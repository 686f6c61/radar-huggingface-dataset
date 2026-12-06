# davidmelash/wechsel_base_v7large_2026-10-09_r4

## Resumen

El modelo `davidmelash/wechsel_base_v7large_2026-10-09_r4` es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de datos personales (PII) en resoluciones judiciales ucranianas. Lo desarrolla el usuario davidmelash y parte de `benjamin/roberta-base-wechsel-ukrainian`, un RoBERTa-base adaptado al ucraniano mediante la técnica WECHSEL. Con 124 millones de parámetros, su propósito es etiquetar nombres, direcciones, identificadores y otra información personal para permitir la anonimización o pseudonimización de textos legales antes de su publicación.

El modelo resuelve un problema concreto del dominio legal ucraniano: el registro judicial publica resoluciones que deben ser desidentificadas siguiendo cuatro categorías propias del sistema (ОСОБА, АДРЕСА, НОМЕР, ІНФОРМАЦІЯ). Frente a soluciones genéricas, emplea el esquema de etiquetado BIO y las convenciones específicas del registro (por ejemplo, los números de expediente no se consideran datos personales, mientras que todo nombre de persona física sí). Ha sido entrenado exclusivamente con datos sintéticos, sin datos personales reales.

Es relevante por su equilibrio entre precisión y coste: alcanza un macro F1 de 0,958 en el conjunto de prueba declarado por el autor, funciona en CPU sin GPU y se distribuye con licencia MIT, lo que facilita su integración en pipelines de publicación de documentos judiciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) |
| Parametros totales | 124.061.961 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ventana de entrada del tokenizador) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Se trata de un fine-tuning de `benjamin/roberta-base-wechsel-ukrainian`, un RoBERTa-base (12 capas, 768 dimensiones ocultas, 124M de parámetros) adaptado al ucraniano mediante WECHSEL, una técnica de transferencia de vocabulario y embeddings entre idiomas. La tarea es token-classification con esquema BIO sobre cuatro categorías: ОСОБА (persona), АДРЕСА (dirección), НОМЕР (número identificador) e ІНФОРМАЦІЯ (otra información identificativa).

El entrenamiento se realizó sobre 42.031 resoluciones judiciales publicadas cuyos marcadores de anonimización fueron rellenados con valores sintéticos, de modo que el modelo nunca vio datos personales reales. El conjunto de prueba consta de 240 resoluciones (1,4 millones de caracteres). La model card indica que todos los modelos de la familia v7 quedan dentro de 0,011 puntos de macro F1 entre sí, lo que sitúa las diferencias dentro del ruido del conjunto de prueba. No se detallan en la información disponible el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Detección de PII en textos legales ucranianos con cuatro categorías específicas del dominio judicial.
- Etiquetado de nombres de personas en cualquier forma y caso gramatical (nombre completo, iniciales, orden invertido).
- Detección de direcciones de residencia, estancia o propiedad.
- Detección de identificadores personales: número fiscal (РНОКПП/ІПН), pasaporte o tarjeta de identidad, teléfono, IBAN, tarjeta bancaria, matrícula, VIN, número de unidad militar y número de procedimiento de ejecución.
- Detección de otra información identificativa: fechas de nacimiento o defunción, correo electrónico, URL, alias en redes sociales y nombre de unidad militar demandada.
- Ejecución en CPU sin necesidad de GPU.
- Soporte de procesamiento de documentos largos mediante ventanas solapadas y fusión de resultados.

## Casos de uso

- Anonimización de resoluciones judiciales antes de su publicación: el modelo etiqueta las entidades PII y un postprocesador las sustituye por marcadores, con un macro F1 de 0,958 en el conjunto de prueba declarado.
- Pseudonimización con consistencia: al detectar nombres y números identificadores, permite mapear cada entidad a un seudónimo estable a lo largo del documento.
- Redacción de expedientes legales para terceros: filtrado previo de datos personales en documentos que se comparten con peritos, aseguradoras o abogados externos.
- Cumplimiento de protección de datos en archivos judiciales: auditoría automatizada de lotes de resoluciones para verificar que no queda PII sin enmascarar.
- Procesamiento por lotes en servidores sin GPU: con unos 100 segundos para 240 resoluciones en CPU de portátil, es viable en infraestructura modesta.
- Construcción de pipelines de publicación documental: integración como etapa de token-classification dentro de un flujo mayor de normalización y revisión humana.
- Extracción de entidades para análisis estadístico de jurisprudencia: identificar partes, direcciones y unidades militares en corpus de resoluciones para estudios agregados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de prueba de pseudonimización de resoluciones judiciales ucranianas (240 resoluciones):

| Metrica | Valor |
|---|---|
| Macro F1 (relaxed, IoU >= 0.5) | 0,9581 |
| Macro precision (relaxed) | 0,9826 |
| Macro recall (relaxed) | 0,9360 |
| Macro F1 (strict, límites exactos) | 0,9115 |
| F1 ОСОБА (relaxed) | 0,9958 |
| F1 АДРЕСА (relaxed) | 0,9717 |
| F1 НОМЕР (relaxed) | 0,9795 |
| F1 ІНФОРМАЦІЯ (relaxed) | 0,8854 |

La model card añade que solo 15 de las 864 personas del conjunto de prueba conservan alguna mención de su nombre sin enmascarar. No se han publicado resultados de benchmarks en la información disponible para tareas estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo NER.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (124M de parámetros); menos aún en cuantización de 8 o 4 bits, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo no requiere GPU y está diseñado para CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en portátiles sin GPU dedicada.
- Opciones de despliegue: pipeline de transformers, exportación a ONNX, integración en servicios REST propios; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Rendimiento declarado: unas 240 resoluciones (1,4 millones de caracteres) en aproximadamente 100 segundos con PyTorch en CPU de portátil.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos comparables de NER de PII en ucraniano. La model card menciona una familia de modelos v7 del mismo autor, pero no detalla sus especificaciones individuales. Por tanto, la comparativa con alternativas se indica como no disponible.

| Modelo | Parametros | Contexto | F1 (relaxed) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wechsel_base_v7large_2026-10-09_r4 | 124M | 512 tokens | 0,9581 | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ventana de contexto limitada a 512 tokens: las resoluciones judiciales suelen ser más largas, por lo que es necesario dividir el texto en ventanas solapadas y fusionar resultados; la opción `stride` del pipeline no cubría textos largos en transformers 5.19 según la model card.
- Entrenado solo con datos sintéticos: el rendimiento en textos reales con distribuciones distintas de PII puede diferir del conjunto de prueba.
- Especializado en ucraniano y en el dominio judicial: no se ha evaluado su transferencia a otros idiomas ni a otros tipos de documento legal.
- La categoría ІНФОРМАЦІЯ presenta el F1 más bajo (0,8854), por lo que es la más propensa a falsos negativos.
- Los resultados de los benchmarks son declarados por el autor y no están verificados (`verified: false`).
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de errores de etiquetado y de límites de entidad inexactos (F1 estricto de 0,9115 frente a 0,9581 relajado).
- Licencia MIT: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base.
- Para producción se recomienda validación humana en los casos de baja confianza, especialmente en la categoría ІНФОРМАЦІЯ.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidmelash/wechsel_base_v7large_2026-10-09_r4
- Modelo base: https://huggingface.co/benjamin/roberta-base-wechsel-ukrainian
- Repositorio GitHub (código, generador de datos y evaluación): https://github.com/EnderLancer/anonimimizer
- Dataset de referencia: https://huggingface.co/datasets/lang-uk/court-decisions-uk
