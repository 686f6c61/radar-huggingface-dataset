# ian139/form-field-router-polarity-ettin-400m-onnx

## Resumen

El modelo `ian139/form-field-router-polarity-ettin-400m-onnx` es un encoder de texto especializado en clasificación de intenciones para pipelines de automatización de formularios. Lo desarrolla el usuario independiente ian139 y parte del encoder Ettin-400M de JHU CLSP, sobre el que se ha construido una cabeza doble exportada a ONNX en FP32. Resuelve dos problemas concretos: enrutar una pregunta de formulario a una de 25 clases de esquema de campo (24 claves de hecho personal más una clase `NOT_A_HARD_FACT`) y detectar la polaridad de una respuesta `Yes/No` en tres categorías (afirma, niega, ambiguo). La motivación es sustituir llamadas a LLM en el enrutamiento por un encoder que corre en CPU en aproximadamente 52 ms por pregunta.

El modelo está pensado para escenarios de alta sensibilidad a la polaridad, como preguntas de elegibilidad laboral o de visado, donde un falso positivo de polaridad puede tener consecuencias graves. El autor reporta cero inversiones críticas de polaridad y una tasa de falsos positivos del 0 % sobre negativos duros en una replay de producción de 264 ejecuciones. La licencia es Apache 2.0 y el repositorio ocupa 1,6 GB en FP32.

