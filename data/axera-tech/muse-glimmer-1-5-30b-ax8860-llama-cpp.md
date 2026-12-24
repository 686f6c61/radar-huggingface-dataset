# AXERA-TECH/Muse-Glimmer-1.5-30B-AX8860-llama.cpp

## Resumen

Muse-Glimmer-1.5-30B-AX8860-llama.cpp es una distribución lista para ejecutar del modelo multimodal Muse-Glimmer-1.5-30B, publicada por AXERA-TECH, orientada a aceleradores NPU AX8860 y AX8860P mediante el backend `ggml-axera` de llama.cpp. El paquete incluye pesos GGUF estándar de la comunidad (INT4-Q4_K), un modelo borrador para decodificación especulativa DFlash2, el proyector de visión y binarios estáticos compilados para aarch64, de modo que no hace falta convertirlos ni compilar `.axmodel` offline.

El modelo resuelve el problema de ejecutar un LLM de aproximadamente 27.900 millones de parámetros con ventana de 256K tokens y comprensión de imágenes sobre silicio NPU de borde, manteniendo compatibilidad con la API OpenAI de `llama-server`. Según la model card, con 256K de contexto completo la inferencia ocupa 20,4 GiB de memoria CMM, y con decodificación especulativa activa se alcanzan entre 11,38 y 42,32 tokens por segundo según la tarea, lo que representa hasta 3,92 veces la velocidad de la decodificación nativa.

