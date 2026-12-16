# amazingvince/falcon-ocr-v1.5-cpu

## Resumen

Falcon-OCR v1.5 CPU es un paquete de pesos preempaquetados del modelo tiiuae/Falcon-OCR v1.5 (revision `fe757d59`), preparados por el usuario amazingvince para su ejecucion en CPU mediante el runner en Rust `falcon-ocr-cpu`. No se trata de un checkpoint compatible con `transformers`, sino de ficheros safetensors con los tensores dispuestos en el layout exacto que esperan los kernels del runner, de modo que pueden mapearse en memoria directamente y cargarse en 10-20 ms, frente a los aproximadamente 2 s que requeriria cuantizar el checkpoint FP32 original al arranque.

El paquete incluye cuatro variantes de pesos del cuerpo del modelo (FP32, INT16 con escala por grupo de 64, INT8 GPTQ con grupos de 64 y un modo experimental W4 QAT mixto con grupos de 32) y varios cabezales draft EAGLE-3 entrenados para decodificacion especulativa, que aceleran la generacion sin alterar los tokens de salida. El modelo resuelve OCR de imagenes a texto (pipeline `image-to-text`) y esta pensado para despliegue en CPU en entornos sin GPU, con licencia Apache 2.0.

El repositorio ocupa 6,9 GB y acumula 145 descargas y 0 likes en el momento de la consulta. La informacion disponible no detalla el numero de parametros del modelo base ni la longitud de contexto, aunque el modo W4 menciona un vocabulo de 16.384 tokens y ventanas deslizantes de 1.024 tokens en el cabezal draft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tiiuae/Falcon-OCR; el runner menciona atencion con attention sinks y projector, compatible con vision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el cabezal draft W4 usa ventana deslizante de 1.024 tokens en capas 0-4) |
| Tipos de cuantizacion | FP32, INT16 (escala por grupo de 64), INT8 GPTQ (act-order, grupos de 64), INT4 QAT mixto (W4G32-Asym con W8G64 en capas bridge 5-8); KV cache en FP32, INT16, INT8 y Q4Rot con Q8 selectivo en capas 13, 14 y 16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout propio de kernel (`falcon-ocr-kernel-fp32-v1`, `falcon-ocr-kernel-v1`, `falcon-ocr-kernel-w4-v1`); no compatible con `transformers` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `tiiuae/Falcon-OCR` (numero de capas, dimensiones, mecanismo de atencion ni proceso de entrenamiento). Los metadatos del paquete indican que es un modelo de imagen a texto con componentes de vision (embeddings, projector y attention sinks), y que el modo W4 QAT aplica cuantizacion consciente del entrenamiento con un esquema mixto de 4 bits con grupos de 32 y capas bridge en 8 bits con grupos de 64. El cabezal draft EAGLE-3 es una red de 3 o 4 capas (indices 2, 11, 19 y opcionalmente 21) entrenada para decodificacion especulativa.

