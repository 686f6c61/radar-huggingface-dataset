# levikim/NSFW-Uncensored

## Resumen

NSFW-Uncensored es un modelo de generación de imágenes texto-a-imagen publicado por el usuario levikim en Hugging Face. Se distribuye como un checkpoint completo de Stable Diffusion XL (SDXL) en formato diffusers, con 2.567.463.684 parámetros en pesos safetensors y un repositorio de 13,9 GB. Su propósito declarado es servir como entorno de pruebas para explorar los límites de la censura en modelos de difusión, reduciendo las restricciones de contenido que suelen incorporar los modelos base.

El modelo se presenta como un fine-tune de SDXL orientado a la generación de contenido sin filtros, incluyendo material NSFW, y está etiquetado explícitamente como no apto para audiencias generales. La model card no documenta el proceso de entrenamiento, el dataset utilizado ni las técnicas de ajuste aplicadas, por lo que la mayor parte de los detalles técnicos de su construcción no están disponibles.

Por su tamaño y arquitectura, hereda las capacidades y limitaciones de SDXL: resolución nativa de 1024x1024, dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG), un UNet con atención y un VAE. Es relevante para quienes investigan el comportamiento de los filtros de seguridad en modelos generativos y para desarrolladores que necesitan un checkpoint SDXL sin restricciones para experimentación controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (UNet + doble text encoder CLIP + VAE) |
| Parametros totales | 2.567.463.684 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión; el prompt se tokeniza con CLIP, límite típico de 77 tokens por encoder) |
| Tipos de cuantizacion | no disponible en la model card; al ser SDXL es compatible con fp16, fp32 y cuantizaciones de la comunidad (GGUF, bitsandbytes) vía diffusers |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (formato diffusers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Stable Diffusion XL: un UNet con bloques de atención cruzada que recibe las representaciones de dos text encoders (CLIP ViT-L/14 y OpenCLIP ViT-bigG/14), un VAE para codificar y decodificar imágenes en el espacio latente, y un scheduler de difusión. El pipeline declarado es `StableDiffusionXLPipeline` de la librería diffusers.

No hay información pública sobre el dataset de entrenamiento, el número de pasos, el uso de técnicas como LoRA, DreamBooth o fine-tuning completo, ni sobre procesos de alineación o filtrado. La model card solo indica que el modelo "minimiza las restricciones de censura" y ofrece ejemplos de código con parámetros estándar de inferencia (30-50 pasos, guidance scale 7,5-8,0, resolución 768x768). No se documenta ninguna innovación técnica específica más allá de la eliminación de filtros de contenido.

## Capacidades

- Generación de imágenes texto-a-imagen con resolución configurable (ejemplos a 768x768; SDXL soporta hasta 1024x1024).
- Soporte de prompt negativo para excluir atributos no deseados (calidad, deformaciones, etc.).
- Control de semilla para reproducibilidad de resultados.
- Ajuste de pasos de inferencia y guidance scale para equilibrar fidelidad y calidad.
- Generación de contenido sin filtros de seguridad, incluyendo material NSFW.
- Compatible con el ecosistema diffusers y con endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación sobre filtros de seguridad: el modelo permite estudiar qué tipos de prompts superan los mecanismos de censura de los modelos base y cómo se comportan los clasificadores de contenido, en un entorno controlado y con fines académicos.
- Pruebas de robustez de pipelines de moderación: integrar el modelo en un banco de pruebas para evaluar si los filtros de salida de una aplicación detectan correctamente contenido no deseado.
- Generación de arte conceptual para adultos: estudio de composición, iluminación y estilos en un contexto de contenido para mayores de edad, con la licencia MIT que facilita su uso en proyectos personales o comerciales.
- Evaluación comparativa de checkpoints SDXL: usar este fine-tune como referencia frente a otros checkpoints para medir diferencias en fidelidad al prompt y calidad de imagen.
- Prototipado rápido de interfaces de generación de imágenes: al ser un pipeline diffusers estándar, se puede desplegar en demos internas con `DiffusionPipeline.from_pretrained` y precisión fp16 en GPU.
- Benchmarking de hardware: servir como carga de trabajo representativa de SDXL (2,5 mil millones de parámetros) para medir VRAM, latencia y throughput en distintas GPU.
- Docencia sobre ética de la IA: ilustrar de forma práctica cómo un fine-tune puede eliminar salvaguardas y qué implicaciones tiene para el despliegue responsable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6-8 GB para el pipeline completo (UNet, text encoders y VAE), con picos algo superiores según resolución y batch.
- En fp32 la huella se duplica (en torno a 12-14 GB), por lo que se recomienda fp16 en GPU.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100, H100 para mayor throughput; RTX 3060 de 12 GB o superiores pueden ejecutar el modelo en fp16 a resoluciones moderadas.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en fp16 y resolución 768x768; para 1024x1024 se recomienda 12 GB o más.
- Opciones de despliegue: diffusers (nativo), endpoints compatibles, y potencialmente ComfyUI, Automatic1111 o InvokeAI al ser un checkpoint SDXL; también cuantizaciones GGUF de la comunidad para CPU/GPU mixtas.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware, resolución y número de pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| NSFW-Uncensored (levikim) | 2.567.463.684 | SDXL, hasta 1024x1024 | MIT | Hugging Face |
| Stable Diffusion XL base (Stability AI) | ~2.567 M | 1024x1024 | CreativeML Open RAIL++-M | Hugging Face |
| SDXL fine-tunes sin filtros de la comunidad | ~2.567 M | 1024x1024 | variable (a menudo CreativeML o MIT) | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo (FID, CLIP score) en la información proporcionada. La comparación se limita a parámetros, resolución y licencia.

## Limitaciones y advertencias

- Contenido NSFW: el modelo está diseñado para generar material explícito; no debe desplegarse en entornos accesibles a menores ni en productos de consumo sin moderación.
- Sesgos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos de género, etnia o representación; los fine-tunes sin filtros suelen amplificar estereotipos presentes en los datos.
- Alucinación visual: como todo modelo de difusión, puede generar anatomías incorrectas, texto ilegible y artefactos, especialmente en resoluciones altas o prompts complejos.
- Limitación de idioma: solo se declara inglés; los prompts en otros idiomas pueden degradar la fidelidad.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material para adultos; el usuario asume la responsabilidad legal.
- Falta de documentación: no hay información sobre el proceso de entrenamiento, lo que dificulta la reproducibilidad y la evaluación de riesgos.
- Riesgo de suplantación: la model card usa el identificador `Heartsync/NSFW-Uncensored` en el código de ejemplo, distinto del ID del repositorio (`levikim/NSFW-Uncensored`), lo que puede causar errores de carga.
- Fecha de creación futura (2026-11-28) en los metadatos, un dato anómalo que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/levikim/NSFW-Uncensored
- Documentación de diffusers: https://huggingface.co/docs/diffusers
- Stable Diffusion XL (modelo base): https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
