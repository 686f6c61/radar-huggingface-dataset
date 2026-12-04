# 1bit-MONSTER/Qwen3.8-27B-DFlash2-GGUF

## Resumen

Qwen3.8-27B-DFlash2-GGUF es una conversión a formato GGUF del modelo borrador (draft model) DFlash2 para el modelo objetivo Qwen3.8-27B. Lo publica el usuario 1bit-MONSTER, que parte del borrador original de z-lab (a su vez espejo de incoai/Qwen3.8-27B-DFlash2) y lo convierte y cuantiza sin reentrenar pesos. No es un modelo de lenguaje autónomo: genera bloques de tokens que un Qwen3.8-27B verifica, por lo que solo funciona dentro de un servidor de decodificación especulativa junto a un GGUF del modelo objetivo.

La relevancia del artefacto es práctica: permite acelerar la decodificación de Qwen3.8-27B en el motor 1bit (ruta GGUF de llama.cpp) sin necesidad de usar la cabeza MTP incluida en el propio modelo objetivo. El borrador declara bloques de 8 tokens (siete tokens redactados por paso de verificación) y un selector top-k de 16, y se distribuye en dos cuantizaciones: Q8_0 (2,06 GB) y Q4_K (1,21 GB).

El repositorio tiene 1274 descargas y ningún like en el momento de la consulta, con licencia Apache-2.0 tanto para el borrador como para el modelo base Qwen3.8-27B. El autor clasifica explícitamente el release como "declined" en su propio sistema de control: no aporta filas propias de calidad ni de velocidad porque esas métricas pertenecen a la ficha del modelo objetivo que lo ejecuta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa DFlash2 (bloques de 8 tokens, selector top-k 16) sobre transformer Qwen3.8-27B |
| Parametros totales | 1.924.404.480 (según safetensors del artefacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (2,06 GB) y Q4_K (1,21 GB); conversión intermedia en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors como origen de la conversión) |

## Arquitectura y entrenamiento

El artefacto es una conversión, no un entrenamiento. El flujo declarado parte de los safetensors de z-lab/Qwen3.8-27B-DFlash2 (revisión 50307d4c4cde, sha256 67fc76d68dc5a9415511a4f394ef744d67510cd20e93b37cc2cc7d28e4bab65c, 3.848.817.896 bytes), se convierte a GGUF BF16 con convert_hf_to_gguf.py y se cuantiza con llama-quantize a Q8_0 y Q4_K. El GGUF BF16 intermedio se borró tras la conversión y su hash no quedó registrado, por lo que la cadena de procedencia tiene un salto sin verificar entre el safetensors original y los dos ficheros publicados.

Técnicamente, DFlash2 es un borrador de decodificación especulativa: propone bloques de tokens que el modelo objetivo Qwen3.8-27B acepta o rechaza en un paso de verificación. Los metadatos del GGUF fijan dflash.block_size = 8 (siete tokens redactados por paso) y dflash.selector_top_k = 16. El autor recomienda Q8_0 sobre BF16 para el borrador y señala que DFlash2 rinde mejor en código y salida estructurada que la cabeza MTP incluida en el modelo objetivo, que sigue siendo la opción por defecto para turnos de chat cortos. La conversión se realizó con el fork 1bit-MONSTER/llama.cpp (rama 1bit/hrx-vulkan-patched), que incorpora el port upstream ggml-org/llama.cpp#27816 más cambios del runtime HRX.

## Capacidades

- Redacción de bloques de tokens para decodificación especulativa verificada por Qwen3.8-27B (bloques de 8 tokens, 7 redactados por paso).
- Aceleración de la decodificación del modelo objetivo en código y salida estructurada, donde los bloques largos rinden más.
- Integración con el motor 1bit (`1bit serve --dflash`) y con llama-server del fork mediante `--spec-type draft-dflash -md`.
- No soporta generación autónoma: no produce respuestas por sí mismo ni mantiene conversaciones sin el modelo objetivo.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento propios; esas capacidades pertenecen al modelo objetivo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Aceleración de inferencia de Qwen3.8-27B en producción: desplegar el borrador junto al GGUF del objetivo con `1bit serve -m Qwen3.8-27B-UD-Q4_K_XL.gguf --device hrx --dflash Qwen3.8-27B-DFlash2-q8_0.gguf` para elevar el throughput de decodificación en la ruta HRX.
- Generación de código asistida: al redactar bloques de 8 tokens, DFlash2 rinde especialmente en código y salida estructurada, por lo que encaja en pipelines de autocompletado o generación de parches donde el modelo objetivo verifica cada token.
- Servicios de chat de baja latencia con llama.cpp: usar el fork 1bit-MONSTER/llama.cpp con `--spec-type draft-dflash` para reducir el tiempo por token en despliegues existentes de Qwen3.8-27B sin cambiar de motor.
- Evaluación comparativa de estrategias de especulación: alternar `--mtp` y `--dflash` (son mutuamente excluyentes) para medir la tasa de aceptación por clase de prompt y elegir la mejor opción por carga de trabajo.
- Despliegue con restricciones de memoria: la variante Q4_K (1,21 GB) permite añadir el borrador a entornos donde Q8_0 (2,06 GB) no cabe, manteniendo la verificación del objetivo.
- Reproducibilidad y auditoría de artefactos: el repositorio documenta comandos de conversión y cuantización y el sha256 del safetensors de origen, lo que facilita reconstruir el pipeline en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

