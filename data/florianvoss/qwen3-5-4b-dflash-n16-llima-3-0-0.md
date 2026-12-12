# florianvoss/Qwen3.5-4B-DFlash-N16-LLiMa-3.0.0

## Resumen

Qwen3.5-4B-DFlash-N16-LLiMa-3.0.0 es un paquete compilado del modelo multimodal Qwen3.5-4B, empaquetado por el usuario florianvoss para su ejecución en hardware de SiMa.ai Modalix mediante el runtime LLiMa (Neat Runtime 0.6.0 o superior). No se trata de un modelo entrenado desde cero, sino de una distribución de inferencia que combina un modelo objetivo cuantizado (INT4 en pesos del modelo de lenguaje, BF16 en activaciones) con un modelo borrador (draft) en INT8 para decodificación especulativa DFlash, una técnica que acelera la generación al proponer varios tokens candidatos que el modelo objetivo valida en paralelo.

El modelo base es Qwen3.5-4B, un transformer multimodal de 4.000 millones de parámetros con capacidad image-text-to-text, distribuido originalmente por simaai en formato safetensors y adaptado aquí a un formato compilado propietario que no puede cargarse con `transformers.AutoModel`. La relevancia de esta ficha es acotada: el artefacto está pensado exclusivamente para placas Modalix de SiMa.ai, con una ventana de contexto fija de 4.096 tokens y resolución de imagen fija de 448 × 448 píxeles.

El paquete ocupa 9,6 GB en el repositorio y no registra descargas en el momento de la consulta, lo que sugiere un uso muy restringido a entornos con hardware Modalix. La licencia declarada es Apache 2.0, heredada del modelo base, aunque conviene verificar los términos de los checkpoints fuente originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), modelo base Qwen3.5-4B; paquete compilado con decodificación especulativa DFlash |
| Parametros totales | 4.000 millones (modelo base Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (entrada + salida); recompilable a 8.192 tokens |
| Tipos de cuantizacion | BF16 en activaciones, INT4 en pesos del modelo objetivo de lenguaje, INT8 en pesos del modelo borrador (draft/assistant) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos compilados para SiMa.ai Modalix (no safetensors, no GGUF, no cargable con transformers) |
| Resolución de imagen | 448 × 448 fija |
| Tamaño del repositorio | 9,6 GB |
| Librería | llima |
| Runtime requerido | SiMa.ai Neat Runtime 0.6.0 o superior con soporte DFlash |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B, un transformer multimodal de 4.000 millones de parámetros que procesa entradas de imagen y texto para generar texto. Sobre esa base, el paquete incorpora un esquema de decodificación especulativa DFlash: un modelo borrador pequeño en INT8 propone secuencias de tokens candidatos que el modelo objetivo en INT4 verifica en una sola pasada, reduciendo el número de pasos de decodificación necesarios. Según la model card, esto puede ofrecer entre 2 y 4 veces más throughput de generación respecto al modelo de decodificación estándar, aunque el rango es indicativo y depende de la aplicación, la entrada y la tasa de aceptación del borrador. La aceleración se refiere únicamente a la fase de decodificación posterior al primer token, no necesariamente a la latencia total ni al prefill.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni sobre si se aplicaron técnicas de RLHF o DPO en el modelo base, más allá de lo que pueda figurar en la model card de Qwen3.5-4B original. La compilación para Modalix se realiza mediante el script `compile.sh` en un entorno compatible con SiMa.ai Model Compiler, que descarga checkpoints fuente fijados y compila ambos componentes (objetivo y borrador). El paquete incluye directorios separados para ambos componentes, que deben mantenerse juntos para que el runtime los localice.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto), con pipeline image-text-to-text.
- Descripción y comprensión de imágenes a resolución fija de 448 × 448.
- Decodificación especulativa DFlash con modelo borrador INT8, que acelera la generación entre 2 y 4 veces según la tasa de aceptación.
- Conversación multi-turno dentro de la ventana de 4.096 tokens.
- No se dispone de información sobre soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la documentación proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se mencionan modos especiales como thinking mode, audio o vídeo.

## Casos de uso

- Asistente multimodal en el borde: el modelo puede desplegarse en una placa Modalix para describir imágenes capturadas por sensores locales, sin enviar datos a la nube, gracias a su resolución fija de 448 × 448 y a la ventana de 4.096 tokens.
- Descripción de imágenes en entornos industriales: integrado en el runtime LLiMa, puede generar informes textuales de imágenes de inspección visual en tiempo real, aprovechando la aceleración DFlash para reducir la latencia de decodificación.
- Demo de asistente multimodal: la guía GenAI Multimodal Assistant de SiMa.ai permite montar una aplicación de referencia que combina entrada de imagen y texto para atención al usuario en kioscos o paneles.
- Prototipado de aplicaciones de visión-lenguaje en hardware dedicado: útil para equipos que evalúan el rendimiento de Qwen3.5-4B en aceleradores Modalix antes de comprometerse con un despliegue mayor.
- Generación de texto asistida por imagen en sistemas embebidos: por ejemplo, lectura de etiquetas o documentos capturados por cámara y generación de resúmenes o respuestas en lenguaje natural.
- Servicio de API compatible con OpenAI u Ollama: mediante la guía Serve GenAI Models, el modelo puede exponerse como endpoint local para integrarse en aplicaciones existentes que ya consumen APIs de ese tipo.
- Recompilación para contextos mayores: equipos con necesidades de 8.192 tokens pueden recompilar ambos componentes con `MAX_NUM_TOKENS=8192` y desplegar la nueva variante.

