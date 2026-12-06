# masterofaudio2077/medical-pii-ner-mdeberta-v3

## Resumen

medical-pii-ner-mdeberta-v3 es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) e información sanitaria protegida (PHI) en textos clínicos multilingües. Lo desarrolla el usuario de Hugging Face masterofaudio2077 y se construye mediante un ajuste fino completo (full fine-tune) del encoder microsoft/mdeberta-v3-base, un transformer de 278 millones de parámetros basado en la arquitectura DeBERTa-v2.

El modelo resuelve un problema concreto y con implicaciones legales: localizar y etiquetar datos identificativos (nombres, fechas, direcciones, contactos, identificadores nacionales y sanitarios) y contenido médico (diagnósticos, medicación, síntomas, resultados de pruebas) en documentos clínicos, de modo que puedan enmascararse antes de compartir, almacenar o enviar el texto a otro sistema. Está entrenado sobre un corpus sintético multilingüe en alemán, inglés, español, francés y neerlandés, y declara un F1 micro de span de 0,9104 en el conjunto de test reservado.

Su relevancia actual radica en que cubre cinco idiomas europeos con una única licencia permisiva (Apache-2.0), un tamaño contenido que permite desplegarlo en hardware modesto y una salida granular de 36 etiquetas en formato BIO que permite al integrador decidir qué enmascarar. No obstante, al haberse entrenado exclusivamente con datos sintéticos, debe tratarse como una primera pasada dentro de una tubería de desidentificación, nunca como única salvaguarda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v2 (mDeBERTa-v3) con cabeza lineal de clasificación de tokens |
| Parametros totales | 278.274.889 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base mDeBERTa-v3 admite hasta 512 tokens, dato no declarado en la model card) |
| Tipos de cuantizacion | no disponible (entrenado en bf16; el repo solo publica safetensors) |
| Idiomas soportados | de, en, es, fr, nl |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de mDeBERTa-v3-base, un encoder transformer de la familia DeBERTa-v2 con atención desenredada (disentangled attention) y embeddings de posición relativos. Sobre la representación del encoder se añade una cabeza lineal de clasificación de tokens que produce 73 etiquetas en formato BIO (36 entidades, cada una con prefijo `B-` e `I-`, más la etiqueta exterior). Cada subword recibe etiqueta: el primer fragmento de un span lleva `B-` y los siguientes `I-`. Las 36 entidades se reparten en 28 etiquetas identificativas (nombres, fechas, direcciones, datos de contacto, identificadores sanitarios y nacionales propios de cada país) y 8 etiquetas de contenido médico (diagnóstico, medicación, síntomas, resultados de pruebas, entre otras).

El entrenamiento se realizó sobre el dataset sintético masterofaudio2077/medical-pii-multilingual. Según la model card, todos los documentos fueron generados por un LLM (ChatGPT) a partir de fichas de hechos estructuradas y verificados por código; no se empleó texto real de pacientes. El corpus cubre distintos tipos de documento: formularios, cartas, informes, exportaciones técnicas, notas desordenadas y "hard negatives" con números y nombres que se parecen a identificadores pero no deben enmascararse. La model card menciona el uso de optimizador Lion y precisión bf16. No se detalla el número de tokens de entrenamiento ni si hubo una fase de RLHF o DPO (en una tarea de etiquetado no sería el enfoque habitual).

## Capacidades

- Detección de PII/PHI a nivel de span en texto clínico, con 36 etiquetas en formato BIO y etiquetado de todos los subwords.
- Distinción entre etiquetas identificativas (28) y etiquetas de contenido médico (8), lo que permite enmascarar solo lo identificativo o también el contenido clínico.
- Multilingüe en cinco idiomas: alemán, inglés, español, francés y neerlandés.
- Robustez frente a "hard negatives": el entrenamiento incluye documentos con números y nombres que parecen identificadores pero no deben enmascararse.
- Cobertura de múltiples formatos de documento: formularios, cartas, informes, exportaciones técnicas y notas desordenadas.
- Salida compatible con el pipeline `token-classification` de transformers y con endpoints de Hugging Face.
- No soporta generación de texto, tool calling, agentes ni visión: es un modelo exclusivamente extractivo de etiquetado.

## Casos de uso

