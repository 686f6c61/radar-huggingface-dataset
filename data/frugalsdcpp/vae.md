# FrugalSDCPP/VAE

## Resumen

FrugalSDCPP/VAE es un repositorio de pesos de codificadores automáticos variacionales (VAE) destinados a la decodificación de latentes en modelos de generación de imágenes, empaquetados para su uso con la herramienta FrugalSDCPP y `stable-diffusion.cpp`. El repositorio no contiene un modelo propio: recopila copias exactas de tres VAE publicados por terceros (Black Forest Labs y Qwen/Comfy-Org) para que todas las piezas necesarias estén en un único lugar.

Los tres ficheros suman unos 0,84 GB: `ae.safetensors` (0,34 GB, procedente de FLUX.1 schnell, para Z-Image Turbo), `qwen_image_vae.safetensors` (0,25 GB, procedente de Qwen-Image, para Anima Turbo y Krea 2 Turbo) y `full_encoder_small_decoder.safetensors` (0,25 GB, procedente de FLUX.2 Small Decoder, para FLUX.3 Image klein e Ideogram 4.6). Cada uno de ellos basta para un modelo concreto y, conjuntamente, cubren todos los modelos de imagen contemplados por el proyecto.

Su relevancia es operativa: no se trata de un VAE entrenado ex novo, sino de un paquete de distribución pensado para simplificar el despliegue local y en entornos frugales de la fase de decodificación de imagen, con licencia Apache 2.0 heredada de los originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (codificador automático variacional) para modelos de difusión de imagen |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (no aplica: modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ae.safetensors, qwen_image_vae.safetensors, full_encoder_small_decoder.safetensors) |

## Arquitectura y entrenamiento

El repositorio no aporta detalles de arquitectura ni de entrenamiento propios, ya que los pesos son copias sin modificar de los originales de Black Forest Labs y Qwen. Se trata de tres VAEs independientes, cada uno diseñado para decodificar las latentes producidas por un conjunto concreto de modelos de generación de imagen:

- `ae.safetensors` (0,34 GB): VAE de FLUX.1 schnell, usado por Z-Image Turbo.
- `qwen_image_vae.safetensors` (0,25 GB): VAE de Qwen-Image, usado por Anima Turbo y Krea 2 Turbo.
- `full_encoder_small_decoder.safetensors` (0,25 GB): VAE del FLUX.2 Small Decoder, usado por FLUX.3 Image klein e Ideogram 4.6.

No se documentan en la información disponible innovaciones técnicas propias, número de tokens de entrenamiento, composición del dataset ni procedimientos de RLHF/DPO, dado que estos pesos no fueron entrenados ni modificados por el autor del repositorio. La única indicación operativa es que los ficheros deben colocarse en `models/vae` para que la herramienta `stable-diffusion.cpp`/FrugalSDCPP seleccione automáticamente el adecuado; los checksums están en `SHA256SUMS`. Los upscalers SeedVR2 y RelayVSR usan su propio VAE, disponible en el repositorio FrugalSDCPP/Upscalers.

## Capacidades

- Decodificación de latentes a imágenes para los modelos de difusión soportados (Z-Image Turbo, Anima Turbo, Krea 2 Turbo, FLUX.3 Image klein, Ideogram 4.6).
- Selección automática del VAE adecuado cuando los pesos se ubican en `models/vae`.
- Verificación de integridad mediante fichero `SHA256SUMS`.
- No incluye generación de texto, capacidades conversacionales, tool calling, agentes, visión ni procesamiento de lenguaje.
- No se documentan capacidades multilingües (no aplica).

## Casos de uso

