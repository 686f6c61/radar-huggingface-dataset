# FraserB-dev/sdxl-turbo-gguf

## Resumen

SDXL-Turbo GGUF es una conversión del modelo de difusión text-to-image SDXL-Turbo de Stability AI al formato GGUF, empaquetada en un único archivo cuantizado q4_0 de 2,7 GB y orientada al motor de inferencia stable-diffusion.cpp. El autor de la conversión es FraserB-dev, mientras que el modelo original (stabilityai/sdxl-turbo) es obra de Stability AI. El objetivo es claro: permitir la generación de imágenes en hardware de bajos recursos, incluidos teléfonos móviles, sin necesidad de GPU dedicada.

El modelo base cuenta con aproximadamente 3.469 millones de parámetros y está diseñado para generar imágenes en un solo paso de muestreo con cfg-scale 1, una de las características distintivas de la familia SDXL-Turbo. Esta conversión concreta añade el uso del decodificador VAE ligero taesdxl para reducir aún más el consumo de memoria.

Su relevancia radica en demostrar que un modelo de difusión de calidad SDXL puede ejecutarse en un dispositivo móvil de gama alta (el autor reporta unos 45 segundos por imagen de 512 px en un Galaxy Z Fold 5 con Snapdragon 8 Gen 2, usando 2,1 GB de memoria). Es una pieza útil para prototipado local, aplicaciones offline y experimentación en entornos sin GPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (UNet) sobre base SDXL, text-to-image |
| Parametros totales | 3.468.838.868 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; ventana de texto del codificador CLIP no especificada) |
| Tipos de cuantizacion | q4_0 (único archivo publicado) |
| Idiomas soportados | No disponible (prompts en texto; el codificador subyacente de SDXL es principalmente inglés) |
| Licencia | Stability AI Community License (stabilityai-ai-community) |
| Formato de pesos | GGUF (2,7 GB, un solo archivo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SDXL-Turbo: un modelo de difusión latente basado en UNet con codificadores de texto CLIP, entrenado por Stability AI mediante destilación adversarial (adversarial diffusion distillation) para permitir la generación en un único paso. La conversión a GGUF no altera la arquitectura, solo el formato y la precisión de los pesos, que pasan a q4_0 mediante la herramienta `sd-cli -M convert` de stable-diffusion.cpp (commit da1c031).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o las técnicas de alineación (RLHF/DPO) en la información proporcionada, ya que esta ficha describe una conversión y no el entrenamiento original. La innovación técnica destacable de esta conversión es la combinación de cuantización q4_0 con el decodificador VAE ligero taesdxl (madebyollin/taesdxl), que reduce drásticamente los requisitos de memoria y hace viable la inferencia en CPU móvil.

## Capacidades

- Generación de imágenes text-to-image a partir de descripciones en lenguaje natural.
- Generación en un solo paso de muestreo (steps 1) con cfg-scale 1, lo que minimiza el coste computacional.
- Resolución de trabajo de 512x512 px según la configuración recomendada por el autor.
- Ejecución en CPU sin GPU dedicada gracias al formato GGUF y a la cuantización q4_0.
- Integración con el decodificador VAE ligero taesdxl para reducir el uso de memoria.
- Compatibilidad con el ecosistema stable-diffusion.cpp (CLI y bindings asociados).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento, al tratarse de un modelo de imagen.

## Casos de uso

- Generación de imágenes offline en dispositivos móviles: el modelo puede ejecutarse en un teléfono de gama alta (por ejemplo, Snapdragon 8 Gen 2) generando imágenes de 512 px en torno a 45 segundos, útil para apps sin conexión.
- Prototipado rápido en portátiles sin GPU: al caber en 2,1 GB de memoria y ejecutarse en CPU, permite iterar sobre prompts e ideas de diseño en equipos modestos.
- Pruebas de concepto de pipelines text-to-image: sirve para validar flujos de generación de imágenes antes de migrar a modelos de mayor calidad o a infraestructura con GPU.
- Educación y demostraciones: su bajo coste de ejecución lo hace adecuado para talleres y entornos docentes donde no hay acceso a hardware especializado.
- Aplicaciones de escritorio ligeras: integrable en herramientas nativas mediante stable-diffusion.cpp para generar ilustraciones o borradores de forma local.
- Investigación en eficiencia de modelos de difusión: permite experimentar con cuantización q4_0 y decodificadores VAE ligeros en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es empírico: aproximadamente 45 segundos por imagen de 512 px en un Galaxy Z Fold 5 (Snapdragon 8 Gen 2) con 4 hilos y 2,1 GB de memoria.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el autor reporta 2,1 GB de memoria en inferencia en CPU móvil.
- GPU recomendadas: no disponibles; el modelo está pensado para CPU, aunque stable-diffusion.cpp puede aprovechar aceleración por hardware según la plataforma.
- ¿Cabe en GPU de consumo? Sí, con gran holgura, dado su tamaño de 2,7 GB en disco y ~2,1 GB en memoria; cualquier GPU de consumo moderna podría alojarlo.
- Opciones de despliegue: stable-diffusion.cpp (CLI `sd-cli`), con soporte del decodificador taesdxl.
- Latencia y throughput: ~45 s por imagen de 512 px en Snapdragon 8 Gen 2 con 4 hilos; no se dispone de datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FraserB-dev/sdxl-turbo-gguf | 3.469 M | GGUF q4_0 | 512 px, 1 paso | Stability AI Community | Hugging Face |
| stabilityai/sdxl-turbo (original) | 3.469 M | safetensors fp16 | 512 px, 1 paso | Stability AI Community | Hugging Face |
| SDXL base 1.0 | ~3.500 M | safetensors | 1024 px, múltiples pasos | CreativeML Open RAIL++-M | Hugging Face |

La diferencia principal frente al original es el formato y la cuantización, que reducen el tamaño y permiten ejecución en CPU a costa de cierta pérdida de calidad. Frente a SDXL base, la conversión hereda la ventaja de generación en un solo paso, aunque con menor resolución nativa.

## Limitaciones y advertencias

- La cuantización q4_0 introduce pérdida de calidad respecto al modelo fp16 original.
- Resolución de trabajo limitada a 512 px en la configuración recomendada; no está pensada para alta resolución.
- El codificador de texto subyacente de SDXL está orientado principalmente al inglés; el soporte multilingüe no está garantizado.
- Riesgo de sesgos y estereotipos heredados de los datos de entrenamiento originales de SDXL-Turbo.
- Posibilidad de generar contenido inexacto o inapropiado; se recomienda moderación en producción.
- La licencia Stability AI Community impone restricciones para uso comercial (requisitos de atribución y límites de ingresos anuales); es necesario revisar LICENSE.md antes de desplegar en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del artefacto.
- El autor no documenta pruebas exhaustivas de calidad ni comparativas frente al original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FraserB-dev/sdxl-turbo-gguf
- Modelo base: https://huggingface.co/stabilityai/sdxl-turbo
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Decodificador VAE ligero: https://huggingface.co/madebyollin/taesdxl
- Licencia: LICENSE.md en el repositorio del modelo
