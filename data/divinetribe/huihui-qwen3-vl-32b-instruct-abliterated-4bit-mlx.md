# divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx

## Resumen

Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx es una cuantizacion en 4 bits en formato MLX del modelo multimodal Huihui-Qwen3-VL-32B-Instruct-abliterated, obra de huihui-ai, que a su vez deriva del Qwen3-VL-32B-Instruct de Alibaba. La conversion a MLX la firma el usuario divinetribe y esta pensada para inferencia local de vision-lenguaje en Apple Silicon, sin dependencia de la nube ni de claves de API.

El modelo es un transformer denso de 32.000 millones de parametros con capacidad de entrada de imagen y texto y salida de texto, cuantizado con cuantizacion afin de 4 bits y tamano de grupo 64. Ocupa aproximadamente 17 GB en disco (el repositorio completo mide 19,6 GB) y hereda la ventana de contexto de 262.000 tokens (256.000 nativos) de la familia Qwen3-VL.

Su relevancia reside en tres factores: es la primera cuantizacion en formato MLX de un Qwen3-VL abliterado, la abliteracion elimina la direccion de rechazo del modelo para reducir negativas en consultas benignas pero incomodas, y la licencia Apache 2.0 permitida por el modelo base permite uso comercial con las condiciones habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal Qwen3-VL, familia Qwen3 |
| Parametros totales | 32B (modelo base denso; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.000 tokens (256.000 nativos) |
| Tipos de cuantizacion | 4 bits, cuantizacion afin, tamano de grupo 64 |
| Idiomas soportados | Ingles (segun la model card; el modelo base Qwen3-VL es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

Otros datos: modalidades text + image → text; pipeline `image-text-to-text`; libreria `mlx`; tamano del repo 19,6 GB (~17 GB en disco segun la model card); creado el 2026-05-22, actualizado el 2026-12-27; 1.461 descargas.

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-32B es un transformer denso multimodal de la familia Qwen3. Qwen3-VL sustituye el codificado posicional T-RoPE por marcas de tiempo textuales explicitas, lo que facilita el tratamiento de videos como secuencia de fotogramas con timestamps. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

La capa especifica de este artefacto es doble. Por un lado, huihui-ai aplico abliteration: una proyeccion que introduce un vector de direccion de rechazo ortogonal a los estados ocultos, siguiendo el metodo de Arditi et al. (2024), de modo que el modelo reduce sus negativas ante consultas benignas pero incomodas. Conviene subrayar que la abliteracion no mejora las capacidades generales del modelo; solo altera el comportamiento de rechazo. Por otro lado, divinetribe convirtio el modelo BF16 abliterado a MLX con `mlx-vlm` 0.4.4, aplicando cuantizacion afin de 4 bits con grupo 64.

## Capacidades

- Generacion de texto a partir de entrada de imagen y texto (image-text-to-text).
- Razonamiento visual sobre imagen unica, imagen multiple y video (via ingestion por fotogramas con timestamps textuales).
- OCR de imagenes y documentos.
- Ventana de contexto de 262.000 tokens, util para ingestas de capturas, documentos o secuencias de fotogramas extensas.
- Conversacion multi-turno.
- Comprension de idioma en ingles documentada; el resto de idiomas no esta confirmado en esta model card.
- Capacidad de computo en local en Apple Silicon mediante el framework MLX.
- Comportamiento abliterado: atenuacion de la direccion de rechazo en consultas benignas pero sensibles.

No se mencionan en la informacion disponible habilidades especificas de tool calling, function calling ni razonamiento agentico multi-paso para este artefacto.

## Casos de uso

- **Q&A visual sobre una imagen en local**: el modelo responde preguntas sobre una imagen en un Mac de 32 GB o mas sin envio de datos a un servicio externo, lo que elimina el riesgo de fuga de contenido no publico.
- **Razonamiento multiimagen**: comparar dos diagramas, resumir capturas de pantalla de varias paginas o contrastar imagenes de documentacion tecnica gracias a la ventana de 262.000 tokens, que permite incluir todas las imagenes y el contexto textual en un mismo prompt.
- **Comprension de video por fotogramas**: al trabajar Qwen3-VL con marcas de tiempo textuales, el modelo puede procesar secuencias de fotogramas con sus timestamps asociados, lo que resulta adecuado para revision de grabaciones o analisis de tutoriales.
- **OCR de documentos ofimaticos**: extraccion de texto de documentos que no se quieren enviar a una API de vision en la nube, como contratos, facturas o formulas tecnicas.
- **Revision documental en flujos de conformidad**: la model card menciona explicitamente revisiones de NDA, historiales medicos y declaraciones selladas, donde la inferencia local evita que el contenido salga del entorno.
- **Investigacion de seguridad y pruebas de moderacion**: al estar abliterado, el modelo no produce rechazos que sirvan de ruido en tareas de evaluacion de contenido, pruebas de sesgos o analisis de documentos atipicos.
- **Servidor local compatible con OpenAI**: mediante `mlx_vlm.server`, se expone un endpoint `http://localhost:8080/v1/chat/completions` que acepta el formato estandar de mensajes de vision, util para integrar aplicaciones existentes que hablen ese protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/espacio en disco**: aproximadamente 17 GB en disco para los pesos cuantizados a 4 bits; el repositorio completo ocupa 19,6 GB.
- **Memoria recomendada**: la model card indica que se ejecuta con comodidad en un Mac de 32 GB y con mayor fluidez en 64 GB o mas.
- **GPU**: no se detallan GPU NVIDIA especificas (A100, H100, RTX 4090) porque el formato MLX esta orientado a Apple Silicon. No es un modelo ejecutable en consumer GPU NVIDIA con los scripts indicados.
- **Compatibilidad Apple**: los chips de Apple Silicon con memoria unificada de 32 GB o superior son el objetivo de diseno.
- **Despliegue**: `mlx-vlm` 0.4.4 o superior para Python, CLI de `mlx_vlm.generate` y servidor local `mlx_vlm.server` compatible con la API de OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles. La model card solo califica el rendimiento como "snappy" en Macs de 64 GB o mas.

## Comparativa con modelos similares

| Modelo | Parametros | Modo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx (este) | 32B | Denso, 4 bits MLX | 262.000 | Apache 2.0 | Hugging Face |
| Huihui-Qwen3-VL-32B-Instruct-abliterated | 32B | Denso, BF16 | 256.000 | Apache 2.0 | Hugging Face (modelo base) |
| Cuantizaciones MLX no abliteradas de Qwen3-VL (lmstudio-community, mlx-community) | 32B | Denso, 3 a 8 bits MLX | 256.000 | Apache 2.0 | Hugging Face |
| Gemma-4-31B-it-abliterated-4bit-mlx (mismo autor, solo texto) | 31B | Denso, 4 bits MLX | no disponible | no disponible | Hugging Face |
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx (mismo autor, solo texto) | 70B | Denso, 8 bits MLX | no disponible | no disponible | Hugging Face |

La diferencia principal frente a las builds de mlx-community y lmstudio-community es la abliteracion, ausente en ellas. Frente a los modelos de texto del mismo autor, el aporte es la capacidad multimodal, que no incluye Gemma ni Llama.

## Limitaciones y advertencias

- **Abliteracion**: el modelo ha sido modificado para suprimir la direccion de rechazo, lo que aumenta la probabilidad de respuestas ante consultas sensibles. La model card advierte de usarlo con responsabilidad y recuerda que el usuario sigue sujeto a la licencia Apache 2.0 del Qwen3-VL original. No es una mejora general de capacidades.
- **Sesgos**: no se han documentado sesgos especificos del modelo cuantizado. Al derivar de Qwen3-VL y de una abliteracion, se mantienen los sesgos del modelo base y la modificacion puede alterar el comportamiento en temas sensibles.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de fiabilidad del modelo en la informacion disponible; no hay datos sobre la tasa de alucinacion en tareas de OCR, Q&A visual o video.
- **Idioma**: la model card solo declara soporte de ingles. El comportamiento en castellano u otros idiomas no esta verificado en esta ficha.
- **Licencia y uso comercial**: Apache 2.0 heredada del Qwen3-VL-32B-Instruct, que permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia. La abliteracion no transfiere automaticamente garantia alguna sobre moderacion o cumplimiento normativo en produccion.
- **Cuantizacion a 4 bits**: la perdida de calidad respecto al BF16 del modelo base no esta cuantificada en la informacion disponible, por lo que se recomienda validar en tareas criticas antes de reemplazar al modelo BF16.
- **Hardware**: no es ejecutable en GPU NVIDIA con los scripts de `mlx-vlm`; requiere Apple Silicon con al menos 32 GB de memoria unificada.
- **Ambito de plataforma**: la inferencia esta vinculada al stack MLX; no se ofrecen variantes GGUF, vLLM ni equivalentes en esta publicacion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated
- Organizacion huihui-ai: https://huggingface.co/huihui-ai
- Familia Qwen: https://huggingface.co/Qwen
- Paper de abliteracion (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- GitHub del autor: https://github.com/nicedreamzapp
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- AirGap AI (mencionado en la model card): https://nicedreamzwholesale.com/airgap/
