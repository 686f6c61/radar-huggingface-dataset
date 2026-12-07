# cisco-ai/lev-3b

## Resumen

Lev-3B es un modelo de decisión probabilístico compacto desarrollado por Cisco AI (con código alojado en la organización Splunk) y construido sobre el backbone `ibm-granite/granite-4.1-3b-base`. A diferencia de un LLM generativo convencional, Lev-3B lee evidencia de logs una sola vez y, mediante una cabeza pointer entrenada, devuelve probabilidades sobre un conjunto de alternativas proporcionadas por el llamante, sin generar texto. Está diseñado como un "System One model for logs": un evaluador rápido y calibrado para tareas de ciberseguridad y observabilidad.

El checkpoint se ha adaptado mediante LoRA (rango 16, alpha 32, sobre proyecciones de atención y MLP) para tres familias de tareas: detección de anomalías en logs, clasificación de técnicas parentales de ATT&CK y análisis general de logs. El modelo destaca por su calibración y por manejar múltiples tareas sin fine-tuning específico por tarea, lo que lo hace relevante para pipelines de seguridad que necesitan decisiones probabilísticas rápidas y auditables en lugar de texto libre.

Con 3B parámetros en el backbone, licencia Apache 2.0 y un formato de adaptador ligero (0,1 GB en el repo, sin pesos base incluidos), Lev-3B apunta a despliegues donde el coste por inferencia y la fiabilidad de las probabilidades importan más que la generación abierta de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión probabilístico: backbone causal LM (Granite-4.1-3B-Base) + cabeza pointer entrenada, con adaptadores LoRA |
| Parametros totales | 3B (backbone); adaptadores LoRA adicionales (rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Límites de ejecución guardados: estado 32768 tokens, rama 65536, packed 65536 |
| Tipos de cuantizacion | No disponible (inferencia en BF16 para backbone, FP32 para adaptadores y cabeza) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), head.pt, tokenizer.json, temperature.json; pesos base no incluidos |

## Arquitectura y entrenamiento

Lev-3B combina un backbone transformer causal (`ibm-granite/granite-4.1-3b-base`, revisión `dacb9cb9157bec98e99b09f285c92a4d58405c96`) con una cabeza pointer entrenada que produce una distribución de probabilidad sobre las alternativas de cada pregunta formulada por el llamante. Sobre el backbone se aplican adaptadores LoRA de rango 16 y alpha 32 en las proyecciones de atención y MLP, junto con filas de tokens estructurales entrenadas. La inferencia usa BF16 para el backbone y FP32 para adaptadores, filas estructurales y cabeza pointer. La ejecución es por filas independientes, con límites guardados de 32768 tokens de estado, 65536 por rama y 65536 packed.

El entrenamiento se realizó con datos de detección de anomalías, clasificación de técnicas parentales de ATT&CK y logs generales. El modelo incorpora una temperatura post-hoc ajustada opcional (`T=1.8234449771164334`), aplicada explícitamente para calibrar las probabilidades; con `T=1` se obtienen probabilidades crudas. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset, ni si hubo RLHF o DPO. La innovación principal es el enfoque de "leer una vez y decidir": no genera texto, sino que evalúa alternativas con una cabeza entrenada, lo que permite calibración explícita y ejecución determinista.

## Capacidades

- Evaluación probabilística de alternativas: devuelve probabilidades sobre opciones suministradas por el llamante, sin generar texto.
- Detección de anomalías en logs: clasificación binaria (anómalo/no anómalo) sobre sesiones de log.
- Clasificación de técnicas parentales de ATT&CK: asignación de técnicas entre 130 clases.
- Análisis general de logs: adaptado con datos de logs generales además de las tareas específicas.
- Multitarea sin fine-tuning por tarea: el checkpoint maneja varias tareas de decisión de forma unificada.
- Calibración mediante temperatura ajustada opcional.
- Soporte de preguntas de tipo "noul" (según el ejemplo de la model card) con criterios por alternativa.
- No soporta tool calling, function calling ni razonamiento multi-paso generativo según la información disponible.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Triaje de alertas de seguridad: usar Lev-3B para puntuar sesiones de log como anómalas o normales, priorizando alertas antes de la revisión humana; su F1 in-domain (99,36% en BGL) lo hace adecuado para filtrar ruido en pipelines SOC.
- Clasificación de técnicas ATT&CK: mapear evidencia de logs a técnicas parentales para enriquecer incidentes y alimentar sistemas de detección; útil por su cobertura de 130 técnicas y su capacidad multitarea.
- Detección de anomalías en logs de sistema: aplicar el modelo a logs de infraestructura (tipo BGL, Thunderbird, Spirit) para identificar fallos o comportamientos inconsistentes con la operación normal.
- Enrutamiento de decisiones en pipelines de observabilidad: integrar la cabeza pointer para elegir entre alternativas predefinidas (por ejemplo, severidad o categoría) con probabilidades calibradas que permitan umbrales auditables.
- Evaluación out-of-domain con cautela: usar el modelo en dominios no vistos (como HDFS) sabiendo que su F1 baja a 43,32%, adecuado para experimentación y no como única señal en producción.
- Análisis de logs en entornos con GPU limitada: al ser un adaptador de 0,1 GB sobre un backbone de 3B, permite despliegues compactos en una sola GPU NVIDIA con BF16.
- Investigación en calibración de modelos de decisión: utilizar la temperatura ajustada y las probabilidades crudas como base para estudiar calibración en tareas de ciberseguridad.

