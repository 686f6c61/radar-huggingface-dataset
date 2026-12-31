# ggufvault/Huihui-Qwen3.5-9B-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3.5-9B-abliterated-i1-GGUF es una version cuantizada en formato GGUF del modelo Huihui-Qwen3.5-9B-abliterated, una variante "abliterated" (sin las capas de rechazo aplicadas en la alineacion) del Qwen3.5-9B de Alibaba Qwen. La cuantizacion la publica el perfil ggufvault y emplea el perfil i1-GGUF (iMatrix), con tensores de salida y de embedding protegidos en Q8_0, pensado para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo arrastra la arquitectura `Qwen3_5ForConditionalGeneration`, con 9.197.093.888 parametros en los pesos completos segun los metadatos del Hub (el autor indica 9,65B) y una plantilla de chat ChatML lista para razonamiento y para tool calling. Los tags del repositorio incluyen `image-text-to-text`, lo que sugiere soporte de entrada multimodal (imagenes y videos en la plantilla Jinja), aunque el pipeline declarado es `text-generation`.

Su relevancia radica en que permite ejecutar en hardware de consumo un modelo de ~9B sin filtros de rechazo, con cuantizacion de 4 bits cercana en calidad a formatos mayores, calibrada con un corpus mixto (chat, herramientas, codigo y cadena de pensamiento). Es un lanzamiento muy reciente (diciembre de 2026), con 754 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, por confirmar detalles internos) |
| Parametros totales | 9.197.093.888 (metadatos Hub); 9,65B segun badge del autor |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (perfil i1-GGUF / iMatrix, con proteccion Q8_0 en salida y embedding); K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |
| Modelo base | huihui-ai/Huihui-Qwen3.5-9B-abliterated |
| Linea upstream | Qwen/Qwen3.5-9B |
| Plantilla de chat | ChatML con soporte de razonamiento (7.756 caracteres, compatible con `--jinja`) |
| Tokens EOS | `<|im_end|>` y `<|im_start|>` |

## Arquitectura y entrenamiento

La arquitectura es `Qwen3_5ForConditionalGeneration`, la clase de Qwen3.5 para modelos de la linea pequena; el repo upstream Qwen/Qwen3.5-9B es la referencia. La model card no detalla configuracion de capas, atencion ni datos de entrenamiento del modelo original. La plantilla Jinja incrustada incluye marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), lo que evidencia soporte de imagen y video a nivel de plantilla, coherente con el tag `image-text-to-text`.

Esta version concreta es una cuantizacion, no un reentrenamiento. El proceso de abliteration se realizo sobre el modelo Qwen3.5-9B en el repositorio huihui-ai y consiste en eliminar las direcciones de rechazo del espacio de activaciones; no se publican aqui detalles del metodo ni de sus hiperparametros. La cuantizacion usa un corpus de calibracion hibrido `bartowski_v6` (chat multi-turno, tool calling, matematicas tipo GSM8K y codigo de python_code_instructions_18k_alpaca), aplicada con el algoritmo iMatrix de llama.cpp y proteccion Q8_0 de tensores criticos.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y soporte de modo de razonamiento (etiquetas think en el formato Qwen).
- Tool calling / function calling via bloque `<tool_call>` con JSON de nombre y argumentos.
- Soporte de agentes y razonamiento multi-paso, favorecido por el perfil de calibracion que incluye cadenas de pensamiento.
- Entrada multimodal (imagen y video) segun la plantilla Jinja y el tag `image-text-to-text`; sin confirmacion de como se gestiona en el GGUF.
- Comportamiento "uncensored": sin capas de rechazo tras la abliteration, útil para tareas creativas o de investigacion sobre seguridad de modelos.
- Generacion de codigo Python y resolucion de problemas matematicos, segun el corpus de calibracion.
- Idiomas: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local de desarrollo en portatil o estacion de trabajo: ejecutandolo en Ollama o LM Studio con IQ4_XS (~5–6 GB de VRAM) y el chat template ChatML para completar codigo y responder preguntas tecnicas sin enviar datos a la nube.
- Agente de automatizacion con tool calling: usar el formato `<tool_call>` con JSON para encadenar llamadas a APIs internas, extraccion de datos y ejecucion de scripts en pipelines de automatizacion.
- Investigacion en seguridad de modelos: evaluar el comportamiento de un modelo abliterated frente al original de Qwen, comparando tasas de rechazo y calidad en tareas de contenido sensible dentro de un entorno controlado.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido editorial con tematicas adultas o controvertidas donde los modelos alineados estandar rechazan peticiones.
- Analisis local de documentacion con imagenes: aprovechar la entrada de imagen de la plantilla para extraer informacion de capturas o diagramas combinados con texto, ya que el repo declara `image-text-to-text`.
- Prototipado de chatbots de atencion al cliente en entornos aislados (sin red), donde la licencia Apache 2.0 permite uso comercial sin restricciones de peso.
- Razonamiento matematico en local: gracias a la calibracion con GSM8K y el modo de pensamiento, resolver ejercicios paso a paso para validar resultados antes de integrarlos en aplicaciones educativas.

