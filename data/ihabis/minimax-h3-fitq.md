# IHaBiS/MiniMax-H3-FITQ

## Resumen

MiniMax-H3-FITQ es un conjunto de checkpoints cuantizados de un solo archivo para ComfyUI, derivados del modelo de generación de vídeo MiniMax-H3 (en sus variantes FL2VA y Ref2VA) publicado por MiniMaxAI y reempaquetado en formato BF16 por Comfy-Org. El autor de la cuantización es IHaBiS, que aplica su propia herramienta ComfyUI-FITQ con un esquema de cuantización por bloques secuencial denominado Asymmetric Block LDLQ (GPTAQ). El objetivo es reducir el peso y acelerar la inferencia del modelo original manteniendo la fidelidad visual y sonora respecto a la referencia BF16.

El modelo base es un transformer de difusión para text-to-video con 50 bloques, que genera vídeo a 24 fps acompañado de audio estéreo a 32 kHz. La cuantización se aplica sobre la variante "pruned" de Comfy-Org, que recorta la curva AdaLN (tabla `adaln_t_table`) para reducir cómputo, y preserva en FP32 los islotes sensibles (`video_patch_proj`, `audio_patch_proj`, `final_layer.*`, `adaln_t_table`, `rope.inv_freq`) junto con los metadatos de cabecera PDD (`config` / `pdd_steps`).

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización post-entrenamiento poco habitual (LDLQ con propagación de error entre bloques y codificación Trellis/Viterbi); por otro, advierte de que el repositorio se encuentra en estado inicial (0 descargas, 0 likes, tabla de checkpoints aún sin publicar) y de que el modelo base no está pensado para usos de producción sin evaluar la licencia comunitaria de MiniMax.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para text-to-video (50 bloques), con ramas de vídeo y audio; variante "pruned" con curva AdaLN recortada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ (Trellis 16×16 decodificado a INT8), INT8-ConvRot, BF16 (referencia); text encoder auxiliar en INT8-ConvRot, NVFP4-AWQ o BF16 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (pesos); ComfyUI-FITQ bajo Apache-2.0 |
| Formato de pesos | safetensors (checkpoints de un solo archivo para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un transformer de difusión con 50 bloques que procesa latentes de vídeo y audio de forma conjunta. La variante utilizada aquí es la "pruned" de Comfy-Org, que sustituye la curva AdaLN completa por una tabla (`adaln_t_table`) y conserva islotes en FP32 para las proyecciones de parche de vídeo y audio, la capa final y las frecuencias de RoPE. El text encoder asociado es Qwen3-VL de 32B, disponible en versiones INT8-ConvRot, NVFP4-AWQ y BF16 en el repositorio de Comfy-Org.

La innovación principal de esta ficha no está en el entrenamiento (no se documentan tokens, composición del dataset ni etapas de RLHF/DPO) sino en la cuantización post-entrenamiento. El esquema Asymmetric Block LDLQ (GPTAQ) propaga de forma secuencial, bloque a bloque, dos trayectorias de activaciones: la de referencia en BF16 (`X`) y la cuantizada (`X_hat`). Antes de la codificación LDLQ en base rotada y del Viterbi de Trellis, los pesos objetivo se desplazan según `W* = W + α W C (Ĥ + λI)^-1` para cancelar el error de cuantización acumulado aguas arriba. Los parámetros declarados son `alpha=0.5`, `damp=0.01`, `gptaq_damp=0.05`, `max_rel_shift=0.35` y `protect_edges=True`, con los bloques primero (`blocks.0`) y último (`blocks.49`) mantenidos en BF16 exacto. La cuantización se realizó en una NVIDIA GeForce RTX 5090.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video) con resolución de trabajo documentada de 768×512 y 73 fotogramas a 24 fps.
- Generación de audio sincronizado: pista estéreo a 32 kHz generada junto al vídeo por la rama de audio del modelo.
- Variantes FL2VA (first-last frame to video and audio) y Ref2VA (reference to video and audio), según la nomenclatura del checkpoint.
- Integración nativa en ComfyUI mediante el nodo estándar `Load Diffusion Model`, sin cambios en los flujos de trabajo existentes.
- Inferencia acelerada en GPUs Ampere o superiores: FITQ decodifica los mosaicos Trellis 16×16 a bloques INT8 y ejecuta GEMM con los tensor cores INT8 de CUTLASS a través de `comfy-kitchen`.
- Compatibilidad con text encoder Qwen3-VL 32B en tres formatos (INT8-ConvRot, NVFP4-AWQ, BF16) y con VAEs de vídeo y audio separados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeo de 73 fotogramas a 24 fps con audio estéreo en una sola pasada, lo que permite iterar sobre guiones y ajustar semillas en ComfyUI sin salir del entorno.
- Prototipado de animáticas con audio: la variante FL2VA permite fijar el primer y el último fotograma y generar la transición intermedia, útil para previsualizar secuencias antes de producir el render final.
- Doblaje y sonorización automática de clips: la rama de audio a 32 kHz genera la banda sonora junto al vídeo, lo que simplifica la creación de contenido para redes sociales sin postproducción de audio separada.
- Evaluación de técnicas de cuantización: el repositorio sirve como banco de pruebas reproducible para comparar FITQ e INT8-ConvRot frente a BF16 en PSNR, WinSSIM, tiempo de KSampler y VRAM pico, con semilla y parámetros fijados.
- Despliegue en estaciones de trabajo con una sola GPU: el checkpoint BF16 de referencia ocupa 37,46 GiB y requiere 28,86 GiB de VRAM pico; las variantes cuantizadas buscan reducir esa huella para caber en GPUs de consumo alto.
- Investigación sobre propagación de error en cuantización post-entrenamiento: el esquema GPTAQ con desplazamiento de pesos y protección de bloques extremos es un caso de estudio aplicable a otros transformers de difusión.
- Integración en pipelines de ComfyUI existentes: al cargarse con el nodo estándar, se puede insertar en flujos ya montados para sustituir el checkpoint BF16 por una versión cuantizada sin reescribir el grafo.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al checkpoint BF16 de referencia, medidos a 768×512, 73 fotogramas (24 fps más audio estéreo a 32 kHz), 20 pasos, sampler `res_multistep`/`simple`, CFG 1.0 y semilla 20261212.