Su relevancia actual radica en que demuestra inferencia de un modelo multimodal de 30B con contexto de 256K y decodificación especulativa sin pérdida sobre hardware NPU de AXERA, con licencia Apache 2.0 y endpoints compatibles con el ecosistema llama.cpp. La información pública se limita a la model card del repositorio; los datos de entrenamiento del modelo base no se detallan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con encoder ViT (SigLIP de 50 capas) y atención de ventana deslizante (SWA) más atención de contexto largo en bloques FP8 |
| Parametros totales | 27.854.794.240 (metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (262.144) |
| Tipos de cuantizacion | INT4-Q4_K (GGUF); FP8 en la atención de contexto largo |
| Idiomas soportados | inglés (`en`) y chino (`zh`) |
| Licencia | apache-2.0 (metadatos del Hub); los pesos siguen la LICENSE y USAGE_POLICY.md del modelo base meta-models/Muse-Glimmer-1.5-30B-GGUF |
| Formato de pesos | GGUF (llama.cpp); pesos estáticos en `bin/` para aarch64 |
| Tamaño del repositorio | 19,5 GB |
| Pipeline | image-text-to-text (texto más imagen a texto) |
| Backend y acelerador | llama.cpp con `ggml-axera`, AX8860 / AX8860P (NPU de 4 núcleos), SDK V0.9.0+ |
| Decodificación especulativa | DFlash2 (modelo borrador `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, `--spec-type draft-dflash --spec-draft-n-max 15`) |

## Arquitectura y entrenamiento

La model card describe un modelo de aproximadamente 27.900 millones de parámetros con capacidad multimodal: un encoder de visión SigLIP de 50 capas más una capa de proyección, y un decodificador de lenguaje con atención de ventana deslizante combinada con atención de contexto largo en bloques con precisión FP8 para sostener ventanas de 256K tokens. El paquete AX8860 separa tres artefactos GGUF: el modelo principal INT4-Q4_K, el proyector vision-language INT4 (`mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`) y el modelo borrador DFlash2 para decodificación especulativa con verificación sin pérdida.

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento (número de tokens, composición del dataset ni si se aplicó RLHF o DPO al modelo base). Sí se documentan optimizaciones de ejecución en el paquete AXERA: compilación y caché automática de formas computacionales en `AXERA_CACHE_DIR`, atención de ventana en bloques diagonales para el ViT, prefill por bloques de 2048 tokens (`-b 2048 -ub 2048`) y decodificación especulativa DFlash2 con hasta 15 tokens de borrador por paso.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino, servida mediante API OpenAI compatible (`/v1/chat/completions`).
- Comprensión de imágenes (image-text-to-text): descripción de imágenes y preguntas sobre su contenido a través de `llama-mtmd-cli` o de la API con `--jinja` y `--image-max-tokens 1024`. El ejemplo de la model card identifica correctamente un autobús eléctrico y el texto rotulado en la imagen.
- Razonamiento matemático: la model card documenta una derivación de series de Maclaurin como caso de prueba, con aceptación de borrador del 57,3% en DFlash2.
- Generación de código: Python (por ejemplo, una implementación de LRU con TTL) con decodificación especulativa documentada.
- Generación de contenido estructurado tipo SVG: la model card incluye un SVG generado en placa ("pelícano en bicicleta").
- Contexto largo: ventanas de hasta 256K tokens con degradación medida del prefill y del decode.
- Decodificación especulativa DFlash2 sin pérdida de calidad (verificación del token aceptado) mediante el modelo borrador suministrado.
- No se menciona soporte explícito de tool calling, function calling, modo think, audio ni tiempos de razonamiento extendido; la model card no lo documenta.

## Casos de uso

- Asistentes de atención al cliente con contexto largo: con 256K tokens de ventana y 7,04 t/s de decode en esa longitud, el modelo puede mantener conversaciones multi-turno con manuales o historiales extensos incrustados en el prompt en inglés o chino.
- Descripción y análisis de imágenes en el borde: la codificación ViT tarda 1,08 s en caliente para una imagen de 1080×810, adecuado para clasificación y etiquetado de imágenes en dispositivos sin núcleo GPU dedicado.
- Generación de código asistida sobre NPU: el caso de Python con LRU+TTL muestra 23,22 t/s con DFlash2, apto para autocompletado y generación de scripts en entornos con AX8860.
- Generación automática de gráficos vectoriales SVG: el ejemplo del pelícano demuestra la capacidad de producir SVG completo con la placa NPU, útil para generación procedural de iconos y diagramas.
- Razón y tutoría matemática: las series de Maclaurin alcanzan 42,32 t/s con DFlash2 y una aceptación del 57,3%, lo que permite iteraciones de derivada simbólica y explicación paso a paso.
- Inferencia en borde con requisitos de memoria estrictos: 16K de servicio con DFlash2 ocupa 24,9 GiB de CMM, y 256K sin especulación ocupa 20,4 GiB, lo que permite desplegar en placas de 48 GiB de CMM indefinidamente.
- Servicio local compatible con OpenAI: `run.sh -s 8080` levanta un servidor con `/v1/chat/completions` que se integra en clientes y pipelines existentes sin cambiar el contrato.
- Evaluación reproducible de rendimiento: `bench.sh` y los ficheros de prompt (`p_short.txt`, `p4k.txt`, `p8k.txt`, `p32k.txt`) permiten reproducir las curvas de escalado de contexto.

## Benchmarks y rendimiento

Los únicos datos disponibles son los de la model card, medidos sobre AX8860/AX8860P (NPU de 4 núcleos, commit `4d2942bed`), en estado caliente y con `-np 1 -ctxcp 0 --cache-ram 0`. No se publican resultados académicos estándar (MMLU, HumanEval, GSM8K, etc.).

Escalado de contexto sin decodificación especulativa (modelo INT4-Q4_K):

| Contexto | Prompt tokens | Prefill (t/s) | Decode (t/s) | Latencia/token |
|---|---:|---:|---:|---:|
| Corto | 16 | — | 10,87 | 92,0 ms |
| 4K | 4.096 | 981,52 | 10,39 | 96,2 ms |
| 32K | 32.768 | 781,72 | 9,36 | 106,8 ms |
| 128K | 131.072 | 558,44 | 7,28 | 137,4 ms |
| 256K | 253.952 | 417,20 | 7,04 | 142,0 ms |

Decodificación especulativa DFlash2 frente a decode nativo (10,80 t/s, contexto 16K, CMM 24,9 GiB):

| Tarea | Nativo (t/s) | DFlash2 (t/s) | Aceleración | Aceptación |
|---|---:|---:|---:|---:|
| Matemáticas (Maclaurin, 512 tok) | 10,80 | 42,32 | 3,92x | 57,3% (media 9,46 pasos, pico 64,6 t/s) |
| SVG (pelícano en bici, 983 tok) | 10,80 | 30,56 | 2,83x | 43,7% |
| Código (Python LRU+TTL, 512 tok) | 10,80 | 23,22 | 2,15x | 24,4% |
| Preguntas técnicas en chino (512 tok) | 10,80 | 11,38 | 1,05x | 8,7% (media 2,28 pasos) |

Visión: `bus.jpg` (1080×810), ViT de 50 capas a T=3888 en 1.074 ms más proyección a T=972 en 9 ms, total 1.083 ms en caliente.

Otro dato: la memoria CMM necesaria es 20,4 GiB a 256K y 24,9 GiB a 16K con DFlash2.

## Requisitos de hardware

- Acelerador objetivo: AX8860 / AX8860P (NPU de 4 núcleos); SDK AXERA V0.9.0+.
- Memoria CMM: 20,4 GiB con 256K de contexto sin especulación; 24,9 GiB para servir 16K con DFlash2; la model card indica que las variantes de 48 GiB, 64 GiB y 112 GiB son válidas.
- GPU consumidoras: no aplica; el paquete se ejecuta mediante el backend `ggml-axera` y no se documenta ejecución en GPU convencionales (no disponible).
- Despliegue: binarios estáticos en `bin/` (`llama-server`, `llama-completion`, `llama-mtmd-cli`, `llama-perplexity`) para aarch64; los pesos son GGUF estándar y, en principio, los mismos ficheros pueden cargarse con llama.cpp convencional, aunque el rendimiento documentado es el de NPU AX8860.
- Latencia y rendimiento: 92,0–142,0 ms por token según contexto (sin especulación); 42,32 t/s en caliente en matemáticas con DFlash2; prefill de 981,52 t/s a 4K y 417,20 t/s a 256K.
- Primer arranque: compilación de formas y coste de caché de aproximadamente 1 minuto; las ejecuciones posteriores cargan la caché en milisegundos.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la información proporcionada, por lo que las filas alternativas figuran como no disponible.

| Modelo | Parámetros | Contexto | Licencia | Backend/Acceso | Rendimiento documentado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-AX8860-llama.cpp | 27,85B | 256K | apache-2.0 (metadatos) | llama.cpp + ggml-axera sobre AX8860 | 7,04–42,32 t/s según contexto y DFlash2 |
| Muse-Glimmer-1.5-30B-GGUF (modelo base) | no disponible (el repo base comparte cuantización) | no disponible | LICENSE/USAGE_POLICY.md del upstream | GGUF estándar | no disponible |
| Alternativa 1 (mismo tamaño o tarea) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 (mismo tamaño o tarea) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card y los metadatos solo declaran inglés y chino como idiomas; no hay evaluación de calidad en español.
- La cuantización INT4-Q4_K introduce degradación de calidad frente al modelo en precisión completa; no se publican evaluaciones perplejidad/MMLU con esta cuantización.
- Los benchmarks publicados utilizan un único usuario (`-np 1`) y contexto de 16K–256K; no se documenta rendimiento con batching múltiple ni en cargas concurrentes.
- La decodificación especulativa DFlash2 reduce su eficacia en chino (1,05x, aceptación del 8,7%), y en código la aceptación es del 24,4%, por lo que la ganancia varía mucho por dominio.
- La licencia de los metadatos es apache-2.0, pero los pesos heredan la LICENSE y el USAGE_POLICY.md del modelo base `meta-models/Muse-Glimmer-1.5-30B-GGUF`, que hay que revisar antes de uso comercial; la model card remite explícitamente a ellos.
- El paquete está destinado a AX8860/AX8860P con SDK V0.9.0+; los binarios incluidos son aarch64 estáticos y no se documenta ejecución en otras plataformas.
- El primer arranque tiene una latencia de compilación de aproximadamente 1 minuto por forma nueva; los ficheros descargados de HF no conservan permisos de ejecución y deben lanzarse con `sh`.
- Riesgo de alucinación y sesgos no se han evaluado de forma específica; el modelo se apoya en un corpus de entrenamiento no publicado en la información disponible.
- El tamaño de contexto de 256K compensa parcialmente la ventana, pero el decode cae a 7,04 t/s en ese extremo, lo que limita la fluidez percibida en tareas de generación larga.
- No se documenta soporte de tool calling ni agentes; no debe asumirse sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Muse-Glimmer-1.5-30B-AX8860-llama.cpp
- Modelo base GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Ficheros citados en la model card (relativos al repositorio): `Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`, `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`, `run.sh`, `bench.sh`, `pelican.svg`, `pelican.png`, `bus.jpg`, `LICENSE`, `USAGE_POLICY.md`.
- Paper, blog, demo o repositorio de código adicional: no disponible.
