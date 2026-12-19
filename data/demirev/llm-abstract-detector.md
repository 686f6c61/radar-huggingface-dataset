# demirev/llm-abstract-detector

## Resumen

El modelo `demirev/llm-abstract-detector` es un clasificador binario basado en un encoder BERT que estima la probabilidad de que un resumen (abstract) de un articulo cientifico haya sido escrito o editado con ayuda de un modelo de lenguaje grande (LLM). Lo desarrolla el investigador Demirev como parte del trabajo *Is AI Reviving the Renaissance Man? LLM Adoption and Scientific Novelty in 22 Million Abstracts* (2026), y se distribuye bajo licencia Apache 2.0 en Hugging Face.

Parte de `allenai/specter2_base`, un encoder especializado en texto cientifico, y anade una capa lineal sobre el embedding `[CLS]` cuya salida pasa por una sigmoide para producir un score entre 0 y 1. El modelo tiene aproximadamente 110 millones de parametros, una ventana de 512 tokens y esta entrenado exclusivamente en ingles. Su proposito no es detectar LLM en textos generales, sino medir de forma agregada la proporcion de abstracts asistidos por IA en grandes corpus cientificos, con tasas de error conocidas y corregibles.

Su relevancia actual radica en que ofrece un instrumento cuantitativo para estudiar la adopcion de IA generativa en la literatura cientifica a escala de millones de articulos, con evaluacion desagregada por cuartil de revista (Q4 a revistas top) y por generador o editor de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base: allenai/specter2_base) + capa lineal de clasificacion sobre `[CLS]` |
| Parametros totales | 109.918.464 (~110 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrada truncada a 512) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (encoder en el repo principal y cabecera en `head.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de tipo base, inicializado desde `allenai/specter2_base`, al que se le anade una capa lineal de dimension `hidden_size` a 1. La inferencia consiste en tokenizar el abstract (truncado a 512 tokens), obtener el embedding `[CLS]` y aplicar la sigmoide sobre la salida de la capa lineal. El autor recomienda una funcion de normalizacion previa del texto (eliminar etiquetas HTML, markdown, enlaces, saltos de linea y espacios redundantes).

El entrenamiento se realizo sobre 40.559 abstracts humanos publicados antes del 1 de noviembre de 2022 en revistas de Dimensions, muestreados por 34 campos de evaluacion y complementados con hasta 100 abstracts de revistas Q1 y hasta 100 de una lista de revistas top. A esos abstracts humanos se les anadieron 114.799 abstracts generados por LLM mediante dos procedimientos: reescritura desde un resumen en vinetas producido por GPT-5-mini (20 modelos generadores) y edicion directa del abstract humano para mejorar claridad y fluidez (11 modelos editores). La particion es 80/20 (123.407 entrenamiento y 31.951 test), manteniendo el abstract humano y todas sus versiones LLM en el mismo lado.

Se ajustaron todos los pesos de SPECTER2 durante 3 epocas, con learning rate 2e-5, batch size 16, semilla 42 y perdida de entropia cruzada binaria bajo Group-DRO online sobre cinco niveles de revista (Q4, Q3, Q2, Q1 y revistas top), con paso de grupo 0,1. Al final del entrenamiento el grupo de revistas top tenia un peso de 0,96, lo que prioriza el rendimiento en el nivel mas dificil.

## Capacidades

- Clasificacion binaria de texto cientifico: devuelve un score continuo entre 0 y 1 que indica la probabilidad de que el abstract haya sido escrito o editado con asistencia de LLM.
- Deteccion de abstracts generados desde cero a partir de un resumen de hechos (procedimiento de escritura).
- Deteccion de abstracts humanos editados para mejorar claridad y fluidez (procedimiento de edicion).
- Evaluacion desagregada por nivel de revista (Q4, Q3, Q2, Q1 y top), con tasas de error conocidas por nivel.
- Procesamiento por lotes de abstracts en ingles, con truncado a 512 tokens.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No es un modelo generativo: solo produce una puntuacion de clasificacion.

## Casos de uso

- Medicion de la adopcion de LLM en corpus cientificos: aplicar el detector a millones de abstracts de bases como Dimensions y calcular la proporcion de abstracts asistidos por IA por campo, cuartil de revista o periodo, aplicando la correccion por tasas de error documentadas en el paper.
- Estudios de ciencia de la ciencia: combinar el score del detector con metricas de novedad cientifica para analizar si la adopcion de LLM se asocia con cambios en la novedad de los articulos publicados.
- Auditoria editorial agregada: estimar la prevalencia de abstracts asistidos por IA en revistas o areas concretas para informar politicas editoriales, siempre a nivel de corpus y no de autores individuales.
- Filtrado y curaduria de datasets: marcar abstracts con score superior a 0,99 para revisar manualmente o excluir de conjuntos de datos de investigacion que requieran texto estrictamente humano.
- Investigacion metodologica sobre deteccion de texto generado: usar el modelo y sus tasas de error publicadas como referencia para comparar otros detectores en el dominio cientifico.
- Monitorizacion longitudinal: procesar series temporales de abstracts por revista para detectar cambios en la proporcion de texto asistido por IA a lo largo del tiempo.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (31.951 abstracts), con FPR y FNR al umbral 0,99:

| Subconjunto | N | AUROC | FPR (%) | FNR (%) |
|---|---:|---:|---:|---:|
| Todos los abstracts | 31.951 | 0,972 | 0,6 | 31,1 |
| Revistas Q4 | 2.009 | 0,969 | 1,0 | 34,7 |
| Revistas Q3 | 2.550 | 0,980 | 0,1 | 28,3 |
| Revistas Q2 | 6.139 | 0,976 | 0,5 | 29,9 |
| Revistas Q1 | 14.918 | 0,979 | 0,4 | 26,4 |
| Revistas top | 6.335 | 0,916 | 2,6 | 40,8 |

Rendimiento por modelo generador (cada uno comparado con los 8.113 abstracts humanos del test, FPR constante del 0,6%):

| Modelo | Procedimiento | N | AUROC | FNR (%) |
|---|---|---:|---:|---:|
| GPT-4o | escrito | 1.652 | 0,994 | 12,3 |
| GPT-4o-mini | escrito | 2.663 | 0,994 | 10,5 |
| GPT-5 | escrito | 1.400 | 0,982 | 27,6 |

El resto de filas por modelo no estaba completo en la informacion disponible. Al umbral por defecto de 0,5, el FPR es del 28,4%, el FNR del 2,2% y el F1 de 0,943. El umbral recomendado para marcar abstracts es 0,99.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en fp32 para un modelo de ~110 M de parametros, mas el overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU sin problema para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: `transformers` con PyTorch (el codigo de la model card carga el encoder con `AutoModel` y la cabecera desde `head.safetensors`); tambien es compatible con ONNX o TensorRT si se exporta, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| demirev/llm-abstract-detector | ~110 M | 512 tokens | Deteccion de LLM en abstracts cientificos | Apache 2.0 | Hugging Face |
| allenai/specter2_base | ~110 M | 512 tokens | Embeddings de texto cientifico (no detector) | Apache 2.0 | Hugging Face |
| Detectores genericos de texto IA (p. ej. clasificadores RoBERTa) | ~125 M | 512 tokens | Deteccion de texto generado en dominios generales | Variable | Variable |

No se dispone de datos comparativos de rendimiento frente a otros detectores en la informacion proporcionada. La diferencia clave frente a SPECTER2 base es que este ultimo produce embeddings para similitud y recuperacion, mientras que el detector anade una cabecera de clasificacion entrenada especificamente para distinguir abstracts humanos de abstracts asistidos por LLM.

## Limitaciones y advertencias

- Un score individual no es evidencia fiable de que un abstract concreto haya sido escrito con un LLM; el modelo esta disenado para medicion agregada de corpus, no para juzgar autores o envios individuales.
- El FNR al umbral recomendado (0,99) es alto (31,1% en el conjunto global y hasta 40,8% en revistas top), por lo que muchos abstracts asistidos por IA no se detectan.
- Al umbral por defecto de 0,5 el FPR es del 28,4%, lo que produce una tasa elevada de falsos positivos.
- El rendimiento es peor en revistas top (AUROC 0,916) que en revistas Q1-Q3 (AUROC 0,976-0,980).
- Entrenado exclusivamente con abstracts en ingles de revistas indexadas en Dimensions anteriores a noviembre de 2022; puede degradarse en otros idiomas, dominios o estilos de escritura.
- La deteccion se apoya en diferencias estilisticas; abstracts LLM muy editados o generados por modelos no representados en el entrenamiento pueden escapar al detector.
- La entrada se trunca a 512 tokens, por lo que abstracts mas largos pierden informacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso previsto del autor es la investigacion agregada; el uso para acusar a personas o rechazar envios no esta respaldado por la validacion del modelo.
- Requiere aplicar la funcion de normalizacion de texto documentada para reproducir el comportamiento de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/demirev/llm-abstract-detector
- Modelo base SPECTER2: https://huggingface.co/allenai/specter2_base
- Paper (SSRN): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7682051
- DOI del paper: https://doi.org/10.2139/ssrn.7682051
- Dimensions: https://www.dimensions.ai/