| Checkpoint | Formato / preset | Tamano de archivo | Tiempo de KSampler | VRAM pico | PSNR vs BF16 | WinSSIM vs BF16 |
|---|---|---:|---:|---:|---:|---:|
| `minimax_h3_fl2va_pruned_bf16.safetensors` | BF16 (`pruned` ref) | 37,46 GiB | 70,13 s (3,51 s/it) | 28,86 GiB | referencia | referencia |

La tabla de checkpoints cuantizados del repositorio aparece como "Upload in progress", por lo que no hay cifras de PSNR, WinSSIM, tiempo de muestreo ni VRAM para las variantes FITQ e INT8-ConvRot. Tampoco se publican resultados de MMLU, HumanEval, GSM8K ni métricas de calidad de vídeo estándar (FVD, CLIP score).

## Requisitos de hardware

- VRAM de referencia: 28,86 GiB pico con el checkpoint BF16 `pruned` a 768×512, 73 fotogramas y 20 pasos.
- Las variantes cuantizadas FITQ e INT8-ConvRot no publican cifras de VRAM; se espera una reducción proporcional al tamaño de archivo, pero no está cuantificada en la información disponible.
- GPU de cuantización declarada: NVIDIA GeForce RTX 5090.
- Aceleración INT8: requiere GPU Ampere o superior para los tensor cores INT8 vía CUTLASS en `comfy-kitchen`.
- Despliegue: ComfyUI 0.31.0 o superior para INT8-ConvRot nativo; ComfyUI-FITQ como custom node para los checkpoints FITQ. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables a este pipeline de difusión).
- Archivos auxiliares necesarios: text encoder Qwen3-VL 32B (`qwen3vl_32b_minimax_h3_int8_convrot.safetensors` o alternativas NVFP4-AWQ/BF16), VAE de vídeo (`minimax_h3_video_vae_int8_convrot.safetensors` o FP16) y VAE de audio (`minimax_h3_audio_vae_fp32.safetensors`), todos en `ComfyUI/models/diffusion_models/`.
- Latencia de referencia: 3,51 s por paso de muestreo con BF16 en el hardware de referencia (no especificado con precisión).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-FITQ (este) | Text-to-video con audio, cuantizado | no disponible | 768×512, 73 fotogramas, audio 32 kHz | minimax-h3-community-license-agreement | Hugging Face, 0 descargas |
| MiniMax-H3 (base) | Text-to-video con audio | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face (MiniMaxAI) |
| Comfy-Org/MiniMax-H3 (BF16 `pruned`) | Repackaging BF16 para ComfyUI | no disponible | 768×512, 73 fotogramas | minimax-h3-community-license-agreement | Hugging Face (Comfy-Org) |

No se dispone de datos de benchmarks comparativos con otros modelos de generación de vídeo (por ejemplo, familias Wan, HunyuanVideo o CogVideoX) en la información proporcionada, por lo que la comparativa se limita a las variantes del propio MiniMax-H3.

## Limitaciones y advertencias

- Repositorio en estado inicial: 0 descargas, 0 likes, tamaño de repo de 0,0 GB y tabla de checkpoints marcada como "Upload in progress"; los archivos cuantizados podrían no estar disponibles todavía.
- Sin métricas de calidad publicadas para las variantes FITQ e INT8-ConvRot: no hay PSNR, WinSSIM, FVD ni comparación visual frente al BF16, lo que impide evaluar la pérdida de fidelidad de la cuantización.
- Licencia comunitaria de MiniMax: el uso comercial está sujeto a los términos de `minimax-h3-community-license-agreement`, que deben revisarse antes de cualquier despliegue en producción; el repositorio no aclara restricciones adicionales.
- Riesgo de artefactos por cuantización: la protección de los bloques `blocks.0` y `blocks.49` en BF16 mitiga el error en los extremos, pero no hay evidencia publicada sobre la degradación en el resto de la pila.
- Idiomas soportados no documentados: al depender del text encoder Qwen3-VL 32B, la cobertura lingüística real no está verificada en esta ficha.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni de fidelidad semántica del vídeo generado respecto al prompt.
- Dependencia de `comfy-kitchen` y de ComfyUI 0.31.0 o superior: versiones anteriores no ejecutarán los checkpoints INT8-ConvRot de forma nativa.
- Requisito de VRAM elevado incluso en BF16 (28,86 GiB pico): no cabe en GPUs de consumo de 24 GB sin recurrir a las variantes cuantizadas, cuyas cifras no están publicadas.
- Fecha de creación del repositorio (2026-12-12) y ausencia de historial de mantenimiento: la fiabilidad a largo plazo del proyecto no está contrastada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IHaBiS/MiniMax-H3-FITQ
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repackaging BF16 de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Herramienta de cuantización ComfyUI-FITQ: https://github.com/IHaBiS02/ComfyUI-FITQ
- Ejemplo de salida BF16: `examples/minimax_h3_fl2va_pruned_bf16.mp4` (dentro del repositorio)
