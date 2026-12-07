# baneido/sumi-ja-pii-nemotron-ft

## Resumen

Sumi-ja-pii-nemotron-ft es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en textos en japonés. Lo desarrolla el usuario baneido como un fine-tuning de Sumi-ja-pii, el modelo base de NagaYu, y está pensado para cubrir una debilidad concreta del original: los nombres de persona que aparecen sin ninguna etiqueta, tratamiento honorífico ni encabezado que los contextualice, como ocurre en líneas de log, literales de cadena en código o ficheros CSV sin cabecera.

El modelo tiene 132 millones de parámetros (0,13B) y emplea la arquitectura ModernBERT adaptada a clasificación de tokens, con una cabeza de 21 clases BIO sobre 10 tipos de PII: nombre, dirección, teléfono, correo electrónico, fecha de nacimiento, cuenta bancaria, tarjeta de crédito, My Number, número de socio y código postal. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y una versión ONNX cuantizada a int8 pensada para ejecución en CPU sin PyTorch.

Es relevante porque ataca un caso real y problemático en pipelines de cumplimiento normativo: los escáneres de PII suelen depender de etiquetas explícitas y fallan ante nombres desnudos incrustados en texto técnico. El autor lo integra con jp-pii-detect, un escáner de PII basado en reglas para repositorios Git y CI. El propio autor marca el modelo como experimental: un único entrenamiento, una sola semilla y evaluación en una única plataforma (macOS arm64).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (ModernBertForTokenClassification) |
| Parametros totales | 132.413.973 (0,13B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud de entrenamiento; entradas mayores deben dividirse en ventanas) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en precisión original |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de la familia ModernBERT con una cabeza de clasificación de tokens. Mantiene sin cambios las etiquetas, el tokenizador y el formato de entrada/salida del modelo base Sumi. La salida son 21 clases BIO sobre 10 tipos de PII. El entrenamiento consistió en un único fine-tuning de 1.500 pasos con semilla 0 sobre el dataset nvidia/Nemotron-PII-Japan (CC BY 4.0), en su mayoría datos sintéticos, partiendo de la revisión `daa43a033830a38911b178e7951b97ad64b0080a` de NagaYu/sumi-ja-pii.

Las modificaciones respecto al modelo base son cuatro. Primero, para el 30 % de los documentos de entrenamiento se añade una copia con las etiquetas del estilo `氏名:` eliminadas, de modo que el modelo debe reconocer el nombre por sí mismo. Segundo, cuando el Sumi original predice NAME sobre un fragmento que el dataset deja sin etiquetar y el apellido figura en un diccionario de apellidos, ese fragmento se excluye de la pérdida en lugar de entrenarse como O. Tercero, se incorporan textos y código sin PII de ja.react.dev, railsguides.jp y kagome como negativos, sustituyendo algunos literales de cadena por nombres o razones sociales. Cuarto, se introducen formatos que Sumi nunca vio: CSV sin cabecera y listas de palabras en las que el 25 % de las líneas son nombres, con valores no-nombre extraídos de palabras comunes de IPADIC y sus lecturas en katakana. El modelo incluye un fichero `calibrator.json` con temperatura 0,9 para obtener probabilidades calibradas.

## Capacidades

- Detección de 10 tipos de PII en japonés: nombre, dirección, teléfono, correo electrónico, fecha de nacimiento, cuenta bancaria, tarjeta de crédito, My Number, número de socio y código postal.
- Reconocimiento de nombres desnudos sin etiqueta, honorífico ni encabezado, incluso en líneas de log, literales de cadena y CSV sin cabecera.
- Reducción de falsos positivos sobre palabras comunes que el modelo base confundía con nombres.
- Clasificación de tokens con 21 clases BIO y salida compatible con el pipeline `token-classification` de transformers.
- Inferencia en CPU mediante ONNX Runtime int8, sin dependencia de PyTorch.
- Probabilidades calibradas mediante división de logits por temperatura antes del softmax.
- Integración con jp-pii-detect para escaneo de repositorios Git y CI.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo discriminativo de etiquetado.

## Casos de uso

