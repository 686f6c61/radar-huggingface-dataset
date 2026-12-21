# aiUserJoshi/adaption_contractnli_train_verdict_on

## Resumen
Verdict-2B es un adaptador LoRA para el modelo base Qwen/Qwen3.5-2B, desarrollado por Joshi Sankarsh (aiUserJoshi) para el reto Adaption x HackCulture Adaptive Intelligence Challenge. El adaptador se ha entrenado sobre el conjunto de datos ContractNLI utilizando únicamente las etiquetas de veredicto (Entailment, Contradiction, NotMentioned), sin supervisión de fragmentos de evidencia ni justificaciones, aplicando la receta de etiquetas solas descrita en un estudio de PwC.

El modelo resuelve una tarea concreta de análisis legal: leer un acuerdo de confidencialidad (NDA) y determinar si el contrato respalda, contradice o no menciona una hipótesis dada. Es relevante porque demuestra que un adaptador LoRA sobre un modelo de 2B parámetros puede alcanzar un 85,51% de precisión en veredictos, superando a modelos mucho más grandes sin ajustar, y que aprende a citar evidencia textual sin haber recibido supervisión de evidencia durante el entrenamiento.

El repositorio contiene únicamente el adaptador (0,7 GB), por lo que requiere cargar el checkpoint base Qwen/Qwen3.5-2B. La evaluación se realizó en una única GPU Tesla T4 de 15 GB, con un protocolo reproducible que incluye predicciones en bruto, prompts renderizados y código evaluador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre Qwen/Qwen3.5-2B (transformer) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el protocolo de evaluacion uso max_model_len=8192 y un maximo de 7.260 tokens de entrada renderizada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-2B |
| Tamano del repo | 0,7 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros. El entrenamiento consiste en un ajuste fino supervisado (SFT) con LoRA sobre el conjunto ContractNLI, utilizando exclusivamente las etiquetas de veredicto como supervision. No se emplearon fragmentos de evidencia ni justificaciones como objetivo de entrenamiento, siguiendo la receta de etiquetas solas del estudio de PwC (arXiv:2610.06962) a una escala mucho menor.

El protocolo de evaluacion, denominado faithful-kaggle-parallel-v2, emplea decodificacion voraz (temperatura 0.0, semilla 42), max_model_len=8192, max_tokens=900 y un limite de 7.260 tokens para la entrada renderizada completa, recortando solo el prefijo del contrato cuando es necesario. No se utiliza decodificacion restringida por gramatica ni reparacion posterior de respuestas. El entrenamiento se realizo durante 1 epoca y el modelo resultante mejoro la precision en las 17 hipotesis del conjunto de test.

## Capacidades
- Clasificacion de relaciones contractuales en tres clases: Entailment, Contradiction y NotMentioned.
- Generacion de veredictos en formato JSON con extraccion valida del veredicto en el 96,51% de los casos.
- Cita de evidencia textual (quotes) sin supervision explicita de evidencia: la tasa de coincidencia normalizada de todas las citas subio del 50,67% al 73,48%.
- Razonamiento sobre documentos legales de tipo NDA con contexto de hasta 7.260 tokens de entrada.
- Capacidad multilingue limitada al ingles.
- No se menciona soporte de tool calling, function calling, agentes ni modos de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso
- Revision automatizada de NDAs en flujos de contratacion: el modelo lee el contrato y determina si una clausula concreta esta respaldada, contradicha o ausente, con un 85,51% de precision en veredictos, lo que permite filtrar documentos antes de la revision humana.
- Deteccion de contradicciones en clausulas de confidencialidad: la recall de contradicciones paso del 14,09% al 68,18%, lo que lo hace util para senalar clausulas que contradicen una hipotesis de politica interna.
- Extraccion de evidencia citada para auditoria: el modelo genera citas textuales del contrato con una tasa de coincidencia normalizada del 73,48%, facilitando la trazabilidad de cada veredicto en un expediente de cumplimiento.
- Clasificacion masiva de contratos en pipelines de descubrimiento legal: al ser un adaptador de 0,7 GB sobre un modelo de 2B, puede desplegarse en una GPU T4 de 15 GB para procesar lotes de contratos con coste reducido.
- Asistente de primera linea para equipos legales internos: dado un NDA y una lista de hipotesis, el modelo devuelve veredictos estructurados en JSON que pueden integrarse en una herramienta de gestion contractual.
- Validacion de plantillas de NDA: comparar un contrato candidato contra las 17 hipotesis estandar de ContractNLI para identificar desviaciones respecto a la plantilla aprobada.
- Investigacion academica sobre aprendizaje con etiquetas solas: el repositorio incluye predicciones en bruto, prompts renderizados, codigo evaluador y hash del dataset, lo que permite reproducir el experimento y estudiar la emergencia de citas sin supervision de evidencia.

## Benchmarks y rendimiento
Conjunto de test: ContractNLI canonical test split, 123 contratos, 2.091 filas (1.188 con evidencia). Mismo prompt, decodificacion y evaluador para ambos modelos.

