# dcol91869/clauselens-distilroberta-base

## Resumen

clauselens-distilroberta-base es un clasificador multi-etiqueta de clausulas contractuales desarrollado por el usuario dcol91869 (proyecto clauselens) y publicado en Hugging Face. Se construye sobre el checkpoint distilroberta-base de 82,1 millones de parametros y se ha afinado para etiquetar fragmentos de contrato con 37 tipos de clausula del dataset CUAD (por ejemplo, Change Of Control, Uncapped Liability, Most Favored Nation, Non-Compete o Anti-Assignment).

El modelo resuelve una tarea de triaje en revision de contratos: dada una clausula o fragmento de contrato, devuelve las etiquetas mas probables para orientar al revisor hacia las secciones que probablemente requieran atencion. Se entrena exclusivamente sobre CUAD v1 (510 contratos comerciales estadounidenses procedentes de EDGAR, licencia CC BY 4.0), con los 102 contratos de test oficiales reservados para evaluacion y un 10 % de los restantes para validacion.

Su relevancia actual es mas metodologica que de rendimiento: es un punto de referencia reproducible y ligero (repo de 0,3 GB, entrenado solo en CPU durante 3 epocas sobre 26.168 fragmentos con un maximo de 256 tokens) que el propio autor presenta como referencia y no como modelo de produccion, ya que no supera a una linea base TF-IDF en las metricas principales. Su licencia CC BY 4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa destilado, distilroberta-base) |
| Parametros totales | 82.146.853 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16; sin versiones GGUF publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification (multi-label) |
| Dataset de entrenamiento | theatticusproject/cuad (CUAD v1) |
| Modelo base | distilbert/distilroberta-base |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en distilroberta-base, el checkpoint destilado de RoBERTa con 82,1 millones de parametros. Sobre ese backbone se anade una cabeza de clasificacion multi-etiqueta que predice la presencia de 37 tipos de clausula CUAD para cada fragmento de entrada. El pipeline de datos segmenta los contratos en fragmentos de tamano de clausula mediante `clauselens.data.segment`, y la inferencia espera esos mismos fragmentos como entrada.

El entrenamiento se realizo unicamente en CPU, durante 3 epocas, sobre 26.168 fragmentos con una longitud maxima de 256 tokens. Los fragmentos positivos se mantuvieron todos y los negativos se submuestrearon en una proporcion 3:1 solo durante el entrenamiento. Los 102 contratos de test oficiales de CUAD quedaron fuera, y un 10 % de los contratos restantes se reservo para validacion, donde se ajustaron los umbrales por clase que se distribuyen en `thresholds.json`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo coherente con un modelo de clasificacion.

## Capacidades

- Clasificacion multi-etiqueta de fragmentos de contrato en 37 tipos de clausula CUAD (Change Of Control, Uncapped Liability, Most Favored Nation, Non-Compete, Anti-Assignment, entre otras).
- Asignacion de una capa de prioridad ilustrativa para ordenar las clausulas detectadas en el triaje de revision.
- Umbrales de decision por clase ajustados en validacion y publicados en `thresholds.json`, lo que permite recalibrar sensibilidad frente a especificidad.
- Procesamiento de fragmentos de hasta 256 tokens, adecuado para clausulas individuales mas que para contratos completos.
- Solo ingles: no hay soporte multilingue documentado.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo de pensamiento; es exclusivamente un clasificador.

## Casos de uso

- Triaje inicial en revision de contratos: el modelo etiqueta cada fragmento generado por `clauselens.data.segment` y ordena las clausulas detectadas por capa de prioridad, de modo que el revisor juridico empieza por las secciones con mayor probabilidad de requerir atencion, reduciendo el tiempo de lectura de contratos largos.
- Deteccion de clausulas de riesgo en due diligence: al aplicar umbrales orientados a recall (F-beta con beta mayor que 1) sobre clases como Uncapped Liability o Change Of Control, el sistema prioriza fragmentos que conviene revisar manualmente antes de una operacion corporativa.
- Control de calidad en pipelines de extraccion documental: como clasificador ligero (82 millones de parametros, repo de 0,3 GB) puede ejecutarse en CPU o GPU modesta para etiquetar lotes de fragmentos antes de pasarlos a un modelo generativo o a un revisor humano.
- Linea base reproducible para investigacion en NLP juridico: el codigo, los umbrales y las metricas estan publicados en el repositorio de GitHub, lo que permite reproducir el experimento y comparar nuevas aproximaciones contra el mismo protocolo de evaluacion sobre CUAD.
- Filtrado previo en busquedas sobre repositorios de contratos: indexar fragmentos por tipo de clausula para localizar rapidamente contratos que contengan Non-Compete o Anti-Assignment en una coleccion de EDGAR.
- Prototipado de asistentes de revision con intervencion humana: el modelo sirve como primera pasada en una herramienta interna que marca clausulas candidatas y deja la decision final a un abogado cualificado, respetando la restriccion de uso indicada por el autor.
- Evaluacion comparativa de clasificadores juridicos: al incluir una linea base TF-IDF con resultados publicados, permite medir si un modelo mas grande o un enfoque generativo aporta mejora real sobre una alternativa clasica en la misma tarea.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los 102 contratos de test oficiales de CUAD:

| Metrica de test (102 contratos CUAD) | Este modelo | Linea base TF-IDF |
|---|---:|---:|
| Micro-F1 por fragmento | 0,481 | 0,575 |
| Macro-F1 por fragmento | 0,445 | 0,517 |
| F1 a nivel de contrato | 0,719 | 0,806 |
| Recall a nivel de contrato | 0,796 | 0,818 |

El propio autor indica que el modelo no supera a la linea base TF-IDF en el computo global y que debe usarse como punto de referencia, no como modelo de produccion. Los resultados por clase y el analisis de errores estan en `metrics.json` y en `docs/RESULTS.md` del repositorio, pero no se incluyen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (82 millones de parametros, aproximadamente 0,33 GB de pesos) y alrededor de 0,2 GB en fp16; el consumo real depende del tamano de lote y de la longitud de los fragmentos (maximo 256 tokens).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque no las necesita.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU, ya que el entrenamiento se realizo integramente en CPU.
- Opciones de despliegue: transformers (libreria nativa), text-embeddings-inference segun los tags del Hub, y endpoints compatibles; no hay versiones GGUF, Ollama ni vLLM publicadas en la informacion disponible.
- Latencia y throughput estimados: no disponible; al ser un encoder de 82 millones de parametros con entradas de 256 tokens, se espera baja latencia, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento publicado |
|---|---:|---:|---|---|---|
| clauselens-distilroberta-base | 82,1 M | 256 tokens | Clasificacion multi-etiqueta de 37 clausulas CUAD | CC BY 4.0 | Micro-F1 0,481; F1 contrato 0,719 |
| Linea base TF-IDF (mismo estudio) | No aplica | No aplica | Clasificacion multi-etiqueta de clausulas CUAD | No disponible | Micro-F1 0,575; F1 contrato 0,806 |
| distilroberta-base (modelo base) | 82,1 M | 512 tokens | Representaciones generales de lenguaje | MIT (segun el modelo base) | No disponible para esta tarea |
| RoBERTa-base | 125 M | 512 tokens | Representaciones generales de lenguaje | MIT | No disponible para esta tarea |

La comparativa directa disponible es con la linea base TF-IDF del mismo estudio, que obtiene mejores resultados en las cuatro metricas publicadas. Frente al checkpoint distilroberta-base sin afinar, no hay datos de evaluacion en CUAD en la informacion disponible.

## Limitaciones y advertencias

- El autor advierte explicitamente que el modelo no debe usarse para decisiones legales automatizadas, para juzgar si una clausula es favorable ni sin un revisor cualificado.
- No supera a la linea base TF-IDF en micro-F1, macro-F1, F1 a nivel de contrato ni recall a nivel de contrato; se presenta como referencia, no como modelo de produccion.
- Entrenado solo con contratos comerciales de empresas publicas estadounidenses (CUAD v1); el rendimiento puede degradarse en otras jurisdicciones y tipos de contrato.
- Detecta la presencia de un tipo de clausula, no sus terminos ni si resulta favorable o desfavorable.
- Las clases raras tienen muy pocos ejemplos de test, por lo que sus puntuaciones son inciertas.
- Los falsos negativos son el error mas costoso en revision; se recomienda usar umbrales orientados a recall (F-beta con beta mayor que 1) donde omitir una clausula resulte caro.
- Solo soporta ingles y fragmentos de hasta 256 tokens; no procesa contratos completos de una sola pasada.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero no se documentan condiciones adicionales en la informacion disponible.
- El modelo no ha sido validado en produccion y no se han publicado mediciones de latencia ni de throughput.

## Enlaces

- Hugging Face: https://huggingface.co/dcol91869/clauselens-distilroberta-base
- Repositorio de codigo, entrenamiento y evaluacion: https://github.com/dcol91869/clauselens
- Ejecucion de entrenamiento en GitHub Actions: https://github.com/dcol91869/clauselens/actions/runs/49919221848
- Resultados y analisis de errores: `docs/RESULTS.md` en el repositorio de GitHub
- Dataset CUAD: https://huggingface.co/datasets/theatticusproject/cuad
- Paper de CUAD: Hendrycks, D., Burns, C., Chen, A., & Ball, S. (2021). CUAD: An Expert-Annotated NLP Dataset for Legal Contract Review. NeurIPS Datasets and Benchmarks.
