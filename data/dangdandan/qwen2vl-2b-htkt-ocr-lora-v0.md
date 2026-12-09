# DangDanDan/qwen2vl-2b-htkt-ocr-lora-v0

## Resumen

`DangDanDan/qwen2vl-2b-htkt-ocr-lora-v0` es un adaptador LoRA (PEFT) de bajo rango entrenado mediante SFT sobre el modelo base `unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit`, que a su vez es una versión cuantizada en 4 bits del modelo multimodal Qwen2-VL-2B-Instruct de Alibaba. El nombre del repositorio sugiere un ajuste orientado a tareas de OCR (reconocimiento óptico de caracteres), aunque la model card no documenta explícitamente el propósito, el dataset ni los hiperparámetros empleados.

Se trata de un artefacto de pesos de adaptador (0,2 GB), no de un modelo completo: para utilizarlo es necesario cargar primero el modelo base cuantizado en bnb-4bit y aplicar encima el adaptador mediante la librería PEFT. El autor no ha rellenado ninguna sección sustantiva de la model card (entrenamiento, datos, evaluación, licencia, idiomas), por lo que la mayoría de los datos técnicos de esta ficha se infieren del modelo base o se marcan como no disponibles.

Su relevancia es limitada y experimental: cuenta con 0 descargas y 0 likes en el momento de la consulta, y no aporta documentación reproducible. Resulta útil únicamente como ejemplo de flujo de fine-tuning LoRA con Unsloth sobre un VLM pequeño para tareas de OCR, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen2-VL (modelo base: Qwen2-VL-2B-Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2-VL-2B-Instruct tiene aproximadamente 2,2 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2-VL-2B-Instruct soporta hasta 32 768 tokens |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base referenciado está cuantizado en bnb-4bit |
| Idiomas soportados | No disponible (el modelo base Qwen2-VL es multilingüe, pero el adaptador no lo declara) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango (PEFT 0.22.0) aplicado sobre un transformer multimodal Qwen2-VL de 2B parámetros. Qwen2-VL combina un codificador visual con un decoder de lenguaje basado en la familia Qwen2, e incorpora mecanismos de atención con RoPE multimodal para procesar imágenes de resolución variable. El modelo base empleado está cuantizado en 4 bits mediante bitsandbytes y empaquetado por Unsloth, lo que reduce el coste de memoria del fine-tuning.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, los hiperparámetros (rango LoRA, alpha, learning rate, épocas) ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card es la plantilla por defecto de Hugging Face sin rellenar. El único dato concreto de entrenamiento es la mención a SFT (supervised fine-tuning) y al framework Unsloth/TRL en las etiquetas. El sufijo "htkt-ocr" del nombre sugiere un ajuste para reconocimiento de texto en imágenes, pero no está verificado por el autor.

## Capacidades

- Generación de texto condicionada por imagen, heredada del modelo base Qwen2-VL-2B-Instruct.
- Procesamiento de imágenes de resolución variable mediante atención multimodal.
- Presunta especialización en OCR (lectura de texto en imágenes), inferida del nombre del repositorio y no documentada.
- Conversación multi-turno (etiqueta `conversational`).
- Soporte de tool calling y function calling: no disponible en la documentación del adaptador; el modelo base Qwen2-VL-Instruct sí lo soporta parcialmente.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingües: no declaradas; el modelo base es multilingüe pero el adaptador no especifica idiomas.
- Modo thinking, visión extendida o audio: no disponible.

## Casos de uso

- Extracción de texto en documentos escaneados: aplicar el adaptador sobre Qwen2-VL-2B-Instruct para digitalizar facturas, recibos o formularios, aprovechando la presumible especialización OCR del ajuste. Requiere validación previa, ya que no hay métricas publicadas.
- Prototipado de pipelines de OCR con recursos limitados: al ser un adaptador de 0,2 GB sobre un modelo de 2B en 4 bits, permite experimentar en una GPU de consumo sin infraestructura dedicada.
- Investigación sobre fine-tuning LoRA multimodal: sirve como referencia de flujo Unsloth + PEFT + TRL para reproducir el entrenamiento con otros datasets.
- Preprocesamiento de datos para RAG: usar el modelo para transcribir texto de imágenes antes de indexarlo en un sistema de recuperación, siempre que se valide la calidad de la transcripción.
- Clasificación y enrutado de documentos a partir de su contenido visual y textual, en entornos de bajo volumen donde el coste computacional importa más que la precisión máxima.
- Evaluación comparativa de adaptadores OCR pequeños frente a modelos dedicados (TrOCR, Donut, PaddleOCR) en tareas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bnb-4bit ocupa aproximadamente 1,5-2 GB de pesos; con el adaptador y el overhead de activaciones y caché KV, se estima un consumo de 4-6 GB para contextos moderados (estimación, no dato del autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia cómoda (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); A100/H100 solo si se necesita throughput alto o lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8 GB o más con cuantización 4 bits.
- Opciones de despliegue: transformers + PEFT (ruta nativa del adaptador); vLLM y TGI no soportan adaptadores LoRA multimodales de forma estándar sin conversión; llama.cpp/Ollama requerirían fusionar el adaptador con el modelo base y convertir a GGUF, lo cual no está documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2vl-2b-htkt-ocr-lora-v0 (este) | ~2,2B (base) + adaptador LoRA | No disponible (base: 32k) | Adaptador LoRA sobre VLM | No disponible | Hugging Face, 0 descargas |
| Qwen2-VL-2B-Instruct (base) | ~2,2B | 32 768 tokens | VLM completo | Apache 2.0 (según el modelo original de Qwen) | Hugging Face, ampliamente utilizado |
| TrOCR (Microsoft) | ~334M (base) / ~558M (large) | No aplica (encoder-decoder de imagen) | Modelo OCR dedicado | MIT | Hugging Face |
| Donut (Naver Clova) | ~177M-200M | No aplica | Modelo OCR/documento end-to-end | MIT | Hugging Face |

La comparación con TrOCR y Donut es orientativa: son modelos específicos de OCR, mientras que este adaptador se apoya en un VLM generalista. No hay datos de rendimiento del adaptador que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card está completamente sin rellenar: no hay información sobre datos de entrenamiento, evaluación, sesgos ni uso previsto.
- Riesgo alto de alucinación y de transcripción incorrecta en OCR: no hay métricas que respalden la calidad del ajuste.
- El adaptador no es un modelo autónomo: requiere cargar el modelo base `unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit`, lo que añade dependencia de bitsandbytes y Unsloth.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y verificar la licencia del modelo base (Qwen2-VL se distribuye bajo Apache 2.0, pero el adaptador no lo confirma).
- Idiomas no declarados: no hay garantía de soporte para castellano u otros idiomas en la tarea de OCR.
- Sin descargas ni validación comunitaria: no hay evidencia de que el ajuste funcione más allá del entorno del autor.
- El nombre del repositorio sugiere OCR, pero no hay confirmación documental del propósito ni del dominio de aplicación.
- Fecha de creación futura (2026-12-09) en los metadatos, lo que puede indicar un artefacto de prueba o un error de registro.

## Enlaces

- Hugging Face: https://huggingface.co/DangDanDan/qwen2vl-2b-htkt-ocr-lora-v0
- Modelo base: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Paper de Qwen2-VL: https://arxiv.org/abs/2409.12191
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
