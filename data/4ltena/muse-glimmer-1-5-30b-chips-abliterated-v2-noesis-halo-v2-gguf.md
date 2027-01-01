# 4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF es una derivación GGUF publicada por el usuario 4ltena (Altena Works) sobre el paquete cuantizado de Kujirachan, que a su vez parte del modelo base Muse-Glimmer-1.5-30B de meta-models. No se trata de un modelo nuevo entrenado desde cero, sino de un empaquetado "Method C": los 731 tensores cuantizados del GGUF original en formato UD-Q5_K_M se conservan bit a bit sin recuantizar y solo se amplía la cabecera GGUF con 16 entradas de metadatos `noesis_halo.*` v2, más un codificador de resumen temático ("gist encoder") de 2.146.305 parámetros empaquetado aparte en `noesis_halo.safetensors`.

La innovación es el mecanismo Noesis-Halo v2, orientado a contexto largo. En lugar de depender solo de la ventana de atención, el sistema extrae estados ocultos al 70% de profundidad (capa 36 de 52, `hidden_size = 6656`) y entrena un `NeuralTopicGistEncoder` (`d_gist = 256`, `d_mid = 64`) que resume la conversación en un vector de 256 dimensiones; ese vector se usa para recuperar identificadores de prefijo que han salido de la ventana. Con este codificador dedicado, el Top-5 en WikiText-2 sube de 50,89% a 52,68% y el Top-1 en OpenFrontier-10K de 5,36% a 9,82% frente al gist "stock" reutilizado.

Es relevante ahora porque propone una ruta de bajo coste para conceder memoria efectiva de largo plazo a un GGUF de 30B sin reentrenar los pesos y sin tocar su cuantización. Conviene leerlo con cautela: el nombre "30B" aparece en el identificador, pero el recuento de parámetros no está verificado y la model card no infiere VRAM ni tamaño de pesos a partir de él. Además, el modelo hereda la condición de "abliterated" (edición de pesos para suprimir el rechazo) del upstream, con el riesgo de comportamiento que eso implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (upstream Muse-Glimmer-1.5; 52 capas según la referencia a "layer 36 / 52" de la model card) |
| Parametros totales | no disponible (el recuento del identificador "30B" no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona "long-context" y una prueba con desbordamiento de más de 1.024 tokens) |
| Tipos de cuantizacion | UD-Q5_K_M (Q5_K_M "unsloth dynamic") en el GGUF principal; sin recuantización respecto al upstream |
| Idiomas soportados | en, ja, multilingüe (según etiquetas y cabecera de la model card) |
| Licencia | MIT para el empaquetado y el codificador de Altena Works; pesos upstream bajo Apache-2.0 y `USAGE_POLICY.md` |
| Formato de pesos | GGUF (`Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-UD-Q5_K_M-noesis-halo-v2.gguf`, 17,88 GiB / 19.194.299.936 bytes) + `noesis_halo.safetensors` (8,21 MiB) |

## Arquitectura y entrenamiento

El artefacto es un retrofit, no un entrenamiento completo. Los 731 tensores cuantizados del `Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-UD-Q5_K_M.gguf` (SHA-256 `ea9c8dab608112d803c0f16eb235afc82424f955910e1962a3dfca6c39e1b33d`) se copian literalmente, sin deserializar ni volver a cuantizar, y solo se añaden 16 pares clave-valor `noesis_halo.*` v2 y la etiqueta `noesis-halo-v2` en la cabecera GGUF. El sufijo "CHiPS-Abliterated-V2" procede del upstream y describe una edición de 13 tensores repartidos entre las capas 18 y 31; esa edición no la realiza este repositorio.

El único componente entrenado de nuevo es el `NeuralTopicGistEncoder` de CHiPS-V2, de 2.146.305 parámetros, empaquetado en `noesis_halo.safetensors`. Se entrenó tomando estados ocultos de la capa 36 (70% de profundidad, `hidden_size = 6656`) extraídos directamente del GGUF cuantizado mediante la utilidad `llama-noesis-tap-dump`, sobre WikiText-2 de entrenamiento y OpenFrontier-10K limpio (sin Claude), en 672 pares y sin datos de QA ni de diálogo de benchmarks. El resultado es un codificador de gist con `tap_layer = 36`, `d_gist = 256` y `d_mid = 64`, configurado con un adaptador "Strict Total-O(1)" documentado en `noesis_halo_adapter_config.json`.

