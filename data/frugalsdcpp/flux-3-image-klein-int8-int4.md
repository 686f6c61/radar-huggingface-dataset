# FrugalSDCPP/FLUX.3-Image-Klein-INT8-INT4

## Resumen

FLUX.3 Image Klein INT8/INT4 es una versión cuantizada no oficial del modelo de generación de imágenes text-to-image `black-forest-labs/flux-3-image-klein`, distribuida por el usuario FrugalSDCPP para su uso con la aplicación FrugalSDCPP (derivada de stable-diffusion.cpp). Su objetivo es hacer viable la inferencia del modelo original en equipos modestos: PC convencionales con poca VRAM (2-6 GB), tarjetas gráficas antiguas o incluso sin GPU. El repositorio ofrece dos pesos alternativos: uno en INT8 (5,66 GB) y otro en INT4 (3,02 GB), frente a los 11,10 GB del original en bf16.

El modelo cubre generación de imágenes a partir de texto y edición guiada por instrucciones con hasta tres imágenes de entrada. La cuantización permite ejecutar el pipeline completo (con un codificador de texto Qwen3-VL 4B en INT8 y un VAE reducido, ambos también cuantizados por el mismo autor) en hardware de gama baja. Es relevante para desarrolladores que necesiten probar FLUX.3 en local sin infraestructura de GPU dedicada, aceptando las limitaciones de calidad del INT4 y las restricciones de la licencia FLUX Community.

Al tratarse de una cuantización de terceros, no cuenta con respaldo de Black Forest Labs, y el autor solo ha verificado los ficheros en FrugalSDCPP (formato `comfy_quant` de ComfyUI).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image (arquitectura interna del modelo base no detallada en la información disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 (`flux3-image-klein_fsdcpp_int8.safetensors`, 5,66 GB) e INT4 (`flux3-image-klein_fsdcpp_int4.safetensors`, 3,02 GB); bf16 original: 11,10 GB |
| Idiomas soportados | No disponible (el codificador de texto asociado es Qwen3-VL 4B) |
| Licencia | FLUX Community License v1.0 (`flux-kommunity-license`), uso no comercial salvo para "Qualifying User" |
| Formato de pesos | safetensors con layout `comfy_quant` de ComfyUI (convrot) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni los datos de entrenamiento del modelo base `flux-3-image-klein`. Se trata de un modelo de difusión de la familia FLUX orientado a generación text-to-image y edición por instrucciones, con capacidad de aceptar hasta tres imágenes de entrada para tareas como "make it a sunny day" o "put the apple on the book". El original se distribuye en bf16 con un tamaño de 11,10 GB.

La contribución de este repositorio es exclusivamente la cuantización: los ficheros se han generado a partir del `model.safetensors` oficial mediante la función Quantization de FrugalSDCPP, que produce variantes INT8, mixtas o INT4. Según el autor, el INT8 apenas se diferencia del original y es la opción más rápida en ejecución por CPU; el INT4 preserva la composición de la escena aunque puede alterar detalles pequeños. Los checksums están en `SHA256SUMS`. El pipeline completo requiere además un codificador de texto (`qwen3vl_4b_fsdcpp_int8.safetensors`) y un VAE (`full_encoder_small_decoder.safetensors`), ambos de repositorios del mismo autor.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) hasta 1024x1024.
- Edición de imágenes guiada por instrucciones en lenguaje natural, con hasta tres imágenes de entrada.
- Modificación de escenas existentes: condiciones climáticas, iluminación, colocación de objetos, etc.
- Ejecución en CPU sin GPU, con resultados funcionales aunque lentos.
- Uso con parámetros recomendados: 16 pasos (mínimo 8), CFG 1, sampler euler, scheduler discrete.
- Compatible exclusivamente con FrugalSDCPP (formato `comfy_quant`); no verificado en otras herramientas.
- No se indican capacidades de tool calling, agentes, visión (aunque el codificador de texto Qwen3-VL sugiere posible comprensión débil de imágenes de entrada) ni audio.

## Casos de uso

