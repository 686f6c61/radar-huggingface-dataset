# AXERA-TECH/Qwen3-VL-4B-AX8860-SGLang

## Resumen

Qwen3-VL-4B-AX8860-SGLang es un paquete de adaptación del modelo multimodal Qwen3-VL-4B-Instruct para su ejecución sobre la NPU Axera AX8860. Lo publica AXERA-TECH, el fabricante del silicio, e incluye el grafo de visión compilado en formato AXModel, una caché de kernels BRUN precompilada y los scripts de exportación y validación necesarios para servir el modelo con sglang-axera, el backend de SGLang específico para esta NPU.

El modelo resuelve un problema de despliegue: llevar un VLM de 4.000 millones de parámetros a un acelerador de borde con soporte de texto e imagen y una API compatible con OpenAI. El checkpoint del modelo de lenguaje no se almacena en el repositorio, sino que se descarga por separado en formato NVFP4 (4,43 GB de `model.safetensors`), mientras que la torre de visión se distribuye como un AXModel BF16 de rejilla fija de 32x32 parches (512x512 píxeles, 256 tokens de imagen).

Es relevante para quienes despliegan inferencia multimodal en hardware no NVIDIA: demuestra el flujo completo de compilación, validación y servicio sobre AX8860, con métricas de latencia publicadas y una caché de kernels verificada. El repositorio ocupa 1,8 GB y la adaptación se publica bajo licencia BSD 3-Clause, mientras que los pesos originales siguen la Apache-2.0 de Qwen3-VL-4B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL): torre de visión + modelo de lenguaje; pesos del LLM en NVFP4, visión en BF16 compilada a AXModel |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10236 tokens configurados en el lanzamiento (`--context-length 10236`); `--max-total-tokens 16384` |
| Tipos de cuantizacion | NVFP4 en el modelo de lenguaje; BF16 en la torre de visión |
| Idiomas soportados | no disponible |
| Licencia | BSD 3-Clause para los artefactos de adaptación; Apache-2.0 para el checkpoint Qwen3-VL-4B-Instruct |
| Formato de pesos | safetensors (checkpoint NVFP4) y `.axmodel` (grafo de visión compilado para AX8860) |

## Arquitectura y entrenamiento

La ficha corresponde a una adaptación de despliegue, no a un entrenamiento nuevo. El modelo subyacente es Qwen3-VL-4B-Instruct, un transformer multimodal con una torre de visión que proyecta parches de imagen a embeddings y un modelo de lenguaje que los consume junto con el texto. AXERA-TECH no reentrena: convierte el checkpoint a NVFP4 para el LLM y compila la torre de visión a un grafo estático BF16 para la NPU AX8860.

La innovación técnica está en el pipeline de compilación y servicio. La visión usa una rejilla fija de 32x32 parches (entrada BF16 `[1024, 1536]`, salida BF16 `[256, 10240]`), de modo que cualquier imagen se redimensiona en el servidor a 512x512 y se procesa como 256 tokens visuales; para otras resoluciones hay que recompilar con `export_qwen3_vl_vision_axmodel.py`. El repositorio incluye además una caché de kernels BRUN precompilada (22 entradas, stack `c1af9455`) validada por auditoría, y parches de runtime para DMA de visión y rutas de caché en la pila legacy. El servidor se lanza con `--disable-cuda-graph`, `--page-size 256`, `--chunked-prefill-size 256` y `--max-running-requests 1`, lo que refleja un diseño orientado a una sola petición concurrente.

## Capacidades

- Generación de texto e inferencia de lenguaje sobre la NPU AX8860 (validado según la model card).
- Comprensión de imágenes: inferencia de visión validada, con una imagen por petición redimensionada a 512x512.
- Servicio con API compatible con OpenAI mediante `sglang.launch_server`, lo que permite integrarlo con clientes existentes.
- Procesamiento multimodal externo mediante el paquete `sglang.srt.hardware_backend.axera.processors`.
- Soporte de streaming SSE (las métricas de TTFT se miden sobre el primer token SSE).
- Tool calling, agentes, modo thinking, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en el borde: desplegar un VLM de 4B en un dispositivo con NPU AX8860 para tareas de descripción de imágenes o respuesta a preguntas visuales sin depender de GPU NVIDIA, usando el AXModel de visión ya compilado.
- Servicio interno compatible con OpenAI: lanzar el servidor en el puerto 30001 y conectar aplicaciones existentes que usen el esquema de la API de OpenAI, aprovechando el backend `axera` de SGLang.
- Clasificación y extracción de información de documentos escaneados: enviar cada página como imagen de 512x512 y obtener texto estructurado, con un TTFT de visión de 287 ms y 55,2 tok/s de decodificación según las métricas publicadas.
- Prototipado de producto en hardware Axera: validar la viabilidad de una función de visión antes de invertir en un despliegue mayor, usando los scripts de validación de formas y dtypes incluidos.
- Evaluación comparativa de latencia en borde: reproducir el protocolo de medición publicado (semillas 1001/1002/1003, 2 calentamientos y 5 medidas) para comparar AX8860 con otras plataformas.
- Recompilación para resoluciones específicas: si el caso requiere otra rejilla, usar `export_qwen3_vl_vision_axmodel.py` con un checkpoint BF16 y `--grid-size` distinto para generar un AXModel a medida.
- Integración en pipelines de captura: al soportar una imagen por petición y una sola petición concurrente, encaja en flujos secuenciales de inspección o monitorización donde el throughput agregado no es crítico.

