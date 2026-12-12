# bretttay24/opf_pii_phi

## Resumen

opf_pii_phi es un modelo de clasificación de tokens especializado en la detección de información personal identificable (PII) e información sanitaria protegida (PHI) en texto en inglés. Lo desarrolla bretttay24 como proyecto de fin de máster (DSCI 598) del M.S. en Inteligencia Artificial de la Universidad de Maryville, y se construye mediante fine-tuning de OpenAI Privacy Filter (openai/privacy-filter), el modelo base de OpenAI que detecta 8 categorías de información sensible. Este modelo amplía la cobertura hasta 55 categorías, incluyendo datos como números de la seguridad social, tarjetas de crédito, direcciones, identificadores biométricos, historiales médicos o creencias religiosas.

El modelo resuelve un problema concreto de cumplimiento y privacidad: la redacción automática de datos sensibles antes de que el texto se procese, almacene o se envíe a terceros. Su relevancia práctica está en el contexto del Reglamento General de Protección de Datos (RGPD) y de normativas sanitarias como HIPAA, donde la detección fiable de PII/PHI es un paso previo obligatorio en muchos pipelines de datos.

Técnicamente es un modelo de 1.399.607.152 parámetros (unos 1,4 mil millones) con licencia Apache 2.0, publicado en formato safetensors y pensado para ejecutarse con la herramienta `opf` de OpenAI. El autor lo entrena y evalúa únicamente con texto sintético del dataset Nemotron-PII de NVIDIA, y advierte que no lo ha probado con registros personales o sanitarios reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de tokens basado en openai/privacy-filter) |
| Parámetros totales | 1.399.607.152 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint OPF en la raíz; copia convertida en `transformers/`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de openai/privacy-filter, un modelo de clasificación de tokens que etiqueta el texto token a token usando el esquema BIOES (B para inicio de entidad, I para interior, E para fin, S para entidad de un solo token y O para fuera de entidad). Cada una de las 55 categorías dispone de sus propias etiquetas B, I, E y S, que junto con la etiqueta O compartida dan un total de 221 clases de salida. La decodificación se realiza por defecto mediante el método de Viterbi, que selecciona la secuencia de etiquetas más consistente para el texto completo; este checkpoint no incluye archivo de calibración de Viterbi, por lo que todos los ajustes quedan a cero y la decodificación coincide con la del modelo base.

El entrenamiento se llevó a cabo sobre Nemotron-PII, un dataset sintético de NVIDIA con licencia CC BY 4.0. El split de entrenamiento contiene 100.000 registros construidos a partir de 50.000 identificadores, con un registro estadounidense y otro internacional por cada identificador. El autor no documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si aplicó RLHF o DPO. El repositorio incluye `finetune_summary.json` con los ajustes de entrenamiento y los resultados por época, así como los logs de entrenamiento y evaluación.

## Capacidades

- Detección y redacción de 55 categorías de PII y PHI en texto en inglés, entre ellas nombre, apellidos, correo electrónico, teléfono, dirección postal, ciudad, país, código postal, fecha de nacimiento, número de la seguridad social, tarjeta de crédito, CVV, IBAN/SWIFT, identificador fiscal, número de historial médico, número de beneficiario de plan sanitario y credenciales como contraseñas, PIN o claves de API.
- Etiquetado a nivel de token con esquema BIOES, lo que permite delimitar con precisión el inicio y el fin de cada entidad dentro del texto.
- Salida estructurada en JSON mediante el método `redact` de la librería `opf`, apta para su consumo programático.
- Integración como reconocedor de Presidio dentro de hooks de agentes de IA, según indica el autor en la model card.
- Capacidad multilingüe limitada: solo se declara soporte de inglés.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; se trata de un modelo exclusivamente de clasificación de tokens.

## Casos de uso

- Redacción automática de documentos antes de su almacenamiento: el modelo etiqueta y elimina nombres, correos, teléfonos y direcciones en textos que van a persistirse en bases de datos, reduciendo la exposición de datos personales en reposo.
- Cumplimiento del RGPD en pipelines de datos: se puede insertar como paso previo a la ingesta de textos en sistemas analíticos para detectar y enmascarar categorías sensibles como origen étnico, creencias religiosas, orientación sexual o datos de salud.
- Desidentificación de notas clínicas sintéticas: con sus categorías específicas de PHI (número de historial médico, número de beneficiario, grupo sanguíneo), sirve para anonimizar textos sanitarios en entornos de desarrollo y pruebas.
- Protección de logs y trazas de aplicaciones: detecta claves de API, contraseñas, cookies HTTP, direcciones IP y MAC, lo que permite limpiar logs antes de compartirlos con equipos de soporte o herramientas de observabilidad.
- Filtrado previo en agentes de IA: el autor lo aplica como reconocedor de Presidio dentro de hooks de agentes, de modo que la información sensible se redacte antes de que el agente la procese o la envíe a un modelo externo.
- Enmascaramiento en sistemas de atención al cliente: permite redactar datos personales en conversaciones multi-turno antes de que se almacenen o se analicen, siempre que el texto esté en inglés.
- Generación de datasets de entrenamiento conformes: se puede usar para eliminar PII de corpus sintéticos o de textos recopilados antes de publicarlos o reutilizarlos.

