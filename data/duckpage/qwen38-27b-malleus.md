# duckpage/qwen38-27b-malleus

## Resumen

Qwen3.8-27B Malleus es una conversión del modelo multimodal Qwen/Qwen3.8-27B al formato MLS4, un esquema de cuantización de 4 bits diseñado por el proyecto Malleus para su motor de inferencia orientado a APUs AMD RDNA 3.5 (gfx1150 y gfx1151). El modelo conserva las capacidades de entrada image-text-to-text del checkpoint original de 27.000 millones de parámetros, pero almacena los pesos en un único fichero de 17,6 GB con cuantización de grupo 128, rotación Hadamard aleatorizada y calibración GPTQ.

La relevancia de esta conversión radica en que evita duplicar los pesos en el dispositivo: tanto el prefill como el decode leen los mismos pesos de 4 bits (W4A8), lo que reduce el consumo de memoria frente a esquemas que mantienen una copia en fp16 para las fases de prefill. El autor publica mediciones en una Radeon 890M (gfx1150) con 32 GB de RAM de sistema, comparando el rendimiento con llama.cpp Q4_K_M con flash attention.

El modelo se distribuye bajo licencia Apache-2.0, heredada del checkpoint base, y se sirve mediante una API compatible con OpenAI en el puerto 8090 del motor Malleus.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; conversión de formato y precisión) |
| Parámetros totales | 27B (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurable mediante `MALLEUS_CTX`; el ejemplo de despliegue usa `--ctx 32768`) |
| Tipos de cuantización | MLS4: 4 bits, group size 128, rotación Hadamard aleatorizada, calibración GPTQ, W4A8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.malleus` (contenedor GGUF v3) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre el proceso de entrenamiento del checkpoint base Qwen/Qwen3.8-27B en la información proporcionada. La conversión realizada por el autor cambia únicamente el formato de almacenamiento y la precisión de los pesos, sin modificar el resto del modelo.

La innovación técnica destacable es el formato MLS4: pesos de 4 bits con group size 128, una rotación Hadamard aleatorizada que evita que los valores atípicos sobrevivan en fp16 y calibración GPTQ. Esta combinación permite que una sola copia de los pesos sirva tanto para decode como para prefill (W4A8), eliminando la necesidad de mantener una segunda copia más ancha en el dispositivo. El formato se documenta en el repositorio del motor (`src/crates/malleus-gguf`).

## Capacidades

- Generación de texto y procesamiento multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Conversación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`, `/v1/models`, `/health`).
- Contexto de hasta 32.768 tokens configurable en el motor.
- Decodificación especulativa con MTP (multi-token prediction) mencionada como la técnica que permite superar el límite de ancho de banda en decode.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Despliegue local en APUs AMD RDNA 3.5: el modelo está optimizado para ejecutarse en gfx1150 y gfx1151 con 17,6 GB de pesos en disco, lo que permite inferencia de un modelo de 27B en equipos con 32 GB de RAM de sistema sin GPU dedicada de gran VRAM.
- Servicio de chat multimodal en local: el motor expone una API compatible con OpenAI en el puerto 8090, de modo que aplicaciones existentes pueden apuntar a `http://localhost:8090/v1/chat/completions` y enviar imágenes junto con texto.
- Procesamiento de documentos con imágenes: al admitir image-text-to-text y 32.768 tokens de contexto, puede usarse para extraer información de capturas, diagramas o páginas escaneadas en flujos por lotes.
- Evaluación de cuantización en producción: el autor publica tensores de referencia en `duckpage/malleus-golden` para reejecutar la comparación frente al checkpoint bf16 (top-1 de último token, KL y comparación greedy) sin necesidad de descargar los 55 GB del modelo original.
- Inferencia de bajo consumo en estaciones de trabajo con RAM unificada: al ser un modelo denso de 27B a 4 bits, el decode está limitado por ancho de banda; el uso de MTP permite mejorar el throughput en escenarios de generación larga.
- Integración en contenedores: el despliegue se realiza con un Containerfile de Podman y el binario `malleus serve`, lo que facilita empaquetar el modelo y el motor en una imagen reproducible para entornos de desarrollo o CI.

## Benchmarks y rendimiento

