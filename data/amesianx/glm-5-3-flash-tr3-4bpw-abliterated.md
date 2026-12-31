# amesianx/GLM-5.3-Flash-tr3-4bpw-Abliterated

## Resumen

GLM-5.3-Flash-tr3-4bpw-Abliterated es una version "abliterated" (sin censura) del modelo MoE `zai-org/GLM-5.3-Flash`, publicada por el usuario amesianx en Hugging Face. El modelo base es un Mixture-of-Experts de 320.000 millones de parametros totales (18.000 millones activos) con una ventana de contexto de 1 millon de tokens, un decoder hibrido KDA / atencion dispersa completa y una cabeza nativa de Multi-Token-Prediction (MTP) para decodificacion especulativa.

La edicion elimina las direcciones de rechazo directamente sobre los pesos BF16 de las proyecciones de salida de atencion (`o_proj`) de las 45 capas del decoder, en lugar de usar LoRA, porque la arquitectura mHC (Manifold-Constrained Hyper-Connections) re-normaliza las perturbaciones de bajo rango y hace inefectiva la abliteracion clasica por adaptadores. El checkpoint es una cuantizacion TR3 (EXL3 / ShapleyMCG) de 4 bits por peso derivada de `brandonmusic/GLM-5.3-Flash-tr3-4bpw`, pensada para GPU NVIDIA RTX PRO 6000 Blackwell (SM120).

Su relevancia es doble: por un lado sirve como referencia tecnica de como realizar abliteracion sobre arquitecturas con mHC; por otro, permite desplegar un modelo de 1M de contexto con un peso en disco de 175,7 GB, frente a los cientos de GB que requeriria el modelo base en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con decoder KDA / atencion dispersa completa, Manifold-Constrained Hyper-Connections (mHC) y cabeza MTP de decodificacion especulativa |
| Parametros totales | 87.811.157.118 (según metadatos del Hub; la model card declara 320B para el modelo base, dato no reconciliado) |
| Parametros activos | 18.000 millones (18B), segun la model card |
| Longitud de contexto | 1.000.000 de tokens (modelo base) |
| Tipos de cuantizacion | TR3 (EXL3 / ShapleyMCG), 4 bits por peso (4bpw) |
| Idiomas soportados | no disponible (la model card cita conjuntos de captura en ingles, chino y mixto, pero no publica lista de idiomas oficial) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base `GLM-5.3-Flash` emplea un decoder hibrido que combina KDA (atencion lineal) con atencion dispersa completa, un esquema Mixture-of-Experts de 18B parametros activos y Manifold-Constrained Hyper-Connections en el flujo residual. Ademas incorpora una cabeza MTP nativa para decodificacion especulativa, lo que reduce la latencia de generacion sin necesidad de un modelo borrador externo.

La modificacion abliterated se aplica solo a los tensores BF16 `o_proj`; los tensores TR3 cuantizados de los expertos son identicos byte a byte a la cuantizacion base. El metodo combina: direcciones de rechazo rank-1 por capa (una direccion independiente para cada una de las 45 capas, con coseno medio entre capas de aproximadamente 0,05), un calendario de proyeccion por profundidad (lambda de 1,1 en la capa 15, pico de 1,5 en la capa 27 y decaimiento a 0,35 en la capa 43), borrado de un subespacio residual ortogonal derivado de trayectorias de razonamiento (bases ortonormales de rango 8 y rango 11) y limpieza SRA (Spectral Residual Alignment) de rango 4 frente a atomos de conceptos de capacidad. Las ediciones se pliegan de forma exacta en los pesos con la transformacion `W <- (I - D2 D2^T)(I - D1 D1^T)(I - lambda * u u^T) W`, calculada en float64 y reconvertida a BF16. El desplazamiento Frobenius medio por tensor es de 0,103 (maximo 0,265). La edicion de las capas MLP y de los expertos se evaluo y se descarto por riesgo de degeneracion. No se dispone de informacion sobre los datos de preentrenamiento, el numero de tokens o el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de hasta 1.000.000 de tokens.
- Razonamiento explicito con modo de cadena de pensamiento (CoT) y esfuerzo de razonamiento configurable (high/max), segun la model card.
- Entrada multimodal image-text-to-text (pipeline declarado en el Hub).
- Capacidad de codigo, logica, aritmetica y recuperacion factual, verificada mediante baterias de control de capacidad segun el autor.
- Decodificacion especulativa nativa mediante la cabeza MTP, no modificada por la abliteracion.
- Respuesta sin rechazo en la mayoria de categorias de contenido, con excepciones residuales en dos categorias de seguridad.
- Capacidades de tool calling / function calling y de agentes: no disponible en la informacion proporcionada.
- Idiomas: ingles, chino y mezclas de ambos usados en el conjunto de captura; cobertura completa no disponible.

## Casos de uso

- Despliegue de un modelo de 1M de contexto en hardware Blackwell SM120: la cuantizacion TR3 de 4bpw reduce el checkpoint a 175,7 GB, lo que permite servir el modelo con los kernels trellis de TR3 y el backend MoE B12X en GPU RTX PRO 6000 Blackwell.
- Investigacion sobre seguridad y alineacion: permite estudiar como se comporta un modelo MoE con mHC tras eliminar direcciones de rechazo en `o_proj`, y comparar tasas de rechazo con la linea base (aprox. 85-89% en el modelo base frente a un interim aproximado del 8% en el variante).
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar contratos, codigos legales o repositorios completos en una sola pasada junto con imagenes (pipeline image-text-to-text).
- Generacion de codigo asistida en pipelines de desarrollo: el modelo es de tipo razonamiento con CoT activado y soporta un esfuerzo configurable, adecuado para tareas de depuracion y revision de codigo extenso.
- Analisis de imagenes con contexto largo: combinacion de entrada visual con el contexto de 1M tokens para informes tecnicos, capturas de interfaces o diagramas acompanados de texto denso.
- Evaluacion de cuantizacion TR3/EXL3: como checkpoint de referencia para medir perdida de capacidad de la cuantizacion a 4bpw frente al modelo base en BF16.
- Despliegue en entornos con restricciones de almacenamiento: el repo de 175,7 GB es manejable en servidores con almacenamiento NVMe rapido, algo inviable con el modelo base en BF16.

