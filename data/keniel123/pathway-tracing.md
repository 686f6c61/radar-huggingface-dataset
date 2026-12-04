# keniel123/pathway-tracing

## Resumen

Pathway-tracing es un conjunto de dos clasificadores de tipo tumoral pan-cancer basados en un transformer ligero, desarrollado por Keniel Peart y Joanna Grundy (University of Southampton) y publicado junto al articulo "Prediction-to-Pathway Tracing: An Explainable Transformer for Pan-Cancer Classification and Biomarker Discovery" (2026). El modelo resuelve un problema concreto de genomica computacional: clasificar perfiles de expresion RNA-seq de TCGA en 33 tipos tumorales (o 34 clases incluyendo tejido normal) y, ademas, trazar esas predicciones hasta genes concretos mediante atribuciones gradient×input para generar hipotesis de biomarcadores.

A diferencia de los transformers de lenguaje, aqui la entrada es un vector tabular de 60.660 valores FPKM (sin transformacion logaritmica) correspondiente a todos los genes de un perfil TCGA. Dos convoluciones 1D con max pooling comprimen ese vector y una proyeccion lineal compartida lo mapea a cuatro tokens de 512 dimensiones; una unica capa de self-attention de 4 cabezas mezcla los tokens y una cabeza MLP produce la clasificacion. El modelo total tiene 33,4M de parametros, lo que lo hace muy ligero frente a los LLM.

Su relevancia actual reside en el enfasis en explicabilidad: no solo predice el tipo tumoral con alta exactitud (93,1% en 33 clases, 93,6% con tejido normal), sino que ofrece un mecanismo reproducible para derivar genes marcadores por clase y contrastarlos con enriquecimiento MSigDB CGP frente a controles aleatorios. Es una herramienta de investigacion e hipotesis, no un dispositivo diagnostico, y su licencia es exclusivamente research-only.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ligero sobre entrada tabular: 2 convoluciones 1D + max pooling, proyeccion lineal a 4 tokens de 512 dim, 1 capa de self-attention (4 cabezas), cabeza MLP |
| Parametros totales | 33,4M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; entrada fija de 60.660 genes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biologico, no linguistico) |
| Licencia | research-only (license: other) |
| Formato de pesos | checkpoints PyTorch (.pt): `gene_transformer_tcga33.pt`, `gene_transformer_tcga34_normal.pt` |
| Entrada | Perfil RNA-seq TCGA de 60.660 genes en FPKM sin log-transform |
| Salida | Clase tumoral (33 o 34 clases) + atribuciones por gen |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es deliberadamente compacta. El vector de entrada de 60.660 dimensiones pasa por dos capas convolucionales 1D con max pooling que reducen la dimensionalidad, seguido de una proyeccion lineal compartida que genera cuatro tokens de 512 dimensiones. Una sola capa de self-attention con 4 cabezas mezcla la informacion entre esos cuatro tokens, y una cabeza MLP final emite la prediccion de clase. El modelo completo suma 33,4M de parametros.

El entrenamiento se realizo sobre datos RNA-seq de TCGA descargados del Genomic Data Commons en junio de 2022, con un split estratificado 49/21/30 (train/validacion/test). No se redistribuyen los datos originales de TCGA. La innovacion tecnica principal no esta en la arquitectura sino en el pipeline de explicabilidad: las predicciones se trazan a genes mediante atribuciones gradient×input, se promedian por tipo tumoral y los genes marcadores resultantes se contrastan con enriquecimiento MSigDB CGP frente a controles de conjuntos de genes aleatorios. No se menciona RLHF, DPO ni decodificacion especulativa (no aplica a este tipo de modelo).

## Capacidades

- Clasificacion de tipo tumoral pan-cancer a partir de perfiles de expresion RNA-seq de TCGA (33 tipos en un checkpoint, 34 clases incluyendo tejido normal en el otro).
- Atribucion por gen mediante gradient×input para identificar que genes sustentan cada prediccion.
- Derivacion de genes marcadores por tipo tumoral promediando atribuciones por clase.
- Contraste estadistico de los marcadores con enriquecimiento MSigDB CGP frente a controles aleatorios.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica.
- Capacidades especiales: explicabilidad integrada (trazado prediccion-a-gen), pensada para generacion de hipotesis biologicas.

