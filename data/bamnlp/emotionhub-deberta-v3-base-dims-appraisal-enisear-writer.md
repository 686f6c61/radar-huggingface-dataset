# bamnlp/emotionhub-deberta-v3-base-dims-appraisal-enisear-writer

## Resumen

El modelo `emotionhub-deberta-v3-base-dims-appraisal-enisear-writer` es un clasificador de texto especializado en el análisis emocional y la evaluacion cognitiva (appraisal) de textos en ingles. Lo desarrolla el grupo bamnlp y se distribuye a traves de Hugging Face bajo licencia CC BY 4.0. Se construye mediante fine-tuning del modelo base `microsoft/deberta-v3-base`, un transformer encoder de tipo DeBERTa-v2 con 184 millones de parametros, sobre el corpus Appraisal-enISEAR en su variante writer.

El modelo resuelve un problema concreto: no solo detecta categorias emocionales basicas (ira, asco, miedo, alegria, tristeza, verguenza/culpa), sino que tambien estima siete dimensiones de appraisal segun el esquema Smith-Ellsworth (atencion, certeza, esfuerzo, agradabilidad, responsabilidad, control y circunstancia). Esta doble salida lo hace util para investigacion en psicologia computacional y para sistemas que necesitan comprender no solo que emocion se expresa, sino como el autor evalua cognitivamente la situacion.

Es relevante porque los modelos de emociones habituales se limitan a la clasificacion categorica, mientras que este anade la capa de appraisal, un marco teorico consolidado en psicologia. El modelo esta entrenado sobre un unico corpus y esta pensado para texto en ingles; su ventana de contexto practica es de 256 tokens segun el ejemplo de uso de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2), base microsoft/deberta-v3-base |
| Parametros totales | 184.426.758 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (segun ejemplo de uso; limite nativo del modelo base no especificado en la card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, heads.pt (cabezas auxiliares), card.json (configuracion) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer de la familia DeBERTa-v2 con atencion desenredada y embeddings de posicion relativos. Sobre la representacion del primer token (last hidden state) se anaden cabezas auxiliares especificas por tarea, cada una compuesta por una capa Dropout(0.1), una capa lineal del tamano oculto, una activacion Tanh, otro Dropout(0.1) y una capa lineal final con una salida por dimension. Las cabezas se guardan aparte en `heads.pt` y se cargan dinamicamente segun la configuracion de `card.json`.

El entrenamiento se realizo sobre el corpus Appraisal-enISEAR (variante writer), descrito en Hofmann, Troiano, Sassenberg y Klinger (2020), "Appraisal Theories for Emotion Classification in Text" (COLING). La semilla de entrenamiento indicada es 13. Las salidas de emociones se obtienen aplicando sigmoide sobre los logits y umbrales definidos en `card.json`; las dimensiones de appraisal se mapean desde la escala original 0-3 a un rango 0-1. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un clasificador de este tipo).

## Capacidades

- Clasificacion multi-etiqueta de emociones: ira, asco, miedo, alegria, tristeza y verguenza/culpa, con umbrales configurables en `card.json`.
- Estimacion de siete dimensiones de appraisal (esquema Smith-Ellsworth): atencion, certeza, esfuerzo, agradabilidad, responsabilidad, control y circunstancia, en rango 0-1.
- Analisis de texto en ingles a nivel de oracion o fragmento corto (hasta 256 tokens).
- Salida interpretable y continua (probabilidades y puntuaciones), adecuada para analisis psicologico y estudios de validacion.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para agentes.
- No dispone de capacidades de vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en psicologia computacional: el modelo permite medir dimensiones de appraisal sobre corpus de textos en ingles, facilitando replicar o extender estudios basados en la teoria Smith-Ellsworth sin anotacion manual.
- Analisis de testimonios y encuestas abiertas: procesar respuestas de usuarios para detectar no solo la emocion expresada sino tambien como evaluan la situacion (control, responsabilidad, certeza), util en estudios de experiencia de cliente.
- Moderacion de contenido sensible: detectar tristeza, miedo o verguenza/culpa en textos de foros o redes para priorizar revision humana, usando los umbrales configurables de `card.json`.
- Investigacion en salud mental (con supervision clinica): analizar diarios personales o narrativas de pacientes para identificar patrones de appraisal asociados a ansiedad o culpa, siempre como herramienta auxiliar y no diagnostica.
- Analisis de narrativas y literatura: estudiar como autores construyen la evaluacion emocional de personajes o situaciones en textos en ingles, gracias a las puntuaciones continuas de las siete dimensiones.
- Etiquetado asistido de datasets emocionales: pre-anotar corpus con categorias y dimensiones de appraisal para acelerar la creacion de datasets supervisados, reduciendo el esfuerzo de anotacion manual.
- Sistemas de recomendacion de contenido sensible al estado emocional: ajustar respuestas o sugerencias segun la appraisal detectada (por ejemplo, mayor atencion o menor control percibido) en plataformas de bienestar digital.

## Benchmarks y rendimiento

La model card reporta un unico dato de validacion agregado:

| Metrica | Valor |
|---|---|
| Esquema smith-ellsworth-7 (Pearson r para dimensiones valoradas, macro-F1 para binarias) | 0.767 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB solo para pesos (184 M de parametros), mas activaciones y cabezas auxiliares; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problema.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers (con el codigo de la model card), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles; no se mencionan pesos GGUF ni soporte directo en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un encoder base, se espera baja latencia en GPU para lotes moderados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-appraisal-enisear-writer | 184 M | 256 tokens (uso) | Emociones + appraisal | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens (nativo) | Modelo base generico | MIT | Hugging Face |
| Modelos de emociones tipo GoEmotions (RoBERTa) | ~125 M | 512 tokens | Clasificacion emocional categorica | variable | Hugging Face |

La comparativa con modelos especificos de appraisal no esta disponible en la informacion proporcionada. Frente al modelo base, este anade las cabezas de emociones y appraisal; frente a clasificadores categoricos como los basados en GoEmotions, incorpora las siete dimensiones de appraisal, aunque con menor cobertura de categorias emocionales.

## Limitaciones y advertencias

- Entrenado sobre un unico corpus (Appraisal-enISEAR, variante writer), lo que limita la generalizacion a otros dominios o generos textuales.
- Solo soporta ingles; no se han validado otros idiomas.
- Ventana de contexto practica de 256 tokens segun el ejemplo de uso; textos mas largos requieren truncado y pueden perder informacion.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de calibracion: las puntuaciones de appraisal son estimaciones y pueden desviarse en textos atipicos.
- Posibles sesgos heredados del corpus de entrenamiento (textos en ingles, contexto cultural especifico) y del modelo base.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar los papers del corpus de entrenamiento segun indica la model card.
- No es una herramienta clinica ni diagnostica; su uso en salud mental debe ser auxiliar y supervisado.
- Requiere cargar manualmente `heads.pt` y `card.json` ademas del modelo, lo que complica el despliegue estandar en pipelines que solo esperan safetensors.
- El numero de descargas (15) y likes (0) sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-appraisal-enisear-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus (Hofmann et al., 2020, COLING): https://aclanthology.org/2020.coling-main.11/
- Datasets unificados emotionanalysis.de: https://www.emotionanalysis.de/datasets/#appraisal-enisear@writer
