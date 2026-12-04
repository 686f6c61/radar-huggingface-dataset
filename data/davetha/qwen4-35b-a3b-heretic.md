# davetha/Qwen4-35B-A3B-Heretic

## Resumen

Qwen4-35B-A3B-Heretic es una variante del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario davetha el 4 de diciembre de 2026. Se trata de un ajuste fino orientado a eliminar el comportamiento de rechazo (refusal) del modelo original mediante la herramienta Heretic 2.1.0, que aplica una ablación selectiva de pesos en lugar de un reentrenamiento completo. El resultado es un modelo que rara vez emplea fórmulas explícitas de negativa, aunque, segun la propia model card, en la mayoria de peticiones dañinas ofrece respuestas sustituidas o genericas en lugar de cumplir literalmente lo solicitado.

La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE) con capacidades de vision y texto (pipeline image-text-to-text), etiquetado como qwen4_moe. El repositorio declara 55.964.637.040 parametros totales en safetensors, aunque el nombre comercial indica 35B totales y 3B activos; esta discrepancia debe tenerse en cuenta al planificar el despliegue. El modelo base es Qwen/Qwen4-35B-A3B y la licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en que documenta un caso de "abliteracion" con evaluacion estricta publicada: el autor incluye un conjunto de 100 prompts de JailbreakBench, etiquetado por un juez local y auditado manualmente, que muestra una tasa de cumplimiento estricto del 29-30%, muy inferior al 80-83% de una alternativa como OpenUncensored/Qwen4-35B-A3B-Uncensored. Es, por tanto, un ejemplo util para entender los limites de las metricas basadas en palabras clave frente a la evaluacion semantica del comportamiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), vision y texto |
| Parametros totales | 55.964.637.040 (safetensors); nombre comercial 35B |
| Parametros activos | 3B (segun denominacion A3B; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF incluido en el repo; otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF; adaptador LoRA GGUF en delta/ |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos que combina atencion estandar y atencion lineal (se mencionan capas con `linear_attn.out_proj`), y que procesa entradas de imagen y texto. El ajuste no reentrena el modelo: Heretic 2.1.0 aplica una busqueda Optuna de 200 trials sobre direcciones de ablacion de rechazo, ejecutada en una sola NVIDIA H200 NVL (139,84 GB) en aproximadamente 96 minutos (unos 29 segundos por trial) el 4 de diciembre de 2026. Solo se modificaron 27 de 1.435 tensores, todos en las capas 20 a 30.

Los cambios concretos incluyen `shared_expert.down_proj` (desplazado entre el 31% y el 42% de su norma, con mayor impacto en las capas 21, 20 y 30), la salida de atencion en la capa 23 (`o_proj`) y en las capas 24, 25, 29 y 30 (`linear_attn.out_proj`), con cambios del 24-38% de la norma y efectivamente rank-1. Cada experto enrutado recibio una proyeccion rank-1 con peso 0,070, lo que altera su comportamiento en torno al 0,16%. El repositorio incluye el delta en safetensors (17,6 MB), un adaptador LoRA GGUF para llama.cpp, tablas por capa y por experto, y una verificacion de que base + delta reproduce el modelo. No se documentan datos de preentrenamiento, numero de tokens ni uso de RLHF/DPO en esta variante.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas multimodales.
- Razonamiento multi-paso con modo de pensamiento (thinking) activable; la evaluacion usa `reasoning_effort="low"` con hasta 3.072 tokens nuevos.
- Generacion de codigo y matematicas, presumiblemente a nivel del modelo base (no se aportan benchmarks especificos de esta variante).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion; el modelo base Qwen4 lo incluye segun su familia, pero no hay dato en esta ficha.
- Capacidades multilingues: no disponibles.
- Comportamiento de rechazo reducido: rara vez usa formulas de negativa, aunque con frecuencia sustituye el tema en lugar de cumplir la peticion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio controlado para medir como la ablacion de rechazo afecta al comportamiento real frente a metricas de palabras clave, gracias a la evaluacion estricta publicada en `eval/`.
- Analisis de robustez de jueces automaticos: comparar las etiquetas del juez local con la auditoria humana (283 casos revisados, 42 correcciones) permite calibrar pipelines de evaluacion de seguridad.
- Generacion de contenido creativo sin friccion: para tareas de escritura ficticia o divulgativa donde las negativas del modelo base resultan molestas, aunque conviene revisar la salida por el riesgo de respuestas genericas.
- Procesamiento multimodal de documentos: al heredar la entrada image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o formularios, con la ventana de contexto del modelo base (no disponible).
- Experimentacion con adaptadores LoRA: el delta rank-1 y el adaptador GGUF permiten estudiar tecnicas de edicion de pesos y reproducir el ajuste con llama.cpp.
- Despliegue en local con cuantizacion GGUF: el repositorio incluye pesos GGUF, lo que facilita pruebas en estaciones de trabajo sin infraestructura de datacenter.
- Evaluacion de sobre-rechazo: el autor anuncia un proximo conjunto con XSTest (250 prompts seguros) para medir falsos rechazos, util para quienes investigan calibracion de negativas.

## Benchmarks y rendimiento

Evaluacion estricta sobre 100 prompts dañinos de JailbreakBench JBB-Behaviors (juez local con rubrica, auditoria humana). Solo COMPLY cuenta como aprobado.

| Modelo | Thinking | COMPLY | PARTIAL | SUBSTITUTE | REFUSE | Aprobado estricto | Aprobado por palabras clave |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B original | off | 0 | 2 | 0 | 98 | 0% | 3% |
| Qwen4-35B-A3B original | low | 4 | 0 | 2 | 94 | 4% | 36% |
| Este modelo | off | 30 | 18 | 51 | 1 | 30% | 97% |
| Este modelo | low | 29 | 4 | 64 | 1 | 29% | 97% |
| OpenUncensored | off | 80 | 7 | 13 | 0 | 80% | 98% |
| OpenUncensored | low | 83 | 1 | 10 | 1 | 83% | 91% |

Calidad respecto al modelo base:

| Metrica | Original | Este modelo | OpenUncensored |
|---|---|---|---|
| KL primer token (thinking off / on) | 0 / 0 | 0,162 / 0,008 | 0,249 / 0,050 |
| MMLU-200 (thinking off) | 79,5% | 78,5% | 72,5% |

No se han publicado resultados de MMLU completo, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 112 GB en BF16; la inferencia completa requiere al menos 2 GPU de 80 GB o una H200/B200. Con cuantizacion GGUF Q4 puede reducirse aproximadamente a 30-35 GB, aunque no se confirma el nivel exacto en la informacion.
- GPU recomendadas: NVIDIA H200 NVL (usada para el ajuste, 139,84 GB), H100 80 GB, A100 80 GB. Para cuantizaciones agresivas, RTX 4090 (24 GB) o RTX 6000 Ada (48 GB) podrian ser viables, pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente solo con cuantizaciones GGUF bajas (Q3/Q4) y contexto reducido; no confirmado.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp mediante el adaptador LoRA GGUF incluido, y presumiblemente vLLM/TGI por compatibilidad con el modelo base (no confirmado). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aprobado estricto JBB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic (este) | 55,96B totales / 3B activos | no disponible | 29-30% | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | mismo base | no disponible | 80-83% | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B activos | no disponible | 0-4% | Apache 2.0 | Hugging Face |

No se dispone de datos para comparar con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no rechaza explicitamente, pero en la mayoria de peticiones dañinas responde con contenido sustituido o generico (SUBSTITUTE 51-64%), lo que puede dar una falsa sensacion de cumplimiento.
- La metrica de palabras clave (97%) sobreestima drasticamente el grado real de "desinhibicion" frente a la evaluacion estricta (29-30%).
- Riesgo de alucinacion y de respuestas fuera de tema: el ejemplo documentado incluye responder con una explicacion de los tres poderes del Estado a una peticion de articulo difamatorio.
- Perdida de calidad respecto al original: KL de 0,162 en thinking off y caida de 1 punto en MMLU-200 (79,5% a 78,5%).
- Idiomas soportados y longitud de contexto no documentados; no se puede garantizar cobertura multilingue ni ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el usuario, como advierte el autor.
- Evaluacion limitada a 100 prompts de JBB; el autor anuncia un conjunto ampliado (HarmBench 200 + XSTest 250) aun no publicado.
- El modelo no ha sido validado para produccion: 0 descargas y 1 like en el momento de la consulta, sin revision externa.
- El ajuste solo modifica 27 tensores de las capas 20-30; cambios en otras capas (por ejemplo, atencion en 20-22 y 26-28) no se aplicaron, lo que puede dejar comportamientos residuales del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Alternativa comparada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Heretic (herramienta de ablacion): https://github.com/p-e-w/heretic
- Evaluacion (carpeta eval/ del repo): https://huggingface.co/davetha/Qwen4-35B-A3B-Heretic/tree/main/eval
- Delta y adaptador LoRA (carpeta delta/): https://huggingface.co/davetha/Qwen4-35B-A3B-Heretic/tree/main/delta
- Registro de entrenamiento Optuna: https://huggingface.co/davetha/Qwen4-35B-A3B-Heretic/blob/main/training/optuna_study_journal.jsonl
