# ikimyaii/HGRN-340M-semi-structured-ELSA-30pct

## Resumen

HGRN-340M-semi-structured-ELSA-30pct es un modelo de lenguaje de 341 millones de parámetros derivado de m-a-p/340M-20B-HGRN-pure-baseline, al que se le ha aplicado una poda semi-estructurada del 30 % mediante el código oficial del método ELSA (paper arXiv:2510.01650). Lo publica el usuario ikimyaii como baseline de referencia para sus modelos EHWS. La poda afecta a todas las capas lineales internas de los bloques, manteniendo intactos los embeddings y la lm_head, y conserva exactamente el 70 % de los pesos de mayor magnitud en cada fila, de modo que todas las filas de una misma capa tienen el mismo número de valores no nulos.

El modelo base pertenece a la familia HGRN (Hierarchically Gated Recurrent Network), una arquitectura recurrente con puertas jerárquicas que se presenta como alternativa eficiente a los transformers para modelado de lenguaje. El checkpoint base fue entrenado sobre 20 000 millones de tokens según la nomenclatura del repositorio de origen. El resultado de la poda es un modelo que mantiene la calidad del denso en evaluaciones zero-shot (media de 0,4404 frente a 0,4400) a cambio de un aumento moderado de la perplejidad (24,26 frente a 21,96 en WikiText-2; 23,26 frente a 21,94 en C4).

La relevancia de esta ficha es doble: por un lado, documenta un caso reproducible de poda semi-estructurada con equilibrio perfecto de trabajo por fila, lo que facilita implementaciones eficientes en hardware; por otro, sirve como punto de comparación para investigaciones sobre compresión de modelos recurrentes lineales, un área con menos literatura que la poda de transformers. El entrenamiento de poda completo se ejecutó en 2,08 horas sobre una única A100 de 40 GB, lo que lo convierte en un experimento asequible para laboratorios pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (Hierarchically Gated Recurrent Network), red recurrente con puertas jerárquicas |
| Parametros totales | 341.148.672 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16/fp16 en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Esparsidad | 30 % semi-estructurada por filas (0,2998 medida en 168 capas lineales) |
| Modelo base | m-a-p/340M-20B-HGRN-pure-baseline |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es HGRN, una red neuronal recurrente con compuertas jerárquicas que sustituye la atención por una recurrencia lineal con decaimiento controlado por puertas. El modelo base, m-a-p/340M-20B-HGRN-pure-baseline, fue entrenado sobre 20 000 millones de tokens (según la nomenclatura del repositorio) y contiene 341 millones de parámetros. La poda se aplica sobre los pesos del modelo denso ya entrenado; no hay un reentrenamiento completo posterior, sino un ajuste mediante el procedimiento ADMM de ELSA.

El proceso de poda siguió la configuración del run oficial de ELSA para HGRN-1.3B al 80 %, sin modificaciones por modelo ni por nivel de esparsidad: 4096 pasos ADMM, paso z cada 32 pasos, batch de 1 con 8 acumulaciones (batch efectivo 8), learning rate 2e-4, lambda 0,01, precisión bf16 y 32 768 secuencias de C4 de 2048 tokens tokenizadas con el tokenizador del propio modelo, semilla 0. La proyección se realizó con `--admm_comparison_group=row`, una opción añadida por los autores sobre el código de ELSA (el paper original no reporta este ajuste). El resultado es una esparsidad semi-estructurada por filas: cada fila de cada capa podada conserva el mismo número de pesos no nulos (el 70 % superior), lo que garantiza equilibrio perfecto de trabajo por fila. Se podaron las 168 capas lineales internas de los bloques; embeddings y lm_head permanecen densos. El entrenamiento completo de poda consumió 2,08 horas en una A100 de 40 GB.

## Capacidades

