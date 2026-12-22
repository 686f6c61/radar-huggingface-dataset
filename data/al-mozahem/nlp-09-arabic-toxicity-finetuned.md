# AL-mozahem/NLP-09-Arabic-Toxicity-Finetuned

## Resumen

NLP-09-Arabic-Toxicity-Finetuned es un modelo de clasificación de texto en árabe desarrollado por el usuario AL-mozahem como proyecto educativo de investigación. Se trata de un ajuste fino (fine-tuning) del modelo base CAMeL-Lab/bert-base-arabic-camelbert-mix, un transformer BERT de 109 millones de parámetros especializado en árabe, sobre el conjunto de datos IbrahimAmin/egyptian-arabic-hate-speech.

El modelo resuelve la tarea de clasificar texto en árabe egipcio en cinco categorías: Neutral, Offensive, Racism, Religious Discrimination y Sexism. Es relevante como ejemplo de pipeline completo de ajuste fino reproducible, con métricas de evaluación publicadas (exactitud del 94,98 % y F1 macro del 95,19 % sobre un conjunto de test de 1.634 muestras) y exportación a ONNX para inferencia en navegador mediante Transformers.js.

No es un modelo fundacional nuevo, sino un clasificador de dominio específico entrenado sobre un subconjunto de 5.750 muestras de entrenamiento, 785 de validación y 1.634 de test. Su utilidad principal es educativa y de investigación; el propio autor advierte de que no está validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, base) |
| Parametros totales | 109.085.189 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX float32 (416,33 MB) y ONNX q8 (104,75 MB) |
| Idiomas soportados | arabe (ar), con enfasis en arabe egipcio |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Tarea | Clasificacion de texto (5 clases) |
| Modelo base | CAMeL-Lab/bert-base-arabic-camelbert-mix |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura BERT base de CAMeL-Lab (camelbert-mix), un transformer encoder con 109 millones de parametros preentrenado en arabe. Sobre esa base se aplico un ajuste fino supervisado para clasificacion de texto con cinco etiquetas: Neutral, Offensive, Racism, Religious Discrimination y Sexism.

El entrenamiento se realizo sobre el conjunto de datos IbrahimAmin/egyptian-arabic-hate-speech durante 4 epocas, con un split de 5.750 muestras de entrenamiento, 785 de validacion y 1.634 de test. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste fino supervisado estandar. El autor indica que el entrenamiento se hizo sobre un subconjunto del dataset original y que las metricas corresponden a ese subconjunto de evaluacion retenido.

## Capacidades

- Clasificacion de texto en arabe en cinco categorias: Neutral, Offensive, Racism, Religious Discrimination y Sexism.
- Especializacion en arabe egipcio, dialecto predominante en el conjunto de datos de entrenamiento.
- Inferencia en Python mediante `transformers.pipeline('text-classification', ...)`.
- Inferencia en navegador mediante Transformers.js v3 con cuantizacion q8 (`onnx/model_quantized.onnx`).
- Exportacion a ONNX en precision float32 y q8 para despliegue ligero.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso; es exclusivamente un clasificador.

## Casos de uso

- Moderacion de comentarios en plataformas arabofonas: el modelo puede clasificar automaticamente comentarios de usuarios en arabe egipcio en las cinco categorias y priorizar la revision humana de las etiquetas Racism, Religious Discrimination y Sexism.
- Filtrado de contenido en foros y redes sociales: integrado en un pipeline de premoderacion, permite descartar o marcar mensajes ofensivos antes de su publicacion, reduciendo la carga de moderadores humanos.
- Investigacion academica sobre discurso de odio en arabe: el modelo sirve como linea base reproducible para estudios de deteccion de toxicidad en dialecto egipcio, con metricas publicadas y dataset de origen identificado.
- Analisis de corpus para ciencias sociales: clasificacion masiva de conjuntos de textos arabes para cuantificar la prevalencia de las distintas categorias de toxicidad en un corpus dado.
- Demostracion educativa de fine-tuning y despliegue: el modelo ilustra un flujo completo desde un BERT preentrenado hasta la exportacion ONNX y la inferencia en navegador con Transformers.js, adecuado para cursos y talleres de NLP.
- Prototipado de sistemas de alerta temprana: en un entorno de investigacion, puede alimentar un panel que agregue predicciones por categoria y detecte picos de contenido ofensivo en una comunidad concreta.
- Evaluacion comparativa de modelos de toxicidad: al estar basado en camelbert-mix y tener metricas detalladas, sirve como referencia para comparar otros clasificadores arabes en la misma tarea.

