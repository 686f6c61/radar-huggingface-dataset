# nahcmon/Qwen-Image-2.1-Fast

## Resumen

Qwen-Image-2.1-Fast es un repositorio publicado por el usuario nahcmon que contiene un text encoder cuantizado para el motor de generación de imágenes qwen-image-2.1-fast. No se trata de un modelo generativo completo, sino de una pieza concreta de la cadena de inferencia: el codificador de texto que transforma los prompts en condicionamiento para el modelo de difusión Qwen-Image 2.1. El archivo principal, `qwen3vl_8b_textonly_int8_convrot.safetensors`, es el modelo de lenguaje de Qwen3-VL-8B-Instruct cuantizado a INT8 en formato ConvRot (comfy_kitchen), con la torre de visión y el `lm_head` eliminados, lo que reduce el peso de 17,5 GB a 7,6 GB.

La relevancia del artefacto está en su enfoque de despliegue: permite renderizar Qwen-Image 2.1 a resolución completa de 2048×2048 (4 MP) en aproximadamente 54 segundos sobre una RTX 3080 Ti de 12 GB, frente a los 160 segundos de ComfyUI con el modelo BF16, con un PSNR de 32,9 dB respecto al render BF16. El motor ejecuta el encoder en modo weight-only, desquantizando los pesos INT8 a BF16 en la GPU y manteniendo la aritmética en BF16, con streaming desde RAM de dos capas a la vez junto al DiT residente.

