# c-bone/CrystaLLM-cXRD_ranker

## Resumen

CrystaLLM-cXRD_ranker es una red neuronal convolucional 1D de aproximadamente 159K parámetros desarrollada por Bone et al. (University College London) como componente de reordenación dentro del pipeline CrystaLLM-cXRD. Su función es seleccionar, de entre un conjunto de estructuras cristalinas candidatas generadas por un modelo CrystaLLM-cXRD para un mismo patrón de difracción de rayos X de polvo (XRD), aquella que más probablemente corresponde a la estructura real. Para ello predice el RMSD de cada candidata respecto a la estructura verdadera y retiene la de menor predicción, sustituyendo criterios previos como la perplejidad del modelo generativo o el residuo de perfil fijo R~wp~.

El modelo no genera estructuras ni texto: es un regresor especializado que opera sobre tres canales alineados en una rejilla fija de 1000 puntos en Q (de 0 a 10 Å⁻¹): el perfil medido normalizado, los picos simulados de la candidata (CIF) binneados sin ensanchamiento y la propia posición Q escalada. Esta arquitectura ligera lo hace extremadamente barato computacionalmente en comparación con los modelos generativos a los que acompaña, y es relevante porque mejora la selección final en búsquedas de estructuras por XRD continuo, un paso crítico en la recuperación de materiales cristalinos a partir de datos de difracción.

