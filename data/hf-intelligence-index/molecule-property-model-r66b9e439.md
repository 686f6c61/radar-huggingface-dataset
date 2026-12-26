# hf-intelligence-index/molecule-property-model-r66b9e439

## Resumen

Molecule property model r66b9e439 es un modelo de regresion sobre cadenas SMILES afinado a partir de ChemBERTa-zinc-base-v1 (`seyonec/ChemBERTa-zinc-base-v1`), un transformer basado en RoBERTa de 44,1 millones de parametros. Lo publica la organizacion `hf-intelligence-index` y resuelve una tarea muy concreta: predecir un unico valor escalar de un ensayo quimico interno (`num_labels=1`, `problem_type="regression"`) a partir de la representacion textual de una molecula.

Su relevancia practica radica en que se distribuye con pesos en formato safetensors y se carga con `transformers` estandar, sin `trust_remote_code`, con licencia MIT. Es un ejemplo de modelo pequeno, desplegable en CPU o en una GPU consumer, orientado a cribado virtual y a la integracion de predicciones quimicas en pipelines de datos.

El repositorio ocupa 0,2 GB y los pesos del modelo suman 44.104.705 parametros segun los metadatos del Hub. No se documentan resultados de benchmarks en la model card, ni elaboracion sobre el conjunto de datos de entrenamiento del ensayo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (Transformer encoder), base `seyonec/ChemBERTa-zinc-base-v1` |
| Parametros totales | 44.104.705 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible como limite oficial; el ejemplo de uso trunca a 128 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible; la entrada es SMILES, no lenguaje natural |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea (`pipeline_tag`) | text-classification (con cabeza de regresion, `num_labels=1`) |
| Tamano del repositorio | 0,2 GB |
| Carga con `trust_remote_code` | No requerido |
| Estrategia de pesos | Model soup: promedio de pesos de 4 semillas de entrenamiento |

## Arquitectura y entrenamiento

El modelo es un RoBERTa de 44 millones de parametros que parte del checkpoint ChemBERTa-zinc-base-v1, preentrenado sobre moleculas representadas como SMILES. Sobre ese backbone se anade una cabeza de clasificacion reconfigurada como regresion escalar (`num_labels=1`, `problem_type="regression"`), de modo que la salida es un tensor de forma `(len(smiles), 1)`.

El ajuste fino se realizo sobre un ensayo quimico interno del que la model card no detalla nombre, unidades de medida, rango de valores ni tamano del dataset. La tecnica destacable es el promediado de pesos (model soup) sobre cuatro semillas de entrenamiento, una practica habitual para reducir varianza entre ejecuciones y mejorar la calibracion de la regresion sin coste adicional en inferencia. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa, lo cual es coherente con un modelo de regresion de un solo paso. Tampoco se documenta la composicion del dataset de entrenamiento ni si hubo validacion fuera de dominio.

## Capacidades

- Regresion de un valor escalar por molecula a partir de su cadena SMILES.
- Tokenizacion y codificacion de SMILES con el tokenizador de RoBERTa/Transformer del backbone.
- Procesamiento por lotes con relleno y truncado (`padding=True`, `truncation=True`), con ejemplo explicito a 128 tokens.
- Inferencia via `AutoModelForSequenceClassification` de `transformers`, sin codigo remoto.
- Carga directa de pesos safetensors compatibles con el ecosistema Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modos de pensamiento.
- Capacidades multilingues: no aplica ni esta documentada; la entrada es notacion quimica.

## Casos de uso

