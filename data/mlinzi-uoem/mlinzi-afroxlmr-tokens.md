# mlinzi-uoem/mlinzi-afroxlmr-tokens

## Resumen

MLINZI-UoEm word-level details model (AfroXLMR-base) es un modelo de clasificación de tokens (token classification) especializado en la detección de datos personales identificables (PII) en textos académicos redactados en inglés, kiswahili o una mezcla de ambos. Lo desarrolla el proyecto de investigación MLINZI-UoEm, un prototipo que decide si permitir, redactar o bloquear un texto antes de compartirlo con herramientas de IA externas. El modelo se presenta como uno de los dos componentes del sistema, junto con un modelo a nivel de documento.

Técnicamente se trata de un fine-tuning de Davlan/afro-xlmr-base, un XLM-RoBERTa base (277 millones de parámetros) entrenado adicionalmente con lenguas africanas, incluyendo el kiswahili. El modelo etiqueta siete tipos de entidades mediante el esquema B-/I-/O y está pensado para integrarse en una pipeline que combina sus predicciones con expresiones regulares y reglas de decisión escritas. Su relevancia radica en cubrir una laguna poco atendida: la detección de PII en contextos multilingües africanos, donde las herramientas comerciales suelen rendir mal.

El repositorio contiene cinco ejecuciones de entrenamiento (una por semilla); la versión usada en producción por el sistema es la semilla 46, en la rama `seed-46`. Es un prototipo de investigación entrenado exclusivamente con datos sintéticos y no ha sido validado sobre registros universitarios reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base, fine-tuning para token classification) |
| Parámetros totales | 277.464.591 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (límite usado en entrenamiento y evaluación) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | en, sw (inglés y kiswahili, incluido texto mixto) |
| Licencia | Apache 2.0 (modelo base AfroXLMR-base bajo licencia MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa base, con 277 millones de parámetros, adaptado a clasificación de tokens con etiquetas B-/I-/O para siete categorías: `STUDENT_NAME`, `STAFF_NAME`, `STUDENT_ID`, `PHONE`, `EMAIL`, `NATIONAL_ID` y `GRADE`. El modelo base, Davlan/afro-xlmr-base, es un XLM-R-base continuado sobre lenguas africanas, lo que aporta cobertura del kiswahili. Los títulos como "Dr" o "Bi." se excluyen explícitamente de las entidades de nombre.

El entrenamiento se realizó sobre los 940 ejemplos de entrenamiento del dataset mlinzi-uoem/mlinzi-data v1.0 (commit `f35d26b`): 426 en inglés, 374 en kiswahili y 140 mixtos, todos sintéticos y generados a partir de plantillas. Los hiperparámetros fueron 5 épocas, learning rate 3e-5, batch size 16, longitud máxima de 256 tokens, precisión mixta sobre una Tesla T4 y semilla 46. La selección del modelo se hizo comparando AfroXLMR-base y XLM-R-base con cinco semillas cada uno, eligiendo la ejecución con mejores resultados de validación antes de tocar el conjunto de test.

## Capacidades

- Detección de entidades PII a nivel de token en inglés, kiswahili y texto mixto.
- Reconocimiento de siete tipos de detalles personales: nombres de estudiantes, nombres de personal, identificadores de estudiante, teléfonos, correos electrónicos, documentos nacionales de identidad y calificaciones asociadas a un estudiante.
- Etiquetado con esquema B-/I-/O compatible con la pipeline `token-classification` de transformers.
- Integración con expresiones regulares y reglas de decisión del sistema MLINZI-UoEm (no toma decisiones por sí solo).
- Capacidad multilingüe limitada a los dos idiomas de entrenamiento.
- No soporta tool calling, function calling, agentes ni modos de razonamiento extendido; es un modelo discriminativo, no generativo.

## Casos de uso

- Redacción previa a compartir con IA externa: el modelo marca nombres, identificadores y calificaciones en un mensaje académico para que el sistema los oculte antes de enviarlo a un servicio de terceros, aprovechando su cobertura de inglés y kiswahili.
- Cumplimiento de privacidad en entornos universitarios: integrado en una pasarela que decide permitir, redactar o bloquear textos, permite aplicar políticas de minimización de datos sobre comunicaciones internas.
- Detección de PII en textos mixtos code-switching: es uno de los pocos modelos disponibles que maneja frases que alternan inglés y kiswahili, frecuentes en universidades keniatas.
- Anonimización de datasets de investigación: puede usarse para preprocesar corpus académicos antes de su publicación o compartición con revisores externos.
- Filtrado en tiempo real de mensajes de estudiantes: con un encoder de 277 millones de parámetros y contexto de 256 tokens, el coste de inferencia es bajo y permite clasificar mensajes cortos en flujos de atención al estudiante.
- Componente de evaluación comparativa de privacidad: sirve como referencia para medir el rendimiento de herramientas como Microsoft Presidio en contextos africanos multilingües, tal como documenta el proyecto.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (predicciones en bruto del modelo; una entidad cuenta como encontrada solo si coinciden primer token, último token y tipo):

| Conjunto de datos | Precisión (detalle) | Recall (detalle) | F1 (detalle) | F1 a nivel de token |
|---|---|---|---|---|
| Validación v1.0 (126 ejemplos generados) | 0,977 | 0,984 | 0,980 | 0,994 |
| Test v1.0 (134 ejemplos generados) | 0,843 | 0,974 | 0,904 | 0,963 |
| Test escrito a mano (120 mensajes humanos) | 0,750 | 0,841 | 0,793 | 0,907 |

Las puntuaciones de validación son optimistas porque se usaron para elegir la ejecución. En el test escrito a mano, la media de F1 de detalle entre las cinco semillas de AfroXLMR-base fue 0,758, frente a 0,827 de las cinco semillas de XLM-R-base.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB en fp32 para los 277 millones de parámetros, más memoria de activaciones; en la práctica cabe en GPUs de 4 GB o menos en fp16.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el entrenamiento se hizo en una Tesla T4. Para lotes grandes, A100 o H100 no son necesarias.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida para lotes pequeños.
- Opciones de despliegue: pipeline `token-classification` de transformers, servidores de inferencia compatibles con modelos de encoder (por ejemplo, Text Embeddings Inference o endpoints de Hugging Face), y exportación a ONNX para CPU.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| mlinzi-afroxlmr-tokens | 277 M | 256 tokens | en, sw | Apache 2.0 | Detección de PII específica de universidad; datos sintéticos |
| Davlan/afro-xlmr-base | 277 M | 512 tokens (XLM-R) | Multilingüe africano | MIT | Modelo base sin fine-tuning para PII |
| XLM-RoBERTa base | 277 M | 512 tokens | 100 idiomas | MIT | Alternativa genérica; el autor reporta mejor F1 en su test escrito a mano (0,827 frente a 0,758) |
| Microsoft Presidio | no aplica (reglas + modelos) | variable | Principalmente inglés | MIT | Herramienta de referencia comparada en el proyecto; rendimiento en kiswahili no disponible |

## Limitaciones y advertencias

- Entrenado solo con texto sintético generado por plantillas sobre una universidad keniana; el rendimiento cae en texto real (F1 de detalle de 0,904 a 0,793 en el test escrito a mano).
- El test escrito a mano tiene 120 mensajes de un único autor, por lo que sus resultados son inciertos.
- Cubre solo siete tipos de detalles; otros datos como números de nómina del personal no se detectan, y nombres de terceros pueden omitirse o etiquetarse mal.
- Límite de 256 tokens: el sistema MLINZI-UoEm bloquea textos más largos en lugar de analizarlos parcialmente; si se usa el modelo por separado hay que controlar la longitud manualmente.
- Nombres de comunidades y grafías no incluidas en las plantillas pueden detectarse con menor fiabilidad; este extremo no se ha medido.
- Es un prototipo de investigación no probado con registros universitarios reales; no debe usarse para proteger datos reales sin pruebas adicionales y revisión humana.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base AfroXLMR-base está bajo MIT; conviene conservar los avisos de copyright correspondientes.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la detección de entidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlinzi-uoem/mlinzi-afroxlmr-tokens
- Modelo complementario a nivel de documento: https://huggingface.co/mlinzi-uoem/mlinzi-afroxlmr-document
- Repositorio del proyecto: https://github.com/mlinzi-uoem/mlinzi-uoem
- Dataset de entrenamiento: https://huggingface.co/datasets/mlinzi-uoem/mlinzi-data
- Guía de etiquetado: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/docs/labeling-guide.md
- Reglas de decisión: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/docs/decision-rules.md
- Documentación de elección de modelo: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/docs/model-choice.md
- Resultados completos y comparación con Presidio: https://github.com/mlinzi-uoem/mlinzi-uoem/blob/main/results/README.md
- Modelo base AfroXLMR-base: https://huggingface.co/Davlan/afro-xlmr-base
- Proyecto afro-maft (licencia del modelo base): https://github.com/uds-lsv/afro-maft
