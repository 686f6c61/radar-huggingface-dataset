# bisectgroup/NovoMolGen_t5gemma_157m_selfies_atomwise_b9a39d00

## Resumen

NovoMolGen_t5gemma_157m_selfies_atomwise_b9a39d00 es un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se basa en la arquitectura t5gemma (una variante encoder-decoder derivada de Gemma) con 163.201.536 parametros totales y esta especializado en generacion molecular a partir de representaciones SELFIES, segun indica el sufijo del identificador.

El modelo resuelve el problema de la generacion de moleculas validas mediante modelos de lenguaje: traduce y genera secuencias SELFIES (representaciones de cadenas moleculares que garantizan validez sintactica) usando un encoder-decoder de transformers. Es relevante para investigacion en descubrimiento de farmacos y diseno molecular asistido por IA, donde se necesitan modelos ligeros (157M de parametros) que puedan ejecutarse en hardware modesto.

Una particularidad tecnica importante es que todos los modelos NovoMolGen se entrenan bajo parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384. Para este checkpoint, con d_model = 768, el multiplicador de logits es 384/768 = 0.5, por lo que debe cargarse mediante el helper `load_novomolgen` para aplicar correctamente el escalado de lectura muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, familia Gemma) |
| Parametros totales | 163.201.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante de tipo encoder-decoder construida sobre Gemma, orientada a tareas de text2text-generation. El checkpoint tiene 163.201.536 parametros y un ancho de modelo (d_model) de 768, segun se deduce del factor de escalado muP indicado en la model card (logit_mult = 384/768 = 0.5).

El entrenamiento se realizo bajo maximal-update parameterization (muP) con ancho base d_base = 384. Esta parametrizacion permite transferir hiperparametros de forma estable entre distintos anchos de modelo, pero exige aplicar un multiplicador de logits (`logits = raw_logits * (384.0 / d_model)`) en la lectura de salida. En este checkpoint el factor es 0.5. La model card advierte explicitamente que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits seria incorrecta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SELFIES (representaciones de cadenas moleculares validas por construccion).
- Tareas de text2text-generation aplicadas a quimica computacional.
- Generacion molecular condicionada (el sufijo "atomwise" sugiere condicionamiento a nivel de atomo, aunque no se detalla en la model card).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingues.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Generacion de moleculas candidatas para descubrimiento de farmacos: el modelo genera secuencias SELFIES validas que pueden convertirse a estructuras moleculares para cribado virtual, aprovechando que SELFIES garantiza validez sintactica.
- Exploracion de espacio quimico en investigacion: con 157M de parametros puede ejecutarse en GPU de consumo para generar y muestrear grandes lotes de moleculas en estudios de diseno molecular.
- Filtrado y priorizacion de candidatos: integrar el modelo en pipelines de generacion masiva de moleculas seguida de evaluacion con descriptores quimicos o docking.
- Prototipado academico de modelos generativos en quimica: su tamano reducido y licencia Apache 2.0 facilitan su uso como linea base en investigacion reproducible.
- Fine-tuning para dominios quimicos especificos: el checkpoint preentrenado puede adaptarse a familias de compuestos concretas (farmacos, materiales, polimeros) con datasets propios.
- Generacion condicionada atomwise: si el checkpoint efectivamente implementa condicionamiento atomwise, puede usarse para diseno guiado por fragmentos o subestructuras (no confirmado en la documentacion disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,65 GB solo para pesos (163M x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,33 GB para pesos.
- Cabe con holgura en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (con el helper `load_novomolgen` para el escalado muP), y potencialmente vLLM/TGI si soportan la arquitectura t5gemma (no confirmado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_157m (este) | 163.201.536 | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Otros modelos de generacion molecular (p. ej. ChemGPT, MolT5) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

No se dispone de datos comparativos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de secuencias, puede producir SELFIES sintacticamente validos pero quimicamente poco probables o inestables; requiere validacion posterior con herramientas quimicas.
- Escalado muP obligatorio: no muestrear con `AutoModelForCausalLM`/`AutoModelForSeq2SeqLM` sin aplicar el multiplicador de logits (0.5 para d_model = 768); de lo contrario la temperatura efectiva es incorrecta.
- Idiomas soportados no documentados; el modelo esta orientado a secuencias SELFIES, no a texto natural multilingue.
- Longitud de contexto no disponible, lo que limita el diseno de pipelines que requieran secuencias moleculares largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye con 0 descargas y sin validacion comunitaria publica.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La model card no detalla el dataset de entrenamiento ni el proceso de preentrenamiento, lo que dificulta evaluar su cobertura quimica.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_selfies_atomwise_b9a39d00
