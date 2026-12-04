# maestic/triage-e5-small-bilingual

## Resumen

El modelo `maestic/triage-e5-small-bilingual` es un clasificador de texto bilingüe (indonesio e inglés) desarrollado por el usuario maestic para estimar el nivel de riesgo de triaje de urgencias a partir de la descripción libre de los síntomas de un paciente. Clasifica cada caso en tres categorías (`LOW_RISK`, `MEDIUM_RISK`, `HIGH_RISK`) alineadas con los niveles 1-5 de las escalas ESI y KTAS. Se trata de un fine-tuning del encoder multilingüe `intfloat/multilingual-e5-small` (MIT), con 117.654.915 parámetros totales, y forma parte de la demo "Smart Triage & Hospital Dispatch".

El modelo resuelve el problema de priorizar pacientes en servicios de urgencias sin depender de un único idioma y con un tamaño lo bastante reducido como para desplegarse en infraestructura modesta. Es relevante ahora por dos motivos: por un lado, aplica una capa de seguridad basada en reglas sobre las predicciones del modelo (frases de emergencia como dolor torácico o signos de ictus fuerzan siempre `HIGH_RISK`), y por otro, documenta con transparencia sus limitaciones, incluyendo que no es un dispositivo médico ni ha sido validado clínicamente. La arquitectura es un transformer encoder BERT de tipo E5-small, con contexto de hasta 512 tokens.

El autor advierte explícitamente de que se trata de un proyecto de investigación y portfolio, no de un producto sanitario, y de que cualquier decisión asistencial debe ser confirmada por un clínico cualificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT / E5-small), clasificación de secuencias |
| Parametros totales | 117.654.915 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base E5-small admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas | LOW_RISK, MEDIUM_RISK, HIGH_RISK |
| Modelo base | intfloat/multilingual-e5-small |
| Tamaño del repo | 0.5 GB |
| Descargas / likes | 15 / 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del encoder multilingüe `intfloat/multilingual-e5-small` para clasificación de secuencias en tres clases. El autor indica que se entrenó durante 2 épocas con los embeddings de palabras congelados, con el objetivo de mantener alineados los espacios semánticos del indonesio y el inglés. La cabeza de clasificación sustituye a la original del modelo E5 y produce logits sobre las etiquetas `LOW_RISK`, `MEDIUM_RISK` y `HIGH_RISK`.

El corpus de entrenamiento combina dos fuentes. La primera son las visitas a urgencias del *Yale emergency-department visits* (Hong et al. 2018): 24.000 visitas, 8.000 por nivel de riesgo, convertidas desde categorías de motivo de consulta a frases en indonesio e inglés con plantillas idénticas en cada nivel. La segunda son 300 historias escritas a mano: 100 motivos de consulta, cada uno redactado como caso leve, urgente y de emergencia en ambos idiomas, para que el modelo aprenda que la duración y la gravedad importan y no solo el nombre del síntoma. Las etiquetas de estas historias son borradores del autor y no han sido revisadas por un clínico. No se documenta uso de RLHF ni DPO, ni innovaciones de decodificación (el modelo es un clasificador, no un generador).

## Capacidades

- Clasificación de texto libre en tres niveles de riesgo de triaje (`LOW_RISK`, `MEDIUM_RISK`, `HIGH_RISK`).
- Funcionamiento bilingüe indonesio-inglés con etiquetas consistentes entre idiomas (89% de coincidencia de nivel en el conjunto de test KTAS con reglas).
- Salida de probabilidades por clase, lo que permite aplicar umbrales configurables (`high_alert_threshold` = 0.21 para este modelo).
- Integración con una capa de seguridad basada en reglas que fuerza `HIGH_RISK` ante frases de emergencia.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Triaje preliminar en urgencias: el modelo clasifica la descripción libre del paciente en un nivel de riesgo y el sistema aplica reglas de seguridad para elevar los casos críticos, ayudando a priorizar la cola de atención.
- Demo de despacho hospitalario: integrado en la aplicación "Smart Triage & Hospital Dispatch" para demostrar un flujo de priorización bilingüe en indonesio e inglés.
- Filtro de derivación en atención primaria: casos clasificados como `LOW_RISK` pueden enrutarse a consulta programada, mientras que los `HIGH_RISK` se escalan a un clínico.
- Investigación en NLP clínico: sirve como línea base reproducible para estudiar clasificación de triaje bilingüe con modelos pequeños y capas de reglas.
- Prototipado rápido en entornos con recursos limitados: al tener 117 M de parámetros y pesos safetensors de 0.5 GB, puede ejecutarse en CPU o GPU modesta para pruebas de concepto.
- Evaluación de sesgos y robustez multilingüe: permite comparar el rendimiento indonesio frente al inglés en tareas de clasificación clínica.
- Enseñanza y portfolio: ejemplo documentado de fine-tuning de un encoder multilingüe con evaluación y limitaciones explícitas.

