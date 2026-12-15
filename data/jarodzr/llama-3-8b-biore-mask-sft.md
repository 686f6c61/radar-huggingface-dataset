# jarodzr/Llama-3-8B-BioRE-MASK-SFT

## Resumen

Llama-3-8B-BioRE-MASK-SFT es un adaptador LoRA sobre Meta-Llama-3-8B-Instruct desarrollado por el usuario jarodzr, orientado a la extraccion de relaciones causales dirigidas entre entidades biomoleculares en texto biomedico. La tarea concreta, denominada MASK_RE dentro del conjunto BioCausal-SFT, consiste en inferir si existe una relacion causal dirigida (activacion, inhibicion, degradacion, etc.) entre dos menciones de entidades que han sido sustituidas por tokens anonimizados `@MASK1` y `@MASK2`.

La particularidad del enfoque es que el modelo debe deducir la relacion a partir de patrones contextuales y no de caracteristicas lexicas de las entidades, lo que reduce el sesgo por memorizacion de nombres de genes o proteinas. El adaptador se entreno con LoRA de rango 8 sobre todas las capas lineales, con aproximadamente un 0,1 % de parametros entrenables, durante 3 epocas en una unica RTX 4090 de 24 GB, usando el framework LLaMA-Factory en bf16 y 3.265 instancias de instruccion.

El modelo es relevante como ejemplo de adaptacion ligera de un LLM generalista a una tarea de NLP biomedico muy especifica, con un coste de entrenamiento reducido y un formato de salida estrictamente estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Llama 3), adaptado mediante LoRA |
| Parametros totales | No disponible en la ficha; modelo base Llama-3-8B-Instruct (8.000 millones) mas adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; hereda la del modelo base (8.192 tokens en Llama 3 8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo base soporta principalmente ingles) |
| Licencia | CC BY 4.0, coherente con la licencia de la fuente SIGNOR |
| Formato de pesos | Adaptador PEFT/LoRA (libreria `peft`); tamano del repo 6,4 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre todas las capas lineales de Meta-Llama-3-8B-Instruct, con aproximadamente un 0,1 % de parametros entrenables. El entrenamiento se realizo con LLaMA-Factory en precision bf16, durante 3 epocas, sobre una unica NVIDIA RTX 4090 de 24 GB. Los datos provienen del subconjunto MASK_RE del dataset BioCausal-SFT, con 3.265 instancias de instruccion.

La tarea MASK_RE sustituye las menciones de entidades por tokens anonimizados (`@MASK1`, `@MASK2`), forzando al modelo a inferir la relacion causal dirigida a partir del contexto. El formato de salida esperado es `@MASK1--up->@MASK2` para activacion, upregulation o fosforilacion, `@MASK1--down->@MASK2` para inhibicion, downregulation o degradacion, y `null` cuando no existe relacion causal directa. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto con formato estructurado restringido a tres posibles salidas (`up`, `down`, `null`).
- Inferencia de relaciones causales dirigidas entre entidades biomoleculares anonimizadas.
- Razonamiento contextual sobre patrones linguisticos sin depender de caracteristicas lexicas de las entidades.
- Clasificacion de relaciones en tres categorias: activacion/upregulation/fosforilacion, inhibicion/downregulation/degradacion y ausencia de relacion.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documentan capacidades multilingues especificas; hereda las del modelo base.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Extraccion de relaciones causales en literatura biomedica: el modelo recibe frases con menciones anonimizadas y devuelve la direccion de la relacion causal, util para construir grafos de conocimiento a partir de articulos cientificos.
- Anonimizacion y evaluacion ciega de modelos: al sustituir entidades por `@MASK1`/`@MASK2`, se puede medir si el modelo razona por contexto o por memorizacion de nombres de genes, util en auditorias de sesgo.
- Construccion de grafos de regulacion genica: las salidas `up`/`down` se pueden mapear directamente a aristas dirigidas en redes de interaccion molecular.
- Etiquetado asistido de corpus SIGNOR: el adaptador puede pre-anotar relaciones causales en textos que luego se revisan manualmente, acelerando la curacion de bases de datos.
- Filtrado de pares de entidades en pipelines de mineria de texto: dado un par de menciones, el modelo descarta rapidamente los pares sin relacion causal (`null`), reduciendo el coste de etapas posteriores.
- Prototipado de tareas de relation extraction con presupuesto reducido: el adaptador se entrena en una unica RTX 4090, lo que permite iterar rapidamente sobre nuevas taxonomias de relaciones.
- Investigacion en NLP biomedico: como referencia reproducible para comparar estrategias de anonimizacion de entidades frente a enfoques basados en nombres reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. El modelo base Llama-3-8B-Instruct en bf16 requiere aproximadamente 16 GB de VRAM; en cuantizacion de 4 bits, alrededor de 5-6 GB, aunque el adaptador LoRA debe fusionarse o cargarse junto al modelo base.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA RTX 4090 de 24 GB; para inferencia son adecuadas GPUs consumer de 24 GB o superiores, asi como A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) con el modelo base en bf16, o en tarjetas de 8-12 GB si se cuantiza el modelo base.
- Opciones de despliegue: el adaptador es compatible con `peft`; puede servirse con vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base y, si procede, convertir a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Meta-Llama-3-8B-Instruct (8.000 millones de parametros, contexto de 8.192 tokens, licencia Llama 3 Community License), pero no se han publicado metricas que permitan compararlo con alternativas de relation extraction biomedica.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al anonimizar entidades se reduce el sesgo lexico, pero el modelo hereda los sesgos del corpus de entrenamiento y del modelo base.
- Riesgo de alucinacion: el formato de salida esta restringido a tres etiquetas, lo que limita la generacion libre, pero el modelo podria producir formatos invalidos si la entrada se aleja de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no se documentan; el modelo base esta orientado principalmente al ingles y el dataset procede de SIGNOR, por lo que el rendimiento fuera de dominio biomedico en ingles es incierto.
- Restricciones de licencia: el adaptador se publica bajo CC BY 4.0, pero el modelo base Llama-3-8B-Instruct tiene su propia licencia (Llama 3 Community License) que impone condiciones adicionales para uso comercial.
- Caveats para produccion: el adaptador tiene un unico proposito (MASK_RE) y no es un modelo generalista; requiere fusionarse con el modelo base para su despliegue; no se han publicado evaluaciones independientes ni metricas de calidad.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jarodzr/Llama-3-8B-BioRE-MASK-SFT
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Dataset BioCausal-SFT: https://huggingface.co/datasets/jarodzr/BioCausal-SFT
- Archivo del dataset en Zenodo: https://doi.org/10.5281/zenodo.24419977
- Paper BioCausal-SFT (Database, Oxford; en preparacion): no disponible como enlace directo
