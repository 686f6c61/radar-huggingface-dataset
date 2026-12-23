# elajeff/greek-pii-redactor-ner

## Resumen

`greek-pii-redactor-ner` es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de nombres de persona en texto en griego moderno. Lo desarrolla el usuario de Hugging Face elajeff como componente principal del proyecto open source [greek-pii-redactor](https://github.com/elajeff/greek-pii-redactor), una herramienta que sustituye nombres e identificadores por marcadores de posición antes de enviar un texto a un LLM y los restaura en la respuesta. El modelo se construye mediante fine-tuning de `FacebookAI/xlm-roberta-large` y clasifica tokens en tres etiquetas: `O`, `B-PERSON` e `I-PERSON`.

Con 558,8 millones de parámetros y un tamaño de repositorio de 5,6 GB, el modelo está pensado para su uso en pipelines de anonimización previos a la inferencia con modelos de lenguaje, un caso de uso cada vez más relevante por las obligaciones de privacidad (RGPD) al procesar documentos con datos personales. Su relevancia actual radica en que cubre un idioma históricamente poco atendido por las herramientas NER comerciales y lo hace con una licencia permisiva (MIT) y métricas publicadas frente a alternativas como Presidio + spaCy para griego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large), token classification |
| Parametros totales | 558.843.907 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (el pipeline lee textos largos en ventanas de 512 tokens) |
| Tipos de cuantizacion | no disponible en el repo principal; existe una copia ONNX de 8 bits de 561 MB |
| Idiomas soportados | Griego (`el`); pruebas sintéticas en inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (repo principal); ONNX (repo separado `elajeff/greek-pii-redactor-ner-onnx`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/xlm-roberta-large` para clasificación de tokens con tres etiquetas (`O`, `B-PERSON`, `I-PERSON`). Se entrenó con el script `train/train_tagger.py` del repositorio, con acumulación de gradiente 4, learning rate 1e-5, `caps-share` de 0,25 y semilla 3, durante 15 épocas, conservando la época 13 (mejor F1 medio en las validaciones de WikiANN y elNER).

Los datos de entrenamiento combinan tres fuentes: el split de entrenamiento de WikiANN `el` (20.000 frases), el split de entrenamiento de elNER4 de [nmpartzio/elNER](https://github.com/nmpartzio/elNER) (17.132 frases de noticias griegas) y 2.000 frases sintéticas en griego e inglés generadas con `eval/make_synthetic.py` (semilla 11). Como técnica de aumento de datos, en cada época se pasa a minúsculas una cuarta parte aleatoria de las frases y otra cuarta parte se escribe en mayúsculas sin acentos, manteniendo las etiquetas. El autor entrenó tres semillas de xlm-roberta-base y tres de xlm-roberta-large, además de tres semillas de large con la cuarta parte en mayúsculas, y seleccionó el modelo final por validación, no por los conjuntos de test.

## Capacidades

- Detección de nombres de persona en griego moderno con etiquetado BIO (`O`, `B-PERSON`, `I-PERSON`).
- Procesamiento de textos largos mediante ventanas de 512 tokens y ensanchado de nombres parcialmente marcados a la palabra completa.
- Funcionamiento sobre texto en minúsculas, en mayúsculas sin acentos y con erratas o caracteres latinos visualmente similares (aunque con mayor tasa de fuga en esos casos).
- Integración con `transformers` como `AutoModelForTokenClassification` y con la librería `greek_pii_redactor` mediante `load_tagger`.
- Capacidad multilingüe limitada: solo hay pruebas sintéticas en inglés, no hay validación real fuera del griego.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo puramente de clasificación de tokens.

## Casos de uso

- Anonimización previa a LLM: el modelo detecta nombres en un documento griego y el pipeline `greek-pii-redactor` los sustituye por marcadores antes de enviar el texto a un modelo de lenguaje, restaurándolos en la respuesta. Es el caso de uso principal para el que se diseñó.
- Cumplimiento del RGPD en atención al cliente: permite procesar correos o transcripciones en griego sin exponer nombres de clientes a servicios externos de inferencia.
- Procesamiento de documentos públicos griegos: el autor lo evaluó sobre 50 decisiones gubernamentales de Diavgeia, donde detectó correctamente 311 de 342 nombres, lo que lo hace apto para redacción de expedientes administrativos.
- Preprocesado de datasets para investigación: útil para limpiar corpus de noticias griegas (elNER, WikiANN) antes de publicarlos o compartirlos.
- Enmascarado en pipelines de búsqueda y recuperación (RAG): permite indexar documentos griegos con nombres anonimizados y rehidratarlos solo en la capa de presentación al usuario autorizado.
- Moderación y revisión de contenido: detección de nombres de personas en foros o comentarios griegos para aplicar políticas de privacidad antes de almacenar o mostrar.
- Integración en flujos de OCR de formularios: al ser un modelo de token classification, puede aplicarse sobre texto extraído de formularios griegos para localizar campos de nombre.

## Benchmarks y rendimiento

Precisión y recall de span exacto, evaluados con `greek-pii-redactor` 0.4.0 (ventanas de 512 tokens y ensanchado de nombres parciales):

| Conjunto de test | Este modelo (P / R) | Presidio + spaCy el (P / R) |
| --- | --- | --- |
| WikiANN `el` test, 2000 frases, 894 nombres | 0.913 / 0.931 | 0.639 / 0.649 |
| elNER4 test, 2000 frases, 1012 nombres | 0.955 / 0.964 | 0.875 / 0.846 |
| Universal NER Greek, 2521 frases, 509 nombres | 0.917 / 0.917 | 0.738 / 0.731 |
| Universal NER en minúsculas | 0.897 / 0.912 | 0.548 / 0.291 |

En 50 decisiones gubernamentales griegas de Diavgeia etiquetadas a mano (342 nombres), el modelo oculta todos los caracteres de 311 nombres y 34 palabras que no son nombres; Presidio oculta 163 nombres y 111 palabras no-nombre; `qwen3:4b-instruct` oculta 216 nombres y 9 palabras no-nombre. En los 530 nombres de test de WikiANN cuyo texto no aparece en entrenamiento, el recall es 0.917. Los comandos y el resto de cifras están en `docs/evaluation.md` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,1-1,3 GB para los pesos, más overhead de activaciones; en la práctica cabe en GPUs consumer de 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). El modelo es pequeño y no requiere GPUs de centro de datos.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más; también en CPU, aunque lento.
- Opciones de despliegue: `transformers` (`AutoModelForTokenClassification`), la librería `greek_pii_redactor` con `load_tagger`, y la copia ONNX de 8 bits (`elajeff/greek-pii-redactor-ner-onnx`, 561 MB) para CPU sin PyTorch.
- Latencia y throughput: en CPU, el autor reporta 191 s para las 2000 frases de test de WikiANN frente a 74 s de la versión anterior; la copia ONNX 8 bits fue unas 6 veces más rápida que PyTorch en esa misma CPU. No hay cifras publicadas de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| `elajeff/greek-pii-redactor-ner` (este) | 558,8 M | 512 tokens por ventana | NER de nombres en griego | MIT | Hugging Face + ONNX 8 bits |
| `elajeff/greek-pii-redactor-ner` revision `cb9d773` (xlm-roberta-base) | ~278 M (1,1 GB) | 512 tokens por ventana | NER de nombres en griego | MIT | Hugging Face (revisión antigua) |
| Presidio + spaCy `el` | no disponible | no disponible | NER genérico + reglas | MIT (Presidio) / MIT (spaCy) | Librerías Python |
| `qwen3:4b-instruct` (como NER zero-shot) | 4 B | no disponible | LLM generalista | no disponible | Ollama / Hugging Face |

La versión anterior basada en xlm-roberta-base obtiene recall 0.733 frente a 0.917 en Universal NER, por lo que el salto a large justifica el mayor tamaño. Presidio + spaCy queda por debajo en todos los conjuntos evaluados. `qwen3:4b-instruct` se usó como referencia en el conjunto de Diavgeia y detectó menos nombres (216 frente a 311).

## Limitaciones y advertencias

- Los nombres escritos en mayúsculas sin acentos siguen filtrándose más que los escritos de forma normal: en una copia de Universal NER en mayúsculas, 53 de 509 nombres se filtran parcial o totalmente, frente a 32 en texto normal.
- El modelo etiqueta a veces palabras comunes como nombres, especialmente en formularios (por ejemplo, ΤΑΜΙΑΣ, "cajero").
- Solo detecta nombres de persona; no encuentra direcciones ni otros datos personales.
- Las pruebas en inglés son únicamente sintéticas; no hay validación en corpus reales en inglés.
- La licencia de WikiANN figura como desconocida y sus etiquetas son generadas automáticamente a partir de Wikipedia; el repositorio de elNER no declara licencia. El autor aplica MIT porque es la licencia del modelo base, pero advierte de que no puede garantizar las implicaciones de las licencias de los datos de entrenamiento.
- El entrenamiento en GPU no es exactamente reproducible: reejecutarlo produce un modelo ligeramente distinto.
- Los resultados de test no son completamente ciegos: el autor reconoce que los resultados previos en test orientaron algunas decisiones de entrenamiento (entrenar con elNER, pasar a minúsculas o mayúsculas parte de las frases).
- No es un modelo de propósito general: no genera texto, no razona y no soporta tool calling; su única salida es la secuencia de etiquetas BIO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elajeff/greek-pii-redactor-ner
- Copia ONNX 8 bits: https://huggingface.co/elajeff/greek-pii-redactor-ner-onnx
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/elajeff/greek-pii-redactor
- Repositorio del proyecto: https://github.com/elajeff/greek-pii-redactor
- Repositorio elNER (datos de entrenamiento): https://github.com/nmpartzio/elNER
- Dataset WikiANN: https://huggingface.co/datasets/unimelb-nlp/wikiann
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Documentación de evaluación (referenciada en la model card): `docs/evaluation.md` dentro del repositorio del proyecto
