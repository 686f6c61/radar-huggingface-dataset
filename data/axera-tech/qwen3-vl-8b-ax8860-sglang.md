# AXERA-TECH/Qwen3-VL-8B-AX8860-SGLang

## Resumen

Qwen3-VL-8B-AX8860-SGLang es un paquete de despliegue, no un modelo entrenado desde cero, publicado por AXERA-TECH (Axera Semiconductor, fabricante de SoC de inferencia). Adapta el checkpoint Qwen3-VL-8B-Instruct de Alibaba Qwen para ejecutarlo sobre la NPU Axera AX8860 mediante el runtime `sglang-axera`. El repositorio contiene el grafo de visión compilado en formato AXModel, una caché de kernels BRUN precompilada y los scripts de arranque y validación; los pesos del modelo de lenguaje, cuantizados en NVFP4, se descargan aparte desde el repositorio LLM-cp-depot del mismo autor.

El modelo subyacente es un transformer multimodal de 8.000 millones de parámetros con torre de visión, capaz de razonamiento sobre imagen y texto. La adaptación fija la entrada visual a una rejilla de 32x32 parches (512x512 píxeles, 256 tokens de imagen), de modo que cualquier imagen se redimensiona en el servidor antes de la inferencia. El servidor expone una API compatible con OpenAI en el puerto 30001.