Es relevante para equipos que ya tienen un pipeline de formularios y quieren reducir coste y latencia sin renunciar a precisión en el enrutamiento. No es un modelo generativo ni un LLM: es un clasificador encoder de 400M de parámetros con dos cabezas de salida, empaquetado en un único fichero ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Ettin-400M) con cabeza doble de clasificación, exportado a ONNX |
| Parametros totales | 400M (modelo base Ettin-400M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens (max_length en el ejemplo de uso) |
| Tipos de cuantizacion | FP32 (este modelo); existe variante UINT8 del mismo autor y variante de 150M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`router_dual.onnx`), FP32 |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/ettin-encoder-400m`, un encoder tipo BERT de 400M de parámetros, y añade dos cabezas sobre la representación del token de clasificación: una de 25 clases para el enrutamiento de campo y otra de 3 clases para la polaridad. La exportación a ONNX en FP32 genera un único fichero `router_dual.onnx` que devuelve `key_logits` y `polarity_logits` en una sola pasada. El tokenizador se carga desde el repositorio con `AutoTokenizer` de Transformers y la inferencia se ejecuta con `onnxruntime` en `CPUExecutionProvider`.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor menciona calibración explícita: reporta ECE de 0,0592 para el router y 0,0176 para la polaridad, y una política de "fail closed" en polaridad, es decir, que ante frases inciertas el modelo predice ambiguo en lugar de arriesgar una inversión. También se menciona que el modelo detectó 7 preguntas de hecho duro en 264 ejecuciones de shadow en producción que habían escapado a las regex previas.

## Capacidades

- Clasificación de preguntas de formulario en 25 clases: 24 claves de hecho personal (`work_authorization`, `sponsorship`, `compensation.expectation`, `education.gpa`, `clearance`, `prior_employment`, entre otras) más `NOT_A_HARD_FACT`.
- Detección de polaridad de respuestas `Yes/No` en tres clases: afirma, niega y ambiguo.
- Salida calibrada con probabilidades utilizables para umbrales de decisión.
- Ejecución en CPU con latencia de decenas de milisegundos, sin GPU.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un generador.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles según la información del repositorio.

## Casos de uso

- Enrutamiento de preguntas en formularios de solicitud de empleo: el modelo clasifica cada pregunta en una de las 24 claves de hecho personal, de modo que el pipeline puede decidir qué campo del formulario rellenar sin invocar a un LLM. Es adecuado por su precisión de 97,5 % en el conjunto de evaluación de 40 preguntas y su latencia de 51,9 ms en CPU.
- Detección de polaridad en preguntas de elegibilidad: ante preguntas como "Can you accept employment without our legal team filing a petition?" con opciones `Yes/No`, el modelo decide si `Yes` afirma o niega, con 100 % de precisión reportada y cero inversiones críticas. Es adecuado porque falla de forma segura (ambiguo) ante frases inciertas.
- Reducción de coste en pipelines de automatización: sustituir llamadas a LLM en el paso de enrutamiento por una pasada de encoder ONNX en CPU reduce latencia y coste por pregunta. Adecuado por el tamaño de 1,5 GB y la ejecución con `onnxruntime` sin GPU.
- Pre-filtrado antes de un LLM: usar el router para descartar preguntas que caen en `NOT_A_HARD_FACT` y enviar solo las que requieren razonamiento a un modelo mayor. Adecuado por la clase explícita `NOT_A_HARD_FACT` y la calibración reportada.
- Shadow mode en producción para detectar fugas de regex: el modelo puede ejecutarse en paralelo al sistema actual y registrar discrepancias. El autor reporta haber detectado 7 preguntas de hecho duro que las regex no capturaban en 264 ejecuciones.
- Clasificación de intenciones en asistentes de rellenado de formularios: el modelo puede etiquetar la intención de una pregunta entrante y decidir la siguiente acción del asistente. Adecuado por la doble salida (campo y polaridad) en una sola pasada.
- Control de calidad y auditoría de formularios: usar las probabilidades calibradas para marcar preguntas de baja confianza y revisarlas manualmente. Adecuado por los valores ECE reportados (0,0592 y 0,0176).

## Benchmarks y rendimiento

Evaluación gold y comparación de cuantización (datos del autor):

| Modelo / precisión | Tamaño | Field Acc (40q) | Field Macro-F1 | Exact Recall | Polarity Acc (30q) | Critical Flips | Unsafe Ambiguous |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ettin-400M FP32 (este modelo) | 1,5 GB | 97,5 % | 0,9588 | 95,83 % | 100,0 % | 0 | 0 |
| Ettin-150M FP32 | 569 MB | 97,5 % | 0,9588 | 95,83 % | 96,67 % | 0 | 0 |
| Ettin-400M UINT8 | 525 MB | 80,0 % | 0,6720 | 66,67 % | 73,33 % | 0 | 0 |
| Ettin-150M UINT8 | 254 MB | 80,0 % | 0,6720 | 66,67 % | 53,33 % | 0 | 0 |
| ModernBERT-base INT8 | 143 MB | 75,0 % | 0,5653 | 58,33 % | 86,67 % | 0 | 1 |

Replay de producción en CPU (264 ejecuciones / 301 preguntas):

| Métrica | Valor |
|---|---:|
| Latencia de enrutamiento de campo (CPU) | 51,9 ms / pregunta |
| Latencia de polaridad (CPU) | 37,9 ms / pregunta |
| Tasa de falsos positivos en negativos duros | 0,0 % |
| ECE de calibración (router / polaridad) | 0,0592 / 0,0176 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- Inferencia en CPU con `onnxruntime` (`CPUExecutionProvider`); no requiere GPU.
- VRAM estimada: 0 GB en GPU; el modelo FP32 ocupa 1,5 GB en disco y se carga en memoria RAM.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Podría ejecutarse en GPU con `CUDAExecutionProvider` si se desea, pero no hay datos de latencia en GPU.
- Cabe en cualquier máquina con al menos 2 GB de RAM libre para el fichero ONNX y el tokenizador.
- Opciones de despliegue: `onnxruntime` (Python), `onnxruntime` en otros lenguajes, o servidores compatibles con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia reportada: 51,9 ms por pregunta para el router y 37,9 ms para polaridad en CPU. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Field Acc | Polarity Acc | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| Este modelo (Ettin-400M FP32) | 400M | 384 | 97,5 % | 100,0 % | Apache 2.0 | ONNX FP32 |
| Ettin-150M FP32 (mismo autor) | 150M | no disponible | 97,5 % | 96,67 % | Apache 2.0 | ONNX FP32 |
| Ettin-400M UINT8 (mismo autor) | 400M | 384 | 80,0 % | 73,33 % | Apache 2.0 | ONNX UINT8 |
| ModernBERT-base INT8 (mismo autor) | ~150M | no disponible | 75,0 % | 86,67 % | Apache 2.0 | ONNX INT8 |

La comparativa se limita a las variantes del mismo autor y al baseline ModernBERT incluido en su tabla de benchmarks. No se dispone de comparación con otros routers de formularios de terceros en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación es pequeño (40 preguntas para campo y 30 para polaridad), por lo que las métricas tienen alta varianza y no deben extrapolarse sin una validación propia.
- La cuantización UINT8 degrada fuertemente el rendimiento (80 % de precisión de campo y 73,33 % de polaridad), así que no se recomienda para producción sin reevaluar.
- El modelo está entrenado para un esquema concreto de 25 clases; cualquier cambio en el esquema de campos requiere reentrenamiento o una cabeza nueva.
- La política de "fail closed" en polaridad puede aumentar los casos marcados como ambiguos, lo que exige un flujo de revisión manual.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni cobertura idiomática; el soporte multilingüe no está confirmado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en preguntas fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la ficha.
- El repositorio incluye una imagen de benchmarks (`./assets/benchmarks.png`) referenciada en la model card; conviene verificarla antes de citar los números.

## Enlaces

- Hugging Face: https://huggingface.co/ian139/form-field-router-polarity-ettin-400m-onnx
- Variante de 150M del mismo autor: https://huggingface.co/ian139/form-field-router-polarity-ettin-150m-onnx
- Modelo base Ettin-400M: https://huggingface.co/jhu-clsp/ettin-encoder-400m