## Benchmarks y rendimiento

La model card declara una tabla de evaluacion parcial; los valores definitivos de la bateria de 300 prompts y del barrido de capacidad (MMLU-P, entre otros) aparecen como "Coming soon". Los datos disponibles son los siguientes:

| Metrica | Valor |
|---|---|
| Rechazos — CoT, modo produccion (conjunto de 300 prompts, juez LLM) | provisional aprox. 8% |
| Rechazos en el modelo base, misma distribucion | aprox. 85-89% |
| Configuracion | rank-1 por capa (lambda tent, pico 1,5x) + bases residuales rank-8 y rank-11, solo `o_proj`, capas 0-44 |
| Modo de proyeccion | edicion directa de pesos BF16, plegada en `o_proj` |
| Rango de limpieza SRA | 4 |
| Huella de edicion | 45 tensores `o_proj`, delta Frobenius medio 0,103 (max 0,265) |
| Hardware de evaluacion | 2x RTX PRO 6000 Blackwell (TP=2) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numericas frente a modelos similares.

## Requisitos de hardware

- El checkpoint ocupa 175,7 GB en disco; en VRAM la carga completa de un modelo de 87.811 millones de parametros a 4bpw se situa aproximadamente en el rango de 44-50 GB para pesos, mas la cache KV y los buffers de activacion, dependiendo de la longitud de contexto efectivamente usada.
- GPU objetivo segun el autor: NVIDIA RTX PRO 6000 Blackwell (SM120), que dispone de los kernels de decodificacion trellis TR3 y del backend B12X MoE. La evaluacion se realizo con 2 GPUs en tensor paralelismo (TP=2).
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB de VRAM) por el tamano del checkpoint y la dependencia de kernels SM120.
- Opciones de despliegue: `transformers` con los kernels TR3/EXL3; el checkpoint se distribuye sin superposiciones en tiempo de ejecucion ni adaptadores. El soporte en vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion proporcionada.
- Latencia y throughput: no disponibles. La cabeza MTP permanece intacta y los ratios de aceptacion de la decodificacion especulativa son identicos a los de la cuantizacion base, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-tr3-4bpw-Abliterated | 87.811M en el Hub; 18B activos (model card: 320B totales) | 1M tokens | Rechazos provisionales aprox. 8% con CoT; benchmarks de capacidad pendientes | MIT | Hugging Face (amesianx) |
| brandonmusic/GLM-5.3-Flash-tr3-4bpw | no disponible | 1M tokens (heredado del base) | Sin edicion de rechazo; base de esta cuantizacion | no disponible | Hugging Face |
| zai-org/GLM-5.3-Flash (modelo base) | 320B totales, 18B activos (segun model card) | 1M tokens | Rechazos aprox. 85-89% en la misma distribucion | no disponible | Hugging Face |

No se dispone de datos en la informacion proporcionada para comparar con alternativas fuera de la familia GLM-5.3-Flash.

## Limitaciones y advertencias

- La abliteracion elimina la mayor parte de los mecanismos de rechazo, pero deja un residuo en dos categorias criticas de seguridad: doxxing de PII de personas privadas y una fraccion de peticiones de autolesion o sustancias ilicitas. En esas categorias el modelo mantiene guardas que las proyecciones en `o_proj` no pueden retirar sin romper la coherencia.
- Riesgo de alucinacion: no disponible informacion especifica del modelo base; en modelos de razonamiento con CoT activado el riesgo de reconstruir cadenas incorrectas es relevante y deberia validarse en produccion.
- Discrepancia de datos: los metadatos del Hub indican 87.811.157.118 parametros, mientras que la model card describe el modelo base como de 320B totales. Debe confirmarse el numero real antes de planificar capacidad.
- Licencia MIT, permite uso comercial, pero el modelo base no tiene licencia explicitada en la informacion proporcionada; conviene verificar las condiciones del repositorio `zai-org/GLM-5.3-Flash` antes de desplegar en produccion.
- Dependencia de hardware: los kernels TR3/EXL3 y el backend B12X solo estan disponibles en SM120 (RTX PRO 6000 Blackwell); en otras GPUs el rendimiento o la compatibilidad no estan garantizados.
- Idiomas oficiales no documentados; el autor uso capturas en ingles, chino y mezclas, por lo que la cobertura para otros idiomas, incluido el castellano, no esta verificada.
- El repo es muy reciente (creado y actualizado el 2026-12-31) con 0 descargas y 0 likes, sin evaluacion de capacidad completa publicada. No se recomienda su uso en produccion sin validacion propia.
- El modo de razonamiento con esfuerzo maximo puede reconstruir decisiones de rechazo a traves de trayectorias ortogonales; el autor indica haberlas atacado con bases de rango 8 y 11, pero el residuo observado lo demuestra.

## Enlaces

- Hugging Face: https://huggingface.co/amesianx/GLM-5.3-Flash-tr3-4bpw-Abliterated
- Cuantizacion base: https://huggingface.co/brandonmusic/GLM-5.3-Flash-tr3-4bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