## Benchmarks y rendimiento

El repositorio incluye `evaluation/v2_metrics.json` con precisión, recall y F1 globales y por categoría, así como `evaluation/v2_timings.json` con los tiempos de ejecución. Sin embargo, en la información proporcionada no se detallan los valores numéricos de estas métricas.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.399.607.152 parámetros, en precisión completa (fp32) se necesitan aproximadamente 5,6 GB solo para los pesos; en fp16 o bf16, unos 2,8 GB; en cuantización de 8 bits, unos 1,4 GB, y en 4 bits, alrededor de 0,7 GB. Estas cifras son estimaciones a partir del número de parámetros y no aparecen en la información proporcionada.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente para inferencia en fp16, incluidas tarjetas de consumo como la RTX 3060, RTX 4060 o superiores. Para despliegues de mayor volumen, una A100 o H100 aportarían margen y paralelismo.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas con 6 GB o más de VRAM en fp16.
- Opciones de despliegue: la vía documentada es la herramienta `opf` de OpenAI, instalada desde el código fuente del repositorio `openai/privacy-filter`, tanto por línea de comandos como desde Python. El repositorio incluye además una copia convertida al formato de Hugging Face Transformers en la carpeta `transformers/`, aunque el autor no la ha evaluado. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles. El autor publica `evaluation/v2_timings.json` con los tiempos de evaluación, pero los valores no se recogen en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Categorías PII/PHI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opf_pii_phi (este modelo) | 1.399.607.152 | no disponible | 55 | Apache 2.0 | Hugging Face, requiere la herramienta `opf` |
| openai/privacy-filter | no disponible | no disponible | 8 | no disponible en la información proporcionada | Hugging Face |
| Microsoft Presidio (analizador) | no aplica (basado en reglas y modelos NER) | no aplica | variable según configuración | MIT | open source en GitHub |

La comparación principal es con su modelo base, openai/privacy-filter, del que hereda la arquitectura y al que amplía de 8 a 55 categorías de detección. Presidio se incluye como referencia de la categoría, ya que el propio autor lo utiliza como marco de integración para este modelo; no es un modelo de pesos comparable, sino una herramienta de detección y anonimización.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente con texto sintético del dataset Nemotron-PII; el autor no lo ha probado con registros personales o sanitarios reales, por lo que su comportamiento en producción con datos reales es incierto.
- Solo soporta inglés; no se declara ni se evalúa su rendimiento en otros idiomas.
- Riesgo de falsos negativos y falsos positivos en categorías ambiguas o en textos con formatos poco habituales; el autor no documenta análisis de errores en la información disponible.
- La copia en formato Transformers de la carpeta `transformers/` no ha sido evaluada ni probada por el autor; solo el checkpoint OPF de la raíz cuenta con métricas.
- No incluye archivo de calibración de Viterbi, por lo que la decodificación usa los valores por defecto del modelo base.
- Es un proyecto académico en curso; el trabajo de integración con Presidio y agentes sigue en desarrollo según el autor.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base openai/privacy-filter y del dataset Nemotron-PII (CC BY 4.0) antes de un uso comercial.
- No se documentan sesgos específicos, pero al entrenarse solo con datos sintéticos en inglés y con una composición estadounidense e internacional fija, puede presentar sesgos de cobertura geográfica y cultural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bretttay24/opf_pii_phi
- Modelo base: https://huggingface.co/openai/privacy-filter
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset convertido por el autor: https://huggingface.co/datasets/bretttay24/nemotron-pii-opf
- Repositorio del proyecto: https://github.com/bretttay24/dsci-598-capstone
- Herramienta `opf` de OpenAI: https://github.com/openai/privacy-filter
- README de la copia Transformers: https://huggingface.co/bretttay24/opf_pii_phi/blob/main/transformers/README.md
