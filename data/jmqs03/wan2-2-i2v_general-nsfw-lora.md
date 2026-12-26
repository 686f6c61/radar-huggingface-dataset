# jmqs03/Wan2.2-I2V_General-NSFW-LoRA

## Resumen
Wan2.2-I2V_General-NSFW-LoRA es un adaptador LoRA (Low-Rank Adaptation) subido por el usuario jmqs03 a Hugging Face, pensado para usarse sobre el modelo de generación de vídeo-a-partir-de-imagen Wan-AI/Wan2.2-I2V-A14B. El LoRA se activa mediante la palabra de disparo `nsfwsks` y está orientado a contenido para adultos (NSFW). El repositorio es un espejo del publicado originalmente en Civitai (modelo 1307155) y aparece referenciado también como nueva versión del usuario lopi999.

El artefacto se distribuye en formato diffusers bajo el template `diffusion-lora` y ocupa 1,2 GB en el repositorio, lo que es coherente con un conjunto de pesos LoRA de rango completo o alto rango añadidos sobre un base de 14.000 millones de parámetros (A14B). Su relevancia actual es limitada y muy de nicho: no aporta innovaciones arquitectónicas ni resultados de evaluación, y su interés radica únicamente en ser un ejemplo de adaptación LoRA de contenido NSFW sobre un modelo I2V de gran tamaño.