El modelo base declarado es Qwen/Qwen3-VL-8B-Instruct y la licencia del repositorio es Apache-2.0. Conviene subrayar que Qwen-Image 2.1 (el DiT y el VAE, que se descargan por separado) está bajo la licencia de investigación de Qwen, no bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de lenguaje (Qwen3-VL-8B-Instruct sin torre de visión ni `lm_head`), cuantizado INT8 ConvRot |
| Parametros totales | 8B en el modelo base; el archivo publicado pesa 7,6 GB en INT8 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only (ConvRot, formato comfy_kitchen); el motor desquantiza a BF16 en GPU |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (el DiT y VAE de Qwen-Image 2.1 tienen licencia de investigación de Qwen) |
| Formato de pesos | safetensors (`qwen3vl_8b_textonly_int8_convrot.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado desde cero, sino una conversión de pesos: se parte del text encoder BF16 de Qwen3-VL-8B-Instruct y se cuantiza a INT8 mediante la herramienta `tools\quantize.py` del repositorio GitHub del motor. La conversión elimina la torre de visión y el `lm_head`, dejando únicamente el cuerpo del modelo de lenguaje, lo que explica la reducción de 17,5 GB a 7,6 GB. El formato de cuantización es ConvRot, propio de comfy_kitchen.

La innovación técnica no reside en el encoder en sí, sino en cómo lo explota el motor: los pesos INT8 se desquantizan a BF16 en la GPU y el cálculo permanece en BF16, con streaming desde RAM fijada (pinned) de dos capas a la vez, coexistiendo con el DiT residente en VRAM. Según la model card, esto cuesta 0,3 segundos por prompt nuevo. El autor reporta que este esquema weight-only obtiene una L2 relativa de 0,051 en el condicionamiento frente a BF16 y un PSNR de imagen de 33,4 dB sin caché de pasos, mejor que el encoder INT8 de ComfyUI (L2 de 0,064) y que una variante W8A8 con activaciones también INT8 (L2 de 0,080, PSNR de 30,3 dB). No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF o DPO para este artefacto.

## Capacidades

- Codificación de texto para prompts de generación de imágenes: transforma instrucciones en lenguaje natural en condicionamiento para el DiT de Qwen-Image 2.1.
- Generación de imágenes a 2048×2048 (4 MP) cuando se combina con el DiT y el VAE correspondientes en el motor qwen-image-2.1-fast.
- Edición de imágenes: la model card menciona un modo de edición que requiere además el archivo `qwen3vl_8b_int8_convrot.safetensors` de Comfy-Org para su torre de visión, con un tiempo de 59 segundos para una edición de 4 MP y 44,8 dB de PSNR frente a BF16.
- Ejecución con caché de K/V de texto por prompt: la mitad de texto de cada bloque de atención conjunta se ejecuta una sola vez en lugar de 25 veces.
- Caché de pasos en el DiT: 7 de las 25 evaluaciones reutilizan la velocidad anterior, con un ahorro del 24 % de tiempo y una pérdida de 0,5 dB.
- Decodificación del VAE por mosaicos de 256 filas, descrita como bit-idéntica.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito para este artefacto.

## Casos de uso

- Generación de imágenes de alta resolución en hardware de consumo: con una RTX 3080 Ti de 12 GB se pueden producir imágenes de 2048×2048 en unos 54 segundos, lo que hace viable el flujo en equipos sin GPUs de datacenter.
- Iteración rápida de prompts en estudios pequeños: el coste de 0,3 segundos por prompt nuevo gracias al streaming del encoder permite probar variaciones de texto sin recargar el modelo completo.
- Edición de imágenes por referencia: el modo de edición con caché de K/V de la imagen de referencia en RAM permite editar a 4 MP en 59 segundos, útil para retoque asistido en flujos de diseño.
- Despliegue en ComfyUI: el archivo se coloca en `models\text_encoders\` y se integra con los nodos habituales, lo que facilita su adopción en pipelines existentes de generación visual.
- Prototipado de motores de difusión optimizados: sirve como referencia para quienes quieran replicar el esquema weight-only INT8 con streaming desde RAM en otros modelos.
- Investigación sobre cuantización de encoders de texto: los datos de L2 relativa y PSNR permiten comparar estrategias W8A8 frente a weight-only en la cadena de condicionamiento.
- Automatización de generación de material gráfico por lotes: la reducción de tiempo frente a BF16 (54 s frente a 160 s) abarata la producción por lotes en una sola GPU.

## Benchmarks y rendimiento

Los datos publicados en la model card se refieren a la calidad de reconstrucción y al tiempo de inferencia, no a benchmarks estándar de lenguaje o imagen:

| Metrica | Este archivo (weight-only) | ComfyUI INT8 | W8A8 (activaciones INT8) |
|---|---|---|---|
| L2 relativa del condicionamiento vs BF16 | 0,051 | 0,064 | 0,080 |
| PSNR de imagen vs BF16 (sin caché de pasos) | 33,4 dB | no disponible | 30,3 dB |

| Metrica de rendimiento | Valor |
|---|---|
| Render 2048×2048 en RTX 3080 Ti 12 GB | ~54 s (frente a 160 s con BF16 en ComfyUI) |
| PSNR del render completo vs BF16 | 32,9 dB |
| Coste por prompt nuevo | 0,3 s |
| Edición 4 MP | 59 s, 44,8 dB vs BF16 |
| Ahorro por caché de pasos | −24 % tiempo, −0,5 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el ejemplo de referencia funciona con 12 GB (RTX 3080 Ti). El DiT en INT8 W8A8 ocupa 7,3 GB en lugar de 14,2 GB, y el encoder se transmite desde RAM, por lo que la VRAM se reparte entre DiT, VAE y buffers.
- RAM: se requiere memoria suficiente para mantener el encoder de 7,6 GB en RAM fijada (pinned) y hacer streaming de dos capas a la vez.
- GPU recomendadas: RTX 3080 Ti (12 GB) como caso validado; GPUs con 16 GB o más (RTX 4080, RTX 4090, A100, H100) deberían ofrecer mayor margen, aunque no se documentan cifras para ellas.
- Cabe en GPU de consumo: sí, al menos en la RTX 3080 Ti de 12 GB según el autor.
- Opciones de despliegue: motor propio qwen-image-2.1-fast (CLI `engine\cli.py` y `start-webui.bat`), con integración en ComfyUI para los archivos auxiliares; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~54 s por imagen de 4 MP en RTX 3080 Ti; 0,3 s por prompt nuevo; 59 s por edición de 4 MP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Fast (este repo) | 8B (encoder INT8, 7,6 GB) | no disponible | L2 0,051; 33,4 dB PSNR; 54 s por 4 MP en 3080 Ti | Apache-2.0 (encoder); DiT/VAE con licencia de investigación Qwen | Hugging Face |
| ComfyUI INT8 text encoder | no disponible | no disponible | L2 0,064; sin dato de PSNR | no disponible | ComfyUI |
| Variante W8A8 del mismo encoder | 8B | no disponible | L2 0,080; 30,3 dB PSNR | Apache-2.0 | Conversión propia |
| Encoder BF16 original (Qwen3-VL-8B-Instruct) | 8B (17,5 GB) | no disponible | Referencia de calidad; 160 s por render en ComfyUI | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar ni de comparativas con otros encoders de texto para difusión en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el DiT y el VAE de Qwen-Image 2.1 descargados por separado, y el motor qwen-image-2.1-fast para funcionar.
- La licencia Apache-2.0 cubre este encoder, pero Qwen-Image 2.1 (DiT y VAE) está bajo la licencia de investigación de Qwen, lo que puede restringir el uso comercial del pipeline completo.
- El modo de edición necesita un archivo adicional (`qwen3vl_8b_int8_convrot.safetensors`) para su torre de visión; sin él, la edición no está disponible.
- La cuantización introduce pérdida de fidelidad: 0,051 de L2 relativa y 33,4 dB de PSNR frente a BF16, con una degradación adicional de 0,5 dB si se activa la caché de pasos.
- El streaming desde RAM exige memoria fijada suficiente y añade 0,3 s por prompt nuevo; en sistemas con poca RAM el rendimiento puede degradarse.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones idiomáticas específicas para este artefacto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 28 de noviembre de 2026, por lo que carece de validación comunitaria independiente.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nahcmon/Qwen-Image-2.1-Fast
- Motor qwen-image-2.1-fast (GitHub): https://github.com/nahcmon/qwen-image-2.1-fast
- DiT y VAE de Qwen-Image 2.1 (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Licencia de Qwen-Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