## Benchmarks y rendimiento

Métricas publicadas por el autor en AX8860, una sola petición, decodificación greedy y temporización SSE por token:

| Escenario | TTFT (ms) | TPOT (ms) | Decodificación (tok/s) |
|---|---|---|---|
| Texto, 4096 entrada / 128 salida (n=15) | 103,62 | 17,90 | 55,88 |
| Visión, imagen 512x512, 128 salida (n=5) | 287,03 | 18,11 | 55,21 |

Protocolo: texto con IDs de token aleatorios, semillas 1001/1002/1003, 2 calentamientos y 5 medidas por semilla; visión con una imagen RGB fija de 512x512, prompt corto y nonce temprano, 2 calentamientos y 5 medidas, 128 tokens de salida forzados. TTFT es la llegada del primer token SSE y TPOT se calcula como (último − primero)/127. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Axera AX8860, validada con axnn 9.0 (Pulsar2 9.0). No es un modelo para GPU convencional.
- VRAM: no aplica; el consumo es de memoria de la NPU y del host. El checkpoint NVFP4 ocupa 4.430.839.936 bytes (unos 4,43 GB) en disco.
- GPU recomendadas: no disponible; el despliegue está atado al backend `axera` de SGLang.
- Cabe en GPU de consumo: no disponible; el artefacto de visión es un `.axmodel` específico de AX8860.
- Opciones de despliegue: `python -m sglang.launch_server` con `--device axera --attention-backend axera`, `--kv-cache-dtype bfloat16`, `--page-size 256`, `--chunked-prefill-size 256`, `--max-running-requests 1`, `--disable-cuda-graph`. Requiere importar antes la caché de kernels BRUN en `~/.cache/axdsl`.
- Latencia y throughput: TTFT de 103,62 ms en texto y 287,03 ms en visión; TPOT de 17,90 y 18,11 ms; unos 55 tok/s de decodificación en ambos casos, con una sola petición concurrente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-AX8860-SGLang | 4B | 10236 configurado | BSD 3-Clause (adaptación) / Apache-2.0 (checkpoint) | Hugging Face, 41 descargas | Adaptación para NPU AX8860 con SGLang |
| Qwen3-VL-4B-Instruct (original) | 4B | no disponible | Apache-2.0 | Hugging Face | Checkpoint BF16 de referencia; requiere GPU o CPU |
| Otras adaptaciones de borde de VLMs de ~4B | ~4B | no disponible | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks de calidad que permitan una comparación cuantitativa con alternativas; la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo de lenguaje no se incluye en el repositorio: hay que descargarlo de `AXERA-TECH/LLM-cp-depot` y verificar el tamaño (4.430.839.936 bytes) y el sha256 indicados.
- La visión está limitada a una rejilla fija de 32x32 parches: cualquier imagen se redimensiona a 512x512 y solo se admite una imagen por petición. Otras resoluciones exigen recompilar el AXModel.
- La recompilación del grafo de visión requiere un checkpoint BF16 de Qwen3-VL-4B-Instruct; el checkpoint NVFP4 no es válido como entrada.
- El servidor se configura con `--max-running-requests 1`, por lo que no hay concurrencia real: el throughput agregado es bajo.
- Dependencia fuerte del stack Axera: axnn 9.0, sglang-axera, caché de kernels BRUN y parches de runtime. Cambios de versión pueden romper la compatibilidad.
- No se han publicado datos sobre sesgos, tasas de alucinación ni cobertura de idiomas en la información disponible.
- La licencia BSD 3-Clause cubre solo los artefactos de adaptación; el uso comercial del checkpoint está sujeto a la Apache-2.0 del modelo original.
- El número de descargas (41) y de likes (0) es muy bajo, lo que sugiere poca validación comunitaria independiente.

## Enlaces

- [Hugging Face: AXERA-TECH/Qwen3-VL-4B-AX8860-SGLang](https://huggingface.co/AXERA-TECH/Qwen3-VL-4B-AX8860-SGLang)
- [Checkpoint NVFP4: AXERA-TECH/LLM-cp-depot](https://huggingface.co/AXERA-TECH/LLM-cp-depot/tree/main)
- [Toolchain axnn 9.0: AXERA-TECH/Pulsar2](https://huggingface.co/AXERA-TECH/Pulsar2/tree/main/9.0)
- Modelo base: Qwen3-VL-4B-Instruct (enlace no incluido en la información proporcionada)