Su relevancia es práctica: demuestra que un VLM de 8B puede servirse en hardware NPU de borde con latencias de decodificación cercanas a 28-29 tokens por segundo y un TTFT de 152 ms en texto y 338 ms en visión, sin GPU dedicada. Está validado sobre axnn 9.0 y la licencia del paquete de adaptación es BSD 3-Clause, mientras que el checkpoint original mantiene Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-8B-Instruct) con torre de visión BF16 compilada a AXModel; LM cuantizado NVFP4 |
| Parametros totales | 8.000 millones (8B, según denominación del checkpoint base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (modelopt) para el modelo de lenguaje; BF16 para la torre de visión |
| Idiomas soportados | no disponible |
| Licencia | BSD 3-Clause para los ficheros de adaptación; Apache-2.0 para el checkpoint Qwen3-VL-8B-Instruct |
| Formato de pesos | NVFP4 (pesos LM, descarga separada desde LLM-cp-depot), AXModel (visión, `.axmodel`), caché de kernels BRUN (`.tar.gz`) |
| Hardware objetivo | NPU Axera AX8860 |
| Runtime | sglang-axera sobre axnn 9.0 |
| Resolución de visión | 512x512 fija (rejilla 32x32, 256 tokens de imagen) |
| Tamaño del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer multimodal con una torre de visión que proyecta parches de imagen a embeddings y un modelo de lenguaje que los consume junto al texto. En esta adaptación, la torre de visión se compila a un grafo estático BF16 con entrada `[1024, 1536]` y salida `[256, 16384]`, correspondiente a una rejilla fija de 32x32 parches. El modelo de lenguaje conserva los pesos cuantizados en NVFP4 generados con modelopt. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del checkpoint original en la documentación proporcionada.

La innovación técnica de este repositorio no está en el entrenamiento sino en el despliegue: se incluye una caché de kernels BRUN precompilada con 22 entradas, auditada como conjunto de trabajo válido para este modelo y stack (`c1af9455`), que evita la compilación en tiempo de ejecución en la NPU. El script `import_cache.sh` la extrae en el directorio de caché del runtime (`~/.cache/axdsl`, configurable con `AXDSL_CACHE_DIR`). El servidor se lanza con `run_qwen3_vl_8b_server.sh` y acepta una imagen por petición, redimensionada en servidor a la rejilla fija; para otras resoluciones sería necesario recompilar el grafo de visión.

## Capacidades

- Inferencia de texto: generación autoregresiva validada sobre la NPU AX8860.
- Inferencia de visión: procesamiento de imágenes de una en una, redimensionadas a 512x512 (256 tokens de imagen).
- Comprensión de imagen y texto combinados: el modelo base Qwen3-VL admite preguntas sobre imágenes, descripción y razonamiento visual.
- Servidor compatible con OpenAI: expone endpoints en el puerto 30001, lo que permite integrarlo con clientes y SDKs existentes.
- Streaming mediante SSE: la validación mide TTFT a partir del primer token SSE.
- Capacidades del checkpoint base (razonamiento, código, matemáticas, tool calling, multilingüismo): no verificadas en esta adaptación; la model card solo confirma texto y visión.
- Sin soporte documentado de audio, agentes multi-paso ni modo thinking en esta adaptación.

## Casos de uso

- Inferencia de visión en el borde: despliegue de un VLM de 8B en un dispositivo con NPU AX8860 para clasificación, descripción o extracción de información de imágenes sin depender de la nube, gracias al grafo de visión compilado y a la caché de kernels precompilada.
- Asistencia documental con imágenes: digitalización de facturas, albaranes o formularios escaneados enviando cada imagen al endpoint OpenAI-compatible y obteniendo texto estructurado; el TTFT de 338 ms con imagen permite respuestas interactivas.
- Moderación de contenido visual: análisis de imágenes subidas por usuarios en un flujo de servidor, con una latencia de decodificación de unos 28 tokens/s que hace viable el filtrado en tiempo casi real.
- Chat multimodal de atención al cliente: conversaciones que combinan texto e imágenes (capturas de pantalla, fotos de producto) sobre el servidor local, sin coste de API externa y con los datos en el propio dispositivo.
- Prototipado de agentes visuales: uso del endpoint compatible con OpenAI para conectar el modelo a frameworks de orquestación existentes y probar flujos de percepción-acción en hardware NPU.
- Evaluación de hardware de inferencia: banco de pruebas para medir TTFT, TPOT y throughput de un VLM de 8B en AX8860, con scripts y manifiesto de artefactos incluidos para reproducir las cifras.
- Despliegue aislado en entornos sin GPU: sustitución de servidores GPU por NPUs de bajo consumo en instalaciones donde no hay aceleradores NVIDIA disponibles.

## Benchmarks y rendimiento

Rendimiento medido por el autor sobre AX8860, petición única, decodificación greedy y temporización por tokens SSE:

| Escenario | TTFT (ms) | TPOT (ms) | Decodificación (tok/s) |
|---|---|---|---|
| Texto, 4096 entrada / 128 salida (n=15) | 152,46 | 34,91 | 28,64 |
| Visión, imagen 512x512, 128 salida (n=5) | 337,56 | 35,74 | 27,98 |

Protocolo: en texto se usan IDs de token aleatorios con semillas 1001/1002/1003, 2 calentamientos y 5 mediciones por semilla; en visión, una imagen RGB fija de 512x512 con prompt corto y nonce temprano, 2 calentamientos y 5 mediciones, con 128 tokens de salida forzados. TTFT es la llegada del primer token SSE y TPOT se calcula como (último − primero)/127, con las cachés de prefijo y características en valores por defecto.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Acelerador: NPU Axera AX8860; no se ejecuta sobre GPU convencional con este paquete.
- Memoria: no disponible el requisito exacto de VRAM o memoria de NPU; los pesos del LM están en NVFP4 (4 bits) y la torre de visión en BF16, lo que reduce la huella frente a un checkpoint BF16 completo.
- Almacenamiento: el repositorio de adaptación ocupa 1,2 GB; los pesos NVFP4 y el tokenizador se descargan aparte desde LLM-cp-depot.
- Cabe en GPU de consumo: no aplica; el destino es la NPU AX8860.
- Despliegue: `sglang-axera` sobre axnn 9.0, con el script `run_qwen3_vl_8b_server.sh`; el servidor escucha en el puerto 30001 (configurable con `PORT`).
- Throughput: unos 28,6 tok/s en texto y 28,0 tok/s en visión en decodificación; TPOT en torno a 35 ms.
- Caché: requiere importar la caché BRUN precompilada (`precompiled-cache-c1af9455.tar.gz`, 22 entradas) antes del arranque.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-VL-8B-AX8860-SGLang (esta ficha) | 8B | no disponible | Sí, 512x512 fija | BSD 3-Clause (adaptación) / Apache-2.0 (checkpoint) | NPU AX8860 |
| Qwen3-VL-8B-Instruct (checkpoint base) | 8B | no disponible | Sí | Apache-2.0 | GPU (vLLM, TGI, etc.) |
| Qwen3-VL-8B-Instruct-NVFP4 | 8B | no disponible | Sí | Apache-2.0 | GPU con soporte NVFP4 |

La comparación con otros VLM de 8B (por ejemplo, Llama 3.2 Vision 11B o InternVL) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La resolución de visión está fijada a 512x512 con rejilla 32x32; imágenes de otra resolución se redimensionan en servidor y se pierde detalle. Cambiar la resolución exige recompilar el grafo de visión.
- Solo se admite una imagen por petición según la model card.
- El paquete está atado al hardware AX8860 y al stack axnn 9.0; no es portable a GPU ni a otras NPU sin recompilación.
- La caché de kernels precompilada es específica de este modelo y stack (`c1af9455`); mezclar cachés de otras versiones puede romper la ejecución.
- Solo están validadas las rutas de texto y visión; no hay evidencia publicada de tool calling, agentes, modo thinking ni capacidades multilingües en esta adaptación.
- No se han publicado benchmarks de calidad ni evaluaciones de sesgo o alucinación para esta adaptación; el riesgo de alucinación del checkpoint base no se ha medido aquí.
- La licencia BSD 3-Clause cubre los ficheros de adaptación, pero el uso comercial del checkpoint exige cumplir la Apache-2.0 del Qwen3-VL-8B-Instruct original.
- El número de descargas (362) y de likes (1) es bajo, lo que sugiere poca validación independiente por parte de la comunidad.
- El repositorio se creó y actualizó en diciembre de 2026 según los metadatos; verificar la vigencia del stack antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-VL-8B-AX8860-SGLang
- Pesos NVFP4 y tokenizador (LLM-cp-depot): https://huggingface.co/AXERA-TECH/LLM-cp-depot/tree/main/Qwen3-VL-8B-Instruct
- Stack axnn 9.0 (Pulsar2): https://huggingface.co/AXERA-TECH/Pulsar2/tree/main/9.0
- Sitio de Axera Semiconductor: https://www.axera-tech.com/en
- Página corporativa de Axera: https://axera-tech.com/en
