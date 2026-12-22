# Hydropix/pixart-turbo-m50-onnx-fp16

## Resumen

PixArt Turbo M50 es un modelo de generación de imágenes image-to-image en formato ONNX fp16, desarrollado por Hydropix como capa generativa de una aplicación personal de pixel art y pintura llamada PixArt. Se trata de un merge a partes iguales de dos modelos SD-Turbo: stabilityai/sd-turbo (commit b261bac6) y Sentovara/Sentinel-Image-Turbo (commit dcd5adce), fusionados en fp32 y exportados posteriormente a fp16.

El modelo mantiene sin cambios el text encoder, el tokenizer y el VAE de SD-Turbo, y únicamente modifica el UNet mediante la fórmula SD-Turbo + 0.5 × (Sentinel-Image-Turbo − SD-Turbo). La exportación está pensada para ejecutarse con onnxruntime-node sobre DirectML y CPU, con una latencia de aproximadamente 1,3–1,5 segundos por imagen de 512 × 512 en una GTX 1070 Ti.

Su relevancia radica en que ofrece un pipeline SD-Turbo completo en ONNX fp16 listo para despliegue en entornos sin PyTorch, con inferencia en muy pocos pasos (LCM, 2 pasos) y compatibilidad con aceleración DirectML en Windows. El repositorio ocupa 2,6 GB y se distribuye bajo la Stability AI Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (SD-Turbo, UNet + VAE + text encoder CLIP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt de 77 tokens en el text encoder) |
| Tipos de cuantizacion | fp16 (pesos), entradas y salidas en float32 |
| Idiomas soportados | no disponible |
| Licencia | Stability AI Community License (license_name: stability-ai-community) |
| Formato de pesos | ONNX (opset 17), grafos text_encoder, vae_encoder, unet, vae_decoder |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de SD-Turbo: un pipeline de difusion latente compuesto por un text encoder, un UNet, un VAE encoder y un VAE decoder. El UNet es el resultado de un merge lineal a partes iguales entre SD-Turbo y Sentinel-Image-Turbo, calculado en fp32 y almacenado en fp16. El resto de componentes (text encoder, tokenizer y VAE) son identicos a los de SD-Turbo, ya que ambas fuentes comparten esos pesos.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si se aplico RLHF o DPO. La innovacion tecnica principal es la exportacion a ONNX con opset 17 y la configuracion de muestreo con LCM en 2 pasos (timesteps 999 y 499 a strength 1; 499 y 249 para image-to-image a strength 0.5), con guidance 0 y factor de escalado VAE de 0.18215. El repositorio incluye los scripts de merge y exportacion en el directorio `recipe/`.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el pipeline SD-Turbo subyacente.
- Edicion image-to-image: el pipeline declarado es image-to-image, con strength 0.5 y timesteps 499 y 249.
- Inferencia en muy pocos pasos (LCM, 2 pasos), lo que reduce la latencia.
- Ejecucion en ONNX Runtime con backend DirectML (GPU Windows) y CPU.
- Grafos separados (text_encoder, vae_encoder, unet, vae_decoder) que permiten encadenar el pipeline manualmente.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de pixel art en aplicaciones de escritorio: el modelo es la capa generativa de PixArt, una app personal de pixel art y pintura; su formato ONNX fp16 y su latencia de 1,3–1,5 s por imagen de 512 × 512 en una GTX 1070 Ti lo hacen adecuado para edicion interactiva en tiempo casi real.
- Edicion image-to-image en herramientas de pintura: el pipeline image-to-image con strength 0.5 permite transformar bocetos o imagenes base sin salir del entorno de la aplicacion.
- Despliegue en Windows sin PyTorch: al estar exportado a ONNX y pensado para onnxruntime-node con DirectML, se integra en aplicaciones Electron o Node.js sin dependencias de Python.
- Prototipado rapido de pipelines de difusion: los cuatro grafos independientes permiten sustituir o inspeccionar componentes (por ejemplo, el VAE) en experimentos de investigacion.
- Inferencia en CPU para entornos sin GPU: el modelo declara soporte de CPU ademas de DirectML, util para pruebas y desarrollo en portatiles.
- Generacion de assets para videojuegos indie: la combinacion de SD-Turbo y Sentinel-Image-Turbo con 2 pasos de LCM permite producir variaciones de sprites y fondos de forma iterativa.
- Uso educativo y de investigacion no comercial: la licencia permite uso gratuito en investigacion, lo que facilita su inclusion en cursos y estudios sobre merges de modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la latencia de inferencia: aproximadamente 1,3–1,5 segundos por imagen de 512 × 512 en una GTX 1070 Ti con DirectML.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 2,6 GB en fp16, por lo que se requiere al menos ese orden de magnitud de memoria para cargar los pesos.
- GPU recomendadas: el autor reporta funcionamiento en una GTX 1070 Ti con DirectML; no se especifican otras GPU.
- Cabe en GPU de consumo: si, segun el dato del autor (GTX 1070 Ti, 8 GB de VRAM).
- Opciones de despliegue: onnxruntime-node con DirectML (GPU) y CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion ONNX).
- Latencia y throughput: 1,3–1,5 s por imagen de 512 × 512 en GTX 1070 Ti con DirectML; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixArt Turbo M50 (este) | no disponible | prompt 77 tokens | 1,3–1,5 s/imagen 512×512 en GTX 1070 Ti | Stability AI Community License | ONNX fp16, repo 2,6 GB |
| stabilityai/sd-turbo | no disponible | prompt 77 tokens | no disponible | Stability AI Community License | PyTorch / diffusers |
| Sentovara/Sentinel-Image-Turbo | no disponible | prompt 77 tokens | no disponible | no disponible | no disponible |

El modelo es un merge de los dos anteriores, por lo que su comportamiento se situa entre ambos; no se han publicado comparativas cuantitativas de calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de SD-Turbo y Sentinel-Image-Turbo hereda los sesgos de sus datasets de entrenamiento, no documentados en la informacion proporcionada.
- Riesgo de alucinacion: propio de los modelos de difusion; no se documenta evaluacion especifica.
- Limitaciones de contexto o idioma: el text encoder procesa prompts de 77 tokens; no se especifican idiomas soportados.
- Restricciones de licencia: uso comercial requiere registro en Stability AI (https://stability.ai/community-license) y solo cubre a individuos y afiliados con ingresos anuales inferiores a 1.000.000 USD; por encima se necesita licencia enterprise. Debe seguirse la Acceptable Use Policy, conservar NOTICE.txt, indicar los cambios propios y mostrar "Powered by Stability AI".
- Caveat de produccion: el proyecto es personal y no comercial; el autor no ofrece garantias de soporte ni mantenimiento. Las entradas y salidas de los grafos son float32 aunque los pesos sean fp16, lo que debe tenerse en cuenta en la integracion.
- El modelo esta etiquetado como image-to-image, no como text-to-image puro, aunque incluye text_encoder.

## Enlaces

- Hugging Face: https://huggingface.co/Hydropix/pixart-turbo-m50-onnx-fp16
- Modelo base SD-Turbo: https://huggingface.co/stabilityai/sd-turbo
- Modelo base Sentinel-Image-Turbo: https://huggingface.co/Sentovara/Sentinel-Image-Turbo
- Licencia comunitaria Stability AI: https://stability.ai/community-license
- Licencia enterprise Stability AI: https://stability.ai/enterprise
- Repositorio del modelo (scripts de merge y exportacion en `recipe/`): https://huggingface.co/Hydropix/pixart-turbo-m50-onnx-fp16/tree/main/recipe
