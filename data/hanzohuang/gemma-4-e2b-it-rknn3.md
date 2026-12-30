# HanzoHuang/Gemma-4-E2B-it-RKNN3

## Resumen

Gemma-4-E2B-it-RKNN3 es una conversión del modelo de texto Gemma 4 E2B IT de Google DeepMind para ejecutarse de forma nativa sobre la NPU RK3572 de Rockchip. El artefacto, publicado por HanzoHuang, no es un modelo entrenado desde cero: es una cuantización W4A16 del modelo base con los pesos y grafos adaptados al runtime RKNN3 (RKLLM3 Server), pensada para despliegue en placas ARM64 con acelerador de IA.

La conversión prioriza la eficiencia en memoria en lugar de la funcionalidad completa: se han eliminado los codificadores de imagen y audio del modelo original y el contexto compartido entre prompt y respuesta se limita a 1.024 tokens. El repositorio ocupa 6,9 GB y el bundle concreto de RK3572/W4A16 pesa 6,47 GiB, distribuido en seis archivos que incluyen grafo, pesos separados, tokenizador, embeddings y un `.safetensors` con la tabla externa de RoPE.

Es relevante para desarrolladores que quieran ejecutar inferencia local en hardware Rockchip RK3572 (4 GiB de RAM en la placa de referencia) sin salir del ecosistema NPU nativo. La licencia declarada es Apache 2.0, heredada del modelo base y del zoo de conversión, aunque el uso comercial requiere revisar los avisos del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E2B IT; grafo NHWC para RKNN3) |
| Parametros totales | no disponible (denominación E2B del modelo base; sin cifra explícita) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens (compartida entre prompt y respuesta) |
| Tipos de cuantizacion | W4A16 (pesos en 4 bits, activaciones en 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN3 (grafo + pesos separados), `.safetensors` para tabla RoPE, `.bin` para embeddings y capas, tokenizador incluido |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 E2B IT de Google DeepMind, un transformer de la familia Gemma 4 con variante "E2B" y ajuste de instrucciones. La conversión a RKNN3 se realizó con el Rockchip RKNN3 Model Zoo y produce un grafo de inferencia para la NPU RK3572 con cuantización W4A16: pesos empacados en 4 bits y activaciones en 16 bits, lo que reduce el footprint de memoria de la NPU.

Durante la conversión se omitieron los codificadores de imagen y audio, de modo que el resultado es exclusivamente texto. La arquitectura requiere componentes externos gestionados por el runtime: el archivo `.safetensors` proporciona la tabla RoPE externa (`--rope-tensor`) y un archivo que termina en `_per_layer_inputs.embed.bin` se pasa vía `--embed-ple` como entrada de embeddings por capa. No hay datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO; esa información corresponde al modelo original, no al artefacto convertido.

## Capacidades

- Generación de texto en modo conversacional (instrucciones + respuesta), con la etiqueta conversacional `conversational` y compatibilidad con endpoints tipo OpenAI (`/v1/chat/completions`).
- Funciona como servidor HTTP via RKLLM3 Server (imagen Docker con puerto 8080 expuesto).
- Sin capacidades multimodales: los codificadores de imagen y audio se han eliminado en la conversión.
- Sin evidencia de tool calling, function calling, agentes o razonamiento multi-paso (no disponible en la información).
- Capacidades multilingües: no disponible (los idiomas del modelo no vienen listados).
- Contexto efectivo limitado a 1.024 tokens compartidos; no se soporta razonamiento extenso ni documentos largos.

## Casos de uso

- Chat local en placa RK3572: servir un asistente de texto básico a través del endpoint `/v1/chat/completions` para prototipos de domótica o paneles industriales que requieran inferencia local sin conexión a la nube, aprovechando que el modelo cabe en 3 GiB de contenedor.
- Aplicaciones embebidas en borde (edge) con presupuesto de memoria estricto: la cuantización W4A16 y la lectura de ~1,46 GiB de memoria del contenedor durante la prueba permiten ejecutarlo en placas de 4 GiB de RAM.
- Generación de respuestas cortas (tasas de ~8,7 tokens/s): útil para prompts de completado corto (por ejemplo, 25-48 tokens generados), como respuestas de FAQ, extracción de campos o conversaciones de una o dos frases.
- Integración con pipelines OpenAI-compatibles: al exponer `/v1/chat/completions` en `127.0.0.1:18080`, puede insertarse detrás de librerías cliente estándar (SDK de OpenAI, LangChain básico) para sustituir servicios en la nube por un backend local.
- Validación y benchmarking de NPU RK3572: el repositorio incluye un script de test (`scripts/test-rk3572.sh`) y mediciones de un run aislado que sirven como punto de partida para medir latencia, throughput y uso de memoria en nuevas variantes de placa.
- Despliegue reproducible en contenedor: la imagen `ghcr.io/hanzo-huang/rkllm3-docker/llm/gemma-4-e2b-it:rk3572-w4a16` permite arrancar el servicio con `docker run`, montando `/dev/rknpu3`, `/dev/dma_heap` y `/proc/device-tree/compatible`, útil para entornos de laboratorio y demostraciones reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí aporta una medición de una única ejecución aislada en placa RK3572 (4 GiB) con RKNN3 Toolkit/API 1.1.0, RKLLM3 Server 1.1.0p1 y driver rknpu3 1.1.3:

| Prompt | Generado | Velocidad de decodificación | Memoria del contenedor |
|---:|---:|---:|---:|
| 41 tokens | 25 tokens | 8,68 tokens/s | 1,459 GiB |

La velocidad de decodificación excluye el procesamiento del prompt. La lectura de memoria es una única muestra; el autor no ha medido pico de RAM, exactitud ni throughput sostenido.

## Requisitos de hardware

- NPU: Rockchip RK3572 con dispositivo `/dev/rknpu3` y `/dev/dma_heap`; el driver probado es rknpu3 1.1.3.
- RAM: la placa de referencia tiene 4 GiB; el autor usa un límite de contenedor de 3 GiB (`--memory=3g --memory-swap=3g`), con una lectura puntual de 1,459 GiB de RAM del contenedor.
- Almacenamiento: 6,47 GiB para el bundle desplegable (6.9 GB de tamaño del repositorio).
- GPU: no aplica; el artefacto está destinado a la NPU integrada, no a GPUs NVIDIA/AMD.
- CPU/entorno: Linux ARM64 con Docker; se requieren `/dev/rknpu3`, `/dev/dma_heap` y `/proc/device-tree/compatible` montados.
- Latencia y throughput: 8,68 tokens/s de decodificación en la prueba aislada; no se ha medido throughput bajo concurrencia.
- Restricción de concurrencia: dejarel NPU libre de otras cargas y ejecutar una sesión cada vez.
- Opciones de despliegue: imagen Docker precompilada con el modelo y el runtime RKNN3 incluidos (`ghcr.io/hanzo-huang/rkllm3-docker/llm/gemma-4-e2b-it:rk3572-w4a16`) o despliegue nativo RK3572 descargando los archivos por separado con la CLI de Hugging Face (`hf download`).
- No cabe en GPU de consumo: no es un checkpoint para llama.cpp, vLLM, TGI ni Ollama; la conversión es específica del runtime RKNN3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/runtime | Licencia | Uso objetivo |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-RKNN3 (este) | no disponible (familia E2B) | 1.024 tokens | RKNN3 / RK3572 NPU | Apache 2.0 | Inferencia local en NPU Rockchip |
| google/gemma-4-E2B-it (base) | no disponible (familia E2B) | no disponible en la información | Pesos originales de Google (no RKNN3) | Apache 2.0 | Referencia; soporta texto e imagen/audio según el modelo original |
| Conversiones RKNN3 del RKNN3 Model Zoo | no disponible | no disponible | RKNN3 | Apache 2.0 (según repo) | Otras conversiones para NPU Rockchip |

Comparativas adicionales: no disponible en la información proporcionada. Los dos modelos de la tabla no son equivalentes en funcionalidad: la versión original conserva los codificadores multimodales y el contexto completo, mientras que este artefacto los omite y recorta el contexto a 1.024 tokens a cambio de ejecutarse en NPU.

## Limitaciones y advertencias

- Contexto muy reducido: 1.024 tokens compartidos entre el prompt formateado y la respuesta generada; no es apto para documentos largos ni conversaciones multi-turno extensas.
- Sin multimodalidad: se han eliminado los codificadores de imagen y audio del modelo original; solo genera texto.
- Idiomas no especificados: no hay datos sobre cobertura lingüística; conviene probar en el idioma de destino antes de usarlo en producción.
- Rendimiento medido muy limitado: las cifras de 8,68 tokens/s y 1,459 GiB provienen de una única ejecución aislada con generación de 25 tokens; no hay mediciones de pico de memoria, exactitud ni concurrencia.
- Restricción de uso por hardware: funciona únicamente con RKNN3/RKLLM3 y RK3572; no es portable a GPUs convencionales ni a otros runtimes (vLLM, llama.cpp, Ollama, TGI).
- Limitación de concurrencia: el NPU debe estar libre de otras cargas y se ejecuta una sesión cada vez.
- Detalles de conversión dependientes de ficheros auxiliares: hay que mantener juntos el grafo, los pesos, el tokenizador y los embeddings por capa; además hay que verificar el `SHA256SUMS` de los seis archivos del bundle.
- Licencia: Apache 2.0 declarada, pero el autor remite a la licencia y al aviso de conversión (NOTICE) del modelo original de Google DeepMind; conviene revisar términos adicionales del modelo base antes de uso comercial.
- Sin aviso de sesgos específicos en la información disponible; al ser un modelo ajustado a instrucciones puede presentar sesgos del dataset original y riesgo de alucinación, aunque no se han documentado en la ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HanzoHuang/Gemma-4-E2B-it-RKNN3
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Rockchip RKNN3 Model Zoo: https://github.com/airockchip/rknn3-model-zoo/tree/174e44c77230735b1458946debb62b3982c1ee58
- Repositorio de conversión y Docker: https://github.com/Hanzo-Huang/rkllm3-docker
- Guía de despliegue nativo RK3572: https://github.com/Hanzo-Huang/rkllm3-docker/blob/main/docs/rk3572.md
- Script de test en placa: https://github.com/Hanzo-Huang/rkllm3-docker/blob/main/scripts/test-rk3572.sh
- Validación RK3572 en Hugging Face: https://github.com/Hanzo-Huang/rkllm3-docker/tree/main/docs/validation/rk3572/huggingface
- Imagen Docker: `ghcr.io/hanzo-huang/rkllm3-docker/llm/gemma-4-e2b-it:rk3572-w4a16`
