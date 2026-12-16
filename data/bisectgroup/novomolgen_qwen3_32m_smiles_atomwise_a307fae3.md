# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_a307fae3

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_a307fae3 es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) desarrollado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. Se construye sobre la arquitectura Qwen3 con aproximadamente 31,9 millones de parametros y se distribuye en formato safetensors bajo licencia Apache 2.0, compatible con la libreria transformers y con text-generation-inference.

El modelo emplea parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`, lo que permite escalar hiperparametros entre anchuras de red. En este checkpoint concreto (`d_model = 384`) el multiplicador de lectura muP es `logit_mult = 384 / 384 = 1`, por lo que no se aplica correccion adicional en la temperatura efectiva de los logits. La variante "atomwise" sugiere un enfoque de generacion a nivel de atomo sobre SMILES, aunque la model card no detalla el esquema exacto de tokenizacion.

Su relevancia radica en ser un modelo pequeno y ligero (32M de parametros) especializado en generacion molecular, lo que facilita despliegue en entornos con recursos limitados para tareas de quimioinformatica como generacion de librerias, filtrado y exploracion de espacio quimico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 31.928.064 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo especializado en SMILES, no en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 384 |
| Multiplicador de lectura muP | 1 (384/384) |
| Tamano del repositorio | 1.3 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, con `d_model = 384` y 31,9 millones de parametros totales. Se entrena bajo parametrizacion muP con anchura base `d_base = 384`, un esquema que permite transferir hiperparametros optimos entre modelos de distinta anchura y que exige aplicar un multiplicador de lectura `logit_mult = 384 / d_model` sobre los logits antes del muestreo. Para este checkpoint el multiplicador es 1, por lo que la salida cruda coincide con la calibrada.

La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP, y recomienda cargar el modelo mediante `load_novomolgen`, que instala el hook de escalado de lectura muP automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante "smiles_atomwise" indica representacion SMILES con generacion a nivel de atomo, pero no se detallan los pormenores del tokenizador.

## Capacidades

- Generacion de texto en el dominio quimico: produce cadenas SMILES correspondientes a moleculas validas.
- Generacion molecular atomwise: la variante "atomwise" sugiere construccion secuencial atomo a atomo sobre la representacion SMILES.
- Modelado de lenguaje causal: al ser un transformer decoder-only, soporta generacion autoregresiva y scoring de secuencias.
- Compatibilidad con text-generation-inference y endpoints compatibles, lo que facilita su despliegue como servicio de generacion.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no es un modelo de lenguaje natural general).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de librerias moleculares: muestrear decenas de miles de SMILES desde el modelo para construir librerias virtuales destinadas a cribado virtual en descubrimiento de farmacos, aprovechando su ligereza para generar a gran escala.
- Filtrado y priorizacion de candidatos: usar el modelo para puntuar secuencias SMILES (log-likelihood) y priorizar moleculas plausibles frente a estructuras quimicamente improbables antes de costosos calculos de docking.
- Exploracion de espacio quimico alrededor de scaffolds: condicionar la generacion con prefijos SMILES para generar analogos de una molecula semilla y explorar variantes estructurales.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado de 32M de parametros, sirve como base para ajuste fino supervisado en conjuntos de moleculas con propiedades objetivo (solubilidad, toxicidad, afinidad), con requisitos de GPU modestos.
- Prototipado en pipelines de quimioinformatica: integrar el modelo en scripts de RDKit para generar, validar y filtrar moleculas en un bucle automatizado de diseno generativo.
- Servicio de inferencia ligero: desplegar el modelo con text-generation-inference o transformers en una GPU consumer para ofrecer generacion molecular como API interna en un laboratorio o equipo de investigacion.
- Investigacion sobre muP en modelos quimicos: utilizar el checkpoint como referencia para estudiar el escalado de hiperparametros y la calibracion de logits en modelos de lenguaje especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 (4 bytes/parametro) aproximadamente 128 MB de pesos; en fp16/bf16 aproximadamente 64 MB; con cuantizacion int8 aproximadamente 32 MB. El repositorio ocupa 1.3 GB, lo que sugiere que incluye artefactos adicionales (posiblemente tokenizador, configuraciones o pesos en varios formatos), pero los pesos del modelo en si son muy ligeros.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (carga via `load_novomolgen` con el hook muP), text-generation-inference (el modelo declara `text-generation-inference` en tags), endpoints compatibles. No se han publicado variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (32M) se espera baja latencia, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise (este) | 31,9M | no disponible | Apache 2.0 | Hugging Face | Especializado en SMILES, muP, atomwise |
| Modelos quimicos tipo ChemBERTa / MolT5 | no disponible en esta ficha | no disponible | variable | Hugging Face | No se dispone de datos comparativos en la informacion proporcionada |
| LLMs generales pequenos (p. ej. Qwen3 0.5B) | ~500M | no disponible | variable | Hugging Face | No especializados en quimica; no comparables directamente |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de generacion molecular. La comparativa cualitativa indica que este modelo es un checkpoint especializado y ligero (32M), orientado a SMILES, con licencia permisiva Apache 2.0, lo que lo diferencia de LLMs generales de mayor tamano no entrenados en el dominio quimico.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre datos quimicos, puede reflejar sesgos del dataset de moleculas utilizado (sobrerrepresentacion de ciertos scaffolds o espacios quimicos).
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente validas pero quimicamente inestables o no sintetizables; se recomienda validacion con RDKit y filtros de propiedades.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta orientado a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se identifican restricciones adicionales en la informacion disponible.
- Caveat critico de produccion: es obligatorio aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`). Para este checkpoint es 1, pero si se reutiliza el codigo con otras anchuras, no aplicar el escalado produce temperaturas efectivas incorrectas. Cargar siempre via `load_novomolgen` o aplicar el hook manualmente.
- El modelo depende de codigo externo (`src.utils.runtime`) no incluido en el repositorio de Hugging Face segun la model card; es necesario disponer de ese codigo para la carga recomendada.
- No se han publicado benchmarks ni metricas de validez molecular, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_a307fae3
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
