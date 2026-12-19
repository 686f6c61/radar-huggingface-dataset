# gschottlender/graphmatch-bioactivity-models

## Resumen

GraphMatch Bioactivity es un repositorio de artefactos versionados que aloja los checkpoints preentrenados del proyecto `graphmatch_bioactivity`, junto con los conjuntos de evaluación congelados necesarios para reproducir los experimentos de validación leave-one-protein-out (LOPO) reportados por el autor. No es un modelo de lenguaje: se trata de un conjunto de modelos basados en redes neuronales de grafos (GNN) orientados a la estimación de bioactividad compartida entre pares de moléculas para cribado virtual (virtual screening).

El repositorio publica 25 proteínas retenidas pertenecientes a cinco familias Pfam, con ficheros de evaluación en formato Parquet en proporciones 1:1 y 1:10, además de un manifiesto con hashes, recuentos de clases e identificadores de modelos compatibles. La relevancia actual radica en que permite reproducir de forma determinista una campaña experimental de LOPO, un protocolo de evaluación exigente en química computacional que evita la fuga de datos entre proteínas de entrenamiento y de test.

El tamaño del repositorio es de 0,3 GB. No se dispone de información sobre arquitectura concreta, número de parámetros ni longitud de contexto, ya que el modelo no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GraphMatch), no disponible el detalle interno |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada basada en grafos moleculares) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; entrada química, no texto) |
| Licencia | Codigo fuente MIT; pesos y datos de evaluacion sujetos a los terminos de las fuentes originales |
| Formato de pesos | Checkpoints empaquetados en `graphmatch-bioactivity-models-v1.tar.gz`; evaluacion en Parquet |

## Arquitectura y entrenamiento

La model card identifica el modelo como GraphMatch, una red neuronal de grafos que estima bioactividad compartida para pares de moléculas. No se detalla la arquitectura interna (tipo de capas, mecanismo de atención, profundidad), ni el número de parámetros, ni la composición del dataset de entrenamiento. Tampoco se documenta si hubo fases de preentrenamiento, ajuste fino supervisado o estrategias de aumento de datos.

Lo que sí se documenta es el protocolo de evaluación: los checkpoints LOPO se entrenan dejando fuera una proteína completa, y los umbrales almacenados en esos checkpoints se seleccionaron sobre validación, no sobre las etiquetas de test. Los conjuntos de evaluación provienen de una campaña experimental congelada y no deben mezclarse con datos de entrenamiento al reportar rendimiento LOPO. El repositorio incluye ficheros `test_balanced.parquet` (1:1) y `test_imbalanced_1to10.parquet` (1:10) para métricas como PR-AUC y enriquecimiento temprano.

## Capacidades

- Estimación de bioactividad compartida entre pares de moléculas representadas como grafos.
- Cribado virtual (virtual screening) sobre familias de proteínas Pfam.
- Evaluación reproducible mediante protocolo leave-one-protein-out (LOPO).
- Generación de predicciones acompañadas de mecanismos de explicabilidad: atención y oclusión (occlusion).
- Integración con RDKit para el procesado de moléculas, según las etiquetas del repositorio.
- Descarga programática de modelos y datasets mediante la CLI del paquete `graphmatch-bioactivity`.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente, visión, audio ni soporte multilingüe.

## Casos de uso

- Cribado virtual de librerías químicas: el modelo puntúa pares de moléculas para priorizar candidatos frente a una familia de proteínas, reduciendo el espacio de búsqueda antes de ensayos experimentales.
- Reproducción de experimentos LOPO: investigadores que necesiten validar resultados de generalización entre proteínas pueden descargar los checkpoints y los ficheros Parquet congelados y replicar exactamente las métricas reportadas.
- Evaluación comparativa de métodos de bioactividad: los conjuntos 1:1 y 1:10 permiten medir PR-AUC y enriquecimiento temprano en condiciones balanceadas y desbalanceadas, sirviendo como referencia para nuevos modelos.
- Análisis de explicabilidad en química medicinal: las salidas de atención y oclusión permiten inspeccionar qué subestructuras moleculares influyen en la predicción, útil para priorizar hipótesis (sin constituir prueba de modo de unión).
- Integración en pipelines de descubrimiento de fármacos: la CLI `graphmatch-bioactivity` facilita la descarga y el uso de modelos y datasets dentro de flujos automatizados de quimioinformática.
- Docencia y formación en GNN aplicadas a química: el repositorio ofrece un caso práctico completo con datos versionados, hashes y manifiestos para enseñar protocolos de evaluación rigurosos.
- Auditoría de sesgos en datos de bioactividad: al conservar los conjuntos originales sin remuestreo, permite estudiar cómo los pseudo-negativos y los sesgos de las fuentes upstream afectan a las predicciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de evaluación (PR-AUC y enriquecimiento temprano) y la existencia de experimentos LOPO reportados, pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB en disco, lo que sugiere que los checkpoints son ligeros, pero no se especifica el consumo en GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del artefacto es plausible que quepa en GPUs de consumo, pero no hay confirmación en la documentación.
- Opciones de despliegue: descarga mediante el paquete `graphmatch-bioactivity[models]` y la CLI `graphmatch-bioactivity`; no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI (no aplicables a modelos de grafos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en el material proporcionado. El repositorio no incluye referencias a alternativas de la misma categoría (GNN para bioactividad o cribado virtual), ni cifras que permitan una comparación objetiva.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GraphMatch Bioactivity | no disponible | no aplica | no disponible | Codigo MIT; pesos sujetos a fuentes upstream | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- GraphMatch estima bioactividad compartida entre pares de moléculas y no recibe secuencia de proteína durante la inferencia; no debe interpretarse como un predictor de unión proteína-ligando.
- Los pseudo-negativos, los registros de bioactividad y los pares derivados heredan los sesgos y las condiciones de licencia de sus fuentes originales.
- La atención y la oclusión explican el comportamiento del modelo, pero no constituyen prueba de un farmacóforo ni de un modo de unión físico.
- Los ficheros de evaluación están congelados y no deben fusionarse con datos de entrenamiento al reportar rendimiento LOPO; hacerlo invalidaría la evaluación.
- Los umbrales de los checkpoints LOPO se seleccionaron sobre validación, no sobre las etiquetas de test, por lo que no deben recalibrarse con los datos de evaluación.
- La licencia del código fuente es MIT, pero los pesos y los datos de evaluación conservan los términos y requisitos de atribución de sus fuentes upstream; es necesario consultar la documentación del proyecto antes de redistribuir o usar comercialmente.
- No se documentan sesgos específicos, tasas de alucinación (no aplica a un modelo de grafos) ni limitaciones de idioma o contexto (no aplican).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se indica pipeline ni licencia explícita en los metadatos de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gschottlender/graphmatch-bioactivity-models
- Repositorio de código en GitHub: https://github.com/gschottlender/graphmatch_bioactivity
- Paquete Python: `pip install "graphmatch-bioactivity[models]"` (índice de paquetes no enlazado en la información proporcionada)
