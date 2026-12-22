# bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_943d380b

## Resumen

NovoMolGen_t5gemma_300m_smiles_atomwise_943d380b es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura t5gemma, publicado por bisectgroup bajo licencia Apache 2.0. El modelo esta especializado en generacion de moleculas representadas como cadenas SMILES, con un enfoque de tokenizacion atomwise (token a token de atomos), lo que lo orienta a tareas de diseno molecular y generacion de estructuras quimicas validas.

El checkpoint cuenta con aproximadamente 302 millones de parametros y una dimension de modelo (d_model) de 1024. Se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con ancho base d_base=384, lo que introduce un requisito critico de escalado del readout: el multiplicador de logits debe ser logit_mult = 384/1024 = 0.375. Este detalle es esencial para la inferencia correcta y su omision produce temperaturas efectivas incorrectas.

El modelo es relevante en el ambito del descubrimiento de farmacos asistido por IA, donde los modelos de lenguaje quimico permiten generar y explorar espacio molecular de forma eficiente. Su publicacion reciente (diciembre de 2026) y su licencia permisiva lo hacen adecuado para investigacion y desarrollo en pipelines de generacion molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, text2text-generation) |
| Parametros totales | 302.452.736 (~302M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo especializado en SMILES, no en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante de transformer encoder-decoder derivada de la familia T5 adaptada con componentes de Gemma. Esta disenada para tareas de generacion texto-a-texto (text2text-generation), lo que en este caso se traduce en la generacion de cadenas SMILES a partir de una representacion de entrada. La tokenizacion es atomwise, es decir, cada atomo (y probablemente sus propiedades asociadas) se representa como un token individual, lo que permite al modelo razonar sobre la estructura molecular a nivel atomico.

El entrenamiento se realizo bajo parametrizacion de actualizacion maxima (muP) con ancho base d_base=384. Bajo muP, el readout de logits debe escalarse proporcionalmente al inverso de la dimension del modelo: para este checkpoint con d_model=1024, el multiplicador es logit_mult = 384/1024 = 0.375. La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar este multiplicador, ya que de lo contrario la temperatura efectiva de los logits sera incorrecta. Se recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado del readout muP.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card no proporciona estos datos.

## Capacidades

- Generacion de moleculas en formato SMILES mediante tokenizacion atomwise.
- Modelado de lenguaje quimico orientado a la generacion de estructuras moleculares validas.
- Tareas de text2text-generation: transformacion de representaciones de entrada en cadenas SMILES de salida.
- Capacidad de exploracion del espacio molecular, util para diseno de farmacos y quimica computacional.
- Soporte de inferencia bajo transformers con la libreria estandar.
- No se ha documentado soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se ha documentado soporte multilingue ni capacidades de vision o audio.
- No se ha documentado un modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Generacion de moleculas candidatas para descubrimiento de farmacos: el modelo puede producir cadenas SMILES validas a partir de representaciones de entrada, lo que permite generar bibliotecas de compuestos candidatos para cribado virtual en etapas tempranas de desarrollo.
- Optimizacion de leads en quimica medicinal: dado un esqueleto o representacion de partida, el modelo puede generar variantes estructurales que exploren el espacio quimico cercano, facilitando la optimizacion de propiedades farmacocineticas.
- Aumento de datos en pipelines de quimica computacional: el modelo puede generar moleculas sinteticas para ampliar datasets de entrenamiento de otros modelos predictivos (por ejemplo, modelos de prediccion de toxicidad o actividad).
- Exploracion de espacio quimico en investigacion academica: investigadores pueden usar el modelo para muestrear regiones del espacio molecular no cubiertas por bases de datos existentes, con fines de estudio de estructura-actividad.
- Generacion de compuestos para cribado de materiales: la generacion atomwise de SMILES es aplicable a diseno de moleculas organicas para materiales, como electrolitos o ligandos.
- Integracion en pipelines de generacion molecular con control de temperatura: gracias al escalado muP del readout, el modelo permite ajustar la temperatura efectiva de muestreo de forma controlada, lo que es util para regular la diversidad de las moleculas generadas en produccion.
- Prototipado de modelos de lenguaje quimico en investigacion: al ser un checkpoint preentrenado de 302M parametros con licencia Apache 2.0, sirve como base para fine-tuning en tareas especificas de quimica (prediccion de propiedades, retrosintesis, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,2 GB para los pesos (302M parametros x 4 bytes), mas memoria adicional para activaciones y overhead de inferencia; en la practica, se recomienda al menos 4-6 GB de VRAM para trabajar con comodidad.
- En fp16/bf16: aproximadamente 0,6 GB para los pesos, con overhead adicional; cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente dado el tamano del modelo; para despliegue en produccion o lotes grandes, se pueden usar A100 o H100, aunque el modelo es pequeno para estas GPUs.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM (y en CPU con suficiente RAM).
- Opciones de despliegue: transformers (libreria estandar), con la advertencia de cargar via load_novomolgen para aplicar el escalado muP del readout. No se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_300m_smiles_atomwise | ~302M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Otros modelos de lenguaje quimico (p. ej. ChemGPT, MolT5) | no disponible en esta busqueda | no disponible | variable | Hugging Face / repositorios academicos |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa detallada con modelos concretos de la misma categoria. La comparativa anterior es orientativa y los datos de los modelos alternativos no han sido verificados en esta busqueda.

## Limitaciones y advertencias

- Requisito critico de escalado muP: no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador logit_mult = 384/1024 = 0.375; de lo contrario, la temperatura efectiva de los logits sera incorrecta y la calidad de las moleculas generadas se degradara.
- La carga debe realizarse via load_novomolgen para instalar automaticamente el hook de escalado del readout muP.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas que no correspondan a moleculas quimicamente validas o estables; se recomienda validacion con herramientas de quimica computacional (por ejemplo, RDKit) antes de usar las moleculas generadas.
- Sesgos conocidos: no disponible; el modelo se entrena sobre datos quimicos y puede reflejar sesgos del dataset de entrenamiento (sobre-representacion de ciertas clases de compuestos).
- Limitaciones de contexto o idioma: no se ha documentado la longitud de contexto; el modelo esta especializado en SMILES y no en lenguaje natural, por lo que no debe esperarse soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no obstante, el uso en produccion debe considerar las implicaciones regulatorias del descubrimiento de farmacos.
- Caveat para produccion: el modelo es un checkpoint preentrenado, no un modelo afinado para una tarea concreta; para uso en produccion sera necesario fine-tuning y validacion exhaustiva.
- El repo ocupa 18,1 GB, lo que sugiere la presencia de multiples artefactos o checkpoints adicionales; verificar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_943d380b
- No se han encontrado otros enlaces relevantes (papers, blogs, repos, demos) en la informacion proporcionada.
