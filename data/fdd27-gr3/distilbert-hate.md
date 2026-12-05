# fdd27-gr3/distilbert-hate

## Resumen

distilbert-hate es un clasificador binario de discurso de odio en ingles, desarrollado por el grupo 3 de la asignatura FDD (UDC, curso 2026/2027) como trabajo academico. Se construye mediante fine-tuning con LoRA sobre distilbert-base-uncased, un transformer encoder de 6 capas y 66,9 millones de parametros, y se publica como un modelo fusionado (merged) en la raiz del repositorio, con el adaptador PEFT original en el subdirectorio `adapter/`.

El modelo resuelve una tarea acotada: dada una entrada de texto en ingles, devuelve una etiqueta binaria donde 0 indica ausencia de discurso de odio y 1 indica presencia. El entrenamiento se realizo sobre comentarios de Reddit en ingles, con truncamiento de entradas a 256 tokens. Su relevancia es principalmente didactica y de prototipado: demuestra un flujo completo de fine-tuning parametrizado eficiente (PEFT) sobre un encoder pequeno, con licencia Apache 2.0 y un tamano de repositorio de 0,3 GB que permite desplegarlo en hardware modesto.

No se trata de un modelo generativo ni de proposito general: no soporta tool calling, agentes ni razonamiento multi-paso. Es un clasificador de secuencia con una unica cabeza de clasificacion y un vocabulario y dominio de entrenamiento muy especificos (Reddit en ingles), lo que condiciona fuertemente su generalizacion fuera de ese contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas), fine-tuning con LoRA sobre distilbert-base-uncased |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256 tokens (truncamiento de entradas en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado en la raiz; adaptador PEFT en `adapter/`) |

## Arquitectura y entrenamiento

La base es DistilBERT, una destilacion de BERT con 6 capas de encoder, atencion multi-cabeza y 66,9 millones de parametros, preentrenada en ingles sin distinguir mayusculas (uncased). Sobre ella se aplica un adaptador LoRA con rango r=8, alpha=16 y dropout 0,1 sobre las proyecciones `q_lin` y `v_lin` de la atencion, mientras que la cabeza de clasificacion se entrena por completo. El resultado se fusiona en un unico checkpoint compatible con la libreria transformers.

El entrenamiento usa learning rate 2e-4 con schedule lineal y 6% de warm-up, batch de 16, 6 epocas, weight decay 0,01 y semilla 42. El mejor checkpoint se selecciona por F1 de la clase 1 sobre el split de validacion. El conjunto de datos son comentarios de Reddit en ingles; no se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un clasificador de este tipo). No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion binaria de texto en ingles: etiqueta 0 (no hate speech) frente a 1 (hate speech).
- Inferencia directa mediante el pipeline `text-classification` de transformers con una sola llamada.
- Entradas truncadas a 256 tokens, adecuado para comentarios cortos y medios.
- Distribucion del modelo fusionado y del adaptador LoRA por separado, lo que permite reutilizar el adaptador sobre distilbert-base-uncased.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de comentarios en foros y comunidades tipo Reddit: el modelo clasifica comentarios individuales en ingles con un coste computacional bajo y una latencia muy reducida, adecuado para filtrar en cola antes de la revision humana.
- Pre-filtrado en pipelines de moderacion a gran escala: al ser un encoder de 66,9 millones de parametros, puede procesar lotes grandes por GPU y reducir el volumen que llega a revisores humanos.
- Prototipado academico y docencia: sirve como ejemplo reproducible de fine-tuning con LoRA (r=8, alpha=16) sobre un encoder pequeno, con hiperparametros y metricas de validacion documentados.
- Base para experimentos de PEFT: el adaptador en `adapter/` permite comparar el rendimiento del adaptador frente al modelo fusionado o reentrenarlo sobre otros subconjuntos de datos.
- Senal auxiliar en sistemas de reputacion o scoring de contenido: la probabilidad de la clase 1 puede usarse como caracteristica adicional en un clasificador de mayor nivel, siempre con supervision humana.
- Despliegue en entornos con recursos limitados: con 0,3 GB de repositorio y pesos safetensors, cabe en CPU y en GPU de consumo para tareas de clasificacion por lotes.

## Benchmarks y rendimiento

Metricas de validacion publicadas por el autor en la model card:

| Metrica | Valor |
|---|---|
| Accuracy | 0,899 |
| F1 (macro) | 0,845 |
| F1 clase 1 | 0,754 |
| Precision clase 1 | 0,782 |
| Recall clase 1 | 0,728 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB solo de pesos (66,9 millones de parametros), con overhead adicional de activaciones segun el tamano de lote; en la practica, menos de 1 GB para lotes moderados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090, A100 o H100 son mas que suficientes y permiten lotes grandes.
- Cabe en GPU de consumo y tambien en CPU para inferencia por lotes, dado el reducido tamano del modelo.
- Opciones de despliegue: transformers (pipeline `text-classification`), Text Embeddings Inference (el tag `text-embeddings-inference` esta presente), y exportacion a ONNX no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilbert-hate | 66.955.010 | 256 tokens | Clasificacion binaria de hate speech (ingles) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66.955.010 | 512 tokens | Modelo base preentrenado (enmascarado) | Apache 2.0 | Hugging Face |
| BERT-base-uncased | 109.000.000 (aprox.) | 512 tokens | Modelo base preentrenado | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con comentarios de Reddit en ingles; la tasa de falsos positivos es mucho mayor en texto no ingles, segun advierte el propio autor.
- Riesgo de sesgo de dominio: el modelo puede no generalizar a otros registros (prensa, redes sociales distintas, texto formal) ni a variantes del ingles no representadas en el corpus.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas con alta confianza; las metricas de validacion (F1 clase 1 de 0,754) indican un margen de error considerable.
- Limitacion de contexto: las entradas se truncan a 256 tokens, por lo que se pierde informacion en textos largos.
- Modelo de caracter academico con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa ni de uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso en moderacion automatizada recae en el integrador; se recomienda supervision humana.
- No debe usarse como unico criterio para sanciones o decisiones que afecten a usuarios sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fdd27-gr3/distilbert-hate
- Modelo base: https://huggingface.co/distilbert-base-uncased
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