Toda la información técnica disponible proviene de las etiquetas y de la model card, lo que no es mucha: no se indican hiperparámetros de entrenamiento, número de pasos, learning rate ni mezcla de datasets. Conviene advertir que el ID del modelo menciona text-to-image y I2V de forma ambigua, y que el pipeline declarado en la ficha de Hugging Face (`text-to-image`) contradice el nombre del modelo base (image-to-video).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Wan-AI/Wan2.2-I2V-A14B (arquitectura del base no especificada en la información disponible) |
| Parametros totales | No disponible (el LoRA ocupa 1,2 GB en el repo; el base es A14B = 14.000 millones de parámetros) |
| Parametros activos | No disponible (el base Wan2.2-I2V-A14B es MoE según nomenclatura A14B, pero no se confirma en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors / diffusers (`template:diffusion-lora`) |

## Arquitectura y entrenamiento
El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base Wan-AI/Wan2.2-I2V-A14B para especializarlo en un dominio concreto. No se trata de un modelo entrenado desde cero: hereda íntegramente la arquitectura del base (un modelo Wan 2.2 de 14.000 millones de parámetros orientado a imagen-a-vídeo) y solo añade un delta de pesos. No se dispone de información sobre el método de entrenamiento (rango del LoRA, dimensiones, si es full-rank o de rango bajo, si se usó DreamBooth, etc.).

En cuanto a datos, las etiquetas listan siete datasets de Hugging Face, todos ellos de contenido para adultos y mayoritariamente en inglés: `vBogdan/blowjob_dataset`, `d14945921/wan_blowjob-dataset`, `d14945921/blowjob`, `Deenchik/blowjob_1`, `Amberamberamber/LoraNsfwRedLSP_extracted_lora_full_rank`, `yesidobyte/nsfw1024` e `Intuit-GenSRF/sexting-nsfw-adultconten`. No consta el número de imágenes ni de pasos de entrenamiento, ni si se aplicó alguna técnica de regularización o de ajuste fino por refuerzo. La única innovación técnica a señalar es la del propio modelo base, sobre cuyas mejoras no hay detalle en la información disponible.

## Capacidades
- Generación de contenido visual para adultos mediante la palabra de disparo `nsfwsks`, según la model card.
- Adaptación LoRA sobre el modelo base Wan2.2-I2V-A14B, por lo que hereda las capacidades del base en la medida en que la información disponible lo permite suponer (generación condicionada por imagen de entrada).
- Soporte multilingüe: limitado a inglés según la etiqueta de idioma.
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No consta capacidad de vision, audio ni thinking mode.

## Casos de uso
- Generación de vídeo o imagen para adultos bajo demanda: el LoRA se aplica sobre el base Wan2.2-I2V-A14B y se activa con `nsfwsks`, de modo que el flujo de inferencia sería cargar el base, cargar el adaptador y usar la palabra de disparo en el prompt.
- Reproducción del pipeline publicado en Civitai: la model card indica que es un espejo del modelo 1307155 de Civitai, por lo que su uso principal previsto es replicar las generaciones de ese espacio.
- Investigación sobre adaptadores LoRA de alta especialización: sirve como ejemplo de cómo un adaptador de 1,2 GB sobre un base de 14B puede especializarse en un dominio concreto.
- Pruebas de fine-tuning de modelos de difusión sobre datasets NSFW de Hugging Face: los datasets listados (blowjob_dataset, nsfw1024, sexting-nsfw-adultconten, etc.) son una referencia para reproducir entrenamientos similares.
- Análisis de sesgos y seguridad en modelos de difusión: el artefacto permite estudiar cómo los LoRA pueden alterar el comportamiento de un base seguro para producir contenido explícito, lo que es útil en trabajos de red-teaming.
- Evaluación de robustez de filtros de contenido: se puede usar como caso negativo para medir la eficacia de sistemas de moderación que revisen prompts o resultados.

Advertencia: el modelo está marcado con `not-for-all-audiences` y su uso comercial, aunque la licencia sea MIT, está sujeto a la legislación aplicable sobre contenido sexual generado por IA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para el LoRA aislado: no disponible de forma independiente; el adaptador pesa 1,2 GB en disco.
- VRAM estimada para el base Wan2.2-I2V-A14B en bf16: del orden de 28 GB solo para pesos; se requiere cuantización para GPUs de gama alta de consumo.
- GPU recomendadas: H100 o A100 80GB para inferencia en precisión completa; RTX 4090 24GB requeriría cuantización del base.
- ¿Cabe en consumer GPU? No con el base a 16 bits; sí el adaptador (1,2 GB) junto con una versión cuantizada del base en GPUs con ≥24 GB.
- Opciones de despliegue: diffusers, por ser el formato declarado; no consta soporte verificado de vLLM, llama.cpp, Ollama ni TGI (los tres últimos no aplican a un modelo de difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No consta información de benchmarks ni de modelos comparables en la documentación proporcionada; los adaptadores NSFW LoRA de difusión rara vez publican métricas objetivas, y la ficha no aporta ninguna.

## Limitaciones y advertencias
- Contenido sexualmente explícito: el modelo está destinado a generación NSFW y la ficha está marcada como `not-for-all-audiences`.
- Riesgo legal: la generación y distribución de contenido sexual puede estar restringida según la jurisdicción; aunque la licencia sea MIT, la responsabilidad de uso recae en quien despliega el modelo.
- Riesgo de alucinación y artefactos: como adaptador LoRA de alto rango sobre un base de vídeo, es probable que degradar la fidelidad del prompt original; no hay datos para cuantificarlo.
- Cobertura de idioma limitada a inglés según la etiqueta oficial.
- No hay información sobre sesgos, sobre la mezcla efectiva de datasets o sobre si los datasets principales han sido filtrados para menores u otras categorías prohibidas.
- El enlace `new_version` apunta a un repositorio de otro usuario (`lopi999`), lo que sugiere que el espejo de jmqs03 es una copia y no el artefacto autoritativo.
- No se ha publicado ninguna evaluación ni documentación técnica detallada; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Confusión de pipeline: la página indica `text-to-image`, pero el modelo base es de imagen a vídeo; conviene verificar la integración en diffusers antes de usarlo en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jmqs03/Wan2.2-I2V_General-NSFW-LoRA
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Nueva versión referenciada: https://huggingface.co/lopi999/Wan2.2-I2V_General-NSFW-LoRA
- Página en Civitai: https://civitai.com/models/1307155
- Datasets: https://huggingface.co/datasets/vBogdan/blowjob_dataset, https://huggingface.co/datasets/d14945921/wan_blowjob-dataset, https://huggingface.co/datasets/d14945921/blowjob, https://huggingface.co/datasets/Deenchik/blowjob_1, https://huggingface.co/datasets/Amberamberamber/LoraNsfwRedLSP_extracted_lora_full_rank, https://huggingface.co/datasets/yesidobyte/nsfw1024, https://huggingface.co/datasets/Intuit-GenSRF/sexting-nsfw-adultconten
