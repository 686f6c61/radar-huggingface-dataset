# aryan-f/DreaMS

## Resumen

DreaMS (Deep Representations Empowering the Annotation of Mass Spectra) es un modelo de extraccion de caracteristicas (feature extraction) especializado en espectrometria de masas, desarrollado originalmente por el laboratorio Pluskal y empaquetado para la libreria Transformers por el usuario aryan-f. El modelo transforma espectros de masas (MS1 y MS2) en embeddings densos de 1024 dimensiones que pueden usarse para tareas de metabolomica como agrupamiento de espectros, busqueda de similitud, anotacion de compuestos o aprendizaje supervisado sobre representaciones.

El repositorio contiene unicamente los tensores de pesos (116.051.429 parametros, unos 116 millones) junto con una reimplementacion ligera del encoder que reproduce exactamente las salidas del modelo original, evitando las dependencias pesadas asociadas al uso de `pickle` en los checkpoints oficiales. Se carga con `trust_remote_code=True` y requiere solo `torch`, `transformers>=5` y `numpy`.

Es relevante porque ofrece una via limpia y reproducible de usar DreaMS dentro del ecosistema Hugging Face, sin necesidad de instalar el stack original completo. No es un modelo generativo ni conversacional: su proposito es producir representaciones de espectros para downstream tasks en metabolomica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (reimplementacion del encoder DreaMS original) |
| Parametros totales | 116.051.429 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 101 tokens por espectro (100 picos + token precursor en MS2) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico, opera sobre espectros de masas) |
| Licencia | MIT |
| Formato de pesos | safetensors (tambien `.pth` para los pesos standalone) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer que procesa espectros de masas como secuencias de tokens. Cada pico se representa mediante su relacion m/z e intensidad, y en espectros MS2 se antepone un token precursor con coordenadas `(precursor_mz, 1.1)`. La secuencia se fija siempre a 101 tokens (100 picos mas el precursor en MS2) porque el mecanismo de atencion enmascara los tokens de relleno solo como queries, de modo que la longitud de padding afecta al resultado. La dimension del embedding de salida es 1024.

El preprocesamiento reproduce la receta original: para MS2 se conservan los 100 fragmentos mas intensos por debajo de m/z 1000 ordenados por m/z, con intensidades escaladas respecto al pico base; para MS1 no hay precursor, se normaliza por TIC y se ordenan los 100 picos mas intensos por intensidad decreciente, tomando el estado del pico base como embedding. El repositorio no documenta el volumen de datos de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO (no procede en un modelo de representacion). La innovacion destacable es el empaquetado limpio: pesos en safetensors mas una reimplementacion del encoder cuyas salidas coinciden exactamente con las del modelo original.

## Capacidades

- Extraccion de embeddings de espectros de masas MS1 y MS2 (vector de 1024 dimensiones por espectro).
- Procesamiento de lotes irregulares (ragged batches) de espectros mediante el processor integrado.
- Centroideado automatico de espectros en modo profile (`centroided=False`).
- Normalizacion interna de intensidades (escalado al pico base en MS2, normalizacion TIC en MS1).
- Generacion de representaciones aptas para similitud coseno, agrupamiento, clasificacion y regresion downstream.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales genericas.

## Casos de uso

- Busqueda de similitud espectral: calcular embeddings de una libreria de referencia y de espectros desconocidos para recuperar los candidatos mas proximos por distancia en el espacio de 1024 dimensiones, acelerando la identificacion de compuestos.
- Anotacion de metabolitos desconocidos: usar los embeddings como entrada de un clasificador entrenado sobre espectros anotados para predecir clase quimica o familia estructural.
- Agrupamiento no supervisado de muestras: agrupar espectros MS1/MS2 de un experimento metabolomico para detectar patrones o clusters de compuestos co-ocurrentes.
- Control de calidad de datos espectrometricos: detectar espectros anomalos o duplicados comparando sus embeddings con los del resto del lote.
- Preentrenamiento de modelos downstream: emplear los embeddings como features congeladas en pipelines de aprendizaje supervisado con pocas etiquetas.
- Integracion en pipelines de analisis metabolomico: sustituir el stack original de DreaMS por esta version ligera dentro de flujos existentes basados en Transformers, reduciendo dependencias.
- Indexacion y recuperacion a gran escala: precalcular embeddings de grandes repositorios espectrales y servirlos en un motor de busqueda vectorial para consultas en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 116 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,5 GB; en fp16 o bf16 baja a unos 0,25 GB, mas el overhead de activaciones, que es reducido dado el contexto fijo de 101 tokens.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3090, RTX 4090, A100 o H100 sobredimensionan ampliamente el modelo. Tambien puede ejecutarse en CPU para lotes pequenos.
- Cabe en cualquier GPU consumer, incluidas tarjetas con 4-8 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: carga nativa via `transformers` con `AutoModel` y `AutoProcessor` (requiere `trust_remote_code=True`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano y la longitud fija de secuencia se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DreaMS (aryan-f/DreaMS) | 116 M | 101 tokens (espectro) | Embeddings de espectros de masas | MIT | Hugging Face |
| DreaMS original (pluskal-lab) | no disponible | 101 tokens (espectro) | Embeddings de espectros de masas | no disponible | GitHub / checkpoints oficiales |
| Alternativas de espectrometria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no generativo: no produce texto ni responde a instrucciones; solo genera embeddings.
- Longitud de secuencia fija de 101 tokens; el padding afecta al resultado, por lo que hay que respetar el preprocesamiento exacto para reproducir las salidas.
- No se deben mezclar espectros MS1 y MS2 en una misma llamada.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar `*_dreams.py` antes de usarlo en produccion.
- No hay informacion publicada sobre sesgos, tasas de alucinacion (no aplica a un modelo de representacion) ni sobre la composicion del dataset de entrenamiento.
- La licencia MIT permite uso comercial, pero el autor del empaquetado no documenta garantias sobre la equivalencia numerica con los pesos originales mas alla de su afirmacion en la model card.
- El rendimiento downstream depende de la calidad del preprocesamiento y de la calibracion de los centroides en espectros profile.

## Enlaces

- Hugging Face: https://huggingface.co/aryan-f/DreaMS
- Repositorio original DreaMS: https://github.com/pluskal-lab/DreaMS
