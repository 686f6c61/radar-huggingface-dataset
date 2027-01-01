# FrugalSDCPP/Wan2.2-TI2V-5B-INT8-INT4

## Resumen

Wan2.2-TI2V-5B-INT8-INT4 es una cuantización no oficial del modelo de generación de vídeo Wan2.2-TI2V-5B de Wan-AI, publicada por FrugalSDCPP para ejecutar generación de vídeo en PC convencionales mediante stable-diffusion.cpp (FrugalSDCPP). El modelo base genera vídeos cortos sin audio a partir de texto o de una imagen inicial, y esta versión lo comprime a formatos INT8 e INT4 para reducir drásticamente el requisito de VRAM y RAM.

La cuantización se realizó directamente desde los pesos fp16 originales (no desde copias ya comprimidas en fp8), lo que preserva mejor la fidelidad respecto al modelo de referencia. Se publican dos archivos: uno INT8 de 5,10 GB, más fiel al original y pensado para GPU de 16 GB o más, y uno INT4 de 2,64 GB, el más ligero, capaz de ejecutarse en una GPU consumer de 8 GB como la RTX 5060.

Es relevante porque rebaja la barrera de entrada para generación de vídeo por difusión: con el LoRA Turbo, un vídeo de 864x480 y 5 segundos se genera en menos de dos minutos en hardware de gama media. El repo ocupa 7,7 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (image-to-video / text-to-video), base Wan2.2-TI2V-5B |
| Parámetros totales | 5B (según nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vídeo) |
| Tipos de cuantización | INT8 (5,10 GB) e INT4 (2,64 GB), layout `comfy_quant` (convrot) de ComfyUI |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`wan2.2_ti2v_5b_fsdcpp_int8.safetensors`, `wan2.2_ti2v_5b_fsdcpp_int4.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-TI2V-5B es un modelo de difusión para vídeo que genera clips cortos sin audio a partir de texto o de una primera imagen. Esta release es exclusivamente una cuantización post-entrenamiento: los pesos fp16 originales de Wan-AI se han convertido a INT8 e INT4 mediante la herramienta FrugalSDCPP, sin reentrenamiento ni fine-tuning. Los archivos usan el layout `comfy_quant` (convrot) de ComfyUI y se han verificado únicamente en FrugalSDCPP.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La cuantización se hizo directamente desde los pesos fp16 (10,00 GB, repackaging de Comfy-Org), no desde una copia fp8 intermedia, lo que reduce la pérdida de calidad acumulada.

## Capacidades

- Generación de vídeo corto (hasta 8 segundos, 24 fps) a partir de una imagen inicial (image-to-video).
- Generación de vídeo a partir de texto (text-to-video).
- Combinación con el LoRA Turbo (Kijai/Wan22-Turbo) para reducir la generación de 30 pasos a 4 pasos.
- Uso con el VAE pequeño `taew2_2` o con `wan2.2_vae.safetensors`.
- Salida sin audio (el modelo no genera sonido).
- No dispone de soporte de tool calling, agentes ni capacidades multilingües documentadas.

## Casos de uso

- Creación de vídeos cortos para redes sociales: animar una imagen fija (por ejemplo una fotografía de producto) en clips de 2 a 5 segundos a 864x480 con el LoRA Turbo, ejecutable en una RTX 5060 de 8 GB.
- Prototipado de escenas para previsualización en estudio: generar movimientos de cámara y transiciones a partir de storyboards en formato imagen antes de producir el render final.
- Contenido educativo y presentaciones: convertir diagramas o ilustraciones estáticas en clips explicativos breves para materiales de formación.
- Pruebas de concepto de pipelines de vídeo en entornos con VRAM limitada: validar prompts, seeds y parámetros de muestreo en INT4 antes de ejecutar la versión INT8 o fp16 en GPU más potente.
- Generación local sin conexión en equipos de sobremesa: con 2,64 GB el modelo INT4 cabe en máquinas con 8 GB de VRAM y 64 GB de RAM, útil en entornos aislados sin acceso a servicios en la nube.
- Integración en aplicaciones de escritorio: mediante FrugalSDCPP (Windows y Linux) el modelo se carga y ejecuta desde una interfaz local, sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es el tiempo de generación en una configuración concreta:

| Tarea (INT4, RTX 5060 8 GB, Core i3-12100F, 64 GB RAM, CUDA) | Tiempo |
|---|---|
| 864x480 desde imagen, 2 segundos, Turbo LoRA | 46 s |
| 864x480 desde imagen, 5 segundos, Turbo LoRA | 1 min 52 s |
| 864x480 desde imagen, 8 segundos, Turbo LoRA | 3 min 10 s |

Ajustes recomendados por el autor: 4 pasos, CFG 1 y sampler LCM con LoRA Turbo; 30 pasos, CFG 3.5 y sampler Euler sin LoRA.

## Requisitos de hardware

- VRAM estimada: INT8 de 5,10 GB, recomendado para GPU de 16 GB o más y PC con abundante RAM; INT4 de 2,64 GB, ejecutable en GPU consumer de 8 GB (probado en RTX 5060 8 GB).
- GPU recomendadas: RTX 5060 8 GB (verificado por el autor en INT4); se presuponen GPU de 16 GB o más para INT8.
- Cabe en GPU consumer: sí, el INT4 en tarjetas de 8 GB de VRAM; el INT8 requiere GPU de 16 GB o más.
- Dependencias adicionales: text encoder `umt5_xxl_fp8_e4m3fn_scaled.safetensors` (6,74 GB), VAE `wan2.2_vae.safetensors` o `taew2_2`, y LoRA Turbo opcional.
- Despliegue: FrugalSDCPP versión 0.3.0 o superior (Windows/Linux). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI al ser un modelo de difusión de vídeo.
- Latencia: 46 s para 2 s de vídeo, 1 min 52 s para 5 s y 3 min 10 s para 8 s, en la configuración INT4 citada.

## Comparativa con modelos similares

| Modelo | Parámetros | VRAM / tamaño | Licencia | Notas |
|---|---|---|---|---|
| Wan2.2-TI2V-5B-INT8 (este repo) | 5B | 5,10 GB | Apache 2.0 | Mayor fidelidad al original, requiere 16 GB+ |
| Wan2.2-TI2V-5B-INT4 (este repo) | 5B | 2,64 GB | Apache 2.0 | Menor detalle, ejecutable en 8 GB |
| Wan-AI/Wan2.2-TI2V-5B (fp16) | 5B | 10,00 GB (repack Comfy-Org) | Apache 2.0 | Referencia original sin cuantizar |
| LTX-2.3-Distilled-INT8-INT4 (FrugalSDCPP) | no disponible | no disponible | no disponible | Según el autor, mayor calidad de imagen pero más memoria |
| teklic/Wan2.2_TI2V_5B_INT4 (Comfy-Org) | 5B | no disponible | Apache 2.0 | Otra cuantización INT4 de terceros |

## Limitaciones y advertencias

- Cuantización no oficial: no está respaldada por los autores del modelo base.
- Los archivos solo se han verificado en FrugalSDCPP; no se garantiza su funcionamiento en ComfyUI aunque usen su layout `comfy_quant`.
- El formato INT4 pierde detalle: la escena se mantiene pero los detalles pequeños pueden diferir del original.
- El modelo no genera audio.
- No se dispone de datos sobre sesgos, idiomas soportados ni rendimiento en benchmarks.
- No se publica copia del text encoder cuantizado por parte del autor; debe descargarse por separado el `umt5_xxl_fp8_e4m3fn_scaled.safetensors` de 6,74 GB.
- Aunque la licencia es Apache 2.0 y permite uso comercial, se aplican las limitaciones de responsabilidad de la licencia tal como indica el autor.
- La generación de vídeo de difusión tiene latencia de minutos por clip en hardware consumer; no es apta para aplicaciones en tiempo real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FrugalSDCPP/Wan2.2-TI2V-5B-INT8-INT4
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repack fp16 de Comfy-Org: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/tree/main/split_files/diffusion_models
- Text encoder (Comfy-Org): https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_Repackaged/tree/main/split_files/text_encoders
- VAE (Comfy-Org): https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged/tree/main/split_files/vae
- LoRA Turbo (Kijai): https://huggingface.co/Kijai/WanVideo_comfy/tree/main/LoRAs/Wan22-Turbo
- FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
- LTX-2.3-Distilled-INT8-INT4: https://huggingface.co/FrugalSDCPP/LTX-2.3-Distilled-INT8-INT4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