## Benchmarks y rendimiento

La model card indica una aceleración de generación de aproximadamente 2 a 4 veces frente al modelo de decodificación estándar, dependiendo de la aplicación y de la tasa de aceptación del borrador. Se remite a `benchmarks.md` para mediciones detalladas, pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

| Métrica | Valor |
|---|---|
| Aceleración de decodificación (DFlash vs. estándar) | 2–4× (rango indicativo) |
| Benchmarks académicos (MMLU, HumanEval, GSM8K) | No disponibles en la información proporcionada |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix. El paquete no puede ejecutarse en GPU convencionales ni en CPU con transformers.
- Runtime: SiMa.ai Neat Runtime 0.6.0 o superior, con soporte LLiMa y DFlash.
- Almacenamiento: 9,6 GB para el repositorio completo, con ambos directorios de componentes (objetivo y borrador) preservados.
- Ruta de despliegue recomendada: `/media/nvme/llima/models/` en el dispositivo Modalix.
- Opciones de despliegue: CLI `llima run`, aplicación GenAI Multimodal Assistant, o APIs compatibles con OpenAI u Ollama mediante la guía Serve GenAI Models.
- VRAM estimada: no aplica en el sentido convencional; el modelo se ejecuta en el acelerador Modalix con cuantización INT4/INT8 y activaciones BF16.
- Latencia y throughput: no se proporcionan cifras absolutas, solo el rango relativo de aceleración de 2 a 4 veces en decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-DFlash-N16-LLiMa-3.0.0 | 4.000 M | 4.096 tokens (8.192 recompilando) | INT4 objetivo, INT8 borrador, BF16 activaciones | Apache 2.0 | Solo SiMa.ai Modalix |
| Qwen3.5-4B-Autoround-a16w4 (modelo estándar) | 4.000 M | 4.096 tokens | INT4 pesos, BF16 activaciones | Apache 2.0 | Solo SiMa.ai Modalix |
| Qwen3.5-4B-Autoround-Safetensors (checkpoint fuente) | 4.000 M | No disponible | Safetensors sin compilar | Apache 2.0 | Hugging Face, cargable con transformers |
| Qwen3.5-4B-DFlash-RTN-INT8-Safetensors (borrador) | No disponible | No disponible | INT8 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá del rango de aceleración indicado para DFlash.

## Limitaciones y advertencias

- El repositorio contiene artefactos compilados para Modalix y no puede cargarse con `transformers.AutoModel`; no es portable a GPU convencionales.
- La ventana de contexto del paquete descargable es de 4.096 tokens, incluyendo entrada y salida; ampliarla requiere recompilar ambos componentes.
- La resolución de imagen está fijada a 448 × 448 en este paquete compilado.
- El modelo borrador debe mantenerse junto al objetivo en el mismo directorio padre; si falta cualquiera de los dos, el runtime falla.
- La aceleración DFlash es indicativa (2–4×) y puede ser menor o mayor según la tasa de aceptación del borrador y la carga de trabajo.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas del modelo base en la documentación proporcionada.
- Aunque la licencia declarada es Apache 2.0, conviene verificar los términos de los checkpoints fuente (simaai/Qwen3.5-4B-Autoround-Safetensors y simaai/Qwen3.5-4B-DFlash-RTN-INT8-Safetensors) antes de uso comercial.
- El repositorio no registra descargas y tiene un único like, lo que sugiere poca validación comunitaria del paquete.
- Requiere permisos de lectura sobre `/media/nvme` y acceso al runtime Neat actualizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florianvoss/Qwen3.5-4B-DFlash-N16-LLiMa-3.0.0
- Modelo estándar de decodificación: https://huggingface.co/simaai/Qwen3.5-4B-Autoround-a16w4
- Checkpoint objetivo: https://huggingface.co/simaai/Qwen3.5-4B-Autoround-Safetensors
- Checkpoint borrador: https://huggingface.co/simaai/Qwen3.5-4B-DFlash-RTN-INT8-Safetensors
- Guía de inicio de Neat: https://developer.sima.ai/software/getting-started/
- GenAI con LLiMa: https://developer.sima.ai/software/genai-llima/
- Servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Demo GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
