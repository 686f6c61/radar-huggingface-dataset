# mohammadJGh/Qwen-Image-gguf

## Resumen

Qwen-Image-gguf es una conversión directa al formato GGUF del modelo de generación de imágenes a partir de texto Qwen-Image, desarrollado originalmente por el equipo Qwen de Alibaba. La réplica está publicada por el usuario mohammadJGh a partir de la cuantización de city96, y mantiene la licencia Apache 2.0 del modelo base. Su propósito es permitir la ejecución del modelo de difusión en hardware de consumo mediante formatos cuantizados de baja precisión.

El modelo base cuenta con aproximadamente 20.430 millones de parámetros en sus pesos completos y está orientado a la generación de imágenes (pipeline text-to-image) con soporte de prompts en inglés y chino. La cuantización GGUF reduce drásticamente el espacio en disco y la VRAM necesaria, lo que lo hace interesante para la comunidad de ComfyUI y para entornos donde no hay acceso a GPUs de centro de datos.

El repositorio ocupa 213,9 GB en total, lo que refleja que incluye múltiples niveles de cuantización del mismo modelo. La publicación es reciente y no registra descargas ni interacciones en el momento de la consulta, por lo que debe considerarse un artefacto derivado sin validación independiente todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (modelo de generación de imagen a partir de texto); arquitectura interna del modelo base no disponible en detalle |
| Parametros totales | 20.430.401.088 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q5_K_M, Q4_K_M, Q3_K_M, Q3_K_S, Q2_K (citados en la model card) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Esta ficha corresponde a una conversión cuantizada del modelo Qwen-Image, no a un entrenamiento nuevo. El modelo base es un sistema de difusión para generación de imagen a partir de texto (text-to-image) con 20.430 millones de parámetros y prompt nativo en inglés y chino. La arquitectura interna detallada (tipo de backbone, mecanismo de atención, número de bloques) no está descrita en la información proporcionada.

La cuantización GGUF de city96 introduce una innovación técnica relevante: los formatos Q5_K_M, Q4_K_M y, especialmente, los de baja tasa de bits (Q3_K_M, Q3_K_S y Q2_K) emplean una lógica dinámica que mantiene la primera y la última capa en alta precisión. Según la model card, con este método incluso el Q2_K sigue siendo "razonablemente usable", y la comparación visual está disponible en una página de imgsli. No se dispone de datos sobre el corpus de entrenamiento, número de tokens, procesos de RLHF/DPO ni otros detalles del entrenamiento del modelo base.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image).
- Soporte de prompts en inglés y chino.
- Integración con ComfyUI mediante el nodo personalizado ComfyUI-GGUF.
- Funcionamiento en cuantizaciones que van desde Q5_K_M (mayor calidad) hasta Q2_K (menor huella), gracias a la lógica dinámica de alta precisión en las capas extremas.
- Requiere componentes auxiliares: un codificador de texto Qwen2.5-VL-7B y el VAE de Qwen-Image.
- No se documentan capacidades de edición de imagen, vídeo, control de estructura (ControlNet) ni tool calling en la información disponible.

## Casos de uso

