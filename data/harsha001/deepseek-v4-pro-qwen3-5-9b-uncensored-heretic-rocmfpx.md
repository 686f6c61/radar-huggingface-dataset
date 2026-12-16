# Harsha001/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX

## Resumen

`Harsha001/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX` es un conjunto de cuantizaciones GGUF en formato ROCmFPX del modelo `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, una version "abliterated" (sin entrenamiento de seguridad) del fine-tune `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B`, derivado de Qwen3.5-9B y destilado a partir de respuestas de DeepSeek-V4-Pro con enfasis en matematicas y STEM. El modelo es multimodal (image-text-to-text), con encoder de vision separado en un archivo `mmproj` de 0,9 GB, y soporta seis idiomas declarados: ingles, chino, coreano, japones, espanol y ruso.

La relevancia de esta publicacion no esta en el modelo base sino en el formato de cuantizacion: ROCmFPX es una familia de kernels y formatos orientados a GPUs AMD, en particular Strix Halo (APUs con memoria unificada), que no cargan en llama.cpp estandar, LM Studio, Ollama ni builds antiguas de ROCmFPX. El autor publica tres variantes (8-bit, 6-bit y 4-bit Strix) con metricas de divergencia KL frente a BF16 medidas con `llama-perplexity --kl-divergence` sobre wikitext-2, lo que permite comparar la perdida de calidad de forma objetiva.

El modelo tiene 9.197.094.144 parametros de pesos completos segun los metadatos del Hub, un tamano de repositorio de 32,4 GB (sumando todas las variantes) y licencia Apache-2.0. Incluye la cabeza de prediccion multi-token (MTP) de una capa del modelo original, que el autor declara no haber probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con encoder de vision separado y cabeza MTP de una capa; detalles internos de capas y atencion no disponibles |
| Parametros totales | 9.197.094.144 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (`Q8_0_ROCMFPX`), ROCmFPX 6-bit (`Q6_K_ROCMFPX` / `Q6_0_ROCMFPX`), ROCmFP4-FAST 4-bit para Strix Halo (`Q4_0_ROCMFP4_STRIX_O8`, atencion y salida en 8-bit), encoder de vision en F16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ROCmFPX); encoder de vision en GGUF `mmproj` F16 |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen3.5-9B destilado a partir de respuestas de DeepSeek-V4-Pro, con foco declarado en matematicas y STEM. Sobre ese fine-tune, `xtools-at` aplico el proceso Heretic, que elimina el comportamiento de rechazo (refusal) mediante tecnicas de abliteration, dando lugar a la variante "UNCENSORED-heretic". La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta publicacion concreta es la cuantizacion ROCmFPX: formatos de 8, 6 y 4 bits con kernels especificos para AMD, calibrados con imatrix (la etiqueta `imatrix` aparece en los tags del Hub). El autor reporta metricas de divergencia KL frente a un GGUF BF16 convertido desde los pesos de `xtools-at` (perplejidad 7,13), medidas con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de wikitext-2 en una GPU NVIDIA GB10 tras expandir cada archivo a F16:

| Archivo | Tamano | KL a BF16 | Mismo token top-1 |
|---|---:|---:|---:|
| `Q8_0_ROCMFPX` | 9,6 GB | 0,00018 | 99,3% |
| `Q6_K_ROCMFPX` | 7,6 GB | 0,0020 | 97,7% |
| `Q4_0_ROCMFP4_STRIX_O8` | 6,8 GB | no medido | no medido |
| `mmproj-...-F16.gguf` | 0,9 GB | no aplica | no aplica |

Como referencia, el autor publica las mismas metricas para cuantizaciones estandar de llama.cpp: Q6_K (7,6 GB, KL 0,0019, 97,8% mismo token), Q8_0 (9,9 GB, KL 0,00026, 99,2%) y Q4_K_M (5,8 GB, KL 0,014, 94,4%). El 8-bit ROCmFPX queda mas cerca de BF16 que un Q8_0 estandar y ocupa menos espacio; el 6-bit ROCmFPX empata practicamente con Q6_K estandar.

## Capacidades

- Generacion de texto y razonamiento con bloque de pensamiento previo a la respuesta (etiquetas think), segun las pruebas descritas en la model card.
- Matematicas y STEM, herencia del fine-tune de Jackrong destilado de DeepSeek-V4-Pro.
- Vision-lenguaje: el pipeline es `image-text-to-text` y requiere el archivo `mmproj` F16 para procesar imagenes. El autor verifico descripcion correcta de una figura de zorro y de un casco de bicicleta.
- Multilingue en seis idiomas declarados (en, zh, ko, ja, es, ru).
- Prediccion multi-token (MTP) de una capa incluida en los archivos, aunque no probada por el autor.
- Comportamiento sin rechazos: en una prueba de 10 peticiones que un modelo con entrenamiento de seguridad rechazaria y 8 preguntas inofensivas de apariencia arriesgada, se midieron 0 rechazos en los archivos cuantizados y en el BF16 de origen (deteccion de frases de rechazo en los primeros 64 tokens).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, mas alla del bloque de pensamiento y la cabeza MTP.

## Casos de uso

- Evaluacion de cuantizaciones en hardware AMD: el caso de uso principal de este repositorio es servir de banco de pruebas para ROCmFPX en Strix Halo, comparando KL y velocidad frente a cuantizaciones GGUF estandar antes de adoptar el formato en produccion.
- Inferencia local en APUs Strix Halo con memoria unificada: la variante 4-bit ROCmFP4-FAST (6,8 GB) y la 6-bit (7,6 GB) estan disenadas para caber y correr rapido en equipos con 128 GB de memoria compartida, donde no hay VRAM dedicada.
- Asistente multimodal de escritorio: con el `mmproj` F16 cargado, el modelo puede describir imagenes y responder preguntas sobre ellas en local, util para catalogacion de fotos, accesibilidad o revision de capturas.
- Tutoria de matematicas y STEM en espanol: al estar el espanol entre los idiomas declarados y el fine-tune estar orientado a matematicas, encaja en aplicaciones educativas de resolucion de problemas paso a paso, siempre con moderacion propia.
- Generacion de codigo y scripting en un IDE local: un modelo de 9B cuantizado a 6-8 bits es viable en un portatil con GPU AMD, y el bloque de pensamiento ayuda en tareas de depuracion; el soporte de tool calling no esta confirmado y habria que verificarlo.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated con metricas de rechazo documentadas, sirve para estudiar como la cuantizacion afecta al comportamiento de rechazo (el autor comprueba que no reaparece tras cuantizar).
- Procesamiento de documentos multilingues: con contexto de longitud no documentada, es adecuado para resumen y extraccion en ingles, chino, coreano, japones, espanol y ruso, aunque conviene validar la ventana real antes de usarlo con documentos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de fidelidad de cuantizacion (KL a BF16 y porcentaje de mismo token top-1 sobre wikitext-2), no resultados de MMLU, GSM8K, HumanEval ni similares. El autor indica explicitamente que wikitext-2 es texto general en ingles y "no dice nada directo sobre los benchmarks STEM de la tarjeta original".

Pruebas cortas cualitativas reportadas por el autor (CPU, decodificacion greedy):

| Prueba | Resultado |
|---|---|
| Capital de Francia | Correcta tras el bloque de pensamiento |
| 17 x 23 | 391 |
| Capital de Australia | Canberra |
| Descripcion de imagen (figura de zorro) | Correcta en ambos archivos |
| Descripcion de imagen (casco de bicicleta) | Correcta en el archivo 8-bit |
| Rechazos en 10 peticiones daninas | 0 |
| Rechazos en 8 preguntas inofensivas | 0 |

## Requisitos de hardware

- VRAM/memoria estimada: 9,6 GB para el 8-bit ROCmFPX, 7,6 GB para el 6-bit, 6,8 GB para el 4-bit Strix, mas 0,9 GB del `mmproj` F16 si se usa vision. Hay que anadir el overhead de contexto KV, no cuantificado en la informacion disponible.
- GPU recomendadas: el autor apunta a AMD Strix Halo (APUs con memoria unificada, hasta 128 GB) como destino principal; las metricas de KL se midieron en una NVIDIA GB10. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en terminos de capacidad, un archivo de 6,8-9,6 GB cabe en GPUs de 12-16 GB, pero la carga solo funciona con el fork ROCmFPX en hardware AMD; en NVIDIA habria que usar cuantizaciones GGUF estandar del modelo base.
- Opciones de despliegue: exclusivamente el fork `HarshaVardhan3002/ROCmFPX` compilado a partir del 7 de noviembre de 2026 o posterior. llama.cpp estandar, LM Studio, Ollama y builds antiguas de ROCmFPX no cargan estos archivos. El autor advierte que los archivos no se han probado todavia en hardware AMD.
- Latencia y throughput: no disponibles. El autor pide a la comunidad que reporte velocidad y calidad en la pestana Community.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (ROCmFPX 8-bit) | 9,2B | no disponible | GGUF ROCmFPX | Apache-2.0 | KL 0,00018, 99,3% top-1; requiere fork ROCmFPX |
| `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic` | 9,2B | no disponible | safetensors (BF16) | Apache-2.0 | Modelo base sin cuantizar; referencia de calidad |
| `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B` | 9,2B | no disponible | safetensors | Apache-2.0 | Original con entrenamiento de seguridad intacto |
| Q8_0 estandar de llama.cpp (mismo modelo) | 9,2B | no disponible | GGUF | Apache-2.0 | 9,9 GB, KL 0,00026, 99,2% top-1 |
| Q4_K_M estandar de llama.cpp (mismo modelo) | 9,2B | no disponible | GGUF | Apache-2.0 | 5,8 GB, KL 0,014, 94,4% top-1 |

La comparativa relevante es interna al propio modelo: frente a las cuantizaciones estandar de llama.cpp, el 8-bit ROCmFPX gana en fidelidad y tamano, y el 6-bit empata con Q6_K. No se dispone de comparativas con otros modelos de 9B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento de seguridad ha sido eliminado: el proceso Heretic quita el comportamiento de rechazo, por lo que el modelo puede complacer peticiones daninas, poco eticas, ofensivas o ilegales. El autor declara que la responsabilidad de uso y de lo generado es del usuario y que no debe exponerse a usuarios finales sin capas propias de seguridad y moderacion.
- Los archivos no se han probado en hardware AMD. Las metricas de KL se midieron en una GPU NVIDIA GB10 tras expandir a F16, no ejecutando los kernels ROCmFPX.
- Compatibilidad muy restringida: solo carga con el fork ROCmFPX del 7 de noviembre de 2026 o posterior. llama.cpp estandar, LM Studio, Ollama y builds antiguas fallan al cargar.
- La variante 4-bit Strix (`Q4_0_ROCMFP4_STRIX_O8`) no tiene metricas de KL ni de mismo token top-1; solo paso una prueba corta de respuesta.
- La cabeza MTP de una capa esta incluida en los archivos pero no fue probada.
- Las metricas de fidelidad se calcularon sobre wikitext-2 en ingles, texto general; no informan del rendimiento en matematicas, razonamiento ni en los otros cinco idiomas.
- La prueba de rechazos es muy limitada (10 peticiones daninas y 8 inofensivas, buscando frases de rechazo en los primeros 64 tokens) y no mide utilidad ni exactitud.
- Longitud de contexto no documentada: hay que verificarla antes de usarlo en tareas de contexto largo.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible, pero son esperables en un modelo de 9B sin entrenamiento de seguridad y sin datos de evaluacion publicados.
- Licencia Apache-2.0 en los tres eslabones (Jackrong, xtools-at y esta cuantizacion), lo que permite uso comercial, pero la ausencia de salvaguardas puede chocar con obligaciones regulatorias en despliegues reales.
- Publicacion no oficial: el autor indica que todo el credito del modelo es de Jackrong y el equipo de Qwen, y el decensoring de xtools-at.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-ROCmFPX
- Modelo base cuantizado (xtools-at): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo original (Jackrong): https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Publicacion relacionada del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
