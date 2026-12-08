# gschottlender/graphmatch-bioactivity-models

## Resumen

GraphMatch Bioactivity es un repositorio de artefactos versionados que contiene los checkpoints preentrenados del proyecto `graphmatch-bioactivity`, una libreria de codigo abierto desarrollada por gschottlender para la prediccion de bioactividad molecular mediante redes neuronales de grafos. El modelo estima la bioactividad compartida entre pares de moleculas representadas como grafos moleculares procesados con RDKit, y se evalua mediante un protocolo de validacion leave-one-protein-out (LOPO) sobre proteinas retenidas de cinco familias Pfam.

El repositorio incluye tanto los pesos del modelo (en un registro empaquetado `graphmatch-bioactivity-models-v1.tar.gz`) como los conjuntos de evaluacion congelados necesarios para reproducir los experimentos LOPO reportados. La version v1 de evaluacion cubre 25 proteinas retenidas, con conjuntos balanceados 1:1 y desbalanceados 1:10 orientados a metricas de PR-AUC y enriquecimiento temprano.

Es relevante en el contexto del cribado virtual (virtual screening) y el descubrimiento de farmacos, donde los modelos de grafos ofrecen una alternativa a los descriptores moleculares clasicos. No obstante, se trata de un artefacto de investigacion con 0 descargas y sin pipeline declarado, por lo que su madurez de produccion es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (graph neural network, GraphMatch) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada basada en grafos moleculares) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Codigo fuente MIT; pesos y datos de evaluacion sujetos a los terminos de las fuentes upstream (no especificados) |
| Formato de pesos | Registro empaquetado `.tar.gz` (checkpoints); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

GraphMatch es una red neuronal de grafos que opera sobre representaciones de moleculas construidas con RDKit. El modelo estima bioactividad compartida para pares de moleculas y, segun la model card, no recibe secuencia de proteina durante la inferencia: la senal proteica se incorpora indirectamente a traves de los checkpoints especificos por familia y proteina retenida en el esquema LOPO.

El entrenamiento se articula en torno a un protocolo leave-one-protein-out sobre cinco familias Pfam, con conjuntos de evaluacion congelados y sin remuestreo. Los umbrales de decision almacenados en los checkpoints LOPO se seleccionaron sobre validacion, no sobre las etiquetas de test. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF/DPO (no aplicables en este dominio). Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de bioactividad compartida entre pares de moleculas representadas como grafos.
- Cribado virtual (virtual screening) de compuestos mediante puntuaciones de bioactividad estimada.
- Evaluacion reproductible mediante conjuntos congelados LOPO por familia Pfam y proteina retenida.
- Metricas orientadas a clases desbalanceadas: PR-AUC y enriquecimiento temprano sobre conjuntos 1:10.
- Interpretabilidad mediante mapas de atencion y oclusion (explican el comportamiento del modelo, no constituyen prueba de farmacoforo ni de modo de union fisico).
- Integracion con RDKit para la construccion de grafos moleculares.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Cribado virtual de librerias quimicas: el modelo puntua pares de moleculas para priorizar compuestos candidatos antes de ensayos experimentales, aprovechando su naturaleza de red de grafos sobre estructuras RDKit.
- Reproduccion de experimentos LOPO: investigadores pueden descargar los checkpoints y los conjuntos congelados `test_balanced.parquet` y `test_imbalanced_1to10.parquet` para replicar las metricas reportadas sin riesgo de contaminacion por remuestreo.
- Evaluacion de generalizacion a proteinas no vistas: el esquema leave-one-protein-out permite medir el rendimiento del modelo en proteinas retenidas de familias Pfam conocidas, util para estudiar transferibilidad.
- Analisis de enriquecimiento temprano en entornos desbalanceados: los conjuntos 1:10 permiten calcular PR-AUC y enriquecimiento temprano, metricas relevantes cuando los positivos son escasos, como en cribado real.
- Estudio de interpretabilidad de predicciones: mediante atencion y oclusion se puede inspeccionar que subestructuras moleculares contribuyen a la puntuacion, con las cautelas indicadas por el autor.
- Integracion en pipelines de descubrimiento con Python: la distribucion `graphmatch-bioactivity[models]` permite descargar modelos y datasets por linea de comandos, facilitando su inclusion en flujos automatizados de quimioinformatica.
- Analisis comparativo por familia Pfam: al disponer de checkpoints por familia y proteina retenida, se pueden comparar patrones de rendimiento entre familias (por ejemplo PF00069) y proteinas concretas (por ejemplo P28482).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (LOPO, 25 proteinas retenidas, cinco familias Pfam, metricas PR-AUC y enriquecimiento temprano) pero no incluye cifras numericas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,3 GB, lo que sugiere que los checkpoints son de tamano moderado, pero no se especifica el consumo en memoria por checkpoint ni por lote.
- GPU recomendadas: no disponible. Al ser una red neuronal de grafos de pequeno tamano aparente, es probable que quepa en GPUs de consumo, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: la via documentada es el paquete Python `graphmatch-bioactivity` con el extra `[models]` y los comandos `models download` y `datasets download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (prediccion de bioactividad con redes de grafos) ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- El modelo no recibe secuencia de proteina en inferencia; la especificidad proteica depende del checkpoint seleccionado segun familia y proteina retenida.
- Los pseudo-negativos, los registros de bioactividad y los pares derivados heredan los sesgos y las condiciones de licencia de sus fuentes upstream.
- La atencion y la oclusion explican el comportamiento del modelo, pero no son prueba de farmacoforo ni de modo de union fisico.
- Los umbrales de los checkpoints LOPO se seleccionaron sobre validacion; usarlos sobre otros datos requiere recalibracion.
- Los archivos de evaluacion estan congelados y no deben fusionarse con datos de entrenamiento al reportar rendimiento LOPO.
- Licencia ambigua para uso comercial: el codigo es MIT, pero los pesos y datos de evaluacion retienen los terminos y requisitos de atribucion de sus fuentes upstream; consultar la documentacion del proyecto antes de redistribuir o comercializar.
- Repositorio con 0 descargas y 0 likes, sin pipeline declarado: madurez y soporte comunitario limitados.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento multi-step.

## Enlaces

- Hugging Face: https://huggingface.co/gschottlender/graphmatch-bioactivity-models
- Repositorio del proyecto: https://github.com/gschottlender/graphmatch-bioactivity