| Metrica | Qwen3.5-2B (base) | Qwen3.5-2B (este adaptador) | Mejora emparejada | IC 95% (bootstrap agrupado por contrato) |
|---|---|---|---|---|
| Precision de veredicto (n=2.091) | 55,57% | 85,51% | +29,94 pts | [+27,02, +32,90] pts |
| Macro F1 (n=2.091) | 0,4593 | 0,8217 | +0,3624 | [+0,3299, +0,3953] |
| Cumplimiento estricto del esquema de salida (n=2.091) | 49,35% | 87,04% | +37,69 pts | n/a |
| Tasa de extraccion valida de veredicto JSON (n=2.091) | 97,47% | 96,51% | -0,96 pts | n/a |
| Tasa estricta de citas todas literales (n=1.188) | 35,35% | 52,02% | +16,67 pts | n/a |
| Tasa normalizada de coincidencia de todas las citas (n=1.188) | 50,67% | 73,48% | +22,81 pts | n/a |
| F1 de solapamiento de tokens unicos (n=1.188) | 0,3787 | 0,6436 | +0,2649 | n/a |

Comparativa con referencias reportadas por PwC (no reejecutadas, con otro setup y ventana de contexto mayor):

| Sistema | Precision de veredicto | Macro F1 | Citas todas literales |
|---|---|---|---|
| Qwen3.5-9B (sin ajustar) | 0,747 | 0,701 | 59,7% |
| Claude Sonnet 4.6 | 0,771 | 0,718 | 70,9% |
| Gemma-4-31B | 0,786 | 0,748 | 77,5% |
| Qwen3.5-9B (RSFT) | 0,797 | 0,758 | 70,1% |
| gpt-5.2 | 0,808 | 0,771 | 48,7% |
| Qwen3.5-9B (label-only SFT) | 0,896 | 0,860 | 72% (dato parcial) |

Notas de evaluacion: las salidas no parseables cuentan como incorrectas. Las predicciones falsas de NotMentioned en filas con evidencia permanecen en el denominador de 1.188 con cero evidencia recuperada. El modelo ajustado corrigio 734 errores del modelo base e introdujo 108 errores nuevos. La recall de contradiccion paso de 31/220 (14,09%) a 150/220 (68,18%). Los intervalos de confianza remuestrean contratos completos con 2.000 replicas bootstrap emparejadas y miden incertidumbre de muestreo, no variacion entre ejecuciones de entrenamiento.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 0,7 GB y el modelo base Qwen3.5-2B requiere memoria adicional segun precision (no especificada).
- GPU recomendadas: la evaluacion se realizo en una unica GPU Tesla T4 de 15 GB, lo que indica que el conjunto base mas adaptador cabe en 15 GB.
- Cabe en GPU consumer: no disponible de forma explicita, pero un modelo de 2B con adaptador LoRA es compatible con GPUs consumer de gama media-alta.
- Opciones de despliegue: el quickstart usa transformers con AutoModelForCausalLM y peft con PeftModel.from_pretrained. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de veredicto en ContractNLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Verdict-2B (este adaptador) | 2B (base) + LoRA | No disponible (evaluado con max 7.260 tokens de entrada) | 85,51% | other | Hugging Face (adaptador) |
| Qwen3.5-9B (sin ajustar) | 9B | No disponible | 0,747 (reportado por PwC, no reejecutado) | No disponible | No disponible |
| Qwen3.5-9B (label-only SFT) | 9B | No disponible | 0,896 (reportado por PwC, no reejecutado) | No disponible | No disponible |
| Claude Sonnet 4.6 | No disponible | No disponible | 0,771 (reportado por PwC, no reejecutado) | Propietaria | API |
| gpt-5.2 | No disponible | No disponible | 0,808 (reportado por PwC, no reejecutado) | Propietaria | API |

La comparacion es una tarea ajustada de 2B frente a modelos sin ajustar o con otro setup, por lo que debe interpretarse con cautela.

## Limitaciones y advertencias
- Entrenado y evaluado exclusivamente sobre NDAs; no es asesoramiento legal y no debe usarse como tal.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- La tasa de extraccion valida de veredicto JSON del modelo ajustado (96,51%) es ligeramente inferior a la del base (97,47%), aunque el cumplimiento estricto del esquema mejora notablemente (87,04% frente a 49,35%).
- Parte de la mejora en cumplimiento de esquema corresponde a aprendizaje de formato, no a comprension semantica.
- 28 salidas del modelo ajustado y 11 del base alcanzaron el limite de tokens; 73 salidas ajustadas y 53 base no produjeron veredicto valido, y todas cuentan como incorrectas.
- Los intervalos de confianza miden incertidumbre de muestreo, no variacion entre ejecuciones de entrenamiento.
- La licencia es "other"; no se detallan restricciones de uso comercial en la informacion disponible, por lo que debe revisarse antes de un despliegue productivo.
- Es un adaptador, no un modelo autonomo: requiere cargar Qwen/Qwen3.5-2B y aplicar el adaptador con PEFT.
- Las comparativas con modelos de PwC provienen de otro setup y no se reejecutaron; la comparacion enfrenta un modelo ajustado a la tarea contra modelos sin ajustar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/aiUserJoshi/adaption_contractnli_train_verdict_on
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Estudio de PwC (receta label-only): https://arxiv.org/abs/2610.06962