- Generación de texto autoregresiva: el modelo es un LM causal de base, sin ajuste por instrucciones documentado.
- Razonamiento básico y respuesta a preguntas de opción múltiple, según los resultados zero-shot en arc, boolq, hellaswag, openbookqa, rte y winogrande.
- Modelado de lenguaje y cálculo de perplejidad sobre corpus como WikiText-2 y C4.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas en la model card).
- No se documentan capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Investigación en compresión de modelos: sirve como baseline reproducible para comparar técnicas de poda semi-estructurada sobre arquitecturas recurrentes lineales, gracias a que el pipeline ELSA está documentado paso a paso y se ejecuta en una sola GPU.
- Evaluación de equilibrio de carga en hardware: al tener todas las filas el mismo número de no nulos, es adecuado para probar kernels dispersos y medir si el equilibrio por fila se traduce en ganancias reales de throughput.
- Modelado de lenguaje de dominio específico: con 341 M de parámetros y perplejidad de 23,26 en C4, puede usarse como modelo de lenguaje base para fine-tuning en corpus técnicos o científicos donde el coste computacional sea restrictivo.
- Generación de texto de bajo coste en entornos con recursos limitados: su tamaño permite inferencia en una sola GPU consumer, útil para prototipos de generación de texto que no requieran alta calidad.
- Estudio de la degradación por poda: la comparación directa denso vs. podado (perplejidad y zero-shot) permite analizar qué tareas se ven más afectadas por la esparsidad en modelos recurrentes.
- Benchmark de referencia para modelos EHWS: la model card lo declara explícitamente como baseline de los modelos EHWS de la misma cuenta, por lo que sirve para medir la mejora relativa de esos modelos.
- Docencia y experimentación: el coste de 2,08 horas en A100 40 GB hace viable reproducir el experimento en un curso o taller de compresión de modelos.

## Benchmarks y rendimiento

Perplejidad (protocolo de evaluación de ELSA, WikiText-2 y C4, fp16, ejecución única):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 21,96 | 21,94 |
| Este modelo (30 % podado) | 24,26 | 23,26 |

Precisión zero-shot (lm-evaluation-harness):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2628 | 0,2679 |
| arc_easy | 0,6153 | 0,5951 |
| boolq | 0,6028 | 0,6131 |
| hellaswag | 0,3423 | 0,3433 |
| openbookqa | 0,2380 | 0,2380 |
| rte | 0,5126 | 0,5162 |
| winogrande | 0,5059 | 0,5091 |
| Media | 0,4400 | 0,4404 |

La esparsidad medida sobre estos pesos es 0,2998 y se verificó que las 168 capas podadas tienen el mismo número de no nulos por fila.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,4 GB en safetensors (bf16/fp16), por lo que la inferencia en precisión nativa requiere aproximadamente 1,5-2 GB de VRAM más el overhead de activaciones y caché.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; una A100 40 GB se usó para el entrenamiento de poda, no para inferencia.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 4 GB o más.
- Opciones de despliegue: la model card indica cargar con `flash-linear-attention` instalado (`import fla`) y `AutoModelForCausalLM.from_pretrained(...)`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo; al ser una arquitectura HGRN, la compatibilidad con esos motores no está garantizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (HGRN-340M 30 % ELSA) | 341 M | no disponible | no disponible | Hugging Face | Poda semi-estructurada por filas, 0,2998 de esparsidad |
| m-a-p/340M-20B-HGRN-pure-baseline | 341 M | no disponible | no disponible | Hugging Face | Modelo denso de origen; perplejidad 21,96 en WikiText-2 |
| HGRN-1.3B (referencia del paper ELSA) | 1,3 B | no disponible | no disponible | no disponible | Configuración de poda al 80 % usada como receta |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un LM base sin ajuste por instrucciones; no debe esperarse un comportamiento de asistente conversacional.
- La poda incrementa la perplejidad en 2,3 puntos en WikiText-2 y 1,32 en C4 respecto al denso, lo que indica pérdida de calidad en modelado de lenguaje puro.
- Los resultados proceden de una única ejecución (seed 0) y del protocolo de evaluación de ELSA; no hay validación independiente.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos; al ser un modelo de 341 M, la alucinación en generación libre es esperable.
- La longitud de contexto no está disponible, lo que impide planificar su uso en tareas de contexto largo.
- La arquitectura HGRN requiere `flash-linear-attention`; no se garantiza compatibilidad con motores de inferencia estándar como vLLM o llama.cpp.
- El modelo se declara explícitamente como baseline de investigación, no como modelo listo para producción.
- La esparsidad es semi-estructurada por filas, pero no se documenta si los kernels de inferencia aprovechan realmente esa estructura; el beneficio práctico en latencia no está medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-340M-semi-structured-ELSA-30pct
- Modelo base: https://huggingface.co/m-a-p/340M-20B-HGRN-pure-baseline
- Paper de ELSA: https://arxiv.org/abs/2510.01650