- Generación de imagen local reproducible: al disponer de los tres VAE en un solo repositorio con checksums, un flujo de trabajo puede reconstruir un entorno idéntico entre máquinas y detectar corrupciones de pesos.
- Despliegue con `stable-diffusion.cpp` en hardware frugal: los pesos en safetensors son los mínimos necesarios para decodificar latentes de modelos como Z-Image Turbo, sin depender de pesos dispersos en otros repositorios.
- Integración con FrugalSDCPP: la herramienta de Rogala remite a este repo para cubrir todas las piezas de decodificación de los modelos de imagen soportados, reduciendo el número de descargas a realizar.
- Evaluación de modelos de imagen en I+D: permite comparar rápidamente el resultado visual de distintos VAE (FLUX.1 schnell vs Qwen-Image vs FLUX.2 Small Decoder) bajo las mismas condiciones y sin depender de servicios externos.
- Pipeline de CI imaging: la disponibilidad de `SHA256SUMS` hace viable verificar la integridad de los pesos descargados antes de ejecutar tests visuales de regresión.
- Reproducción de resultados: al fijar las versiones exactas de los VAE usados por cada modelo de imagen, se garantiza que las muestras generadas siguen siendo comparables entre corridas.
- Escalado de imagen: los VAE propios de los upscalers SeedVR2 y RelayVSR se ubican en un repositorio separado (FrugalSDCPP/Upscalers), lo que facilita gestionar por separado el stack de superresolución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Cada VAE pesa entre 0,25 GB y 0,34 GB en safetensors; el repositorio completo ocupa 0,8 GB.
- No se dispone de estimaciones de VRAM en inferencia; los tamaños de fichero indican que el uso de cada VAE individual es muy reducido frente a los modelos de imagen a los que acompañan.
- Pueden cargarse en GPU consumer de gama media-baja (p. ej. series RTX 30/40) o directamente en CPU, dado el reducido tamaño de cada fichero.
- Opciones de despliegue mencionadas en la información: `stable-diffusion.cpp` y la herramienta FrugalSDCPP de Rogala. No se recogen opciones adicionales (vLLM, llama.cpp, Ollama, TGI) en la documentación disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / Repositorio | Que aporta | Licencia | Disponibilidad |
|---|---|---|---|
| FrugalSDCPP/VAE | Empaquetado de 3 VAE (FLUX.1 schnell, Qwen-Image, FLUX.2 Small Decoder) para `stable-diffusion.cpp`/FrugalSDCPP | Apache 2.0 | Hugging Face |
| black-forest-labs/FLUX.1-schnell | VAE original de FLUX.1 schnell | No indicada en la información disponible | Hugging Face |
| Comfy-Org/Qwen-Image | VAE original de Qwen-Image (split_files/vae) | No indicada en la información disponible | Hugging Face |
| black-forest-labs/FLUX.2-small-decoder | VAE original del FLUX.2 Small Decoder | No indicada en la información disponible | Hugging Face |

El repo FrugalSDCPP/VAE no introduce mejoras técnicas respecto a los originales; su valor es de agregación, disponibilidad unificada y verificación de integridad para el flujo concreto de FrugalSDCPP. Para otros modelos comparables (p. ej. VAE de Stable Diffusion XL o del repositorio `stabilityai/stable-diffusion-xl-base-1.0`), no hay datos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo propio: son copias exactas de los originales de Black Forest Labs y Qwen; no está respaldado ni es una release oficial de los autores.
- No se dispone de información sobre sesgos, riesgos de alucinación ni límites de contexto, dado que no es un modelo de lenguaje.
- La licencia Apache 2.0 se hereda de los originales; conviene verificar los términos y NOTICE de cada origen antes de uso comercial.
- Ausencia de benchmarks, latencias y consumos medidos; cualquier decisión de producción debe basarse en pruebas propias.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta; no hay evidencia de mantenimiento ni soporte de la comunidad.
- No se documentan tipos de cuantización; los pesos son safetensors en `float` estándar (no se especifica el dtype en la información disponible).
- El VAE solo sirve para decodificar latentes de los modelos indicados; no se garantiza su compatibilidad con otros modelos de difusión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FrugalSDCPP/VAE
- Proyecto FrugalSDCPP (GitHub): https://github.com/Rogala/FrugalSDCPP
- FLUX.1 schnell (Black Forest Labs): https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Qwen-Image VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image/tree/main/split_files/vae
- FLUX.2 Small Decoder (Black Forest Labs): https://huggingface.co/black-forest-labs/FLUX.2-small-decoder
- Upscalers (VAE de SeedVR2 y RelayVSR): https://huggingface.co/FrugalSDCPP/Upscalers
