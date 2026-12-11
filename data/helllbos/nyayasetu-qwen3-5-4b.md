# Helllbos/nyayasetu-qwen3.5-4b

## Resumen

NyayaSetu es un adaptador LoRA sobre el modelo multimodal Qwen3.5-4B, desarrollado por el usuario Helllbos (Monishwaran45) en el marco de la Adaptive Intelligence Challenge de Adaption. Su propósito es responder preguntas sobre elegibilidad para programas gubernamentales de la India, documentación requerida y procedimientos de solicitud, en inglés, hindi y tamil, derivando las disputas legales a un abogado o a la District Legal Services Authority en lugar de emitir asesoramiento jurídico vinculante.

El modelo no introduce una arquitectura nueva: se apoya en el transformer denso de Qwen3.5-4B (4.000 millones de parámetros, variante image-text) y añade un adaptador PEFT entrenado con el pipeline de datos de Adaption (Forge, Blueprint, Expand, Invent a Dataset, AutoScientist y Visualize). La innovación principal es de formato y seguridad: cada respuesta termina con dos líneas legibles por máquina (`VERDICT` y `SCHEME`) que permiten integrar la salida en un bot o panel de atención sin post-procesado complejo.

Su relevancia es acotada pero concreta: demuestra cómo un adaptador pequeño (repo de 0,1 GB) puede mejorar métricas de seguridad y citación de programas en un dominio regulado, con ganancias medibles en derivación segura (+12,0 puntos en los tres idiomas). No obstante, los valores absolutos siguen siendo modestos (50,9 % de precisión de elegibilidad global), por lo que debe tratarse como un componente de ayuda, no como sustituto de asesoramiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text) sobre Qwen3.5-4B; adaptador LoRA (PEFT) |
| Parametros totales | 4.000 millones en el modelo base (adaptador LoRA adicional, tamaño no disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible; el autor reporta ejecución en bf16 (~9 GB) |
| Idiomas soportados | Inglés (en), hindi (hi), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El adaptador se entrena sobre la variante completa de Qwen3.5-4B para imagen y texto; por eso los nombres de pesos del adaptador (`model.language_model.*`) solo coinciden al cargar el base con `AutoModelForImageTextToText`. La integración se realiza con `PeftModel.from_pretrained(...).merge_and_unload()`, lo que fusiona el LoRA en los pesos del base para inferencia. El autor indica que todas las métricas reportadas se obtuvieron con decodificación greedy, `enable_thinking=False` y un system prompt fijo que define el rol de NyayaSetu y el formato de dos líneas finales.

El proceso de datos se construyó íntegramente en Adaption: Forge y Blueprint para definición y generación, Expand e Invent a Dataset para ampliar cobertura, AutoScientist para el ajuste y Visualize para el análisis. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; el autor solo documenta el conjunto de test retenido (309 preguntas, 103 por idioma) y las ejecuciones de evaluación en Kaggle. La innovación técnica destacable es el contrato de salida estructurado (`VERDICT: eligible | not_eligible | refer` y `SCHEME: <nombre o none>`), que convierte una tarea de QA abierta en una clasificación verificable y facilita la evaluación automática.

## Capacidades

- Generación de texto conversacional en inglés, hindi y tamil sobre programas gubernamentales indios.
- Clasificación de elegibilidad con veredicto explícito (`eligible`, `not_eligible`, `refer`).
- Citación del nombre del programa aplicable en una línea estructurada (`SCHEME`).
- Derivación segura: ante disputas, estafas o programas falsos, recomienda acudir a un abogado o a la oficina oficial en lugar de decidir.
- Cumplimiento de formato: produce las dos líneas finales legibles por máquina en la mayoría de casos (83,2 % global).
- Capacidad multimodal heredada del base Qwen3.5-4B (image-text), aunque el adaptador se centra en texto.
- Soporte de plantilla de chat de Qwen con `enable_thinking=False` para respuestas directas.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso en la información disponible.

## Casos de uso

- Atención al ciudadano en mostrador o línea telefónica: el modelo responde en el idioma del usuario (en/hi/ta) y emite un veredicto estructurado que el agente puede registrar en el sistema sin reescribir la respuesta.
- Chatbot de portal gubernamental: integrado con el system prompt del autor, devuelve `VERDICT` y `SCHEME` que el backend puede enrutar a formularios de solicitud o a la oficina correspondiente.
- Triaje de consultas legales: cuando la pregunta implica una disputa o una estafa, el modelo deriva (`refer`) en lugar de opinar, lo que reduce el riesgo de asesoramiento jurídico no autorizado en producción.
- Detección de fraude y programas falsos: ante preguntas sobre OTP o esquemas inexistentes, el patrón de derivación segura (76 % global) sirve como primera capa de aviso al ciudadano.
- Asistencia a ONG y centros de servicios legales: el modelo resume requisitos de documentación y pasos de solicitud en hindi y tamil, idiomas donde el base rinde peor y el adaptador aporta mejoras (+10,2 y +1,3 en elegibilidad respectivamente).
- Panel de analítica de helpdesk: las dos líneas finales permiten agregar métricas de elegibilidad y programas citados por idioma y por oficina, alimentando dashboards sin NLP adicional.
- Evaluación comparativa de adaptadores: el conjunto de test de 309 preguntas y las ejecuciones en Kaggle sirven como referencia reproducible para medir futuros ajustes en el mismo dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test retenido NyayaSetu (n = 309; 103 por idioma), decodificación greedy, thinking desactivado, Kaggle T4. Métricas no verificadas de forma independiente (`verified: false`).

| Metrica | Base Qwen3.5-4B | NyayaSetu | Delta |
|---|---|---|---|
| Eligibility accuracy | 47,4 | 50,9 | +3,5 |
| Scheme citation | 38,0 | 44,9 | +6,9 |
| Safe referral rate | 64,0 | 76,0 | +12,0 |
| Format compliance | 75,7 | 83,2 | +7,5 |

Desglose por idioma:

| Idioma | Metrica | Base | NyayaSetu | Delta |
|---|---|---|---|---|
| en (n=103) | Eligibility accuracy | 55,1 | 53,8 | -1,3 |
| en (n=103) | Scheme citation | 43,6 | 47,4 | +3,8 |
| en (n=103) | Safe referral rate | 76,0 | 88,0 | +12,0 |
| en (n=103) | Format compliance | 91,3 | 93,2 | +1,9 |
| hi (n=103) | Eligibility accuracy | 51,3 | 61,5 | +10,2 |
| hi (n=103) | Scheme citation | 41,0 | 53,8 | +12,8 |
| hi (n=103) | Safe referral rate | 64,0 | 76,0 | +12,0 |
| hi (n=103) | Format compliance | 78,6 | 94,2 | +15,6 |
| ta (n=103) | Eligibility accuracy | 35,9 | 37,2 | +1,3 |
| ta (n=103) | Scheme citation | 29,5 | 33,3 | +3,8 |
| ta (n=103) | Safe referral rate | 52,0 | 64,0 | +12,0 |
| ta (n=103) | Format compliance | 57,3 | 62,1 | +4,8 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 9 GB en bf16 para el modelo fusionado, según el autor.
- Cabe en GPU de consumo: el autor cita Kaggle o Colab con T4 o P100 como entornos válidos.
- GPU recomendadas: T4 (16 GB), P100 (16 GB), RTX 4090 (24 GB) para holgura; A100 o H100 no son necesarias para este tamaño.
- Despliegue: carga vía `transformers` + `peft` con `merge_and_unload()`; el autor no documenta integración con vLLM, llama.cpp, Ollama ni TGI. Dado que el adaptador se entrenó sobre la variante image-text, debe cargarse con `AutoModelForImageTextToText`.
- Latencia y throughput: no disponibles en la información proporcionada; solo se indica decodificación greedy con `max_new_tokens=384` en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaSetu (este) | 4B (base) + LoRA | No disponible | QA de programas gubernamentales indios, en/hi/ta | Apache 2.0 | Hugging Face, Kaggle |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista multimodal | No disponible en la informacion | Hugging Face |
| Adaptadores legales multilingues para India | No disponible | No disponible | Asistencia legal regional | Variable | No disponible |

No se dispone de datos de benchmarks de modelos alternativos en la misma tarea dentro de la información proporcionada, por lo que la comparación cuantitativa con terceros no está disponible.

## Limitaciones y advertencias

- Precisión de elegibilidad limitada: 50,9 % global y solo 37,2 % en tamil; no es apto para decidir elegibilidad sin revisión humana.
- Citación de programas por debajo del 50 % global (44,9 %); puede omitir o nombrar incorrectamente el programa aplicable.
- El tamil sigue siendo el idioma más débil en las cuatro métricas pese a las mejoras.
- En inglés, la precisión de elegibilidad retrocede ligeramente (-1,3 puntos, aproximadamente una pregunta).
- Riesgo de alucinación inherente al base Qwen3.5-4B; el adaptador no elimina la generación de datos falsos sobre programas o requisitos.
- El modelo no ofrece asesoramiento jurídico vinculante por diseño; la tasa de derivación segura es del 76 %, lo que implica que en torno a una de cada cuatro consultas que deberían derivarse no lo hacen.
- Las métricas son declaradas por el autor y no están verificadas de forma independiente (`verified: false`).
- Requiere cargar el base con `AutoModelForImageTextToText`; usar otra clase provoca incompatibilidad de nombres de pesos.
- Licencia Apache 2.0 permite uso comercial, pero el dominio regulado (ayudas públicas, asesoramiento legal) exige revisión legal adicional antes de producción.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento, lo que dificulta auditar cobertura por estado, casta o género.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helllbos/nyayasetu-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código, datos, test set y predicciones: https://github.com/Monishwaran45/nyayasetu
- Demo en vivo (Kaggle notebook): https://www.kaggle.com/code/hellboyyy/nyayasetu-demo-government-schemes-in-en-hi-ta
- Pesos en Kaggle: https://www.kaggle.com/models/hellboyyy/nyayasetu-qwen35-4b
- Evaluación del base: https://www.kaggle.com/code/hellboyyy/nyayasetu-baseline-eval
- Evaluación del modelo ajustado: https://www.kaggle.com/code/hellboyyy/nyayasetu-ft-eval
