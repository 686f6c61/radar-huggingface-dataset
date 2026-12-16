# mertefesensoy/SolGraph-6M-AqSolDB

## Resumen

SolGraph 6.4M es un modelo de grafos de tipo graph transformer desarrollado por mertefesensoy (con Atilla A como colaborador de investigacion) que predice la solubilidad acuosa de compuestos quimicos a partir de su representacion SMILES. El modelo devuelve logS, el logaritmo en base 10 de la solubilidad en mol/L, de modo que una unidad de diferencia equivale a un factor de diez en concentracion. Con 6.403.953 parametros entrenables y un checkpoint de 25,6 MB, es la variante mas pequena de la familia SolGraph, disenada para inferencia en CPU sin GPU ni token de Hugging Face.

El modelo se entrena sobre AqSolDB (con MOSES como dataset adicional en el ecosistema de tags) y se evalua con una particion por scaffolds moleculares, un criterio mas exigente que una division aleatoria porque evita que estructuras relacionadas aparezcan a la vez en entrenamiento y test. Su relevancia practica esta en la quimioinformatica de bajo coste: permite estimar propiedades acuosas en pipelines de cribado masivo donde no hay presupuesto de GPU, con un error medio absoluto de 0,8039 logS en el conjunto de test.

La ficha describe un modelo de regresion sobre grafos, no un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y sus entradas son cadenas SMILES validas de una sola estructura con entre 1 y 128 atomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph transformer (red neuronal sobre grafos moleculares, 8 bloques transformer segun la demo de entrenamiento) |
| Parametros totales | 6.403.953 parametros entrenables (6.404.008 en metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada limitada a 1-128 atomos por molecula |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors de 25,6 MB, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No aplica (entrada SMILES; tag de idioma `zxx`, sin contenido linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), state dictionary de PyTorch |

## Arquitectura y entrenamiento

SolGraph 6.4M es un graph transformer en PyTorch que procesa grafos moleculares construidos con RDKit a partir de SMILES. La model card menciona explicitamente 8 bloques transformer en la visualizacion de una pasada forward, y los tags del repositorio incluyen `graph-transformer`, `graph-neural-network` y `self-supervised-learning`. El modelo produce una unica salida escalar de regresion (logS). El repositorio incluye `config.json` con la arquitectura, ademas de `model.py`, `graphs.py` y `predict.py` como codigo de referencia.

El entrenamiento utiliza AqSolDB como dataset principal de solubilidad acuosa, con MOSES listado como dataset secundario en los metadatos. La evaluacion emplea una particion por scaffolds con semilla 442 y 505 grupos de scaffolds, lo que deja 1.452 moleculas en test. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO (no aplicables a un modelo de regresion de este tipo). El autor indica que el modelo descarta la estereoquimica y no toma pH, temperatura ni forma solida como entradas. Existe una familia de tres checkpoints (6.4M, 38M V1 y 38M V2) evaluados sobre el mismo conjunto de test.

## Capacidades

- Prediccion de solubilidad acuosa (logS) a partir de una cadena SMILES valida de una unica estructura.
- Procesamiento de moleculas de entre 1 y 128 atomos; no admite wildcards.
- Inferencia en CPU sin GPU ni token de Hugging Face, con checkpoint de 25,6 MB.
- Carga unica de pesos reutilizable para multiples estructuras en la misma sesion.
- Interfaz de linea de comandos (`predict.py`) y API de Python (`load_model`, `predict`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No procesa imagenes, audio ni datos multimodales.
- No incorpora pH, temperatura, forma solida ni estereoquimica como variables de entrada.

## Casos de uso

- Cribado virtual de bibliotecas quimicas: el modelo evalua miles de SMILES en CPU para priorizar compuestos con mayor solubilidad acuosa antes de sintesis o ensayos experimentales, gracias a su tamano reducido y a la ausencia de requisitos de GPU.
- Filtrado previo en pipelines de descubrimiento de farmacos: se descartan candidatos con logS muy bajo en fases tempranas, reduciendo el coste de caracterizacion experimental posterior.
- Ensenanza de quimioinformatica: el notebook `quickstart.ipynb` y la demo de 83 segundos permiten ilustrar el flujo SMILES a grafo molecular a prediccion de propiedad con un modelo pequeno y reproducible.
- Comparacion de metodos en investigacion: sirve como linea base ligera frente a modelos de grafos mas grandes (38M V1 y V2) sobre la misma particion de scaffolds de AqSolDB.
- Integracion en herramientas de escritorio o notebooks sin GPU: al ejecutarse en CPU con PyTorch y RDKit, encaja en entornos de laboratorio con recursos limitados.
- Analisis de sensibilidad estructural: la visualizacion de cambios en estados ocultos por capa (demo de entrenamiento) permite explorar como el modelo representa atomos individuales, aunque el autor advierte que no establece importancia causal.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre AqSolDB, particion por scaffolds (1.452 moleculas, 505 grupos, semilla 442):

| Metrica | Valor |
|---|---|
| MAE (logS) | 0,803863 |
| RMSE (logS) | 1,092332 |
| R² | 0,817752 |

Comparativa entre releases de la familia SolGraph sobre el mismo conjunto de test:

| Modelo | Caracteristica | MAE ↓ | RMSE ↓ | R² ↑ |
|---|---|---:|---:|---:|
| SolGraph 6.4M | Modelo compacto para CPU | 0,8039 | 1,0923 | 0,8178 |
| SolGraph 38M V1 | Encoder mayor que 6.4M | 0,8079 | 1,0728 | 0,8242 |
| SolGraph 38M V2 | Checkpoint V3, cinco cabezas de salida | 0,7369 | 1,0250 | 0,8395 |

El autor indica que el intervalo bootstrap pareado al 95 % para la mejora de MAE de V2 excluye cero frente a 6.4M e incluye cero frente a V1. En la distribucion de errores de 6.4M, 605 predicciones quedaron dentro de 0,5 logS y 102 superaron 2 logS de error. Ejemplo retenido: para A-100 el modelo predice -4,6255 logS frente a -4,9529 reportado en AqSolDB.

## Requisitos de hardware

- VRAM estimada: no disponible; el checkpoint de 25,6 MB y 6,4M de parametros cabe holgadamente en cualquier GPU y en memoria de CPU.
- GPU recomendadas: no se especifican; el autor disena el modelo para CPU y menciona `device="cuda"` como opcion si hay PyTorch con CUDA y GPU NVIDIA.
- Cabe en GPU consumer: si, en cualquier GPU NVIDIA con CUDA, aunque no es necesario.
- Opciones de despliegue: PyTorch 2.9.1 + RDKit 2025.3.6 + safetensors 0.8.0 + huggingface_hub; scripts propios `predict.py`, `model.py` y `graphs.py`. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de grafos).
- Latencia y throughput: no disponibles. La model card indica que la demo acelera pasos reales del optimizador y ralentiza una pasada forward por 8 bloques transformer, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | MAE (logS) | R² | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SolGraph 6.4M | 6,4M | 1-128 atomos | 0,8039 | 0,8178 | MIT | Hugging Face |
| SolGraph 38M V1 | 38M (aprox. segun nombre) | No disponible | 0,8079 | 0,8242 | No disponible en esta ficha | Hugging Face |
| SolGraph 38M V2 | 38M (aprox. segun nombre) | No disponible | 0,7369 | 0,8395 | No disponible en esta ficha | Hugging Face |
| Otros modelos de prediccion de solubilidad | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a la propia familia SolGraph porque la informacion proporcionada no incluye resultados de modelos externos de prediccion de solubilidad acuosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo se evalua solo sobre AqSolDB y su generalizacion a quimicas fuera de esa distribucion no esta cuantificada.
- Riesgo de alucinacion: no aplica en sentido linguistico, pero si existe riesgo de predicciones erroneas; 102 de las 1.452 moleculas de test superaron 2 logS de error.
- Limitaciones de contexto o idioma: entrada restringida a SMILES validos de una estructura con 1-128 atomos; no admite wildcards; descarta estereoquimica; no acepta pH, temperatura ni forma solida.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion; el autor no impone restricciones adicionales documentadas.
- Caveats para produccion: el autor indica explicitamente que los resultados son para comparaciones de investigacion y docencia, y que el modelo no puede establecer absorcion de farmacos, toxicidad, seguridad ni dosificacion. Los benchmarks son autodeclarados y no verificados. La prediccion de A-100 (-4,6255 frente a -4,9529) muestra errores de casi 0,33 logS incluso en ejemplos retenidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB
- Notebook de inicio rapido: https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB/blob/main/quickstart.ipynb
- Demo en video (83 s): https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB/resolve/main/SolGraph-6M.mp4
- Coleccion SolGraph: https://huggingface.co/collections/mertefesensoy/solgraph-aqueous-solubility-from-smiles-6b1dc1d80a6b14db7fdc00b1
- Pesos: https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB/resolve/main/model.safetensors?download=true
- Evaluacion JSON: https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB/blob/main/evaluation.json
- Instrucciones de entrenamiento: https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB/blob/main/RUN.md
- Arquitectura: https://huggingface.co/mertefesensoy/SolGraph-6M-AqSolDB/blob/main/config.json
- SolGraph 38M V1: https://huggingface.co/mertefesensoy/SolGraph-38M-AqSolDB
- SolGraph 38M V2: https://huggingface.co/mertefesensoy/SolGraph-38M-V2
- Comparativa pareada V2: https://huggingface.co/mertefesensoy/SolGraph-38M-V2/blob/main/comparison.md
- Version original de V2: https://huggingface.co/mertefesensoy/SolGraph-38M-V2/tree/v2-original
- Colaborador: https://huggingface.co/Atilla-V-A
- Dataset AqSolDB: https://huggingface.co/datasets/maomlab/AqSolDB
- Dataset MOSES: https://huggingface.co/datasets/katielink/moses
