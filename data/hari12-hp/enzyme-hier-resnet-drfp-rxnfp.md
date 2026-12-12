# hari12-hp/enzyme-hier-resnet-drfp-rxnfp

## Resumen

`enzyme-hier-resnet-drfp-rxnfp` es un modelo de recuperación de enzimas (enzyme retrieval) publicado por el usuario hari12-hp en Hugging Face. Su tarea es mapear una reacción química representada como SMILES de reacción a una única etiqueta oficial EC L4 (cuarto nivel de la clasificación enzimática). Se trata, por tanto, de un modelo de clasificación/recuperación especializado en química computacional y biología computacional, no de un modelo de lenguaje generativo.

El artefacto principal es un checkpoint denominado `deep__hier_resnet__s42.best.pt`, con un checkpoint de respaldo `drfp__mlp__s42.best.pt`. La inferencia se realiza mediante un script `predict.py` que consume un fichero Parquet y produce un JSONL de predicciones. El pipeline combina descriptores DRFP (calculados en CPU) con un RXNFP preentrenado empaquetado, y contempla un modo de respaldo basado únicamente en DRFP en caso de timeout.

La relevancia del modelo es acotada y experimental: el propio autor indica que solo se han medido puntuaciones de desarrollo y que la precisión oficial en el leaderboard y el tiempo de CPU están pendientes de verificación. El repositorio aparece vacío (0.0 GB), sin licencia declarada, sin idiomas declarados y sin pipeline definido, lo que limita seriamente su evaluabilidad y su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet jerárquica sobre descriptores de reacción (DRFP + RXNFP); respaldo MLP sobre DRFP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: SMILES de reacción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch `.pt` (`deep__hier_resnet__s42.best.pt`, `drfp__mlp__s42.best.pt`) |

## Arquitectura y entrenamiento

La información disponible describe una arquitectura jerárquica basada en ResNet aplicada sobre representaciones de reacciones químicas. La entrada es un SMILES de reacción, que se transforma en descriptores DRFP (calculados en CPU) y en embeddings RXNFP mediante un modelo preentrenado empaquetado. Sobre estas representaciones, una ResNet jerárquica produce una etiqueta EC L4. El diseño "hier" sugiere una descomposición jerárquica de la clasificación EC, aunque la model card no detalla cómo se explota esa jerarquía en la función de pérdida ni en la decodificación.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de aumento de datos, RLHF/DPO (no aplicables en este dominio) o validación cruzada. El checkpoint de respaldo es un MLP sobre DRFP, lo que indica que el sistema está diseñado con degradación controlada: si el cálculo de RXNFP excede un tiempo límite, se recurre a un modelo más simple y rápido. No hay información sobre inicialización, regularización ni detalles del optimizador.

## Capacidades

- Clasificación de reacciones químicas en etiquetas EC L4 (cuarto nivel de la Enzyme Commission).
- Recuperación de enzimas asociadas a una reacción representada como SMILES de reacción.
- Cálculo de descriptores DRFP en CPU, lo que permite despliegue sin GPU.
- Uso de embeddings RXNFP preentrenados empaquetados con el modelo.
- Modo de respaldo DRFP-only ante timeout, con menor coste computacional.
- Procesamiento por lotes mediante entrada Parquet y salida JSONL.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Anotación automática de reacciones en bases de datos internas: dado un lote de reacciones en Parquet, el script `predict.py` genera etiquetas EC L4 en JSONL, lo que permite enriquecer catálogos de reacciones con su clase enzimática probable.
- Priorización en descubrimiento de enzimas: para una reacción de interés industrial, el modelo propone la clase EC L4 y orienta la búsqueda experimental hacia familias enzimáticas concretas.
- Enriquecimiento de pipelines de biología sintética: integración del JSONL de predicciones en flujos que asignan funciones enzimáticas a rutas metabólicas candidatas.
- Filtrado previo en cribado de librerías de reacciones: descartar o agrupar reacciones por clase EC antes de un análisis más costoso (docking, simulación).
- Docencia y prototipado en química computacional: ejemplo reproducible de recuperación de enzimas con descriptores DRFP/RXNFP y un clasificador jerárquico.
- Evaluación comparativa de descriptores: el par de checkpoints (ResNet jerárquica vs. MLP sobre DRFP) permite medir la ganancia de RXNFP frente a DRFP-only en un mismo conjunto de datos.
- Despliegue en entornos sin GPU: al calcular DRFP en CPU y disponer de respaldo DRFP-only, puede ejecutarse en servidores modestos para tareas de anotación por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica únicamente que se han medido puntuaciones de desarrollo y que la precisión oficial en el leaderboard y el tiempo de CPU están pendientes de verificación. No se dispone de cifras de accuracy, top-k, F1 ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el pipeline principal calcula DRFP en CPU y el checkpoint es un `.pt` de tamaño no especificado.
- GPU recomendadas: no disponibles; el diseño prioriza CPU (DRFP en CPU) y no se documenta requisito de GPU.
- Compatibilidad con GPU de consumo: no confirmada; el repositorio pesa 0.0 GB, por lo que no puede verificarse el tamaño real de los pesos.
- Opciones de despliegue: script propio `python /app/predict.py --input ... --output ...`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; existe un mecanismo de timeout que activa el respaldo DRFP-only.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| enzyme-hier-resnet-drfp-rxnfp | ResNet jerárquica + DRFP/RXNFP | SMILES de reacción | EC L4 | no disponible | Hugging Face, repo 0.0 GB |
| Modelos basados en RXNFP | Embeddings + clasificador | SMILES de reacción | clase EC | variable según autor | no disponible en esta búsqueda |
| Modelos basados en DRFP | Descriptor + MLP | SMILES de reacción | clase EC | variable según autor | no disponible en esta búsqueda |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas; los datos de parámetros, contexto y rendimiento de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo se han medido puntuaciones de desarrollo; la precisión oficial en el leaderboard no está verificada.
- El tiempo de CPU de inferencia no está verificado y puede activar el respaldo DRFP-only, con posible pérdida de precisión.
- El repositorio aparece con tamaño 0.0 GB, lo que impide confirmar la disponibilidad efectiva de los checkpoints.
- No se declara licencia, por lo que el uso comercial queda sin marco legal claro.
- No se documentan sesgos, pero al ser un clasificador químico puede heredar sesgos del dataset de entrenamiento (infrarrepresentación de ciertas familias EC).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de asignación errónea de etiquetas EC L4 con alta confianza.
- No soporta entradas fuera del formato SMILES de reacción ni tareas de lenguaje natural.
- No hay información sobre idiomas, pipeline ni métricas de calibración.
- La fecha de creación indicada (2026-11-06) es futura respecto a la información habitual de publicación, lo que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/hari12-hp/enzyme-hier-resnet-drfp-rxnfp
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
