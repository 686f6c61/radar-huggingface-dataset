# davidmelash/wechsel_base_v7large_2026-10-09_r4_s43

## Resumen

wechsel_base_v7large_2026-10-09_r4_s43 es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de datos personales (PII) en resoluciones judiciales ucranianas. Lo desarrolla el usuario davidmelash y parte de benjamin/roberta-base-wechsel-ukrainian, un RoBERTa-base adaptado al ucraniano mediante la técnica WECHSEL. El modelo resuelve un problema concreto: permitir la anonimización o pseudonimización de sentencias antes de su publicación, etiquetando nombres, direcciones, identificadores y otra información identificativa.

Se trata de un modelo de 124 millones de parámetros con arquitectura transformer encoder (RoBERTa-base), una longitud de contexto de 512 tokens y licencia MIT. Es relevante porque opera sin GPU, sobre CPU, y porque se ha entrenado exclusivamente con datos sintéticos: 42.031 resoluciones publicadas cuyos marcadores de posición fueron rellenados con valores ficticios, evitando así el uso de datos personales reales durante el entrenamiento.

El modelo emplea las cuatro categorías que los tribunales ucranianos utilizan al desidentificar resoluciones (ОСОБА, АДРЕСА, НОМЕР e ІНФОРМАЦІЯ) y declara un macro F1 de 0,957 en un conjunto de prueba de 240 resoluciones. Es una variante de la misma receta que ukrainian-pii-ner-roberta-base, con otra semilla aleatoria; el autor indica que el modelo recomendado es precisamente ukrainian-pii-ner-roberta-base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) |
| Parametros totales | 124.061.961 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (unos 1.500-2.000 caracteres de ucraniano) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Etiquetas | BIO con ОСОБА, АДРЕСА, НОМЕР, ІНФОРМАЦІЯ |
| Modelo base | benjamin/roberta-base-wechsel-ukrainian |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un RoBERTa-base fine-tuneado para token classification. Parte de benjamin/roberta-base-wechsel-ukrainian, un checkpoint en el que el vocabulario y los embeddings del inglés se han transferido al ucraniano mediante WECHSEL, y se entrena con un esquema de etiquetado BIO sobre cuatro tipos de entidad. La cabeza de clasificación produce etiquetas B- e I- para cada categoría más la etiqueta O.

El entrenamiento se realizó sin datos personales reales: se tomaron 42.031 resoluciones judiciales publicadas y se rellenaron sus marcadores de posición con valores sintéticos. El conjunto de prueba consta de 240 resoluciones judiciales ucranianas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en NER). La innovación principal es el enfoque de datos sintéticos para evitar exponer PII real durante el desarrollo.

## Capacidades

- Detección de nombres de personas físicas en cualquier forma y caso gramatical (por ejemplo, «Мельничук Андрій Васильович», «Мельничука А. В.», «А. Мельничук»).
- Detección de direcciones de residencia, estancia o propiedad.
- Detección de identificadores personales: número de contribuyente (РНОКПП/ІПН), pasaporte o tarjeta de identidad, teléfono, IBAN, tarjeta bancaria, matrícula de vehículo, VIN, número de unidad militar y número de procedimiento de ejecución.
- Detección de otra información identificativa: fecha de nacimiento o defunción, correo electrónico, URL, alias de redes sociales y nombre de unidad o cuerpo militar parte del caso.
- Etiquetado de todas las personas naturales, incluidos jueces, abogados y secretarios judiciales.
- Exclusión explícita de números de caso, números catastrales, números de contrato, cuentas de instituciones estatales y nombres de tribunales, que no se consideran datos personales según las convenciones del registro judicial.
- Procesamiento en CPU sin necesidad de GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Anonimización de resoluciones judiciales antes de su publicación: el modelo etiqueta nombres, direcciones e identificadores para que un pipeline posterior los sustituya por marcadores o valores ficticios, cumpliendo las convenciones del registro judicial ucraniano.
- Pseudonimización en bufetes y departamentos jurídicos: sustitución consistente de las entidades detectadas por seudónimos para compartir expedientes con terceros sin exponer datos personales.
- Redacción de documentos legales para su publicación en portales de transparencia: el modelo permite filtrar PII en lotes de sentencias antes de subirlas a un repositorio público.
- Cumplimiento normativo y auditoría de privacidad: detección automática de PII en corpus legales ya publicados para verificar que no se han filtrado datos identificativos.
- Preprocesamiento para entrenamiento de modelos legales: limpieza de PII en datasets de resoluciones antes de usarlos para fine-tuning de otros modelos, reduciendo el riesgo legal.
- Procesamiento por lotes en infraestructura sin GPU: al ejecutarse en CPU (unas 100 s para 1,4 millones de caracteres con PyTorch en un portátil), es adecuado para tareas de desidentificación masiva en servidores modestos.
- Integración en flujos de gestión documental: uso como paso previo en sistemas de archivo judicial que necesiten marcar automáticamente los datos personales de cada expediente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de prueba de 240 resoluciones judiciales ucranianas (Ukrainian court decisions pseudonymization test set):

