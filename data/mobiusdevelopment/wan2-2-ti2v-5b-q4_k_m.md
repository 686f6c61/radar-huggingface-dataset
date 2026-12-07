# MobiusDevelopment/Wan2.2-TI2V-5B-Q4_K_M

## Resumen

Wan2.2-TI2V-5B-Q4_K_M es un paquete cuantizado del modelo de generación de vídeo a partir de texto Wan 2.2 TI2V 5B, desarrollado originalmente por Wan-AI (Alibaba) y redistribuido por MobiusDevelopment. El paquete agrupa en un único repositorio tres componentes necesarios para la inferencia con stable-diffusion.cpp: el modelo de difusión cuantizado en Q4_K_M, el VAE de Wan 2.2 en safetensors y el codificador de texto umt5-xxl en Q8_0. El objetivo es claro: permitir la generación de vídeo desde texto en GPUs con menos de 20 GB de VRAM, algo que el modelo original en precisión completa no permite.

El modelo base cuenta con aproximadamente 5.680 millones de parámetros (5,68 B) y está orientado a la tarea text-to-video. Esta versión cuantizada reduce el peso del modelo de difusión a Q4_K_M, mientras que el codificador de texto se mantiene en Q8_0 para preservar la calidad de la comprensión del prompt. El conjunto completo ocupa unos 10,9 GB en disco y requiere alrededor de 11 GB de memoria para ejecutarse según la model card.

La relevancia de esta ficha radica en que democratiza el acceso a un modelo de vídeo de última generación en hardware de consumo, a través del ecosistema stable-diffusion.cpp, que permite ejecución en CPU y GPU sin depender de frameworks pesados como PyTorch con CUDA. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (text-to-video) con VAE y codificador de texto umt5-xxl |
| Parametros totales | 5.680.910.336 (5,68 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no aplica contexto de texto en el sentido de LLM) |
| Tipos de cuantizacion | Q4_K_M (modelo de difusión), Q8_0 (codificador de texto umt5-xxl) |
| Idiomas soportados | no disponible (el prompt se procesa vía umt5-xxl, multilingüe, pero no se especifica lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo de difusión y codificador de texto), safetensors (VAE) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-TI2V-5B es un modelo de difusión para generación de vídeo a partir de texto. La arquitectura combina un modelo de difusión (probablemente un transformer de difusión, aunque la model card no detalla la arquitectura interna) con un VAE para la codificación y decodificación de fotogramas de vídeo, y un codificador de texto umt5-xxl para procesar el prompt. El modelo original fue entrenado por Wan-AI; no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal de esta redistribución es la cuantización a Q4_K_M del modelo de difusión, que reduce drásticamente los requisitos de memoria manteniendo el VAE en safetensors (sin cuantizar) y el codificador de texto en Q8_0 para preservar la calidad de la codificación del prompt. El paquete está diseñado específicamente para stable-diffusion.cpp, lo que permite inferencia eficiente en CPU y GPU con soporte para `--diffusion-fa` (atención flash para difusión) y `--offload-to-cpu`.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución de hasta 832x480 píxeles y 33 fotogramas según la configuración de ejemplo.
- Control de la generación mediante parámetros de muestreo: `--cfg-scale` (6.0 en el ejemplo), `--sampling-method` (euler), `--flow-shift` (3.0).
- Procesamiento de prompts en lenguaje natural a través del codificador umt5-xxl, que es multilingüe (aunque no se detalla la lista de idiomas).
- Ejecución en hardware de consumo gracias a la cuantización Q4_K_M y al soporte de offload a CPU.
- Integración con stable-diffusion.cpp mediante la herramienta `sd-cli` con el modo `vid_gen`.
- No se especifica soporte de tool calling, agentes, visión, audio ni modo de razonamiento (thinking), ya que es un modelo de generación de vídeo, no un LLM.

## Casos de uso

- Generación de clips de vídeo cortos para prototipado rápido: un desarrollador puede crear vídeos de 33 fotogramas a 832x480 para validar ideas visuales antes de producir con modelos de mayor calidad, gracias a que el paquete cabe en GPUs de menos de 20 GB.
- Creación de contenido para redes sociales: el modelo permite generar vídeos breves a partir de descripciones textuales, adecuado para equipos con hardware limitado que no pueden ejecutar modelos de vídeo en precisión completa.
- Pruebas de concepto en investigación sobre difusión de vídeo: al estar empaquetado para stable-diffusion.cpp, facilita la experimentación en entornos sin PyTorch/CUDA, incluyendo ejecución en CPU con offload.
- Educación y demostraciones: el paquete autocontenido (modelo, VAE y codificador de texto) simplifica la instalación y permite demostrar generación de vídeo en talleres o aulas con GPUs de gama media.
- Generación de storyboards animados: guionistas y diseñadores pueden convertir descripciones de escenas en vídeos preliminares para comunicar ideas visuales.
- Integración en pipelines de previsualización: herramientas de edición o creación de contenido pueden incorporar este modelo para generar previsualizaciones de vídeo a partir de texto sin requerir infraestructura de datacenter.
- Experimentación con cuantización en modelos de difusión: investigadores pueden evaluar el impacto de Q4_K_M en la calidad del vídeo generado frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB según la model card (con `--offload-to-cpu`).
- GPU recomendadas: no se especifican modelos concretos; el objetivo declarado es GPUs con menos de 20 GB de VRAM.
- Cabe en GPUs de consumo con al menos 11-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4080), aunque no se confirma oficialmente.
- Opciones de despliegue: stable-diffusion.cpp mediante `sd-cli` con modo `vid_gen`; soporta `--diffusion-fa` y `--offload-to-cpu`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-Q4_K_M (este) | 5,68 B | no aplica | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Wan-AI/Wan2.2-TI2V-5B (original) | 5,68 B | no aplica | no disponible | Apache 2.0 | Hugging Face (safetensors) |
| QuantStack/Wan2.2-TI2V-5B-GGUF | 5,68 B | no aplica | no disponible | Apache 2.0 | Hugging Face (GGUF) |

No se dispone de datos de benchmarks para comparar el rendimiento entre estas variantes. La diferencia principal entre este paquete y el original es la cuantización Q4_K_M y el empaquetado con VAE y codificador de texto para stable-diffusion.cpp.

## Limitaciones y advertencias

- Al ser una cuantización Q4_K_M del modelo de difusión, es previsible una pérdida de calidad en el vídeo generado respecto al modelo en precisión completa, aunque no se cuantifica en la información disponible.
- El VAE se mantiene en safetensors sin cuantizar y el codificador de texto en Q8_0, lo que añade requisitos de memoria adicionales.
- No se especifican los idiomas soportados por el codificador umt5-xxl en esta ficha; aunque umt5 es multilingüe, la calidad por idioma no está documentada.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir contenido incoherente o no fiel al prompt.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codificador de texto tienen sus propias licencias (Apache 2.0 según la model card); se recomienda verificar los términos de umt5-xxl de Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del paquete.
- La fecha de creación indicada (2026-12-07) es futura respecto a la fecha actual, lo que puede indicar un error en los metadatos o una fecha programada.
- No se proporcionan detalles sobre el dataset de entrenamiento ni sobre sesgos conocidos del modelo base.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/MobiusDevelopment/Wan2.2-TI2V-5B-Q4_K_M
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Fuente del GGUF cuantizado: https://huggingface.co/QuantStack/Wan2.2-TI2V-5B-GGUF
- Fuente del codificador de texto: https://huggingface.co/city96/umt5-xxl-encoder-gguf
- stable-diffusion.cpp: no disponible en la información proporcionada