- Generación de ilustraciones y arte conceptual en ComfyUI: se cargaría el GGUF del modelo de difusión en `ComfyUI/models/diffusion_models`, el codificador Qwen2.5-VL-7B y el VAE en sus carpetas correspondientes, y se ejecutaría el flujo de ejemplo incluido en el repositorio. Adecuado porque el formato GGUF está pensado para ejecutarse fuera de GPUs de centro de datos.
- Despliegue en hardware de consumo: las cuantizaciones Q3_K_S y Q2_K permiten reducir la VRAM necesaria frente a los pesos completos, y la model card indica que Q2_K sigue siendo usable gracias a la lógica de capas extremas en alta precisión. Útil en estaciones de trabajo con RTX 4090 o inferiores.
- Prototipado de pipelines de ilustración con prompts en chino e inglés: el modelo base tiene soporte nativo para ambos idiomas, lo que resulta útil para equipos que operan en mercados anglófonos y chinos.
- Investigación en cuantización de modelos de difusión: la inclusión de múltiples niveles (Q5_K_M a Q2_K) permite estudiar el compromiso entre tamaño y calidad perceptual, con la comparación visual disponible en imgsli como referencia.
- Integración en flujos de generación masiva o por lotes: al ejecutarse mediante ComfyUI, se puede encadenar con otros nodos para producir variaciones de imagen de forma automatizada en un grafo.
- Reproducción local de flujos publicados por terceros: el repositorio incluye un archivo de workflow (`qwen-image_workflow.json`), lo que facilita replicar configuraciones existentes sin depender del modelo base en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. Los pesos completos suman 20.430 millones de parámetros; el formato GGUF permite reducir el peso en disco y en memoria según el nivel de cuantización, pero no se aportan cifras de VRAM por cuantización.
- GPU recomendadas: no disponible en la información proporcionada. El formato GGUF está orientado a permitir ejecución en hardware de consumo, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: plausible por el formato GGUF, pero no se detalla qué cuantización cabe en cada tarjeta.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-GGUF; la model card indica colocar el modelo en `ComfyUI/models/diffusion_models`, el codificador Qwen2.5-VL-7B en `ComfyUI/models/text_encoders` y el VAE en `ComfyUI/models/vae`. No se mencionan vLLM, Ollama, TGI ni llama.cpp.
- Latencia y throughput: no disponible.
- El repositorio completo ocupa 213,9 GB, por lo que conviene descargar solo la cuantización necesaria en lugar de clonar todo el espacio de pesos.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables en la búsqueda. Los únicos modelos vecinos citados en la model card son los componentes auxiliares y los pesos del modelo base:

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-gguf (esta ficha) | 20.430 millones (pesos completos) | GGUF | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen-Image (base) | 20.430 millones (pesos completos) | Safetensors | Apache 2.0 | Hugging Face (base) |
| Qwen2.5-VL-7B-Instruct (codificador de texto) | No disponible | Safetensors / GGUF | No disponible en la información | Hugging Face |
| Qwen-Image VAE (componente) | No disponible | Safetensors | No disponible en la información | Hugging Face (Comfy-Org) |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información proporcionada, pero el soporte se limita a inglés y chino, lo que puede sesgar la calidad de las imágenes ante prompts en otros idiomas.
- Alucinación y fidelidad: no se aportan métricas de calidad perceptual ni de alineamiento prompt-imagen; la model card advierte que la imagen de muestra tiene "un tamaño de muestra de 1, no estrictamente representativo".
- Idiomas: solo inglés (en) y chino (zh).
- Licencia: Apache 2.0 en esta cuantización, pero la model card advierte que "al ser un modelo cuantizado y no un finetune, aplican las mismas restricciones y términos de licencia originales", por lo que conviene verificar los términos del modelo base Qwen/Qwen-Image antes de un uso comercial.
- Ausencia de validación independiente: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, publicado el 2026-12-27 y actualizado minutos después, sin evidencia de pruebas comunitarias.
- Calidad de las cuantizaciones bajas: aunque la model card afirma que Q2_K es "razonablemente usable" con la nueva lógica de capas extremas, se trata de una afirmación del autor de la cuantización, no de una evaluación objetiva.
- Dependencia de componentes externos: requiere un codificador Qwen2.5-VL-7B y el VAE de Qwen-Image, cuyo consumo de recursos se suma al del modelo de difusión.
- Tamaño del repositorio: 213,9 GB, lo que puede provocar descargas accidentales completas si no se seleccionan archivos concretos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mohammadJGh/Qwen-Image-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen-Image
- Nodo ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- ComfyUI: https://github.com/comfyanonymous/ComfyUI/
- Codificador de texto Qwen2.5-VL-7B (Safetensors): https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/tree/main/split_files/text_encoders
- Codificador de texto Qwen2.5-VL-7B (GGUF): https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF/tree/main
- VAE de Qwen-Image: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/blob/main/split_files/vae/qwen_image_vae.safetensors
- Comparación visual de cuantizaciones: https://imgsli.com/NDA0MTIy
- Workflow de ejemplo: media/qwen-image_workflow.json (relativo al repositorio)
- Salidas de ejemplo: media/qwen-image.jpg (relativo al repositorio)
