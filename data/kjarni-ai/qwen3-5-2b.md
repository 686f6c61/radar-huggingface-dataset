# kjarni-ai/Qwen3.5-2B

## Resumen

kjarni-ai/Qwen3.5-2B es un reempaquetado del modelo Qwen3.5-2B de Qwen (Alibaba Cloud), publicado por kjarni-ai para ejecutarse localmente a traves de Kjarni, una biblioteca nativa (Rust, con bindings para Python, C#, C++, Go) que no requiere runtime de Python, servidor ni servicio en la nube. Los pesos safetensors, la configuracion, el tokenizador y la plantilla de chat son identicos byte a byte a los del modelo original en la revision `15852e8c16360a2fea060d615a32b45270f8a8fc`.

El modelo base es un transformer de 2.000 millones de parametros orientado a chat, razonamiento, codigo y uso de herramientas. Su innovacion principal es la mezcla de capas de atencion lineal Gated DeltaNet con atencion completa en proporcion 3 a 1, lo que abarata el coste de contextos largos: admite hasta 262.144 tokens y Qwen declara soporte para 201 idiomas y dialectos. El repositorio incluye tambien una cuantizacion Q4_K_M en GGUF (1,3 GB) copiada sin cambios de unsloth/Qwen3.5-2B-GGUF, pensada para CPU y para reducir el consumo de memoria.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 2B con contexto de 256K en un portatil sin infraestructura de servidor, con licencia Apache 2.0 y con la posibilidad de activar un modo de razonamiento paso a paso (etiquetas think) de forma opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion lineal Gated DeltaNet + atencion completa en proporcion 3:1 |
| Parametros totales | 2B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos completos en safetensors (4,5 GB) y Q4_K_M en GGUF (1,3 GB) |
| Idiomas soportados | 201 idiomas y dialectos (segun Qwen); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

Qwen3.5-2B emplea una arquitectura hibrida en la que las capas alternan atencion lineal Gated DeltaNet con atencion completa en una proporcion de tres a una. Este diseno reduce el coste computacional y de memoria del mecanismo de atencion en secuencias largas, lo que explica que el modelo pueda manejar una ventana de 262.144 tokens con solo 2.000 millones de parametros. El modelo esta entrenado para chat, razonamiento, generacion de codigo y uso de herramientas, e incluye un modo de pensamiento paso a paso que en Kjarni viene desactivado por defecto y se activa con la opcion `--think`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card de este repositorio remite a la ficha original de Qwen para esos detalles. Tampoco se documentan innovaciones adicionales como decodificacion especulativa. El unico cambio respecto al original es el empaquetado: los pesos safetensors, la configuracion, el tokenizador y la plantilla de chat son byte a byte identicos, y la cuantizacion Q4_K_M procede de unsloth/Qwen3.5-2B-GGUF sin modificaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat.
- Razonamiento paso a paso opcional mediante etiquetas think (desactivado por defecto en Kjarni, se activa con `--think`).
- Generacion de codigo y resolucion de problemas de programacion.
- Uso de herramientas y llamadas a funciones (tool use), segun la descripcion del modelo base.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones largas.
- Capacidades multilingues: 201 idiomas y dialectos declarados por Qwen.
- En el modelo original, lectura de imagenes y video; Kjarni, segun la model card, solo ejecuta la parte de texto y aun no soporta esas modalidades.
- Ejecucion local sin Python, servidor ni nube mediante la biblioteca Kjarni, con bindings en Python, Rust, C#, C++ y Go.

## Casos de uso

- Asistente de chat local en portatil: con los pesos Q4_K_M de 1,3 GB el modelo cabe en memoria de CPU y responde en tiempos interactivos, lo que permite tener un asistente privado sin conexion a servicios en la nube.
- Reescritura y resumen de textos cortos: la model card lo describe explicitamente como modelo para chat, respuestas breves y reescritura; su contexto de 262.144 tokens permite resumir documentos completos sin trocear.
- Generacion de codigo en herramientas de desarrollo: el soporte de tool use y codigo del modelo base lo hace util para autocompletado, explicacion de fragmentos y generacion de scripts dentro de un IDE o pipeline local.
- Automatizacion de atencion al cliente con contexto largo: la combinacion de ventana de 256K y modo chat permite mantener historiales extensos de conversacion sin perder informacion previa.
- Procesamiento de documentos multilingues: con 201 idiomas declarados, puede usarse para extraer informacion, traducir o clasificar textos en varios idiomas desde una unica instancia local.
- Integracion en aplicaciones nativas sin Python: los bindings de Kjarni para Rust, C#, C++ y Go permiten incrustar el modelo en aplicaciones de escritorio o servicios embebidos donde no se quiere desplegar un runtime de Python ni un servidor de inferencia.
- Prototipado rapido de agentes con razonamiento: activando el modo think se obtienen trazas de razonamiento para tareas de varios pasos en entornos de prueba con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio remite a la ficha de Qwen/Qwen3.5-2B para benchmarks y configuraciones recomendadas, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, los pesos completos ocupan 4,5 GB y la cuantizacion Q4_K_M 1,3 GB, por lo que el consumo real dependera de la implementacion y del contexto utilizado.
- GPU recomendadas: no disponibles en la informacion proporcionada; Kjarni soporta ejecucion en GPU con `--gpu` o `device="gpu"`.
- Ejecucion en CPU: es el escenario principal segun la model card (portatil con CPU); la cuantizacion de 4 bits genera mas rapido en CPU y usa una fraccion de la memoria.
- Cabe en GPU de consumo: no hay datos especificos, pero el tamano de los pesos (1,3 GB en Q4_K_M y 4,5 GB en safetensors) es compatible con GPUs de consumo actuales; no se confirma modelo concreto.
- Opciones de despliegue: biblioteca Kjarni (CLI, Python, Rust, C#, C++, Go) con descarga de pesos en el primer uso; el formato GGUF Q4_K_M es compatible con el ecosistema GGUF (llama.cpp y derivados), aunque la model card solo documenta Kjarni.
- Latencia y throughput: no disponibles; la model card solo indica que el modelo es "rapido en CPU de portatil" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kjarni-ai/Qwen3.5-2B | 2B | 262.144 tokens | Apache 2.0 | Hugging Face (safetensors + GGUF Q4_K_M) |
| Qwen/Qwen3.5-2B | 2B | 262.144 tokens | Apache 2.0 | Hugging Face (modelo original) |
| unsloth/Qwen3.5-2B-GGUF | 2B | 262.144 tokens | Apache 2.0 | Hugging Face (cuantizaciones GGUF) |

Los tres modelos comparten pesos y arquitectura; las diferencias son de empaquetado y distribucion. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un reempaquetado del modelo de Qwen, hereda los sesgos del original, que no se documentan aqui.
- Riesgo de alucinacion: no se documenta; como todo modelo de 2B, la ficha original de Qwen deberia consultarse para evaluar su fiabilidad.
- Limitaciones de contexto o idioma: aunque se declaran 201 idiomas y 262.144 tokens de contexto, no se detalla el rendimiento por idioma ni la degradacion con contextos muy largos.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; se incluye el archivo LICENSE original de Qwen.
- Modalidades: Kjarni solo ejecuta la parte de texto; la lectura de imagenes y video del modelo original no esta soportada aun.
- Afiliacion: Kjarni y este alojamiento no estan afiliados ni respaldados por Qwen ni por Alibaba Cloud.
- Recuento de parametros: el tamano de 2B procede de la denominacion del modelo base y no ha sido verificado; no debe inferirse VRAM a partir de el.
- Produccion: no hay benchmarks ni datos de latencia publicados en esta ficha; conviene validar el rendimiento en el hardware objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizacion GGUF de origen: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Web de Kjarni: https://kjarni.ai
- Guia de uso local: https://kjarni.ai/blog/local-llm-python-without-ollama/
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