## Capacidades

- Generación de texto autorregresiva en inglés, japonés y multilingüe, con orientación conversacional (etiqueta `conversational`).
- Memoria de contexto largo mediante el mecanismo Noesis-Halo v2: recuperación de identificadores de prefijo expulsados de la ventana, verificado en un flujo de desbordamiento de más de 1.024 tokens.
- Variante "abliterated": los pesos upstream han sido editados para suprimir los mecanismos de rechazo, lo que cambia el comportamiento de seguridad por defecto.
- Ejecución en llama.cpp mediante un motor específico (`Altena-Works/llama.cpp-noesis`, C++17/CUDA) que carga automáticamente el gist encoder (`gist_encoder_attached: true`, `gist_d_vec: 256`).
- Etiquetas `strict-o1` y `long-context` declaradas por el autor; no se documenta en la información disponible a qué se refiere exactamente `strict-o1` más allá del nombre del adaptador "Strict Total-O(1)".
- Soporte de tool calling / function calling: no disponible.
- Capacidades de visión o audio: no disponible (el pipeline es `text-generation`).
- Modo de razonamiento extendido: no disponible (la model card no menciona "etiquetas think").

## Casos de uso

- Asistentes conversacionales de sesiones largas: el gist encoder resume la conversación en un vector de 256 dimensiones y permite recuperar referencias que ya salieron de la ventana, lo que resulta útil en chat multi-turno donde el usuario vuelve a mencionar datos introducidos mucho antes.
- Procesado de documentos extensos en local: con un GGUF de 17,88 GiB y cuantización Q5_K_M, el modelo cabe en una configuración con una GPU de 16 GB más offload a CPU, lo que permite analizar documentos técnicos sin salida a servicios en la nube.
- Resumen temático y recuperación de contexto en agentes: el `NeuralTopicGistEncoder` ofrece una señal de routing de 0,0807 ms por paso, adecuada para decidir qué fragmento de historial debe reinyectarse en el prompt antes de cada generación.
- Servidores de inferencia con persistencia de prefijo: el mecanismo de recuperación de identificadores evictos puede usarse en backends de chat que comparten contexto entre peticiones, reduciendo la necesidad de reenviar todo el historial.
- Evaluación de técnicas de memoria explícita para LLM: con dos puntos de referencia reproducibles (WikiText-2 Top-5 = 52,68%; OpenFrontier-10K Top-1 = 9,82%) y un manifiesto `gguf_verification.json`, el repositorio sirve como banco de pruebas para comparar métodos de compresión de contexto.
- Investigación en seguridad de modelos "abliterated": la variante suprimida de rechazo permite estudiar empíricamente el efecto de la edición de pesos en capas 18–31 sobre el comportamiento de negativa, siempre que el despliegue se haga bajo un entorno controlado.
- Generación de texto en japonés e inglés en entornos con recursos limitados: el perfil multilingüe declarado cubre tareas de traducción y redacción en ambos idiomas sin requerir GPUs de datacenter.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a la validación interna del gist encoder de CHiPS-V2 frente al gist reutilizado del modelo INT4 base, no a benchmarks generales de razonamiento o código:

