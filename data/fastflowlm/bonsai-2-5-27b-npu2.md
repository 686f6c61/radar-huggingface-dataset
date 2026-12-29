# FastFlowLM/Bonsai-2.5-27B-NPU2

## Resumen
Bonsai-2.5-27B-NPU2 es un paquete de pesos preconvertido del modelo Ternary Bonsai 2.5 27B para su ejecución en las NPU AMD Ryzen AI XDNA2 (familia de arquitectura aie2p) mediante el runtime FastFlowLM (FLM). Lo publica FastFlowLM, que parte del GGUF de PrismML y de la arquitectura base Qwen3.8-27B de Alibaba, ambos bajo licencia Apache-2.0.

El modelo resuelve un problema muy concreto: llevar un transformer de 27.000 millones de parámetros a inferencia local en el motor neural integrado de los procesadores Ryzen AI (por ejemplo, Strix Halo) sin depender de una GPU discreta. La clave son sus pesos ternarios nativos de 2 bits en formato PQ2_0, que reducen el tamaño en disco a unos 7,27 GB y el consumo de memoria en ejecución a unos 9,4 GB RSS con 32.000 tokens de contexto.

Su relevancia radica en que combina una ventana de contexto de 32k (64k máximo), razonamiento con etiquetas think conmutable y tool calling en formato XML de Qwen, todo ejecutándose íntegramente en NPU y con una API compatible con OpenAI a través de `flm serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de atención híbrida (DeltaNet, atención lineal, más GQA de atención completa); base Qwen3.8-27B |
| Parametros totales | 27B (27.000 millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k por defecto, 64k máximo |
| Tipos de cuantizacion | Ternaria nativa de 2 bits PQ2_0, convertida sin pérdida mediante `FLM_Q4NX_Converter` con rotaciones de Walsh-Hadamard en la NPU |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete preconvertido para NPU XDNA2 (aie2p); GGUF de origen en el repositorio upstream `Ternary-Bonsai-2.5-27B-PQ2_0.gguf` |

Datos adicionales: tamaño del repositorio 7,3 GB; huella en memoria declarada de aproximadamente 9,4 GB RSS con 32k de contexto (7,27 GB en disco); requiere FLM >= v1.0.18 y NPU XDNA2.

## Arquitectura y entrenamiento
La arquitectura deriva de Qwen3.8-27B y emplea un diseño de atención híbrida: capas de atención lineal DeltaNet combinadas con capas de atención completa con GQA (Grouped Query Attention). Este planteamiento reduce el coste computacional y de memoria del mecanismo de atención, lo que resulta crítico para la ventana de 64k y para la ejecución en NPU, donde el ancho de banda y la memoria compartida son limitados.

El proceso de cuantización documentado es una conversión de los pesos GGUF ternarios de PrismML a un formato ejecutable en XDNA2 mediante `FLM_Q4NX_Converter`, aplicando rotaciones de Walsh-Hadamard en la NPU. Según la model card, los 918 tensores del modelo se han verificado en ida y vuelta, es decir, la conversión se presenta como sin pérdida. No se especifican en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset) ni si hubo etapas de RLHF o DPO.

## Capacidades
- Generación de texto y conversación multi-turno.
- Razonamiento con etiquetas think, activable y desactivable.
- Tool calling y function calling en formato XML de Qwen.
- Caché de prefijos híbrida, que reutiliza el estado de la atención lineal y completa entre peticiones.
- Servidor compatible con la API de OpenAI mediante `flm serve`.
- Ejecución íntegra en NPU XDNA2 con el runtime FastFlowLM.
- Capacidad multimodal, visión o audio: no disponible en la información.
- Idiomas específicos soportados: no disponible en la información.

## Casos de uso
- Asistente de código en local: con tool calling XML y 32k de contexto por defecto, puede integrarse en editores y pipelines para generar, revisar y completar código sin salir del portátil, aprovechando que los pesos caben en aproximadamente 9,4 GB de memoria en la NPU.
- Servidor OpenAI-compatible embebido: `flm serve bonsai2.5:27b` expone un endpoint local que cualquier cliente que hable la API de OpenAI puede consumir, útil para prototipos y aplicaciones de escritorio que necesiten un LLM de 27B sin red.
- Automatización de agentes multi-paso: la combinación de tool calling, caché de prefijos híbrida y contexto ampliable a 64k permite mantener planes de tareas largos con llamadas a funciones locales.
- Análisis de documentos extensos: la ventana de 32k a 64k hace viable resumir contratos, informes técnicos o registros de logs de varios miles de líneas en equipos con NPU Ryzen AI.
- Procesamiento de datos sensibles con privacidad estricta: al ejecutarse completamente en la NPU local, no requiere subir información a servicios en la nube, lo que encaja en entornos sanitarios, legales o financieros.
- Razonamiento con modo think conmutable: para tareas matemáticas o de planificación se activa el razonamiento extendido; para chat de baja latencia se desactiva, ajustando la carga computacional.
- Atención al cliente on-device: conversaciones multi-turno con contexto de hasta 32k en aplicaciones de escritorio o terminales de punto de venta con Ryzen AI.

## Benchmarks y rendimiento
La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad. Sí se ofrecen mediciones de rendimiento de inferencia en AMD Ryzen AI Max+ PRO 395 (Strix Halo, 128 GB DRAM, Ubuntu 24.04, XRT, modo de energía por defecto `performance`) con `flm bench bonsai2.5:27b -c 32768` (2 iteraciones):

| Longitud de contexto | Velocidad de prefill (tok/s) | Velocidad de decodificación (tok/s) |
|---|---:|---:|
| 1k | 124,5 | 6,52 |
| 2k | 102,4 | 6,42 |
| 4k | 109,9 | 6,24 |
| 8k | 120,7 | 5,90 |
| 16k | 115,7 | 5,31 |
| 32k | 104,9 | 4,44 |

La decodificación cae de 6,52 tok/s a 4,44 tok/s entre 1k y 32k de contexto, lo cual es coherente con el coste creciente del mecanismo de atención y de la gestión de la caché.

## Requisitos de hardware
- Requisito obligatorio: NPU AMD Ryzen AI XDNA2 (arquitectura aie2p). No es ejecutable en GPU estándar con este paquete preconvertido.
- Runtime: FastFlowLM (FLM) v1.0.18 o superior; en Linux con XRT activo.
- Memoria: aproximadamente 9,4 GB RSS con 32k de contexto; 7,27 GB en disco.
- Tamano de DRAM del sistema: no se especifica un mínimo en la información, aunque las mediciones corresponden a un Strix Halo con 128 GB.
- Decodificación medida: 4,44-6,52 tok/s según longitud de contexto; prefill entre 102,4 y 124,5 tok/s.
- Opciones de despliegue: `flm run bonsai2.5:27b` (CLI) y `flm serve bonsai2.5:27b` (servidor compatible con OpenAI). No se documenta despliegue con vLLM, llama.cpp u Ollama para este paquete.
- Compatibilidad con GPU de consumidor: no aplica a este formato; el modelo está empaquetado exclusivamente para NPU.

## Comparativa con modelos similares
No se dispone de datos de otros modelos en la información proporcionada para comparar parámetros de rendimiento o calidad. La siguiente comparación se limita a los artefactos relacionados que aparecen en la propia model card:

| Modelo | Formato | Destino de ejecución | Cuantizacion | Licencia |
|---|---|---|---|---|
| Bonsai-2.5-27B-NPU2 | Paquete preconvertido XDNA2 | NPU AMD Ryzen AI XDNA2 | Ternaria PQ2_0 | Apache-2.0 |
| Ternary-Bonsai-2.5-27B-GGUF | GGUF | CPU/GPU con runtime GGUF (no disponible) | Ternaria PQ2_0 | Apache-2.0 |
| Qwen3.8-27B | No disponible | GPU/CPU (no disponible) | No disponible | No disponible |

Cualquier comparativa de calidad frente a modelos similares está "no disponible" por falta de benchmarks publicados.

## Limitaciones y advertencias
- Dependencia exclusiva de NPU AMD Ryzen AI XDNA2 (aie2p) y FLM >= v1.0.18; no se puede cargar en GPU NVIDIA, Apple Silicon u otras NPU sin reconvertir.
- Rendimiento de decodificación bajo (4,44-6,52 tok/s), adecuado para chat interactivo y tareas offline, pero poco recomendable para cargas de alto throughput en tiempo real.
- La model card no aporta idiomas soportados, por lo que el comportamiento multilingüe, especialmente en castellano, requiere validación empírica.
- La cuantización ternaria de 2 bits puede degradar la precisión en razonamiento matemático y generación de código; no hay benchmarks que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje de 27B y a la compresión agresiva de pesos; en producción conviene verificar con tool calling y fuentes externas.
- La model card declara la conversión como "sin pérdida" (918/918 tensores verificados en ida y vuelta), pero esa verificación mide fidelidad de conversión, no calidad de output del modelo ternario original.
- Licencia Apache-2.0 en el paquete y en el GGUF upstream; el uso comercial está permitido siempre que se respeten las condiciones de atribución y los avisos (`LICENSE` y `NOTICE.txt` del upstream PrismML).
- No se documentan sesgos, pero tampoco se documentan evaluaciones de seguridad o alineación.
- El tamaño del repositorio (7,3 GB) y el estado de recién publicado (0 descargas en el momento de la consulta, 15 likes) hacen recomendable probar antes de integrarlo en producción.

## Enlaces
- Hugging Face: https://huggingface.co/FastFlowLM/Bonsai-2.5-27B-NPU2
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo base arquitectónico: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