El autor no publica filas propias de calidad ni de velocidad para el borrador, y lo justifica: esas métricas pertenecen a la ficha del modelo objetivo. Los únicos datos numéricos declarados son de la ruta DFlash2 sobre un objetivo Qwen3.8-27B.

| Metrica | Resultado |
|---|---|
| Calidad (KLD / mismo top-1) | no medida (el borrador se verifica contra el objetivo, no se puntúa contra una referencia) |
| Velocidad de decodificación | no medida en este repo; en un objetivo Qwen3.8-27B la ruta DFlash2 mide 45,7 tok/s en código (ficha Qwen3.8-27B-Q4_0-H32) |
| Tasa de aceptación especulativa | no medida en este repo; se registra por ficha de objetivo y por clase de prompt |

## Requisitos de hardware

- VRAM adicional para el borrador: 2,06 GB con Q8_0 y 1,21 GB con Q4_K, sumados a la memoria del GGUF de Qwen3.8-27B que se esté sirviendo.
- GPU recomendadas: el autor cita la ruta HRX GPU con el motor 1bit; no se especifican modelos de GPU concretos (A100, H100, RTX 4090) en la información disponible.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; el borrador se ejecuta junto al objetivo y el requisito real lo marca el tamaño de ese objetivo.
- Opciones de despliegue: motor 1bit (`1bit serve --dflash`) y llama-server del fork 1bit-MONSTER/llama.cpp (`--spec-type draft-dflash -md`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 45,7 tok/s en código sobre un objetivo Qwen3.8-27B en la ruta DFlash2, según la ficha del objetivo citada por el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DFlash2-GGUF (este) | Borrador especulativo GGUF | 1.924.404.480 | no disponible | Apache-2.0 | Hugging Face, 1274 descargas |
| Cabeza MTP de Qwen3.8-27B | Borrador integrado en el objetivo | no disponible | no disponible | Apache-2.0 | Incluida en el GGUF del objetivo (`--mtp`) |
| z-lab/Qwen3.8-27B-DFlash2 | Borrador original (safetensors) | no disponible | no disponible | Apache-2.0 | Hugging Face |

El autor indica que DFlash2 redacta bloques más largos y rinde mejor en código y salida estructurada, mientras que la cabeza MTP sigue siendo la opción por defecto para turnos de chat cortos. No se han publicado comparativas numéricas entre ambas estrategias en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: sin un Qwen3.8-27B que verifique, no produce salida utilizable.
- No tiene filas propias de calidad ni de velocidad; cualquier cifra de rendimiento debe tomarse de la ficha del modelo objetivo.
- `--mtp` y `--dflash` son mutuamente excluyentes; no se pueden usar ambas estrategias a la vez en el motor 1bit.
- El autor advierte de que subir `--spec-draft-p-min` por encima de 0 descarta bloques y ralentiza la prosa; la receta integrada del motor lo fija en 0.
- Procedencia incompleta: el GGUF BF16 intermedio se borró y su sha256 no se registró, por lo que un tramo de la cadena de conversión no es verificable.
- El release está clasificado como "declined" por el propio autor en su control de publicación, con fallo en las comprobaciones de métricas medidas y de selección de punto óptimo.
- Idiomas soportados y longitud de contexto no están documentados en el repositorio.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse también la licencia del modelo objetivo y del borrador original.
- Repositorio con 0 likes y 1274 descargas: ecosistema pequeño, con soporte limitado a un fork concreto de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-DFlash2-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Borrador original: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Espejo del borrador: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Colección de variantes Qwen3.8 de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/qwen38-variants-1bit-monster-6b0efbb746440fc0c454e3f1
- Fork de llama.cpp: https://github.com/1bit-MONSTER/llama.cpp (rama 1bit/hrx-vulkan-patched)
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Port upstream de DFlash2 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/27816
- GGUF del objetivo recomendado: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-UD-Q4_K_XL-MTP