| Codificador de gist | WikiText-2 Top-5 | OpenFrontier-10K Top-1 | OpenFrontier-10K Top-5 |
|---|---|---|---|
| Gist "stock" de Muse-Glimmer-1.5-30B-INT4 (reutilizado) | 50,89% | 5,36% | 25,89% |
| Gist dedicado CHiPS-V2 Method C (incluido) | 52,68% (+1,79 pt) | 9,82% (+4,46 pt) | 31,25% (+5,36 pt) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta una ejecución verificada con 12,88 GiB de VRAM incluyendo 74 MiB de KV cache, más 5,81 GiB de RAM de host con `-ngl 38`.
- GPU recomendadas: RTX 5070 Ti de 16 GB es la configuración verificada; cualquier GPU con 12–16 GB y soporte CUDA puede servir con el mismo nivel de offload.
- Cabe en GPU de consumo: sí, con offload parcial de capas a CPU y RAM de al menos 6 GB adicionales.
- Opciones de despliegue: `Altena-Works/llama.cpp-noesis` con `llama-server` (el autor facilita el arranque rápido); el GGUF es estándar y puede cargarse con otras builds de llama.cpp, pero sin las ventajas del gist encoder ni de las claves `noesis_halo.*`.
- Latencia y rendimiento medidos: 32,0 tok/s de preproceso y 6,4 tok/s de generación en la configuración RTX 5070 Ti + offload; el routing de gist tarda 0,0807 ms (`last_route_ms`).
- Almacenamiento: 17,88 GiB para el GGUF y 8,21 MiB para `noesis_halo.safetensors`, que debe colocarse en el mismo directorio que el `.gguf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (noesis-halo v2, Method C) | no disponible (nombre "30B" sin verificar) | no disponible ("long-context") | WikiText-2 Top-5 52,68%; OpenFrontier-10K Top-1 9,82% | MIT (empaquetado); Apache-2.0 (pesos upstream) | Hugging Face, GGUF, 560 descargas |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face, GGUF (fuente de este retrofit) |
| 4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF | no disponible | no disponible | gist reutilizado: WikiText-2 Top-5 50,89% | no disponible en la información | Hugging Face, GGUF (INT4) |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face, GGUF |

## Limitaciones y advertencias

- "Abliterated": los pesos upstream han sido modificados para suprimir negativas, por lo que el modelo puede responder a peticiones que otros modelos rechazarían; no está pensado para producción sin filtros adicionales.
- No es un lanzamiento oficial de Meta, Unsloth ni Kujirachan; el autor lo declara explícitamente.
- Riesgo de alucinación estándar en modelos cuantizados con recuperación basada en gist: el vector de 256 dimensiones puede coincidir con temas superficialmente similares y recuperar un prefijo incorrecto. Con un Top-1 del 9,82% en OpenFrontier-10K, la tasa de acierto es baja y la recuperación debe tratarse como un mecanismo de ayuda, no como un sistema de memoria fiable.
- El recuento de parámetros no está verificado; no debe asumirse que el modelo tenga exactamente 30B ni dimensionar VRAM a partir del nombre del repositorio.
- La cuantización es UD-Q5_K_M, de la línea "unsloth dynamic"; mezclar capas con distintos niveles de precisión puede degradar tareas específicas sin que el autor publicara comparativa.
- El beneficio del gist encoder requiere `llama.cpp-noesis` y la carga del `noesis_halo.safetensors`; con builds estándar de llama.cpp el GGUF se comporta como el upstream, sin las ventajas de Noesis-Halo v2.
- Licencia dual: el empaquetado es MIT, pero los pesos upstream siguen bajo Apache-2.0 y `USAGE_POLICY.md`, cuyos términos deben revisarse antes de cualquier uso comercial.
- Soporte idiomático declarado solo para inglés y japonés más "multilingual" genérico; no hay evaluación publicada en castellano.
- No se han publicado benchmarks de calidad general (MMLU, HumanEval, GSM8K), por lo que la idoneidad para tareas de código, matemáticas o razonamiento no está acreditada.
- El repositorio tiene 0 likes y 560 descargas en el momento de la consulta: ecosistema pequeño y sin validación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF
- Modelo base (GGUF upstream): https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF
- GGUF upstream de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Implementación y runtime Noesis-Halo v2: https://github.com/Altena-Works/Noesis-Halo
- Motor de inferencia llama.cpp-noesis: https://github.com/Altena-Works/llama.cpp-noesis
- Release INT4 con Noesis-Halo v2: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-INT4-noesis-halo-v2-GGUF
- Licencia MIT del empaquetado: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF/blob/main/LICENSE
- Licencia Apache-2.0 de los pesos upstream: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF/blob/main/LICENSE-APACHE-2.0
- Política de uso: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF/blob/main/USAGE_POLICY.md
- GGUF principal: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF/blob/main/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-UD-Q5_K_M-noesis-halo-v2.gguf
- Codificador de gist: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF/blob/main/noesis_halo.safetensors
- Configuración del adaptador: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF/blob/main/noesis_halo_adapter_config.json
- Manifiesto de verificación GGUF: https://huggingface.co/4ltena/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-noesis-halo-v2-GGUF/blob/main/gguf_verification.json
