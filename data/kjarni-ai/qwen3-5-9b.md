# kjarni-ai/Qwen3.5-9B

## Resumen

Qwen3.5-9B es un modelo de lenguaje de 9.000 millones de parametros desarrollado por Qwen (Alibaba Cloud), entrenado para chat, razonamiento, codigo y uso de herramientas. Esta ficha corresponde a la réplica alojada por kjarni-ai en Hugging Face, que redistribuye los pesos originales sin modificar (safetensors, configuracion, tokenizador y plantilla de chat identicos byte a byte a la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen/Qwen3.5-9B) junto con una cuantizacion Q4_K_M en GGUF procedente de unsloth.

Su interes tecnico reside en la arquitectura hibrida: mezcla atencion lineal Gated DeltaNet con atencion completa en proporcion 3 a 1, lo que abarata el coste de contextos largos y permite una ventana de hasta 262.144 tokens. Qwen declara soporte para 201 idiomas y dialectos. La licencia Apache 2.0 facilita el uso comercial.

La relevancia de esta ficha concreta es de despliegue: el repositorio ofrece pesos completos (19,3 GB) y cuantizados en 4 bits (5,7 GB) para ejecutarse localmente mediante la libreria nativa Kjarni, sin runtime de Python, servidor ni servicio en la nube, con bindings en Python, Rust, C#, C++ y Go.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion lineal Gated DeltaNet y atencion completa en proporcion 3:1 |
| Parametros totales | 9.000 millones (9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos completos en safetensors (19,3 GB) y Q4_K_M en GGUF (5,7 GB) |
| Idiomas soportados | 201 idiomas y dialectos segun Qwen |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer hibrida en la que las capas alternan atencion lineal Gated DeltaNet con atencion completa en una proporcion de tres a una. Este diseno reduce el coste computacional y de memoria de la atencion en secuencias largas, lo que hace viable el contexto de 262.144 tokens. Es un modelo denso de 9.000 millones de parametros, orientado a chat, razonamiento, generacion de codigo y uso de herramientas.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO y datos de preentrenamiento) no estan disponibles en la informacion proporcionada; la model card remite a la ficha original de Qwen para esos datos. Si se documenta una capacidad de razonamiento paso a paso antes de responder, controlable mediante etiquetas think: Kjarni la desactiva por defecto y solo la activa con la opcion `--think` en linea de comandos.

## Capacidades

- Generacion de texto conversacional multirretorno y de proposito general.
- Razonamiento paso a paso opcional mediante etiquetas think (desactivado por defecto en Kjarni, activable con `--think`).
- Generacion y asistencia de codigo.
- Uso de herramientas (tool calling / function calling), segun la descripcion de Qwen de un modelo entrenado para tool use.
- Procesamiento de contextos muy largos de hasta 262.144 tokens gracias a la atencion hibrida.
- Cobertura multilingue de 201 idiomas y dialectos declarada por Qwen.
- Capacidad multimodal en el modelo original (lectura de imagenes y video), que Kjarni no implementa todavia: en Kjarni solo funciona la parte de texto.
- Ejecucion local nativa sin Python, servidor ni nube, con APIs en Python, Rust, C#, C++ y Go.

## Casos de uso

- Asistente de chat local en escritorio: el modelo se integra via la libreria Kjarni en una aplicacion de escritorio o CLI con los pesos Q4_K_M de 5,7 GB, evitando dependencias de Python y de servicios en la nube, lo que simplifica la distribucion y el cumplimiento de privacidad.
- Analisis de documentos extensos: con 262.144 tokens de contexto y atencion lineal Gated DeltaNet, puede resumir o responder preguntas sobre contratos, informes tecnicos o bases de codigo completas en una sola pasada.
- Asistencia de programacion en IDE o pipelines: su entrenamiento en codigo y tool calling permite generar parches, explicar funciones y encadenar llamadas a herramientas dentro de flujos de integracion continua.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y cobertura de 201 idiomas, adecuado para soporte multilingue con historial extenso.
- Agentes de varios pasos: la combinacion de tool calling y razonamiento opcional (etiquetas think) permite construir agentes que planifican, invocan funciones y verifican resultados antes de responder.
- Despliegue en entornos sin Python: mediante los bindings de C++, C#, Go o Rust se puede incrustar el modelo en aplicaciones nativas o servicios embebidos donde no se quiere un runtime de Python.
- Generacion de codigo en produccion: la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion adicionales mas alla de la propia licencia, util para integrarlo en productos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta réplica remite a la ficha original de Qwen/Qwen3.5-9B para los datos de evaluacion.

## Requisitos de hardware

- Pesos completos: 19,3 GB en safetensors; requieren GPU con al menos 24 GB de VRAM para inferencia comoda en precision nativa (por ejemplo, A100, H100 o RTX 4090).
- Cuantizacion 4 bits: 5,7 GB en GGUF Q4_K_M; cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) y en CPU, donde la model card indica que genera mas rapido que los pesos completos.
- La model card recomienda GPU o pesos de 4 bits en CPU para un rendimiento notablemente mejor que la variante de 4B.
- Opciones de despliegue: libreria nativa Kjarni (CLI, Python, Rust, C#, C++, Go) con opciones `--gpu`/`device="gpu"` y `--gguf`/`quantized=True`; los pesos safetensors y el GGUF son compatibles con el ecosistema habitual (llama.cpp, vLLM, TGI) aunque la model card no lo detalla.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B (kjarni-ai) | 9B | 262.144 | Apache 2.0 | Hugging Face, Kjarni | Replica sin cambios de Qwen3.5-9B; incluye GGUF Q4_K_M |
| Qwen3.5-9B (Qwen) | 9B | 262.144 | Apache 2.0 | Hugging Face | Original; incluye vision y video |
| Variante 4B de Qwen3.5 | no disponible | no disponible | Apache 2.0 | Hugging Face | La model card la menciona como menos capaz que la 9B |
| unsloth/Qwen3.5-9B-GGUF | 9B | 262.144 | Apache 2.0 | Hugging Face | Origen de la cuantizacion Q4_K_M redistribuida aqui |

No se dispone de datos de rendimiento comparativo (benchmarks) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo entrenado con datos web, cabe esperar sesgos genericos no cuantificados.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; como en cualquier LLM de 9B, es relevante en tareas factuales y debe validarse en produccion.
- Multimodalidad: el modelo original lee imagenes y video, pero Kjarni solo implementa la parte de texto; no se debe asumir capacidad visual en este despliegue.
- Razonamiento: las etiquetas think estan desactivadas por defecto en Kjarni; si se necesita razonamiento paso a paso hay que activarlas explicitamente.
- Licencia: Apache 2.0 permite uso comercial, pero conviene conservar el archivo LICENSE de Qwen incluido en el repositorio.
- Afiliacion: Kjarni y este alojamiento no estan afiliados ni respaldados por Qwen ni por Alibaba Cloud.
- Contexto e idioma: el limite de 262.144 tokens es el declarado por Qwen; el rendimiento real en contextos muy largos no esta verificado en la informacion disponible.
- Parametros: el recuento de parametros del repositorio no esta verificado; el tamano de 9B procede de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3.5-9B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizacion GGUF de origen: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Web de Kjarni: https://kjarni.ai
- Guia de uso local: https://kjarni.ai/blog/local-llm-python-without-ollama/
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
