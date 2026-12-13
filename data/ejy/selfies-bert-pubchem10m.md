# ejy/SELFIES-BERT-PubChem10M

## Resumen

SELFIES-BERT-PubChem10M es un modelo de lenguaje molecular de tipo BERT entrenado desde cero por el usuario ejy sobre el conjunto de datos PubChem10M, pero utilizando la representación molecular SELFIES (Self-Referencing Embedded Strings) en lugar de SMILES. SELFIES es una codificación de cadenas que garantiza la validez sintáctica de cualquier molécula generada, lo que elimina uno de los principales problemas de los modelos basados en SMILES: la producción de cadenas inválidas. El modelo se publica como un encoder BERT estándar de 109.514.810 parámetros (aproximadamente 110 millones), orientado a la extracción de embeddings moleculares para tareas downstream.

La arquitectura es un transformer encoder BERT clásico con objetivo de preentrenamiento fill-mask (masked language modeling). El tokenizador se entrenó con un alfabeto SELFIES semánticamente robusto, lo que permite que el modelo opere sobre una representación química canónica y válida por construcción. El modelo se entrenó durante 3 épocas con un batch total de 64 en 2 GPUs, usando el script `run_mlm.py` de los ejemplos de Hugging Face.

Es relevante para investigadores en quimioinformática y descubrimiento de fármacos que necesiten representaciones moleculares densas para tareas como predicción de toxicidad, afinidad de unión o propiedades fisicoquímicas, sin depender de descriptores手工. Su principal limitación es la ausencia de benchmarks publicados y de una licencia declarada, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.514.810 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors, pytorch |

## Arquitectura y entrenamiento

El modelo es un BERT base entrenado desde cero (scratch) con objetivo de masked language modeling sobre cadenas SELFIES. El tokenizador se construyó con un alfabeto SELFIES semánticamente robusto, lo que garantiza que las cadenas generadas o enmascaradas sean siempre moléculas válidas. El entrenamiento se realizó sobre el split completo del dataset PubChem10M (aproximadamente 10 millones de moléculas) convertido a SELFIES, con 3 épocas, learning rate 5e-05, batch total de 64 (32 por dispositivo en 2 GPUs), optimizador Adam con betas (0.9, 0.999) y scheduler lineal. No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de dominio científico.

La innovación principal no está en la arquitectura (BERT estándar) sino en la elección de SELFIES como representación: a diferencia de SMILES, cualquier cadena SELFIES es sintácticamente válida, lo que reduce el espacio de salida inválido y facilita tareas de generación y enmascaramiento. El modelo se entrenó en el servicio HPC Baskerville (Universidad de Birmingham) con Transformers 4.27.0.dev0, PyTorch 1.13.1+cu117, Datasets 2.9.0 y Tokenizers 0.13.2.

## Capacidades

