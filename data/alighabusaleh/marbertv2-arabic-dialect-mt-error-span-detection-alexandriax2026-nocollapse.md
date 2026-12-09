# alighabusaleh/marbertv2-arabic-dialect-mt-error-span-detection-alexandriax2026-nocollapse

## Resumen

El modelo `marbertv2-arabic-dialect-mt-error-span-detection-alexandriax2026-nocollapse` es un clasificador de tokens basado en MARBERTv2, desarrollado por Ali Ghabusaleh (TTLab), que detecta y clasifica errores a nivel de caracter en traducciones automaticas del ingles a dialectos arabes. Resuelve un problema concreto de control de calidad en traduccion automatica: identificar que fragmentos de la salida en dialecto arabe son erroneos y asignarles una categoria MQM/LQM (graphetics, morphosyntax, orthography, pragmatics, semantics, sociolinguistics). Es la version revisada del sistema presentado en AlexandriaX-2026 Subtask 3, que entrena las seis categorias originales sin colapsar las raras, elevando la puntuacion oficial de 40,91 a 42,00.

El modelo parte del backbone `UBC-NLP/MARBERTv2`, un BERT adaptado a dialectos arabes, y anade una cabeza lineal de clasificacion de tokens. Con 162 millones de parametros y una longitud maxima de 192 subtokens, esta disenado para una tarea de anotacion fina sobre la salida MT, no sobre el par bilingue completo. Su relevancia actual radica en que aborda la evaluacion automatica de traduccion a dialectos arabes, un area con pocos recursos y donde los estimadores de calidad genericos rinden peor.

La ficha describe un modelo de nicho, orientado a investigacion en evaluacion de MT y a pipelines de control de calidad, con licencia CC-BY-4.0 y disponibilidad publica en Hugging Face y GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) para token classification, backbone MARBERTv2 con cabeza lineal |
| Parametros totales | 162.256.135 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 subtokens (las salidas mas largas se truncan) |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | ar (dialectos egipcio, mauritano, marroqui, palestino y emirati), en (solo como direccion de traduccion de referencia) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un `BertForTokenClassification` estandar construido sobre `UBC-NLP/MARBERTv2`, afinado de extremo a extremo con una cabeza lineal y dropout de 0,1. La entrada es unicamente la salida de traduccion en arabe dialectal (el texto fuente en ingles no se usa como entrada). La cabeza predice la etiqueta `O` mas las seis categorias LQM originales sin remapeo de etiquetas, lo que constituye la diferencia clave respecto al checkpoint de envio oficial, que colapsaba las categorias raras.

El entrenamiento usa el conjunto completo de AlexandriaX Subtask 3 (1.125 frases de entrenamiento, 138 de desarrollo), con perdida focal (gamma = 2, peso alpha = 0,3 para la clase `O`), optimizador AdamW con lr 2e-5, batch 16, 12 epocas, grad-clip 1,0 y semilla 42. La decodificacion de spans aplica umbrales por direccion dialectal (tau entre 0,2 y 0,325), fusiona tokens contiguos de la misma categoria, mapea a offsets de caracter, recorta espacios y puntuacion y descarta spans de menos de 2 caracteres. Para direcciones no vistas, el decodificador usa tau = 0,4. Los umbrales se ajustaron con predicciones out-of-fold de 5 folds sobre una rejilla de 0,20 a 0,70 en pasos de 0,025.

## Capacidades

- Deteccion de spans de error a nivel de caracter en traducciones automaticas al arabe dialectal.
- Clasificacion de cada span en seis categorias LQM/MQM: graphetics, morphosyntax, orthography_writing_conventions, pragmatics, semantics y sociolinguistics.
- Soporte de cinco direcciones dialectales: ENG_EGY, ENG_MAU, ENG_MOR, ENG_PAL y ENG_UAE.
- Salida en formato Codabench `LQM_prediction_tagged_errors` mediante el script `inference.py` incluido en el repo.
- Acceso a probabilidades por token cargando el checkpoint como `BertForTokenClassification` estandar.
- Procesamiento por lotes de ficheros JSONL con identificador, direccion, fuente y prediccion.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Control de calidad en pipelines de traduccion automatica ingles-dialecto arabe: el modelo marca que fragmentos de la salida MT son erroneos y de que tipo, permitiendo filtrar o priorizar revision humana antes de publicar contenido.
- Evaluacion automatica de sistemas MT en investigacion: integrado en un harness de evaluacion, sustituye o complementa metricas de solapamiento con un juicio categorizado de errores, usando la salida JSONL compatible con Codabench.
- Revision asistida por traductores: los spans detectados y su categoria sirven como guia para que un revisor humano se centre en los fragmentos problematicos en lugar de releer toda la traduccion.
- Analisis de errores por dialecto: al tener umbrales especificos por direccion, permite comparar que tipos de error predominan en egipcio, marroqui, palestino, mauritano o emirati, informando decisiones de entrenamiento de sistemas MT.
- Monitorizacion de deriva en produccion: ejecutando el tagger sobre muestras periodicas de traducciones se pueden detectar cambios en la distribucion de errores tras actualizar un motor MT.
- Investigacion en estimacion de calidad (QE): el modelo sirve como componente de referencia para estudiar la relacion entre spans superficiales y juicios MQM, y para ablaciones sobre colapso de categorias raras.
- Generacion de datos de anotacion debil: los spans predichos pueden preanotar corpus para entrenamiento de modelos de QE de mayor tamano, reduciendo coste de anotacion manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index). La metrica Overall es (span F1 + category F1) / 2, en porcentaje, con promedios macro sobre direcciones en el caso oficial.