- Puesta a punto local en portátiles sin GPU dedicada: el INT8 funciona por CPU y, según el autor, es la opción más rápida en ese escenario; útil para probar el pipeline FLUX en desarrollo sin infraestructura.
- Estaciones de trabajo con GPU de gama baja (2-6 GB de VRAM): el INT4 cabe en tarjetas como GT 1030 2 GB (172 s por imagen 512x512) o RTX 5060 8 GB (16 s a 512x512 con cara al modelo ya cargado, 15 s a 1024x1024).
- Prototipado de aplicaciones de edición de imágenes por prompt: el modelo admite hasta tres imágenes de entrada y permite probar flujos como "make it a sunny day" en entornos de desarrollo.
- Investigación reproducibilidad en cuantización: el repositorio incluye `SHA256SUMS` y documenta el procedimiento (int8, mixta, int4 desde el bf16) para verificar variaciones de calidad entre precisiones.
- Generación de material gráfico en contextos no comerciales (educación, documentación interna): la licencia FLUX Community restringe el uso comercial a "Qualifying User", por lo que encaja en flujos académicos o personales.
- Evaluación comparativa de cuantizaciones: permite medir funcionalmente la diferencia INT8 vs INT4 sobre prompts definidos (por ejemplo, la escena de la tetera descrita en la model card, seed 42, 512x512).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Datos de velocidad reportados por el autor para INT4, 512x512, 16 pasos, incluyendo carga del modelo (1 imagen):

| Hardware | Pasos | Tiempo |
|---|---|---|
| GeForce RTX 5060 8 GB + Core i3-12100F + 64 GB RAM | 16 | 16 s (1024x1024: 15 s) |
| GeForce GT 1030 2 GB + Core i3-12100F | 16 | 172 s |
| Sin GPU, Core i3-12100 + 16 GB RAM | 16 | 185 s |

## Requisitos de hardware

- VRAM: no se indica una cifra explícita; el modelo INT4 está orientado a tarjetas de 2-6 GB y funciona sin GPU. El INT8, según el autor, se pensó para CPU.
- GPU recomendadas: de gama muy baja en adelante; el autor solo verifica pruebas en GT 1030 2 GB y RTX 5060 8 GB.
- Cabe en GPU consumer: sí, desde tarjetas de 2 GB con INT4.
- Ejecución sin GPU: sí, con INT8 sobre CPU (185 s por imagen 512x512 en Core i3-12100).
- Opciones de despliegue: FrugalSDCPP (Windows y Linux, versión 0.3.0 o superior) del repositorio `github.com/Rogala/FrugalSDCPP`. No se garantiza compatibilidad con vLLM, llama.cpp, Ollama ni TGI (formato `comfy_quant` verificado solo en FrugalSDCPP).
- Ficheros auxiliares necesarios: codificador `qwen3vl_4b_fsdcpp_int8.safetensors` (repositorio Text-Encoders-INT8-INT4 del autor) y VAE `full_encoder_small_decoder.safetensors` (repositorio VAE del autor).

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.3 Image Klein INT8/INT4 (este repo) | 8,7 GB repo; INT8 5,66 GB, INT4 3,02 GB | No disponible | No disponible (sin benchmarks) | FLUX Community v1.0 | Hugging Face, 0 descargas, 0 likes (a 2026-12-28) |
| FLUX.3 Image Klein bf16 (original) | 11,10 GB | No disponible | Referencia de calidad del autor | FLUX Community v1.0, requiere login y aceptar licencia | Hugging Face (oficial de Black Forest Labs) |
| Modelos text-to-image de código abierto comparables (p. ej. SDXL, SD3) | No disponibles en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

Únicamente el modelo base original está documentado en la información proporcionada; no hay suficiente detalle para una comparativa numérica con terceros.

## Limitaciones y advertencias

- Cuantización no oficial: el repositorio no está respaldado por Black Forest Labs. Cualquier uso de los ficheros se rige por la FLUX Community License, concedida por Black Forest Labs.
- Licencia restrictiva: uso no comercial salvo para "Qualifying User"; verificar la definición en `LICENSE.md` antes de producción.
- Calidad INT4: el autor advierte que los detalles pequeños pueden diferir del original, aunque la escena se mantenga.
- Compatibilidad limitada: el formato `comfy_quant` (convrot) solo se ha probado en FrugalSDCPP; no se garantiza funcionamiento en ComfyUI u otras herramientas.
- Requiere ficheros adicionales no incluidos: codificador de texto Qwen3-VL 4B en INT8 y VAE reducido.
- Riesgo de alucinación y sesgos: inherente a modelos de difusión, no cuantificado ni evaluado en la documentación disponible.
- Sin datos de benchmarks ni de evaluación de calidad objetiva; las afirmaciones de fidelidad INT8 son cualitativas.
- Repositorio sin descargas ni "likes" en el momento de la consulta; madurez y mantenimiento no verificables.
- No se especifican idiomas soportados ni límites de longitud de prompt.
- Licencia y garantías: los ficheros se entregan "as is", sin garantía de ningún tipo, y se aplican los límites de responsabilidad de la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FrugalSDCPP/FLUX.3-Image-Klein-INT8-INT4
- Modelo base original: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Codificadores de texto del autor: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- VAE del autor: https://huggingface.co/FrugalSDCPP/VAE
- Aplicación FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