Se distribuye con licencia MIT, está entrenado exclusivamente con datos simulados derivados de estructuras DFT relajadas del conjunto MP-20 y se evalúa en los benchmarks MP-20 y CHILI-100K del artículo asociado (arXiv:2511.21299). Su ámbito de aplicación es acotado: solo tiene sentido dentro del ecosistema CrystaLLM-cXRD y sobre perfiles XRD continuos, no sobre listas de picos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional 1D con 6 bloques residuales dilatados, pooling medio y máximo, y cabeza lineal |
| Parametros totales | ~159K |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de 1000 puntos en Q, 3 canales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (librería pytorch; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

El ranker es un regresor convolucional 1D que recibe tres canales sobre una rejilla fija de 1000 puntos en Q = arange(0, 10, 0.01) Å⁻¹: (1) el perfil XRD medido en formato (1000, 2) [Q, I] normalizado al máximo en [0, 1], (2) los picos de difracción simulados de la candidata CIF binneados sobre la rejilla Q sin ensanchamiento, y (3) la posición Q escalada a [0, 1] para que la red sepa dónde se sitúa cada característica. Sobre los tres canales se aplican seis bloques de convolución residual dilatada, seguidos de pooling medio y máximo que reducen la representación a un único vector, y una cabeza lineal que devuelve el RMSD predicho. Las candidatas que no coinciden se entrenan hacia un RMSD de 0.5.

El entrenamiento utiliza los pools de candidatas generados por CrystaLLM-cXRD sobre el split de validación de c-bone/cxrd_alex-mp-20 (67.518 estructuras, 20 candidatas por patrón). Como técnica de aumento de datos, cada patrón medido se estira en Q hasta un 5% y el RMSD objetivo de una candidata coincidente crece con ese estiramiento, de modo que el ranker aprende a preferir candidatas con el parámetro de red correcto. No se reporta en la información disponible el uso de RLHF, DPO ni número total de tokens de entrenamiento, dado que no es un modelo de lenguaje.

## Capacidades

- Predicción de RMSD de una estructura candidata respecto a la estructura verdadera a partir de un perfil XRD continuo.
- Reordenación de pools de candidatas generadas por CrystaLLM-cXRD, reteniendo la de menor RMSD predicho.
- Integración como modo de puntuación por defecto en búsquedas Z de XRD continuo (--scoring_mode LEARNED).
- Reordenación de pools existentes mediante el script rerank_xrd.py.
- Generalización a benchmarks MP-20 y CHILI-100K sin haber visto estructuras de esos conjuntos en entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un regresor numérico especializado.
- No aplica a modelos basados en listas de picos top-20, solo a perfiles continuos.

## Casos de uso

- Recuperación de estructuras cristalinas a partir de XRD de polvo: dado un patrón medido y un pool de candidatas generadas por CrystaLLM-cXRD, el ranker selecciona la estructura más plausible prediciendo su RMSD; adecuado porque sustituye heurísticas como R~wp~ por una señal aprendida sobre la geometría de los picos.
- Búsqueda Z con XRD continuo en pipelines de descubrimiento de materiales: se usa como scoring_mode LEARNED por defecto, permitiendo explorar configuraciones de celda y comparar candidatas de forma consistente.
- Reordenación de resultados ya generados: con rerank_xrd.py se puede reprocesar un pool existente sin regenerar candidatas, útil para experimentos de ablación o para mejorar selecciones previas.
- Validación cruzada en benchmarks de materiales: su uso en MP-20 y CHILI-100K permite evaluar la calidad de la selección de candidatas en conjuntos no vistos, sirviendo como referencia en estudios de reproducibilidad.
- Filtrado previo en flujos de refinamiento estructural: al descartar candidatas con parámetro de red incorrecto (gracias al aumento de estiramiento en Q), reduce el número de estructuras que pasan a etapas costosas de refinamiento DFT o Rietveld.
- Investigación en metodologías de ranking para XRD: al ser un modelo pequeño y de código abierto, es una base reproducible para comparar estrategias de selección (perplejidad, R~wp~, ranker aprendido) en experimentos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que este es el ranker usado en los benchmarks de una candidata de MP-20 y CHILI-100K del artículo CrystaLLM-cXRD, y que el finetuning sobre CHILI-100K no lo mejora, pero no se proporcionan cifras numéricas de RMSD, tasas de acierto ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con ~159K parámetros, los pesos ocupan del orden de centenares de KB en fp32.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un coste despreciable frente al modelo generativo que produce las candidatas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrystaLLM-cXRD_ranker | CNN 1D regresora de RMSD | ~159K | Perfil XRD continuo (1000 puntos, 3 canales) | MIT | Hugging Face |
| Ranking por perplejidad (CrystaLLM-cXRD) | Heurística del modelo generativo | no disponible | Candidatas generadas | no disponible | Integrado en el pipeline |
| Ranking por R~wp~ | Residuo de perfil fijo | no aplica | Perfil medido y simulado | no disponible | Método clásico de cristalografía |

No se dispone de datos cuantitativos de rendimiento comparado entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgo hacia datos computacionales: los patrones de entrenamiento se simulan a partir de estructuras DFT relajadas, por lo que las formas de pico son más limpias y ordenadas que en escaneos de laboratorio.
- Sensibilidad al preprocesamiento: la recuperación depende de la sustracción de fondo y de la longitud de onda usadas para construir el perfil; conviene inspeccionar la conversión con --save_plot antes de confiar en el resultado.
- Dependencia del pool: el ranker solo puede elegir entre las candidatas que recibe; si ninguna coincide, aun así devuelve una.
- No es una puntuación calibrada de una estructura aislada: la predicción solo ordena candidatas de un mismo patrón entre sí.
- No aplica a modelos de listas de picos top-20, solo a perfiles continuos.
- Asume CuKα1 cuando no se declara longitud de onda, lo que desplaza silenciosamente todos los picos en Q para datos no CuKα.
- Licencia MIT: permite uso comercial, pero el modelo carece de garantías y su ámbito es la investigación en ciencia de materiales.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe el riesgo de seleccionar una candidata incorrecta cuando el pool no contiene la estructura verdadera.

## Enlaces

- Hugging Face: https://huggingface.co/c-bone/CrystaLLM-cXRD_ranker
- Dataset: https://huggingface.co/datasets/c-bone/cxrd_alex-mp-20
- Repositorio GitHub: https://github.com/C-Bone-UCL/CrystaLLM-cXRD
- Paper: https://arxiv.org/abs/2511.21299
- Notebook de entrenamiento y transferencia CHILI-100K: https://github.com/C-Bone-UCL/CrystaLLM-cXRD/blob/main/notebooks/B4_learned_ranker.ipynb
- Notebook de benchmark MP-20: https://github.com/C-Bone-UCL/CrystaLLM-cXRD/blob/main/notebooks/B1_mp20_benchmark.ipynb
- Notebook de benchmark CHILI-100K: https://github.com/C-Bone-UCL/CrystaLLM-cXRD/blob/main/notebooks/B2_chili100k_benchmark.ipynb