- Escaneo de repositorios Git en CI: integrado en jp-pii-detect, el modelo detecta PII en código y documentación antes de un commit o merge, incluyendo nombres en literales de cadena que las reglas por sí solas pasarían por alto.
- Anonimización de logs de aplicación: procesa líneas como `2024-05-01 12:00:01 INFO login user=佐藤 花子 result=ok` y marca el nombre de usuario para su enmascarado, gracias a su entrenamiento específico con nombres sin etiqueta.
- Revisión de ficheros CSV sin cabecera: identifica columnas o celdas que contienen nombres, direcciones o teléfonos en exportaciones de datos sin metadatos, un formato incluido explícitamente en el entrenamiento.
- Cumplimiento de protección de datos en documentos internos: como capa de preprocesado que señala posibles PII antes de que un documento se envíe a un sistema externo o a un modelo generativo.
- Limpieza de datasets para entrenamiento: detecta y elimina PII de corpus japoneses antes de publicarlos o reutilizarlos, reduciendo el riesgo de filtrar datos personales.
- Despliegue en entornos sin GPU: al disponer de ONNX int8, puede ejecutarse en servidores CPU o portátiles para escaneos puntuales de documentación y código.
- Preprocesado en pipelines de atención al cliente: marca números de teléfono, correos y números de tarjeta en transcripciones antes de almacenarlas o analizarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación comparativa frente al modelo base Sumi, medida en ONNX INT8 combinada con la capa de reglas de jp-pii-detect y contando detecciones con confianza media o superior, pero los valores numéricos no aparecen en la información proporcionada. El autor advierte además que la recall varió notablemente entre checkpoints del mismo entrenamiento y que no se ha medido la varianza entre semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (132M de parámetros); la versión ONNX int8 ocupa una fracción de eso y está pensada para CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura si se usa PyTorch.
- Cabe en cualquier GPU consumer e incluso en CPU sin GPU dedicada, que es el objetivo declarado del autor.
- Opciones de despliegue: transformers (pipeline `token-classification`), ONNX Runtime en CPU, y la herramienta jp-pii-detect apuntando `--model-dir` al directorio con `model.int8.onnx`, `tokenizer.json`, `sumi_labels.json` y `calibrator.json`.
- Latencia y throughput: no disponibles en la información proporcionada. El límite práctico es la ventana de 256 tokens, que obliga a dividir entradas largas en ventanas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baneido/sumi-ja-pii-nemotron-ft | 132M | 256 tokens | Detección de PII en japonés, con nombres desnudos | Apache 2.0 | Hugging Face, ONNX int8 |
| NagaYu/sumi-ja-pii (modelo base) | 132M (aprox.) | 256 tokens (según fine-tuning) | Detección de PII en japonés | Apache 2.0 | Hugging Face |
| Modelos NER japoneses genéricos (por ejemplo, basados en BERT japonés) | Variable | Variable | Reconocimiento de entidades genérico, no específico de PII | Variable | Hugging Face |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. El modelo base Sumi es el referente inmediato: comparte etiquetas, tokenizador y formato, y la diferencia declarada es la detección de nombres sin contexto y la reducción de falsos positivos sobre palabras comunes.

## Limitaciones y advertencias

- Modelo experimental: un único entrenamiento, una sola semilla y evaluación en una única plataforma (macOS arm64). La recall varió entre checkpoints y no se ha medido la varianza entre semillas.
- La mayor parte de los datos de entrenamiento es sintética (Nemotron-PII-Japan), por lo que los resultados no garantizan comportamiento sobre documentos reales. Es obligatorio validar con documentos propios antes de desplegar.
- No garantiza cumplimiento legal ni regulatorio: reduce el riesgo de que se escapen datos personales, pero no es un detector completo y habrá fallos por omisión.
- Ventana de 256 tokens: las entradas más largas deben dividirse en ventanas, lo que puede partir entidades en los límites.
- Solo japonés: no cubre otros idiomas.
- Riesgo de alucinación de entidades: puede marcar como PII fragmentos que no lo son, especialmente en texto técnico o listas de palabras comunes.
- Sesgos: no se han documentado sesgos específicos en la información disponible, pero al entrenar con datos sintéticos puede heredar las distribuciones y sesgos de ese dataset.
- Licencia Apache 2.0: permite uso comercial, pero el dataset de entrenamiento es CC BY 4.0 y el modelo base también es Apache 2.0; conviene revisar las condiciones de atribución del dataset si se redistribuye.
- Para probabilidades calibradas hay que dividir los logits por la temperatura 0,9 de `calibrator.json` antes del softmax; sin ello, las confianzas no son fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baneido/sumi-ja-pii-nemotron-ft
- Modelo base Sumi: https://huggingface.co/NagaYu/sumi-ja-pii
- Dataset de fine-tuning: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Herramienta jp-pii-detect: https://github.com/baneido/jp-pii-detector
- Documentación de ja.react.dev (fuente de negativos): https://ja.react.dev
- Rails Guides en japonés (fuente de negativos): https://railsguides.jp
