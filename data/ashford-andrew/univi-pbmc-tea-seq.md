# ashford-andrew/UniVI-PBMC-TEA-seq

## Resumen

UniVI-PBMC-TEA-seq es un checkpoint de referencia del modelo UniVI, un sistema multimodal de integración de datos de célula única desarrollado por Ashford AJ y colaboradores (publicado en Genome Research, 2026). El modelo aborda el problema de la integración y traducción cruzada entre tres modalidades ómicas medidas en la misma célula: expresión de ARN, abundancia de proteínas de superficie y accesibilidad de cromatina (ATAC). Se entrenó sobre el conjunto de datos TEA-seq de Swanson et al. (2021), que contiene 29.894 células PBMC con las tres modalidades emparejadas.

A diferencia del checkpoint original del artículo, este modelo se reconstruyó mediante la API pública de UniVI y un pipeline de preprocesamiento propio, por lo que el autor advierte explícitamente que no reproduce los resultados numéricos exactos del flujo archivado. La relevancia actual reside en que permite evaluar la transferencia de etiquetas y la predicción cruzada entre modalidades en un contexto de referencia reproducible, con particiones documentadas (entrenamiento, validación y un pocillo experimental retenido).

El repositorio ocupa 0,2 GB y contiene pesos en formato PyTorch (`model.pt`) junto con transformaciones de preprocesamiento ajustadas (`preprocessing.joblib`). No es un modelo de lenguaje: es un modelo biológico de representación latente con tres codificadores y decodificadores gaussianos que comparten un espacio latente de 30 dimensiones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tres codificadores y decodificadores gaussianos con espacio latente compartido de 30 dimensiones |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo biológico, no lingüístico) |
| Licencia | no disponible (el código fuente UniVI es MIT; los derechos del checkpoint son distintos según el autor) |
| Formato de pesos | `model.pt` (PyTorch) y `preprocessing.joblib` (joblib) |

## Arquitectura y entrenamiento

UniVI emplea tres codificadores independientes, uno por modalidad (ARN, proteína y ATAC), que proyectan cada perfil celular a un espacio latente compartido de 30 dimensiones. Cada codificador se acompaña de un decodificador gaussiano que permite reconstruir la modalidad original y generar predicciones cruzadas en las seis direcciones posibles entre modalidades. El modelo produce tanto embeddings unimodales como una representación fusionada de las tres modalidades.

El entrenamiento se realizó sobre 20.226 células del conjunto TEA-seq de Swanson et al. (GEO GSE158013), con 2.247 células de validación y 7.421 células de un pocillo experimental retenido (pocillo 5). La entrada de ARN comprende 2.000 genes seleccionados; la de proteína, 47 etiquetas; y la de ATAC, 100 componentes estandarizados de TF-IDF/LSI (no picos binarios ni probabilidades de accesibilidad). El autor señala que el filtrado de características adicional, el TF-IDF, el LSI y el escalado se ajustaron únicamente sobre células de entrenamiento, y que el pipeline público y el batch de entrenamiento pueden diferir del flujo del artículo. No se documentan fases de RLHF ni DPO, por tratarse de un modelo biológico.

## Capacidades

- Integración multimodal de ARN, proteína y ATAC en un espacio latente compartido.
- Generación de embeddings unimodales (solo ARN, solo proteína, solo ATAC) y fusionados.
- Predicción cruzada en las seis direcciones entre modalidades (por ejemplo, ARN a proteína, ATAC a ARN).
- Reconstrucción de cada modalidad a partir de su representación latente.
- Evaluación de transferencia de etiquetas mediante anotaciones de tipo celular derivadas de ARN (CellTypist).
- Cálculo de métricas de integración como FOSCTTM y Recall@1/5/10 sobre latentes de media de modalidad original.
- Carga en CPU o CUDA mediante `univi.workflows.load_reference`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas.

## Casos de uso

- Integración de datos multiómicos de PBMC: el modelo alinea perfiles de ARN, proteína y ATAC de la misma célula en un espacio latente común, lo que facilita el análisis conjunto de experimentos TEA-seq y la comparación entre modalidades.
- Transferencia de etiquetas de tipo celular: partiendo de anotaciones derivadas de ARN, el modelo permite propagar etiquetas a células con modalidades incompletas y medir la concordancia mediante exactitud y macro-F1.
- Imputación cruzada de modalidades: dado un perfil de ARN, el decodificador correspondiente puede predecir la señal de proteína o de ATAC, útil cuando una modalidad es costosa o no está disponible experimentalmente.
- Evaluación de referencias biológicas: sirve como referencia reproducible para comparar nuevos pipelines de integración multimodal contra una partición documentada (entrenamiento, validación y pocillo retenido).
- Exploración interactiva de TEA-seq: el Space asociado permite inspeccionar los embeddings y las predicciones cruzadas sin necesidad de infraestructura propia.
- Control de calidad de experimentos: la reconstrucción de LSI y las métricas de recall permiten detectar células o pocillos anómalos en un experimento TEA-seq antes de análisis posteriores.
- Desarrollo de métodos: el repositorio incluye el código de construcción, evaluación y sitio (`build_teaseq.py`, `alignment.py`, `space/`), lo que facilita reutilizar la referencia como baseline en investigación metodológica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card remite a los informes JSON/CSV del repositorio para las poblaciones exactas, unidades objetivo y puntuaciones, e indica que las métricas FOSCTTM y Recall@1/5/10 se calculan sobre latentes de media de modalidad original con todos los candidatos retenidos, no sobre UMAP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB y el modelo es de pequeña escala, por lo que probablemente quepa en GPU de consumo, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible; la carga admite CPU o CUDA mediante `load_reference`.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero el tamaño del repositorio sugiere que es viable en hardware modesto.
- Opciones de despliegue: carga mediante la API de UniVI (`univi.workflows.load_reference`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de integración multimodal de célula única ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El checkpoint no reproduce los resultados numéricos exactos del artículo: el preprocesamiento público y el batch de entrenamiento pueden diferir del flujo archivado.
- La evaluación se realiza sobre un pocillo experimental retenido, no sobre generalización a donantes independientes, por lo que las métricas no deben interpretarse como validación entre individuos.
- Las anotaciones de tipo celular son inferidas por CellTypist a partir de ARN, no verificadas experimentalmente; la exactitud de transferencia y el macro-F1 miden concordancia con etiquetas inferidas.
- No se ha auditado el solapamiento entre los datos de entrenamiento de la referencia y TEA-seq.
- Las puntuaciones de reconstrucción de ATAC describen la reconstrucción de LSI, no la accesibilidad por pico.
- Los pozos no se tratan como tipos celulares en la evaluación.
- La licencia del checkpoint no está disponible; el código fuente es MIT, pero los derechos sobre los datos de origen y el checkpoint son distintos y el autor no infiere una licencia de checkpoint a partir de la del código.
- Solo deben cargarse bundles de modelo y preprocesamiento de confianza; las transformaciones esperan AnnData de recuentos crudos en `.X` con las características de origen y no deben reajustarse en inferencia.
- No es un modelo de lenguaje: no admite generación de texto, código, razonamiento ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashford-andrew/UniVI-PBMC-TEA-seq
- Explorador interactivo TEA-seq: https://huggingface.co/spaces/ashford-andrew/UniVI-TEA-seq-explorer
- Dataset de origen (Zenodo): https://zenodo.org/records/22883520
- Código fuente UniVI: https://github.com/Ashford-A/UniVI
- Artículo (Genome Research, 2026): https://doi.org/10.1101/gr.281431.125
- Datos TEA-seq (GEO GSE158013): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158013