- Desidentificación previa al archivado: el modelo actúa como primera pasada que localiza spans de PII/PHI en informes y cartas clínicas antes de almacenarlos en un repositorio compartido, permitiendo sustituir cada span por una etiqueta o un marcador.
- Anonimización antes de enviar texto a un LLM externo: en una tubería que remite notas clínicas a un servicio de terceros, el modelo enmascara nombres, direcciones e identificadores nacionales para reducir la exposición de datos personales.
- Preprocesado para investigación clínica: al preparar corpus para estudios, el modelo separa el contenido médico (diagnóstico, medicación, síntomas) de los identificadores, de modo que se puede conservar la información clínica y eliminar la identificativa.
- Etiquetado asistido para anotación humana: como primer paso de una herramienta de anotación, el modelo preetiqueta spans y el revisor humano corrige, reduciendo el esfuerzo de anotación en corpus multilingües.
- Punto de partida para ajuste fino local: un hospital o un país concreto puede partir de este checkpoint y ajustarlo con texto clínico real anotado, aprovechando que ya conoce cinco idiomas y el formato BIO.
- Cumplimiento normativo en tuberías de datos: integrado como paso previo a la exportación de datos, sirve para documentar un control técnico de minimización de datos en flujos sujetos a normativa de protección de datos.
- Detección de identificadores nacionales por país: las 28 etiquetas identificativas incluyen identificadores propios de cada país, lo que permite adaptar la política de enmascarado según la jurisdicción del documento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre el split de test reservado del dataset medical-pii-multilingual:

| Metrica | Valor |
|---|---|
| F1 micro de span (seqeval) | 0,9104 |
| Precisión micro de span | 0,8952 |
| Recall micro de span | 0,9262 |
| F1 macro de span | 0,8858 |
| F1 micro de span solo PII | 0,9879 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 278 millones de parámetros; en bf16 ocupa aproximadamente 0,56 GB de pesos y en fp32 unos 1,1 GB. Con activaciones y overhead de runtime, un presupuesto de 2-4 GB de VRAM es suficiente para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM sirve para inferencia; para alto throughput, A100, H100 o L4. En consumer, cabe en RTX 3060, RTX 4060, RTX 4090 y similares.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más de VRAM; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline `token-classification`), TGI (Text Generation Inference no aplica a clasificación; usar el servidor de inferencia de transformers), vLLM no es la opción natural para un encoder de clasificación, ONNX Runtime para latencia baja, y llama.cpp/Ollama no aplican porque el repo solo publica safetensors de un encoder.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| medical-pii-ner-mdeberta-v3 | 278 M | no disponible | de, en, es, fr, nl | Apache-2.0 | Ajuste fino sintético, 36 etiquetas BIO, F1 micro 0,9104 declarado |
| microsoft/mdeberta-v3-base | 278 M | hasta 512 tokens | multilingüe | MIT | Modelo base sin ajuste; no detecta PII por sí solo |
| Modelos NER clínicos monolingües (p. ej. basados en BioBERT) | variable | 512 tokens | normalmente en | variable | Requieren ajuste por idioma; no cubren cinco idiomas con un solo checkpoint |

No se dispone de datos de benchmarks de alternativas en la información proporcionada para comparar rendimiento de forma directa.

## Limitaciones y advertencias

- Datos de entrenamiento totalmente sintéticos: los documentos fueron generados por un LLM y verificados por código; no se usó texto real de pacientes. Las notas reales son más cortas, más ruidosas y usan abreviaturas locales, por lo que cabe esperar puntuaciones inferiores en producción.
- Problema de datos conocido: una auditoría con LLM-judge detectó que en la mayoría de documentos los fármacos prescritos no coinciden con el diagnóstico, de modo que el modelo no ha aprendido qué fármaco corresponde a qué patología.
- Etiquetas débiles: `SYMPTOM`, `PROCEDURE`, `TREATMENTINFO`, `ALLERGIES` y `NATIONAL_ID` obtienen un F1 inferior a 0,7 en el test. Las tres primeras tienen límites de span difusos en los datos; `ALLERGIES` y `NATIONAL_ID` tienen muy pocos ejemplos.
- Formatos no vistos en el entrenamiento se escapan: en una prueba con texto neerlandés manuscrito, el modelo encontró nombre, fecha, calle y ciudad, pero no detectó un BSN escrito como `BSN 123456782` ni un móvil escrito como `06-12345678`, y dividió el código postal `3511 AB` en ZIPCODE + CITY.
- Desequilibrio lingüístico: el neerlandés es el idioma con menos documentos de entrenamiento (la model card se interrumpe en ese punto, pero lo declara explícitamente).
- Recall por debajo del 100 %: cada span no detectado es una fuga de datos; no debe usarse como única salvaguarda para liberar datos reales de pacientes.
- Fuera de alcance: idiomas distintos de los cinco declarados, dominios no médicos, reidentificación, perfilado y decisiones clínicas (las etiquetas médicas marcan texto para enmascarar, no son un sistema de diagnóstico ni de codificación).
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad del cumplimiento normativo en su jurisdicción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/medical-pii-ner-mdeberta-v3
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Dataset de entrenamiento: https://huggingface.co/datasets/masterofaudio2077/medical-pii-multilingual
- Perfil del autor: https://huggingface.co/masterofaudio2077
- Paper de referencia citado en los tags (DeBERTa): https://arxiv.org/abs/1910.09700