## Benchmarks y rendimiento

Resultados de evaluacion en el conjunto de test retenido (1.634 muestras), segun la model card:

| Metrica | Valor |
|---|---|
| eval_loss | 0,25247 |
| eval_accuracy | 0,94982 |
| eval_macro_f1 | 0,95187 |
| eval_weighted_f1 | 0,94969 |
| Epocas | 4,0 |
| Tamano train / validation / test | 5.750 / 785 / 1.634 |
| Tamano ONNX float32 | 416,33 MB |
| Tamano ONNX q8 | 104,75 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las metricas anteriores corresponden exclusivamente a la tarea de clasificacion sobre el dataset de origen.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en float32 para el modelo de 109 millones de parametros, mas el overhead de activaciones; en torno a 0,15-0,2 GB con la version ONNX q8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas son innecesarias para su tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Transformers (Python), Transformers.js v3 en navegador con `dtype:'q8'`, ONNX Runtime, y servidores de inferencia compatibles con modelos BERT (por ejemplo, TGI o vLLM, aunque no estan documentados especificamente para este modelo).
- Latencia y throughput estimados: la evaluacion reporta 907,299 muestras por segundo y 57,192 pasos por segundo en el entorno de evaluacion del autor, con un tiempo total de evaluacion de 1,801 segundos para 1.634 muestras; estas cifras dependen del hardware utilizado, que no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLP-09-Arabic-Toxicity-Finetuned | 109 M | no disponible | Clasificacion de toxicidad en arabe (5 clases) | MIT | Hugging Face, ONNX |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | 109 M | no disponible | Modelo base BERT en arabe | no disponible en la informacion | Hugging Face |
| IbrahimAmin/egyptian-arabic-hate-speech (dataset) | no aplica | no aplica | Dataset de hate speech en arabe egipcio | MIT | Hugging Face |

No se dispone en la informacion proporcionada de otros clasificadores de toxicidad en arabe comparables con metricas publicadas; la comparativa se limita al modelo base y al dataset de origen.

## Limitaciones y advertencias

- Uso educativo y de investigacion: el autor indica explicitamente que el modelo no esta validado para produccion.
- Riesgo de alucinacion y error: las predicciones pueden ser incorrectas o sesgadas; no deben usarse de forma aislada para tomar decisiones de alto impacto ni punitivas.
- Sesgo de dominio y dialecto: la evaluacion solo cubre arabe egipcio y los dominios presentes en el dataset de origen; otros dialectos arabes y dominios textuales no estan establecidos por esta evaluacion.
- Generalizacion limitada: no debe equipararse con un detector universal de discurso de odio; las cinco categorias son especificas del dataset de entrenamiento.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; sin embargo, el dataset de origen tambien es MIT y deben preservarse los creditos y obligaciones correspondientes.
- Tamano de entrenamiento reducido: 5.750 muestras de entrenamiento, lo que limita la cobertura de casos limite.
- No es un modelo fundacional: es un ajuste fino sobre camelbert-mix; no incorpora capacidades generativas ni de razonamiento.
- Advertencia etica: nunca debe usarse para penalizar automaticamente a usuarios; se recomienda supervision humana en cualquier flujo de moderacion real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AL-mozahem/NLP-09-Arabic-Toxicity-Finetuned
- Modelo base: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Dataset de origen: https://huggingface.co/datasets/IbrahimAmin/egyptian-arabic-hate-speech
- Dataset preparado por el autor: https://huggingface.co/datasets/AL-mozahem/NLP-09-Arabic-Toxicity-Data