## Benchmarks y rendimiento

El autor enlaza las figuras de referencia del modelo base Qwen/Qwen3.5-9B (imagen `qwen3.5_small_size_score.png`) pero no publica cifras de la cuantizacion i1-GGUF. Segun la informacion disponible:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el archivo IQ4_XS: el repositorio pesa 6,2 GB; la inferencia con contexto largo puede requerir 6–8 GB de VRAM segun longitud de contexto y overhead de la GPU.
- GPU consumer: cabe en tarjetas de 8 GB o superiores (RTX 3070/4060 Ti/4070, RX 7600 XT/7800 XT) con contexto moderado; con 16 GB (RTX 4080/4090) hay margen para KV cache amplia.
- GPU profesional/datacenter: A100, H100 o L40S son excesivas para 4 bits, pero permitiran throughput alto y contexto mas largo; tambien viable en Apple Silicon con 16 GB unificados.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, Open WebUI; el model card indica compatibilidad con `--jinja` y con endpoints compatibles.
- K-quants alternativos y de mayor precision (Q5_K_M, Q6_K, Q8_0) en el repositorio ggufvault/Huihui-Qwen3.5-9B-abliterated-GGUF, con mayor necesidad de memoria (posiblemente 7–10 GB para Q8_0).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-9B-abliterated-i1-GGUF | 9,2B | no disponible | Apache 2.0 | GGUF IQ4_XS | Cuantizacion iMatrix, abliterated |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | ~9,2B | no disponible | Apache 2.0 | safetensors (modelo base) | Sin cuantizar, requiere GPU mayor |
| Qwen/Qwen3.5-9B | ~9B | no disponible | Apache 2.0 (segun lineage) | safetensors | Original alineado (con filtros) |
| ggufvault/Huihui-Qwen3.5-9B-abliterated-GGUF | 9,2B | no disponible | Apache 2.0 | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Misma cuantizacion familia, mayor precision y tamano |

No se dispone de datos de rendimiento numerico ni de contexto comparado en la informacion disponible para cuantificar diferencias.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o inapropiado; no apto para productos de consumo sin moderacion externa.
- Riesgo de alucinacion propio de un modelo de 9B, sin cifras de evaluacion publicadas para esta cuantizacion concreta.
- Los parametros de contexto y los idiomas soportados no se documentan; en particular, no hay garantia de rendimiento en castellano.
- El pipeline declarado es `text-generation`, pero el tag `image-text-to-text` y la plantilla de vision sugieren soporte multimodal cuyo funcionamiento en GGUF con llama.cpp no esta documentado.
- La licencia Apache 2.0 permite uso comercial sin restricciones expresas, pero el modelo base y su proceso de abliteration pueden acarrear implicaciones eticas y de responsabilidad; conviene revisar la documentacion de huihui-ai y de Qwen.
- La cuantizacion IQ4_XS introduce perdida de calidad respecto al modelo original, no cuantificada en este repositorio.
- Repositorio muy reciente (diciembre de 2026) con poca traccion (754 descargas), sin garantias de mantenimiento.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Huihui-Qwen3.5-9B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Linea upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio K-quants: https://huggingface.co/ggufvault/Huihui-Qwen3.5-9B-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks del upstream: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
- Brand assets del autor: https://huggingface.co/datasets/ggufvault/brand-assets