## Casos de uso

- Clasificacion de cohortes TCGA en pipelines de investigacion: dado un perfil RNA-seq de 60.660 genes en FPKM, el modelo devuelve el tipo tumoral mas probable, util para validar anotaciones o detectar discrepancias en conjuntos de datos publicos.
- Generacion de hipotesis de biomarcadores: aplicando `attribute(model, x, "grad_x_input")` se obtienen atribuciones por gen que, agregadas por clase, sugieren genes marcadores candidatos para validacion experimental posterior.
- Analisis de enriquecimiento de vias: los genes marcadores derivados se contrastan con MSigDB CGP para identificar vias biologicas sobrerrepresentadas, apoyando el diseno de estudios mecanisticos.
- Docencia y reproduccion metodologica: el modelo y su codigo permiten reproducir un flujo completo de transformer explicable sobre datos tabulares biologicos, con ejemplos de atribucion y evaluacion.
- Comparacion de normalizaciones y protocolos: sirve como referencia para estudiar como afectan cambios de normalizacion (p. ej. log-transform) al rendimiento, dado que el modelo fue entrenado especificamente sin log-transform.
- Deteccion de tejido normal frente a tumoral: el checkpoint de 34 clases permite distinguir muestras normales de tumorales en un mismo pipeline, util en control de calidad de cohortes.
- Filtrado previo en estudios de discovery: usar las predicciones y atribuciones para priorizar subconjuntos de muestras o genes antes de analisis mas costosos (secuenciacion adicional, validacion wet-lab).

## Benchmarks y rendimiento

| Checkpoint | Tarea | Muestras de test | Accuracy | MCC |
|---|---|---|---|---|
| `gene_transformer_tcga33.pt` | 33 tipos tumorales TCGA | 3.118 | 93,1% | 0,928 |
| `gene_transformer_tcga34_normal.pt` | 33 tipos + tejido normal | 3.337 | 93,6% | 0,933 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (p. ej. MMLU, HumanEval o GSM8K no aplican; no hay tablas frente a baselines de clasificacion genomica).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 33,4M de parametros en fp32 el modelo ocupa aproximadamente 134 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100); no requiere aceleradores de gama alta.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (libreria declarada), carga via `load_checkpoint` del paquete `pathway_tracing`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por muestra en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables explicitos (mismo tamano o misma tarea) con los que contrastar parametros, contexto, rendimiento y licencia. La model card no incluye baselines ni comparaciones con otros clasificadores pan-cancer. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion y generacion de hipotesis; no es un dispositivo diagnostico ni debe usarse en decision clinica.
- Entrenado y evaluado unicamente sobre TCGA; el rendimiento en otras cohortes, protocolos o normalizaciones es desconocido.
- Las atribuciones muestran en que se apoya el modelo (principalmente identidad tisular) y no constituyen evidencia de biologia causal.
- La entrada debe respetar el orden de genes de `ckpt["gene_names"]` y usar FPKM sin log-transform; cualquier desviacion invalida las predicciones.
- Licencia research-only: restringe el uso comercial; es imprescindible revisar los terminos antes de cualquier aplicacion productiva.
- Los datos TCGA no se redistribuyen con el modelo, lo que condiciona la reproduccion completa del entrenamiento.
- Riesgo de sesgo ligado a la composicion de TCGA (cobertura poblacional y de tipos tumorales limitada) y a la sobrerrepresentacion de ciertos tejidos.
- Riesgo de alucinacion en sentido estricto no aplica (no es generativo), pero las atribuciones pueden sobreinterpretarse como hallazgos biologicos si no se validan experimentalmente.
- Sin datos publicados sobre cuantizacion, latencia o throughput; el despliegue en produccion requeriria una evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/keniel123/pathway-tracing
- Codigo: https://github.com/keniel123/pathway-tracing
- Pagina del proyecto: https://keniel123.github.io/pathway-tracing
- Articulo (referencia): Peart, K. y Grundy, J. "Prediction-to-Pathway Tracing: An Explainable Transformer for Pan-Cancer Classification and Biomarker Discovery", arXiv preprint, 2026 (sin URL directa en la informacion disponible).
- Datos de entrenamiento (no redistribuidos): Genomic Data Commons, TCGA RNA-seq, descarga de junio de 2022.
