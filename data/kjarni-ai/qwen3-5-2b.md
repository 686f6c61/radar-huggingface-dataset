# kjarni-ai/Qwen3.5-2B

## Resumen

Qwen3.5-2B es un modelo de lenguaje de 2.274.069.824 parametros desarrollado por Qwen (Alibaba Cloud), orientado a chat, razonamiento, generacion de codigo y uso de herramientas. Esta ficha concreta, publicada por kjarni-ai, es un rehosting sin modificaciones del modelo original: los pesos safetensors, la configuracion, el tokenizer y la plantilla de chat son identicos byte a byte a los de Qwen/Qwen3.5-2B en la revision 15852e8c16360a2fea060d615a32b45270f8a8fc. Su proposito es permitir la ejecucion local a traves de la libreria nativa Kjarni, sin runtime de Python, servidor ni servicio en la nube.

La arquitectura combina capas de atencion lineal Gated DeltaNet con atencion completa en una proporcion de tres a uno, lo que abarata el coste de contextos largos. El modelo admite hasta 262.144 tokens de contexto y Qwen declara soporte para 201 idiomas y dialectos. Incluye modo de razonamiento por pasos (etiquetas think), que Kjarni desactiva por defecto salvo que se solicite explicitamente.

La relevancia de esta publicacion es practica: ofrece los pesos completos (4,5 GB) y una cuantizacion de 4 bits (1,3 GB, Q4_K_M de Unsloth) listos para descargar y ejecutar en CPU de portatil mediante una unica libreria nativa con enlaces para CLI, Python, Rust, C#, C++ y Go. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion lineal Gated DeltaNet y atencion completa en proporcion 3:1 |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos completos (safetensors) y Q4_K_M (GGUF, cuantizacion de Unsloth) |
| Idiomas soportados | 201 idiomas y dialectos segun Qwen; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer hibrida en la que las capas alternan atencion lineal Gated DeltaNet con atencion completa en una proporcion de tres a uno. Este diseno reduce el coste computacional y de memoria de la atencion en secuencias largas, lo que permite sostener una ventana de contexto de 262.144 tokens sin el crecimiento cuadratico tipico de la atencion completa. El modelo esta entrenado para chat, razonamiento, codigo y uso de herramientas, e incorpora un modo de razonamiento explicito delimitado por etiquetas think.

Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO, tecnicas de decodificacion especulativa) no estan disponibles en la informacion proporcionada; la model card remite a la model card original de Qwen para esos datos. Esta publicacion de kjarni-ai no modifica ningun artefacto del modelo original: pesos, configuracion, tokenizer y plantilla de chat son identicos a la revision citada, y la cuantizacion Q4_K_M es la publicada por Unsloth en unsloth/Qwen3.5-2B-GGUF (revision f6d5376be1edb4d416d56da11e5397a961aca8ae), copiada sin cambios.

## Capacidades

- Generacion de texto conversacional y respuestas cortas.
- Razonamiento por pasos mediante modo de pensamiento (etiquetas think), desactivado por defecto en Kjarni y activable con la opcion correspondiente.
- Generacion de codigo y resolucion de problemas tecnicos.
- Uso de herramientas y llamadas a funciones (tool calling), segun la descripcion de Qwen del modelo.
- Procesamiento de contextos muy largos gracias a los 262.144 tokens de ventana y a la atencion lineal hibrida.
- Cobertura multilingue amplia: Qwen declara 201 idiomas y dialectos.
- Capacidades multimodales (lectura de imagenes y video) en el modelo original; Kjarni ejecuta unicamente la parte de texto y no soporta aun esas entradas.
- Ejecucion local nativa en CPU o GPU a traves de Kjarni, con API en CLI, Python, Rust, C#, C++ y Go.

## Casos de uso

- Asistente de chat local en portatil: con los pesos Q4_K_M (1,3 GB) el modelo se ejecuta en CPU sin servidor ni Python, adecuado para herramientas de escritorio que requieren privacidad total de los datos.
- Reescritura y resumen de textos: el modelo esta disenado explicitamente para reescritura y respuestas breves, por lo que encaja en funciones de correccion de estilo, parafraseo y condensacion de documentos dentro de editores o pipelines de documentacion.
- Generacion de codigo en herramientas de desarrollo: su soporte de tool calling y su tamano reducido permiten integrarlo en asistentes de IDE o scripts de automatizacion que necesitan completar funciones y explicar fragmentos de codigo sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite analizar contratos, informes o bases de codigo extensas en una sola pasada, con un coste de atencion reducido gracias a Gated DeltaNet.
- Automatizacion de atencion al cliente en local: conversaciones multi-turno con contexto largo y despliegue embebido en aplicaciones de escritorio o dispositivos sin conexion, usando la API nativa de Kjarni en Rust, C# o Go.
- Traduccion y asistencia multilingue: con soporte declarado para 201 idiomas, puede emplearse en tareas de traduccion y localizacion dentro de aplicaciones que operen en multiples mercados.
- Prototipado e investigacion: al ser Apache 2.0 y estar disponible en safetensors y GGUF, sirve como base para experimentos de ajuste fino o para comparar arquitecturas hibridas de atencion en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card de Qwen/Qwen3.5-2B para los datos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB con pesos completos en precision nativa; aproximadamente 1,3 GB con la cuantizacion Q4_K_M.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; Kjarni permite activar GPU con la opcion correspondiente (--gpu o device="gpu").
- GPU de consumo: por tamano, el modelo cabe en tarjetas consumer con 6 GB o mas de VRAM en cuantizacion de 4 bits; la informacion proporcionada no confirma modelos concretos.
- CPU: el propio autor indica que el modelo es rapido en CPU de portatil, especialmente con los pesos de 4 bits.
- Opciones de despliegue: libreria nativa Kjarni (CLI, Python, Rust, C#, C++, Go) con descarga del modelo en el primer uso. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, aunque el formato GGUF es compatible con herramientas que lo admitan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B (kjarni-ai) | 2.274.069.824 | 262.144 | Apache 2.0 | safetensors, GGUF | Rehosting sin cambios del original; ejecucion nativa via Kjarni |
| Qwen/Qwen3.5-2B (original) | 2.274.069.824 | 262.144 | Apache 2.0 | safetensors | Modelo base; incluye capacidades de imagen y video |
| Alternativas de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo es un rehosting sin modificaciones: cualquier limitacion del Qwen3.5-2B original aplica integramente.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar los sesgos presentes en los datos de entrenamiento de Qwen, no detallados aqui.
- Riesgo de alucinacion: propio de modelos de 2.000 millones de parametros; no se han publicado tasas de error en la informacion disponible.
- Capacidades multimodales: el modelo original lee imagenes y video, pero Kjarni solo ejecuta la parte de texto y no soporta esas entradas.
- Modo de razonamiento: las etiquetas think estan desactivadas por defecto en Kjarni; activarlas cambia el comportamiento y el consumo de tokens.
- Idiomas: se declaran 201 idiomas y dialectos, pero no se detalla el rendimiento por idioma; el castellano no esta verificado en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el archivo LICENSE de Qwen incluido en el repositorio.
- Afiliacion: kjarni-ai declara no estar afiliado ni respaldado por Qwen ni por Alibaba Cloud; para soporte y garantias debe acudirse al modelo original.
- Produccion: no hay datos publicados de latencia, throughput ni benchmarks en esta ficha; conviene evaluar el modelo en el hardware objetivo antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Qwen3.5-2B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio y releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