| Metrica | Valor |
|---|---|
| Macro F1 (relaxed, IoU >= 0,5) | 0,9573 |
| Macro precision (relaxed) | 0,9762 |
| Macro recall (relaxed) | 0,9398 |
| Macro F1 (strict, límites exactos) | 0,9049 |
| F1 ОСОБА (relaxed) | 0,9956 |
| F1 АДРЕСА (relaxed) | 0,9717 |
| F1 НОМЕР (relaxed) | 0,9842 |
| F1 ІНФОРМАЦІЯ (relaxed) | 0,8777 |

Además, el autor indica que solo 14 de las 864 personas del conjunto de prueba conservan alguna mención de su nombre sin enmascarar. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de token classification.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 124 millones de parámetros, la inferencia en fp32 requiere aproximadamente 0,5 GB de memoria, y en fp16 alrededor de 0,25 GB.
- GPU recomendadas: no es necesario GPU; el modelo está diseñado para ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura, aunque no es requisito.
- Cabe en cualquier GPU consumer e incluso en CPU de portátil; el autor reporta unos 100 s para 240 resoluciones (1,4 millones de caracteres) con PyTorch en CPU.
- Opciones de despliegue: pipeline de transformers, y por el formato safetensors, compatible con frameworks de inferencia estándar; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 100 s para 1,4 millones de caracteres en CPU de portátil según el autor; no se dispone de más datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wechsel_base_v7large_2026-10-09_r4_s43 | 124 M | 512 tokens | 0,9573 (relaxed) | MIT | Hugging Face |
| ukrainian-pii-ner-roberta-base | 124 M (misma receta) | 512 tokens | dentro de 0,011 de macro F1 respecto a este modelo | MIT | Hugging Face |
| Otras variantes v7 de la misma familia | 124 M | 512 tokens | dentro de 0,011 de macro F1 entre sí | MIT | Hugging Face |

El autor indica que todos los modelos v7 puntúan dentro de 0,011 de macro F1 entre sí, dentro del ruido del conjunto de prueba, y recomienda ukrainian-pii-ner-roberta-base como modelo principal. No se dispone de comparación con modelos NER multilingües genéricos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado únicamente para ucraniano y para el dominio de resoluciones judiciales; su rendimiento fuera de ese dominio o idioma no está garantizado.
- La ventana de contexto es de 512 tokens (unos 1.500-2.000 caracteres), por lo que las resoluciones largas deben dividirse en ventanas solapadas y fusionar los resultados; la opción stride del pipeline no cubría textos largos en transformers 5.19 según el autor.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y falsos negativos en la detección de entidades; el recall relajado es 0,9398, lo que implica que algunas entidades pueden quedar sin detectar.
- La categoría ІНФОРМАЦІЯ presenta el F1 más bajo (0,8777), por lo que la detección de fechas de nacimiento, correos y unidades militares es menos fiable que la de nombres o números.
- El entrenamiento se basa en datos sintéticos; aunque evita exponer PII real, puede no reflejar toda la variabilidad de los datos reales.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar el cumplimiento normativo de protección de datos en su jurisdicción.
- El autor recomienda usar ukrainian-pii-ner-roberta-base en lugar de esta variante concreta, que solo difiere en la semilla aleatoria.
- No se documentan sesgos específicos más allá de los derivados del dominio legal ucraniano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidmelash/wechsel_base_v7large_2026-10-09_r4_s43
- Modelo base: https://huggingface.co/benjamin/roberta-base-wechsel-ukrainian
- Modelo recomendado de la misma familia: https://huggingface.co/davidmelash/ukrainian-pii-ner-roberta-base
- Repositorio de código, generador de datos y evaluación: https://github.com/EnderLancer/anonimimizer
- Dataset de resoluciones judiciales: https://huggingface.co/datasets/lang-uk/court-decisions-uk
