# divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx

## Resumen

Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx es una cuantizacion en 4 bits con formato MLX del modelo multimodal Qwen3-VL-32B-Instruct, publicado por el usuario divinetribe. El modelo original lo desarrolla el equipo Qwen de Alibaba, y la capa de abliteracion (supresion de la direccion de rechazo) la aplica huihui-ai. Esta version concreta esta pensada para inferencia local de vision-lenguaje en Apple Silicon, sin necesidad de nube ni claves de API.

Se trata de un transformer denso de 32B parametros, con un total real de 33.357.390.064 parametros en los pesos safetensors, y una ventana de contexto de 262.000 tokens (256K nativos segun el modelo upstream). Acepta entrada de texto e imagen y produce texto, lo que permite hacer preguntas sobre imagenes, comparar varias imagenes o procesar fotogramas de video.

Su relevancia actual radica en tres factores: es la primera cuantizacion en formato MLX de un Qwen3-VL abliterado, ocupa unos 17 GB en disco (repo de 19,6 GB) y cabe en un Mac de 32 GB de memoria unificada. Esto lo convierte en una opcion practica para flujos de trabajo sensibles a la privacidad, como OCR de documentos confidenciales o revision de contenido, donde enviar imagenes a una API en la nube no es aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer denso, multimodal image-text-to-text) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.000 tokens (256K nativos segun upstream) |
| Tipos de cuantizacion | 4 bits afina, group size 64 (MLX); el modelo base admite otras cuantizaciones no incluidas en este repo |
| Idiomas soportados | en (segun model card; el Qwen3-VL upstream es multilingue, pero esta ficha declara solo ingles) |
| Licencia | Apache 2.0 (heredada de Qwen3-VL-32B-Instruct) |
| Formato de pesos | safetensors en formato MLX (mlx-4bit) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Qwen3-VL, disenado para entrada multimodal de texto e imagen. El modelo upstream incorpora una ventana de contexto de 256K tokens y sustituye el esquema T-RoPE por marcas de tiempo textuales explicitas para el procesamiento de video, lo que permite la comprension de video mediante ingestion fotograma a fotograma. La variante de 32B es la version Instruct, afinada para seguir instrucciones.

Sobre el entrenamiento no se proporcionan detalles en la informacion disponible: no se especifica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta publicacion concreta no es el entrenamiento, sino la combinacion de dos transformaciones: la abliteracion aplicada por huihui-ai, que proyecta fuera la direccion de rechazo siguiendo el metodo de Arditi et al. (2024), y la cuantizacion en 4 bits con MLX realizada por divinetribe usando mlx-vlm 0.4.4. La abliteracion no mejora capacidades generales; solo suprime el sesgo de rechazo ante consultas benignas pero delicadas.

## Capacidades

- Generacion de texto y razonamiento a partir de imagenes (VQA de imagen unica).
- Razonamiento multi-imagen: comparacion de diagramas, resumen de capturas de pantalla multiples.
- Comprension de video mediante ingestion de fotogramas con marcas de tiempo textuales.
- OCR y extraccion de texto de documentos e imagenes.
- Conversacion multi-turno con contexto largo (hasta 262K tokens).
- Inferencia local en Apple Silicon sin conexion a la nube ni telemetria.
- Servidor local compatible con la API de OpenAI (`/v1/chat/completions`) con formato de mensajes de vision.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- OCR de documentos confidenciales: el modelo procesa imagenes de contratos, NDAs o expedientes medicos en local, evitando que el contenido salga del dispositivo. Adecuado por su capacidad de vision y su despliegue en Mac sin telemetria.
- Revision de contenido y pruebas de moderacion: la version abliterada no rechaza consultas benignas pero delicadas, lo que permite testear clasificadores y flujos de moderacion sin que el modelo interfiera con falsos rechazos.
- Analisis de capturas de pantalla en soporte tecnico: con contexto de 262K tokens puede resumir volcados de varias capturas y responder preguntas sobre ellas en una sola sesion.
- Comprension de video para monitorizacion: ingestion fotograma a fotograma con marcas de tiempo textuales para resumir secuencias o detectar eventos en clips.
- Asistente de desarrollo con vision: integrado en el stack claude-code-local, permite adjuntar diagramas de arquitectura o errores en pantalla y obtener explicaciones en local.
- Comparacion de diagramas tecnicos: razonamiento multi-imagen para contrastar dos esquemas, detectar diferencias o validar cambios de diseno.
- Despliegue de API local para prototipos: el servidor OpenAI-compatible permite sustituir una API en la nube por un endpoint local en el puerto 8080 durante el desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 17 GB en disco y en memoria para la cuantizacion 4-bit; el autor indica que es comodo en un Mac de 32 GB y mas agil en 64 GB o superior.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o mas (MacBook Pro, Mac Studio). No esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en Macs de 32 GB o mas; no aplica a GPUs dedicadas tipo RTX 4090 por el formato MLX.
- Opciones de despliegue: mlx-vlm (Python), CLI de mlx-vlm, servidor local compatible con OpenAI (`python -m mlx_vlm.server`). No soporta vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx (este) | 33,36B | 262K | texto + imagen | MLX 4-bit | Apache 2.0 | Hugging Face, 1.363 descargas |
| huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated (base) | 32B | 256K | texto + imagen | BF16 safetensors | Apache 2.0 | Hugging Face, ~224.000 descargas/mes segun el autor |
| Cuantizaciones MLX no abliteradas (lmstudio-community, mlx-community) | 32B | 256K | texto + imagen | MLX 3-8 bits | Apache 2.0 | Hugging Face |
| gemma-4-31b-it-abliterated-4bit-mlx (del mismo autor) | 31B | no disponible | solo texto | MLX 4-bit | no disponible | Hugging Face, ~17 GB |

## Limitaciones y advertencias

- La abliteracion suprime la direccion de rechazo: el modelo puede responder a consultas que el modelo original rechazaria. No es una mejora de capacidades y su uso queda bajo responsabilidad del desplegador.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para esta cuantizacion; la cuantizacion en 4 bits puede degradar ligeramente la precision respecto al BF16.
- La model card declara solo ingles como idioma soportado, aunque el modelo upstream es multilingue; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del Qwen3-VL upstream y el aviso de uso responsable del autor.
- Formato exclusivo MLX: no es desplegable en CUDA, vLLM, llama.cpp ni Ollama; requiere Apple Silicon.
- Requiere un Mac de 32 GB o mas para funcionar con comodidad; en 16 GB no es viable.
- La model card incluye afirmaciones de marketing (primera cuantizacion MLX abliterada, cifras de descargas) que no se han verificado de forma independiente.
- El contexto de 262K tokens es el maximo teorico; el rendimiento real con contextos muy largos no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated
- Equipo Qwen (Alibaba): https://huggingface.co/Qwen
- Autor huihui-ai: https://huggingface.co/huihui-ai
- Autor divinetribe: https://huggingface.co/divinetribe
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Paper de abliteracion (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- AirGap AI: https://nicedreamzwholesale.com/airgap/
