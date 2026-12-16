# bisectgroup/NovoMolGen_t5gemma_32m_selfies_atomwise_eadc0b8c

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico (chemical language models) preentrenados para la generacion de moleculas, desarrollada por bisectgroup. El checkpoint concreto `NovoMolGen_t5gemma_32m_selfies_atomwise_eadc0b8c` se basa en la arquitectura T5Gemma (un encoder-decoder derivado de Gemma) con aproximadamente 34,4 millones de parametros y esta especializado en la representacion SELFIES con un esquema de tokenizacion atomwise.

El modelo resuelve el problema de la generacion de moleculas validas y controlables mediante modelos de lenguaje, un area clave en descubrimiento de farmacos y diseno de materiales. Su relevancia tecnica reside en que se entrena bajo parametrizacion muP (maximal-update parameterization) con ancho base `d_base = 384`, lo que permite escalar el ancho del modelo sin reajustar hiperparametros de optimizacion, y en que emplea SELFIES, una representacion de moleculas garantizada sintacticamente valida, reduciendo la tasa de moleculas invalidas frente a SMILES.

Este checkpoint concreto tiene `d_model = 384`, por lo que el multiplicador de lectura muP es `logit_mult = 384 / 384 = 1`. La model card advierte explicitamente de que no debe muestrearse con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el hook de escalado muP, y recomienda cargar siempre mediante `load_novomolgen`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (transformer encoder-decoder) con parametrizacion muP |
| Parametros totales | 34.403.328 (~34,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico, representacion SELFIES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Dimension del modelo (d_model) | 384 |
| Multiplicador de lectura muP | 384 / d_model = 1 para este checkpoint |
| Tamano del repositorio | 1,2 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, un transformer encoder-decoder que adapta el bloque de Gemma a un esquema tipo T5, con atencion y normalizacion heredadas de la familia Gemma. El entrenamiento se realiza bajo parametrizacion muP con ancho base `d_base = 384`, lo que implica que las logits en bruto deben escalarse como `logits = raw_logits * (384.0 / d_model)` antes del muestreo. Para este checkpoint, al coincidir `d_model` con el ancho base, el factor es 1, pero la carga mediante `load_novomolgen` instala igualmente el hook de escalado para garantizar coherencia si el modelo se reutiliza o se compara con otras variantes de ancho distinto.

La especializacion del modelo es la generacion molecular en formato SELFIES con tokenizacion atomwise, es decir, tokenizacion a nivel de atomo en lugar de a nivel de caracter o de fragmento. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset quimico, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas en representacion SELFIES, con validez sintactica garantizada por la propia representacion.
- Modelado de lenguaje quimico condicionado (text2text-generation) mediante el esquema encoder-decoder de T5Gemma.
- Tokenizacion atomwise, adecuada para tareas de generacion y edicion a nivel de atomo.
- Escalado muP que facilita el entrenamiento y la transferencia entre anchos de modelo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; el modelo opera sobre el alfabeto SELFIES, no sobre lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SELFIES validas que pueden convertirse a SMILES y evaluarse con filtros de propiedad (Lipinski, QED) en pipelines de cribado virtual.
- Diseno de moleculas condicionado a propiedades: al ser un modelo text2text, puede condicionarse la generacion mediante prefijos o prompts que codifiquen restricciones estructurales o propiedades objetivo.
- Aumento de datos para modelos de quimica: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico en investigacion de materiales: muestreo de estructuras candidatas en dominios como electrolitos, polímeros o ligandos, aprovechando la validez sintactica de SELFIES.
- Linea base para estudios de escalado muP: al ser un checkpoint de 34,4 M con `d_model = 384`, sirve como referencia de ancho base para comparar variantes de mayor ancho entrenadas bajo la misma parametrizacion.
- Integracion en pipelines de generacion controlada: combinado con un modelo de recompensa o un filtro de validez, permite generar y seleccionar moleculas en bucle cerrado.
- Prototipado rapido en entornos con recursos limitados: con 34,4 M de parametros, la inferencia es viable en GPU de consumo, lo que facilita experimentacion academica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 138 MB solo para pesos (34,4 M x 4 bytes), mas activaciones y cache; en la practica, menos de 1 GB para inferencia con lotes pequenos.
- VRAM estimada en fp16/bf16: aproximadamente 69 MB para pesos; el cuello de botella sera el tamano del lote y la longitud de secuencia, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 y H100 son validas, aunque el modelo no aprovechara el paralelismo de las GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` con el hook muP); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. El repositorio ocupa 1,2 GB, lo que sugiere pesos adicionales o artefactos de entrenamiento no detallados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen t5gemma 32m (este) | 34,4 M | T5Gemma encoder-decoder, muP | no disponible | Apache-2.0 | Hugging Face (bisectgroup) |
| Modelos de lenguaje quimico basados en SELFIES (p. ej. variantes ChemGPT) | no disponible | transformer decoder | no disponible | variable | no disponible en esta busqueda |
| MolT5 (familia) | no disponible | T5 encoder-decoder | no disponible | Apache-2.0 | Hugging Face |
| ChemBERTa / MolBERT | no disponible | BERT encoder | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada; la comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP produce logits con temperatura efectiva incorrecta en modelos con `d_model != 384`. En este checkpoint el factor es 1, pero se recomienda cargar siempre con `load_novomolgen`.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datasets quimicos, puede sobrerrepresentar espacios quimicos presentes en las fuentes de entrenamiento.
- Riesgo de alucinacion: aunque SELFIES garantiza validez sintactica, no garantiza viabilidad quimica, estabilidad ni propiedades deseadas; las moleculas generadas deben filtrarse.
- Limitaciones de contexto e idioma: no se documenta longitud de contexto ni soporte multilingue; el modelo no es un modelo de lenguaje natural.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de aviso de licencia.
- Caveat de produccion: el repositorio pesa 1,2 GB frente a los ~138 MB de pesos en fp32, lo que indica artefactos adicionales no documentados; verificar el contenido antes de desplegar.
- Cero descargas y cero likes en el momento de la consulta: modelo muy reciente (creado en diciembre de 2026) sin validacion comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_selfies_atomwise_eadc0b8c
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este checkpoint.
