# Kagandi/Nemotron-Labs-Cascade-3-30B-A3B-mlx-4Bit

## Resumen

Kagandi/Nemotron-Labs-Cascade-3-30B-A3B-mlx-4Bit es una conversion al formato MLX en cuantizacion de 4 bits del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por NVIDIA Labs. La conversion la firma el usuario Kagandi y se ha realizado con mlx-lm 0.31.2, con el objetivo de ejecutar el modelo en hardware Apple Silicon (serie M) mediante el framework MLX de Apple.

El modelo original esta etiquetado para generacion de texto, razonamiento, codigo agentico y uso de herramientas (tool use), lo que lo situa en la categoria de modelos orientados a agentes y flujos de trabajo con llamadas a funciones. La nomenclatura "30B-A3B" indica, por convencion de la familia, aproximadamente 30.000 millones de parametros totales y unos 3.000 millones activos por token, aunque el recuento de parametros del repositorio figura como no verificado y no se debe inferir de el el tamano de los pesos.

Su relevancia radica en que ofrece una via de despliegue local en Mac con cuantizacion de 4 bits, algo poco habitual para modelos MoE de este tamano, y en que el modelo base esta disenado explicitamente para tareas de razonamiento y agentes con herramientas. No obstante, el repositorio no publica informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (tipo `nemotron_h`, segun tags) |
| Parametros totales | No disponible (recuento sin verificar; la nomenclatura sugiere ~30B, sin confirmar) |
| Parametros activos | No disponible (la nomenclatura sugiere ~3B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base puede tener otras cuantizaciones no listadas aqui |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (en la model card figura como `other` con `license_name: openmdw-1.1`) |
| Formato de pesos | MLX (safetensors), cuantizado a 4 bits |
| Tamano del repositorio | 17,8 GB |
| Libreria | transformers (con `custom_code`) |
| Pipeline | text-generation |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Herramienta de conversion | mlx-lm 0.31.2 |

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF, DPO u otros). Los unicos indicios disponibles son las etiquetas: `nemotron_h` como tipo de arquitectura en los metadatos de transformers, `mixture-of-experts` como familia, y las etiquetas de capacidades `reasoning`, `agentic-coding` y `tool-use`. Todo ello apunta a un transformer MoE con enrutado disperso, pero no se dispone de detalles sobre numero de capas, dimensiones, numero de expertos, funcion de enrutado, atencion (estandar o lineal) ni sobre si se empleo decodificacion especulativa u otras optimizaciones.

Respecto al entrenamiento, no hay informacion sobre el numero de tokens, la composicion del dataset, el uso de datos sinteticos o el proceso de post-entrenamiento. La unica innovacion tecnica documentada en este repositorio es la propia conversion a MLX con cuantizacion de 4 bits, que permite ejecutar el modelo en Apple Silicon reduciendo el peso en memoria respecto a los pesos originales en precision completa. Cualquier afirmacion sobre el entrenamiento del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B requeriria consultar la model card del modelo original, que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Razonamiento explicito (etiqueta `reasoning`); la model card no detalla si existe un modo de pensamiento con etiquetas think.
- Programacion agentica (etiqueta `agentic-coding`), orientada a tareas de codigo con agentes.
- Uso de herramientas y llamadas a funciones (etiqueta `tool-use`).
- Razonamiento multi-paso y flujos de agente, por las etiquetas anteriores, aunque sin detalles de implementacion.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible (el pipeline es solo text-generation).
- Ejecucion local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede ejecutarse con mlx-lm en un equipo Apple Silicon y usarse para autocompletar, explicar o refactorizar codigo sin enviar datos a la nube, gracias a su cuantizacion de 4 bits y a la etiqueta `agentic-coding`.
- Agentes de desarrollo con llamadas a herramientas: la etiqueta `tool-use` permite integrar el modelo en un bucle de agente que invoque funciones (busqueda, ejecucion de comandos, consultas a APIs) en un entorno controlado localmente.
- Prototipado rapido de aplicaciones de razonamiento: para investigadores que quieran probar tecnicas de prompting o cadenas de razonamiento en un MoE de gran tamano sin depender de GPUs dedicadas, usando MLX en un portatil o Mac Studio.
- Automatizacion de tareas de texto en escritorio: clasificacion, resumen y generacion de borradores en aplicaciones nativas de macOS que integren mlx-lm como backend de inferencia.
- Evaluacion comparativa de cuantizaciones: este repositorio sirve para medir la perdida de calidad de la cuantizacion a 4 bits frente al modelo base en tareas de codigo y razonamiento, comparando respuestas sobre un mismo conjunto de prompts.
- Entornos con requisitos de privacidad: al ejecutarse en local, es adecuado para procesar documentos internos o codigo propietario donde no se permite el envio a servicios externos.
- Experimentacion academica con modelos MoE: util para estudiar el comportamiento de un MoE de ~30B con ~3B activos en hardware de consumo Apple, siempre que se valide el rendimiento real frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 17,8 GB en disco en cuantizacion de 4 bits; para inferencia hay que anadir la cache KV y overhead del runtime, por lo que se recomienda al menos 24 GB de memoria unificada en Apple Silicon y, para contextos largos, 32 GB o mas. No se dispone de cifras oficiales de consumo.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3 y M4, en versiones Pro, Max y Ultra). No es un formato pensado para GPUs NVIDIA; para esas plataformas habria que usar el modelo base en safetensors o una cuantizacion GGUF.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 24 GB o superior; en GPUs NVIDIA de consumo no aplica este repositorio concreto.
- Opciones de despliegue: mlx-lm (libreria oficial de Apple para MLX); tambien puede cargarse con transformers usando `custom_code`, aunque el rendimiento optimo se obtiene con MLX.
- Latencia y throughput estimados: no disponible. Dependera del chip Apple concreto, de la longitud de contexto y del numero de tokens activos del MoE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kagandi/Nemotron-Labs-Cascade-3-30B-A3B-mlx-4Bit | No disponible (~30B totales / ~3B activos por nomenclatura, sin confirmar) | No disponible | MLX 4 bits | openmdw-1.1 | Hugging Face, 0 descargas, 0 likes |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | No disponible (~30B / ~3B por nomenclatura) | No disponible | Safetensors (presumiblemente) | openmdw-1.1 | Modelo base oficial en Hugging Face |
| Otras cuantizaciones del mismo modelo base (GGUF, AWQ, etc.) | No disponible | No disponible | No disponible | openmdw-1.1 | No confirmadas en la informacion disponible |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, otros MoE de ~30B) en parametros, contexto o rendimiento, ya que la informacion proporcionada no incluye benchmarks ni especificaciones detalladas del modelo base.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo original; no hay evaluaciones publicadas que cuantifiquen esa degradacion en este repositorio.
- El recuento de parametros del repositorio figura como no verificado; no se debe asumir el tamano real de los pesos a partir de la nomenclatura "30B-A3B".
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto, por lo que no se puede garantizar su comportamiento en produccion sin evaluacion previa.
- La licencia openmdw-1.1 tiene condiciones especificas (terminos de uso de OpenMDW); es necesario revisar el texto completo en el enlace de licencia antes de un uso comercial.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA sin reconvertir el modelo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia, lo que indica que es una conversion reciente y sin validacion comunitaria.
- No se documenta si el modelo admite modo de pensamiento con etiquetas think ni como se activa.
- Requiere `custom_code` en transformers y la libreria mlx-lm para su carga; no es un modelo estandar de transformers sin dependencias adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kagandi/Nemotron-Labs-Cascade-3-30B-A3B-mlx-4Bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Libreria mlx-lm (instalacion y uso): `pip install mlx-lm`