El autor publica mediciones en una Radeon 890M (gfx1150, 32 GB de RAM de sistema) comparando Malleus MLS4 con llama.cpp Q4_K_M con flash attention:

| Métrica | Malleus MLS4 | llama.cpp Q4_K_M (flash attention) |
|---|---|---|
| Prefill a 512 tokens (tok/s) | 209,3 | 191,7 |
| Prefill a 1024 tokens (tok/s) | 220,3 | 215,2 |
| Prefill a 2048 tokens (tok/s) | 214,6 | 213,9 |
| Prefill a 8192 tokens (tok/s) | 203,1 | 200,0 |
| Decode a 128 tokens (tok/s) | 5,02 | 4,74 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica que la calidad se verifica con `malleus golden` frente al checkpoint bf16, pero no se incluyen valores numéricos en la model card.

## Requisitos de hardware

- VRAM/RAM: 17,6 GB de pesos en disco a 4 bits; el motor imprime en preflight el coste del modelo y de la sesión en el dispositivo y rechaza la ejecución si no caben. El tamaño del estado KV depende de `MALLEUS_CTX` (32.768 tokens en el ejemplo).
- GPU objetivo: APUs AMD RDNA 3.5, concretamente gfx1150 (Radeon 890M) y gfx1151. Las mediciones publicadas se realizaron en una Radeon 890M con 32 GB de RAM de sistema.
- GPU consumer: cabe en configuraciones con 32 GB de RAM de sistema en APUs RDNA 3.5; no hay datos sobre otras GPU.
- Despliegue: motor Malleus (binario `malleus serve` o imagen de contenedor construida con `deploy/Containerfile`), con API OpenAI en el puerto 8090. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,02 tok/s de decode a 128 tokens y entre 203,1 y 220,3 tok/s de prefill según la longitud del prompt (512 a 8192 tokens) en gfx1150.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duckpage/qwen38-27b-malleus | 27B (denso) | 32.768 tokens configurable | `.malleus` (GGUF v3, 4 bits) | Apache-2.0 | Hugging Face, motor Malleus |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | bf16 (55 GB) | Apache-2.0 | Hugging Face |
| llama.cpp Q4_K_M (referencia del autor) | 27B | no disponible | GGUF Q4_K_M | según modelo base | llama.cpp |

La comparativa se limita a estas referencias porque la información proporcionada no incluye otros modelos de la misma categoría. Frente al checkpoint base, la conversión reduce el tamaño de 55 GB a 17,6 GB manteniendo la licencia Apache-2.0; frente a llama.cpp Q4_K_M, el autor reporta mejoras de prefill de entre el 0,8 % y el 9,2 % y de decode del 5,9 % en gfx1150.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar del checkpoint Qwen3.8-27B, hereda los sesgos de este.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero la conversión hereda la licencia y la autoría del modelo original.
- Hardware restringido: el motor Malleus está orientado a APUs AMD RDNA 3.5 (gfx1150/gfx1151); no hay soporte declarado para GPU NVIDIA ni para otros backends.
- Rendimiento de decode limitado: 5,02 tok/s a 128 tokens en gfx1150; un modelo denso de 27B a 4 bits está limitado por ancho de banda, y el autor advierte que el decode está cerca del suelo salvo que se use decodificación especulativa MTP.
- Calidad de cuantización: la model card no publica métricas numéricas de calidad; la verificación se delega a `malleus golden` frente a los tensores de referencia.
- Repositorio sin adopción: 0 descargas y 0 likes en el momento de la consulta, y creado en noviembre de 2026; no hay evidencia de uso en producción.
- Precisión de la información: el modelo base Qwen/Qwen3.8-27B y el motor Malleus no se detallan en la información disponible; conviene verificar el repositorio del motor y la model card del checkpoint base antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckpage/qwen38-27b-malleus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del motor Malleus: https://github.com/duckpage/malleus
- Mediciones y metodología: https://github.com/duckpage/malleus/blob/main/MODELS.md
- Tensores de referencia para la verificación de calidad: https://huggingface.co/datasets/duckpage/malleus-golden
- Containerfile de despliegue: https://raw.githubusercontent.com/duckpage/malleus/main/deploy/Containerfile
