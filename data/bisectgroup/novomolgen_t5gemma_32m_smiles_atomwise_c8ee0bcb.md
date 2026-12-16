# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_c8ee0bcb

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_c8ee0bcb es un checkpoint preentrenado de un modelo de lenguaje químico de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura t5gemma (encoder-decoder de la familia T5/Gemma). Su proposito es la generacion de moleculas representadas en formato SMILES, mediante una tokenizacion atomwise, dentro de la tarea de text2text-generation aplicada a quimica computacional.

El modelo cuenta con aproximadamente 30,8 millones de parametros (30.829.056 segun los metadatos del Hub) y un tamano de repositorio de 1,0 GB. Se distribuye en formato safetensors bajo licencia Apache 2.0, con compatibilidad con la libreria transformers y con endpoints. Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con anchura base d_model = 384, un esquema de escalado de logits que debe respetarse al inferir para no alterar la temperatura efectiva del muestreo.

Al tratarse de un checkpoint con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia publica de adopcion ni de resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5/Gemma) |
| Parametros totales | 30.829.056 (~30,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder de la familia T5 construida sobre bloques de tipo Gemma. La tarea declarada es text2text-generation orientada a quimica y generacion molecular, con una representacion SMILES tokenizada a nivel de atomo (atomwise). El checkpoint esta etiquetado como preentrenado, sin que la model card detalle el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica destacada es el uso de muP (maximal-update parameterization) con anchura base d_base = 384: los logits se escalan como `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, con d_model = 384, el multiplicador `logit_mult` es 1, pero la model card advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que en anchuras distintas de 384 la temperatura efectiva seria incorrecta. Se recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de texto (text2text-generation).
- Tokenizacion atomwise de representaciones SMILES.
- Modelado de lenguaje quimico preentrenado, orientado a tareas de generacion molecular.
- Compatibilidad con la libreria transformers y con endpoints.
- Soporte de parametrizacion muP con escalado de logits dependiente de la anchura del modelo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo puede muestrear SMILES validos para construir colecciones virtuales que alimenten cribados in silico en descubrimiento de farmacos.
- Filtrado y expansion de espacio quimico: dado un conjunto de moleculas semilla, usar el modelo para proponer analogos estructurales que amplien el espacio de busqueda antes de simulaciones de docking.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas etiquetables para entrenar modelos de prediccion de solubilidad, toxicidad o afinidad.
- Preentrenamiento base para fine-tuning en tareas quimicas especificas: al ser un checkpoint preentrenado con 30,8 M de parametros, es ligero y adecuado como punto de partida para ajuste fino en tareas como generacion condicionada a propiedades.
- Integracion en pipelines de quimica computacional: su compatibilidad con transformers y endpoints permite desplegarlo como servicio de generacion dentro de flujos automatizados de diseno molecular.
- Experimentacion academica con muP: sirve como caso de estudio para validar tecnicas de parametrizacion muP en modelos encoder-decoder pequenos aplicados a dominios cientificos.
- Generacion de moleculas bajo restricciones de recursos: con ~30,8 M de parametros, puede ejecutarse en hardware modesto para prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~30,8 M de parametros en precision completa (fp32) el peso ocupa aproximadamente 123 MB, y en fp16/bf16 unos 62 MB, por lo que es desplegable en GPUs de gama baja.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, cualquier GPU consumer reciente (por ejemplo RTX 3060, RTX 4090) deberia ser suficiente.
- Cabe en GPU consumer: si, dado el reducido numero de parametros.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` segun la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, la familia t5gemma incluye variantes de mayor tamano, pero no se aportan cifras que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_atomwise_c8ee0bcb | ~30,8 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente implausibles; no se documenta validacion quimica en la model card.
- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico, puede reflejar sesgos de los datasets de entrenamiento no descritos.
- Limitaciones de contexto e idioma: no disponibles.
- Restriccion critica de inferencia: no muestrear con `AutoModelForCausalLM`/`AutoModelForSeq2SeqLM` sin el multiplicador muP; en este checkpoint `logit_mult = 1`, pero el uso correcto exige `load_novomolgen`.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos.
- Ausencia de benchmarks publicados y de adopcion (0 descargas, 0 likes): no hay evidencia externa de calidad en produccion.
- No se documentan longitudes de contexto ni idiomas soportados, lo que limita la planificacion de despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_c8ee0bcb
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