## Benchmarks y rendimiento

| Resultado | Lev-3B | Comparación y alcance |
|---|---|---|
| F1 anomalías in-domain | 99,36% BGL · 88,33% Spirit · 88,20% Thunderbird | Lidera frente a modelos de decisión comparados (Jev, Microsoft Decision-1, OpenAI Decisions) y LLMs frontier con prompting (GPT-5.6 Luna y Sol) |
| F1 anomalías out-of-domain | 43,32% HDFS | HDFS excluido de la supervisión de anomalías; lidera los mismos sistemas; mejor baseline OpenAI Decisions zero-shot con 25,91% |
| Precisión clasificación ATT&CK (130 técnicas) | 35,07% represented · 42,13% withheld sourcetypes | Lidera los modelos de decisión comparados; GPT-5.6 Sol five-shot obtiene 45,5% / 56,2% respectivamente |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el backbone de 3B en BF16 requiere aproximadamente 6-7 GB solo para pesos, más overhead de activaciones y la cabeza pointer en FP32.
- GPU recomendadas: NVIDIA GPU con soporte CUDA; el entorno oficial soporta CUDA 12.8/PyTorch 2.8 o CUDA 12.4/PyTorch 2.6.
- Cabe en GPU consumer: previsiblemente sí en GPUs NVIDIA consumer con suficiente VRAM (el repo ocupa 0,1 GB de adaptadores, pero hay que cargar el backbone de 3B).
- Opciones de despliegue: el loader propio de Lev (`kev.api`, `kev.evaluate`) con el repositorio `splunk/lev`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La ejecución es por filas independientes con límites de 32768/65536/65536 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lev-3B | 3B (backbone) + LoRA | Límites de ejecución 32768/65536/65536 | Decisión probabilística sobre alternativas, sin generación | Apache 2.0 | Hugging Face (cisco-ai/lev-3b) |
| Microsoft Decision-1 | No disponible | No disponible | Modelo de decisión | No disponible | No disponible |
| OpenAI Decisions | No disponible | No disponible | Modelo de decisión | No disponible | No disponible |
| Jev | No disponible | No disponible | Modelo de decisión | No disponible | No disponible |

Los datos de los modelos comparados provienen únicamente de la model card de Lev-3B, que los cita como baselines; no se dispone de especificaciones técnicas detalladas de ellos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con logs y datos de ciberseguridad, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: no aplica en el sentido generativo (no produce texto), pero las probabilidades pueden ser erróneas o mal calibradas fuera de distribución.
- Limitación de idioma: solo inglés.
- Limitación de dominio: el rendimiento cae notablemente out-of-domain (F1 43,32% en HDFS frente a 99,36% en BGL); no debe asumirse generalización.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos base de Granite se cargan por separado y están sujetos a su propia licencia.
- Requisito de carga: no se puede usar con `AutoModelForCausalLM` ni solo con PEFT; requiere el loader de Lev y el archivo `head.pt`.
- Tokenizer: no se debe sustituir por el tokenizer base sin modificar; incluye tokens delimitadores añadidos.
- Sensibilidad de entrada: la serialización del estado, la redacción de preguntas, las descripciones de candidatos y el orden de alternativas afectan a los resultados.
- Temperatura: las probabilidades crudas (T=1) no están calibradas; para producción debe aplicarse la temperatura ajustada de forma explícita.
- Límites de ejecución: los límites de tokens son de ejecución, no garantía de que toda petición de ese tamaño quepa en cualquier GPU.

## Enlaces

- Hugging Face: https://huggingface.co/cisco-ai/lev-3b
- Paper: https://arxiv.org/abs/2610.38915
- Código: https://github.com/splunk/lev
- Vídeo walkthrough (3 minutos): https://www.linkedin.com/feed/update/urn:li:activity:7530352765584318464/
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b-base