| Split | Overall | Notas |
|---|---:|---|
| Test oficial, ejecucion original de esta configuracion (paper) | 42,00 | puntuado por los organizadores tras el periodo de evaluacion |
| Dev (138 frases, scorer proxy del autor) | 38,5 | overlap F1 48,1; category micro-F1 28,9 |

El checkpoint de envio oficial (puesto 3, 40,91) esta publicado por separado. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 162 millones de parametros; en la practica cabe en cualquier GPU consumer con 4 GB o mas, e incluso en CPU para lotes pequenos.
- GPU recomendadas: cualquier GPU moderna es suficiente; para procesamiento por lotes a gran escala se recomienda T4, L4, A10 o superiores; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y equivalentes, con margen amplio.
- Opciones de despliegue: transformers (carga estandar `AutoModelForTokenClassification`), ONNX Runtime (el repo incluye pesos ONNX), y el script `inference.py` para decodificacion de spans; compatible con endpoints de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a token classification de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano y longitud maxima de 192 tokens, se espera latencia de milisegundos por frase en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MARBERTv2 surface tagger, no-collapse) | 162 M | 192 subtokens | Deteccion y clasificacion de spans de error MT arabe dialectal | CC-BY-4.0 | Hugging Face, GitHub |
| Checkpoint de envio oficial AlexandriaX-2026 (mismo autor) | 162 M | 192 subtokens | Igual, con categorias raras colapsadas | CC-BY-4.0 | Hugging Face |
| MARBERTv2 base (`UBC-NLP/MARBERTv2`) | ~162 M | 512 tokens (BERT estandar) | Representaciones de dialectos arabes; requiere fine-tuning para esta tarea | no disponible en la informacion | Hugging Face |

No se dispone en la informacion proporcionada de otros sistemas comparables de deteccion de spans de error MT para dialectos arabes con los que contrastar parametros y rendimiento.

## Limitaciones y advertencias

- Solo procesa la salida en arabe dialectal; el texto fuente en ingles no se usa como entrada, por lo que no puede detectar errores de fidelidad que requieran comparar con el original.
- Longitud maxima de 192 subtokens: las traducciones mas largas se truncan y los errores en la parte truncada no se detectan.
- Rendimiento modesto: Overall de 42,00 en test oficial y 38,5 en dev; la F1 de categoria en dev es 28,9, lo que indica dificultad para asignar correctamente categorias finas.
- Sesgos conocidos: no documentados en la model card; al entrenarse solo con 1.125 frases de cinco dialectos, la cobertura de variedades y dominios es limitada.
- Riesgo de alucinacion: bajo en el sentido generativo (es un clasificador, no genera texto), pero puede producir falsos positivos y falsos negativos en la deteccion de spans.
- Direcciones no vistas: el decodificador usa un umbral generico de 0,4 sin calibracion especifica, lo que puede degradar la precision.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar los terminos de los datos de entrenamiento (AlexandriaX) y del backbone MARBERTv2 para produccion.
- Uso previsto acotado a investigacion y evaluacion de MT; no esta disenado como corrector ortografico ni como generador de traducciones.
- El scorer proxy de dev no es directamente comparable con la metrica oficial de Codabench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alighabusaleh/marbertv2-arabic-dialect-mt-error-span-detection-alexandriax2026-nocollapse
- Checkpoint de envio oficial: https://huggingface.co/alighabusaleh/marbertv2-arabic-dialect-mt-error-span-detection-alexandriax2026
- Codigo: https://github.com/aliabusaleh/arabic-dialectal-mt-error-span-detection
- Dataset: https://huggingface.co/datasets/UBC-NLP/AlexandriaX_Subtask_3
- Demo: https://huggingface.co/spaces/alighabusaleh/dialectal-arabic-demos
- Modelo base: https://huggingface.co/UBC-NLP/MARBERTv2
- AlexandriaX-2026: https://alexandriax.dlnlp.ai/
- Paper referenciado: arXiv:2609.29633 (Abusaleh, Verma & Mehler, ArabicNLP 2026)