- Cribado virtual de bibliotecas quimicas: dado un fichero de SMILES, el modelo devuelve un escalar por compuesto y permite ordenar candidatos antes de pasar a sintesis o ensayos reales. La ventaja es el coste de inferencia bajo (44M de parametros, lotes grandes en CPU o GPU small).
- Priorizacion en pipelines de descubrimiento de farmacos: integrar el modelo como etapa de filtro entre la enumeracion combinatoria de moleculas y modelos mas costosos (docking, simulaciones).
- Analisis de series de compuestos anadlogos: predecir el valor del ensayo para variantes estructurales de un hit y detectar zonas del espacio quimico con mayor valor predictivo.
- Integracion en cuadernos y scripts de quimioinformatica: la API de `transformers` (`AutoTokenizer` + `AutoModelForSequenceClassification`) permite sustituir un descriptor manual por una prediccion aprendida en unas pocas lineas.
- Control de calidad de datos: usar el modelo como estimador rapido para detectar valores atipicos en tablas de SMILES con resultados de ensayo ya medidos.
- Prototipado de modelos de regresion en SMILES: servir como linea base para comparar con arquitecturas de grafos (MPNN, GNN) o con modelos de mayor tamano sobre el mismo ensayo, gracias a la licencia MIT.
- Despliegue en entornos con recursos limitados: al residir en 0,2 GB de repositorio y 44M de parametros, es viable en contenedores pequenos o incluso en CPU para procesar lotes moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,18 GB solo por pesos (44,1M x 4 bytes), mas activaciones y batch; entorno de 0,5-1 GB en funcion del tamano de lote y de la longitud de secuencia.
- VRAM estimada en FP16/BF16: alrededor de 0,09 GB de pesos; sigue dominando el coste de activaciones con lotes grandes.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090) es suficiente; para lotes muy grandes o despliegue concurrente, A10, L4 o A100 resultan sobredimensionadas pero validas. Tambien es viable en CPU.
- Cabe sobradamente en GPU consumer de gama baja, incluso en iGPU con memoria unificada si el lote es pequeno.
- Opciones de despliegue: `transformers` (via de referencia, tal como figura en la model card), `vLLM` y `TGI` para servir con batching dinamico, `Ollama` o `llama.cpp` si se convierte a GGUF en tareas de clasificacion/regresion (no documentado por el autor).
- Latencia y throughput: no disponibles; se esperan decenas de miles de SMILES por segundo en GPU con lotes grandes, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molecule-property-model-r66b9e439 | 44,1M | no disponible (ejemplo a 128 tokens) | Regresion escalar sobre SMILES | MIT | Hugging Face, safetensors |
| seyonec/ChemBERTa-zinc-base-v1 | 44M | no disponible | Backbone preentrenado en SMILES | no disponible en la informacion | Hugging Face |
| Modelos de grafos moleculares (MPNN/GNN) | no disponible | no aplica | Regresion de propiedades moleculares | variable | bibliotecas de quimioinformatica |
| Modelos quimicos basados en LLM de mayor tamano | no disponible | no disponible | Prediccion y generacion | variable | Hugging Face |

La comparacion mas directa es con el backbone ChemBERTa original: este checkpoint anade una cabeza de regresion ajustada a un ensayo interno concreto, por lo que solo es util si el objetivo cae dentro de la distribucion de ese ensayo. Frente a modelos de grafos, la entrada basada en texto SMILES simplifica la infraestructura (se reutiliza el ecosistema `transformers`) a cambio de no modelar explicitamente la topologia molecular.

## Limitaciones y advertencias

- La salida corresponde a un ensayo interno no identificado en la model card: no se conocen unidades, rango, ni el dominio quimico de aplicacion, por lo que extrapolar el valor predicho fuera de ese contexto carece de garantias.
- No se documenta la composicion del dataset de entrenamiento ni el tamano del split de validacion, lo que impide evaluar sesgos de dominio (por ejemplo, sesgo hacia familias quimicas de ZINC).
- No hay metricas publicadas (R2, MAE, RMSE) que permitan verificar la calidad del ajuste.
- Riesgo de alucinacion entendido como prediccion de valores fuera de rango: la cabeza de regresion no esta acotada en la documentacion y podria devolver valores irreales para SMILES invalidos o atipicos.
- Entrada sensible a la tokenizacion de SMILES: canonizacion inconsistente entre compuestos puede degradar la prediccion; conviene normalizar antes de tokenizar.
- El truncado del ejemplo a 128 tokens sugiere que moleculas muy grandes pueden perder informacion estructural; no se documenta el limite real del backbone.
- Licencia MIT: uso comercial permitido sin restricciones adicionales documentadas, pero sigue siendo responsabilidad del usuario validar la idoneidad del modelo dentro de un flujo regulatorio o clinico.
- Para produccion en quimica aplicada conviene calibrar contra un conjunto local afectado y monitorizar la deriva del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/molecule-property-model-r66b9e439
- Modelo base: https://huggingface.co/seyonec/ChemBERTa-zinc-base-v1
- Repositorio de `transformers`: https://github.com/huggingface/transformers