- Extraccion de embeddings moleculares densos a partir de cadenas SELFIES.
- Relleno de tokens enmascarados (fill-mask) sobre representaciones SELFIES, util para preentrenamiento y aumentacion de datos.
- Representacion de moleculas para tareas downstream de regresion y clasificacion (afinidad de union, toxicidad, propiedades fisicoquimicas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica; el modelo opera sobre un alfabeto quimico, no sobre lenguaje natural.
- Capacidades especiales: tokenizador basado en alfabeto SELFIES valido por construccion.

## Casos de uso

- Prediccion de toxicidad: usar los embeddings del encoder como features de entrada a un clasificador ligero (p. ej. regresion logistica o MLP) entrenado sobre un dataset etiquetado de toxicidad, aprovechando que el modelo ya ha visto 10 millones de moleculas de PubChem.
- Prediccion de afinidad de union: extraer embeddings de ligandos en SELFIES y alimentar un modelo de regresion para estimar constantes de afinidad frente a una diana terapeutica concreta.
- Filtrado virtual de librerias quimicas: calcular embeddings de una libreria de compuestos y usar similitud coseno o clustering para preseleccionar candidatos antes de simulaciones de docking, reduciendo el coste computacional.
- Aumentacion de datos moleculares: emplear el objetivo fill-mask para generar variantes enmascaradas de una molecula y estudiar regiones relevantes de la estructura, o como preentrenamiento auxiliar en pipelines propios.
- Busqueda de similitud molecular: indexar embeddings de una base de datos de compuestos y realizar busquedas por vecino mas cercano para identificar analogos estructurales.
- Modelado de propiedades fisicoquimicas: regresar solubilidad, logP o punto de fusion a partir de embeddings con un cabezal supervisado, como alternativa a descriptores手工.
- Preentrenamiento base para fine-tuning: partir de estos pesos como inicializacion en tareas de quimioinformatica con pocos datos etiquetados, dado el preentrenamiento sobre PubChem10M.

## Benchmarks y rendimiento

El autor declara en la model card los siguientes resultados sobre el conjunto de evaluacion del preentrenamiento (masked language modeling):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0.1290 |
| Accuracy (evaluacion) | 0.9544 |

No se han publicado resultados en benchmarks estandar de quimioinformatica (p. ej. MoleculeNet, BBBP, Tox21) en la informacion disponible. El model-index del autor no contiene resultados adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (110 M parametros x 4 bytes), mas overhead de activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para procesar lotes grandes de moleculas se recomienda A100 o H100 por throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers (PyTorch), vLLM no aplica de forma nativa para fill-mask, llama.cpp no soporta BERT de forma directa, TGI no soporta fill-mask, Ollama no aplica. El despliegue natural es via `transformers` con `AutoModel` y `AutoTokenizer`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Representacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SELFIES-BERT-PubChem10M (este) | 109,5 M | no disponible | SELFIES | no disponible | Hugging Face |
| ChemBERTa (SMILES, PubChem-10M) | ~44 M (RoBERTa-base reducido) | 512 tokens tipico | SMILES | MIT (segun publicacion original) | Hugging Face |
| MolBERT | ~110 M | 512 tokens tipico | SMILES | no disponible | Hugging Face |
| SMILES-BERT | ~110 M | 512 tokens tipico | SMILES | no disponible | Hugging Face |

La comparativa se basa en la categoria (encoders BERT para moleculas preentrenados sobre PubChem); los datos de contexto y licencia de los alternativos deben verificarse en sus respectivas model cards. La diferencia clave de este modelo es el uso de SELFIES en lugar de SMILES, lo que garantiza validez sintactica de las cadenas.

## Limitaciones y advertencias

- No se ha declarado licencia, lo que impide determinar si el uso comercial esta permitido; es un riesgo legal para produccion.
- No se han publicado benchmarks en tareas downstream estandar (MoleculeNet, Tox21, BBBP), por lo que el rendimiento real en aplicaciones concretas es desconocido.
- El modelo es un encoder de dominio quimico: no genera texto en lenguaje natural ni soporta conversacion, tool calling ni agentes.
- Riesgo de alucinacion en el sentido de que el fill-mask puede producir tokens plausibles pero quimicamente no deseados; la validez SELFIES garantiza sintaxis, no significado quimico.
- Longitud de contexto no documentada; asumir el maximo tipico de BERT (512 tokens) es una suposicion no confirmada.
- Entrenado solo con 3 epocas y sin datos de evaluacion downstream publicos; puede requerir fine-tuning sustancial para tareas especificas.
- El dataset PubChem10M puede contener sesgos de cobertura hacia ciertas familias quimicas, lo que afectaria a la generalizacion.
- El modelo se creo en 2023 y se actualizo en 2026; verificar la version de pesos antes de usarlo en produccion.
- No se documenta el vocabulario ni el tamano maximo de secuencia en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ejy/SELFIES-BERT-PubChem10M
- Dataset PubChem10M: https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/pubchem_10m.txt.zip
- Repositorio SELFIES: https://github.com/aspuru-guzik-group/selfies
- Script de entrenamiento run_mlm.py: https://raw.githubusercontent.com/huggingface/transformers/main/examples/pytorch/language-modeling/run_mlm.py
- Baskerville HPC: https://www.baskerville.ac.uk/
- Articulo de revision sobre LLMs y agentes en quimica (menciona SELFIES y BERT): https://arxiv.org/html/2407.01603v3