## Benchmarks y rendimiento

Los datos de evaluación provienen de la model card. Los números se presentan como modelo solo / modelo con las reglas de seguridad de la aplicación.

| Conjunto de test | Casos | Emergencias clasificadas HIGH (ID / EN) | Casos leves clasificados HIGH (ID / EN) |
|---|---:|---|---|
| KTAS test, motivos reales de urgencias con niveles de expertos | 739 | 31% / 75% solo; 87% / 90% con reglas | - |
| Symptom2Disease test, condiciones leves | 140 | - | 12% / 9% solo; 23% / 13% con reglas |
| Viñetas escritas a mano (etiquetas borrador) | 60 | 85% / 90% solo; 100% / 100% con reglas | - |

Coincidencia del mismo nivel de riesgo en ambos idiomas, test KTAS: 89% con reglas. El modelo IndoBERT anterior capturaba el 56% de las emergencias del test KTAS con las mismas reglas y clasificaba como `HIGH_RISK` el 29% (indonesio) y el 93% (inglés) de los casos leves.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (117 M de parámetros, ~0.47 GB de pesos) y menos de 0.5 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o T4 es más que suficiente. También puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo actual e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (AutoModelForSequenceClassification + AutoTokenizer), y potencialmente ONNX Runtime o TorchScript; no se documentan artefactos vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| maestic/triage-e5-small-bilingual | 117.654.915 | no disponible (base E5-small: 512) | id, en | MIT | Clasificador de triaje bilingüe con capa de reglas |
| intfloat/multilingual-e5-small (base) | ~118 M | 512 | multilingüe | MIT | Encoder de embeddings; no clasifica triaje por sí solo |
| Modelo IndoBERT previo del mismo autor | no disponible | no disponible | id | no disponible | Capturaba 56% de emergencias KTAS con las mismas reglas; clasificaba 29% (ID) y 93% (EN) de casos leves como HIGH |

No se dispone de datos de benchmarks comparativos adicionales con otros clasificadores de triaje en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: es un proyecto de investigación y portfolio, no validado clínicamente; no debe usarse para tomar decisiones asistenciales sin confirmación de un clínico cualificado.
- El modelo solo acierta el 31% de las emergencias cortas en indonesio en el test KTAS; depende del umbral y de las reglas de seguridad para alcanzar el 87%.
- Los expertos KTAS también disponían de constantes vitales que el texto no contiene, por lo que ningún modelo solo de texto puede igualar sus niveles exactamente.
- El texto indonesio de los conjuntos de evaluación es traducción automática no revisada; las etiquetas de las viñetas e historias son borradores del autor.
- En indonesio clasifica demasiados casos urgentes como `LOW_RISK`: 53 de 180 casos de desarrollo (KTAS 3) frente a 11 del modelo anterior, aunque las emergencias no detectadas bajaron de 49 a 11.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos negativos y falsos positivos en la clasificación.
- Sesgos potenciales derivados del corpus Yale (población estadounidense) y de las plantillas de generación de frases.
- Licencia MIT permite uso comercial, pero la advertencia de no uso clínico debe respetarse.
- Cobertura limitada a indonesio e inglés; no se documenta soporte para otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maestic/triage-e5-small-bilingual
- Repositorio de la demo: https://github.com/Maesticc/optimization-healthcare-ai
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Hong WS, Haimovich AD, Taylor RA (2018), PLOS ONE: https://doi.org/10.1371/journal.pone.0201016
- Moon SH et al. (2019), PLOS ONE (KTAS, CC BY 4.0): https://doi.org/10.1371/journal.pone.0216972
- Symptom2Disease (Kaggle, CC0): https://www.kaggle.com/datasets/niyarrbarman/symptom2disease