El paquete no incluye informacion sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable del empaquetado es el uso de un cribado exacto INT8 de Cauchy-Schwarz sobre el cabezal de vocabulario para seleccionar el mismo token greedy que la proyeccion completa, junto con la decodificacion especulativa mediante cabezales EAGLE-3 que, segun el autor, no cambian los tokens de salida.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de imagenes a texto, con soporte de paginas de documentos.
- Procesamiento por lotes de paginas mediante listas (`--list pages.txt`), con opciones de poda de parches (`--prune-patches safe`), recorte de margenes (`--crop-margins`) y salida en JSONL.
- Pipeline adaptativo agnóstico de CPU (`--adaptive`) con escalado por lotes opcional (`--escalate`).
- Decodificacion especulativa con cabezales draft EAGLE-3 para acelerar la inferencia sin modificar los tokens generados.
- Ejecucion en CPU con objetivos x86-64 (AVX2, AVX-512), aarch64 (NEON) y fallback escalar.
- Verificacion de integridad de pesos mediante SHA-256 por tensor (`--verify-model-file`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Digitalizacion masiva de archivos en servidores sin GPU: el modo `near-exact` (806 MB) o `fast` (638 MB) permite procesar lotes de paginas escaneadas en CPU con un consumo de memoria moderado y una fidelidad practicamente identica al modelo FP32.
- Extraccion de texto en entornos air-gapped: al ser un binario Rust con pesos locales y sin dependencias de servicios en la nube, resulta adecuado para organismos que no pueden enviar documentos a APIs externas.
- Procesamiento de documentos legales o administrativos de gran volumen: el pipeline por lotes con salida JSONL y progreso (`--progress`) facilita la integracion en colas de trabajo batch.
- Digitalizacion de publicaciones cientificas y libros: la evaluacion sobre OmniDocBench (118 paginas en ingles) sugiere un buen comportamiento en paginas con figuras y tablas, con una tasa de error de caracteres ligeramente inferior en modo `fast` que en FP32.
- Despliegue en equipos de escritorio o portatiles: el modo `w4` (323 MB) permite ejecutar OCR en hardware consumer con poca RAM, usando el cabezal draft W4 para mantener velocidad de decodificacion.
- Verificacion y auditoria de pipelines OCR: la comparacion token a token entre modos (near-exact coincide con FP32 en las 118 paginas evaluadas) permite validar que la cuantizacion no degrada la salida antes de pasar a produccion.
- Integracion en aplicaciones Rust: al exponerse como binario con CLI y runner propio, puede invocarse desde servicios backend o scripts de automatizacion documental.

## Benchmarks y rendimiento

Fidelidad frente al modelo FP32, evaluada con teacher forcing sobre 55 paginas de calibracion (24.262 tokens):

| Modo | KL medio por token | Tokens con eleccion greedy distinta |
|---|---:|---:|
| exact (FP32) | 0 | 0 |
| near-exact | 9e-8 | 1 |
| fast | 2.7e-4 | 63 |

En 118 paginas nuevas en ingles de OmniDocBench, `near-exact` produjo exactamente los mismos tokens que FP32 en todas las paginas; `fast` coincidio token a token en 93 paginas y su tasa de error de caracteres fue 0,11 puntos inferior a la de FP32, sin bucles de repeticion.

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni cifras completas de velocidad, ya que la tabla de rendimiento del model card aparece truncada tras el encabezado de la pagina de periodico (6.544 tokens de imagen) en Ryzen 9 7950X con 16 nucleos y DDR5 bajo Windows 11.

## Requisitos de hardware

- Memoria en disco y RAM: 1.133 MB para el fichero FP32, 806 MB para INT16, 638 MB para INT8 y 323 MB para W4, mas 14,8-15,2 MB de cabezales draft W4 (o 94 MB para el draft FP32).
- Carga en memoria: 10-20 ms mediante mapeo en memoria, frente a unos 2 s de cuantizacion al arranque del checkpoint original.
- CPU: x86-64 con AVX2 o AVX-512, aarch64 con NEON, o fallback escalar; el runner realiza balanceo de etapas segun la topologia sin fijar hilos.
- GPU: no requerida; el paquete esta disenado especificamente para ejecucion en CPU.
- Despliegue: runner Rust `falcon-ocr-cpu` (compilacion con `cargo build --release --locked`, requisitos Rust 1.94.0, compilador C/C++, CMake y NASM en x86); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (la tabla de velocidad del model card esta truncada en la informacion proporcionada).

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de OCR.

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Falcon-OCR v1.5 CPU (este paquete) | no disponible | no disponible | Apache 2.0 | Runner Rust en CPU |
| tiiuae/Falcon-OCR (modelo base) | no disponible | no disponible | no disponible en esta ficha | `transformers` |
| Alternativas OCR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los ficheros no son checkpoints de `transformers`: solo funcionan con el runner `falcon-ocr-cpu` y sus layouts de kernel especificos.
- El modo `w4` es experimental (etiquetado como PR #21+ y V5.2) y puede presentar diferencias de salida frente a FP32.
- El modo `fast` difiere de FP32 en 63 tokens de 24.262 en la calibracion, por lo que no es estrictamente lossless.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; la evaluacion de calidad se limita a 118 paginas en ingles de OmniDocBench.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `tiiuae/Falcon-OCR`, no detallada en esta informacion.
- El repositorio tiene 0 likes y 145 descargas, lo que indica una adopcion muy limitada y poca validacion externa.
- La documentacion de velocidad esta incompleta en la informacion disponible, por lo que no pueden estimarse cifras de throughput en produccion.
- El entrenamiento del cabezal draft asume un vocabulario de 16.384 tokens y ventanas de 1.024 tokens; su comportamiento fuera de esas condiciones no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/amazingvince/falcon-ocr-v1.5-cpu
- Modelo base: https://huggingface.co/tiiuae/Falcon-OCR
- Runner Rust: https://github.com/amazingvince/falcon-ocr-cpu
- Documentacion de modos: https://github.com/amazingvince/falcon-ocr-cpu/blob/main/docs/MODES.md
- Paper referenciado en tags: arxiv:2603.27365 (no verificado en la informacion disponible)
