# JoaoZaokk/Gemma-3-12B-it-Heretic-W4A8

## Resumen

Gemma-3-12B-it-Heretic-W4A8 es una cuantización de pesos de 4 bits con ruta de activaciones de 8 bits (esquema `asym_w4a8_int8`, group size 16) del modelo DreamFast/gemma-3-12b-it-heretic, que a su vez es un fine-tune del Gemma 3 12B instruct de Google. El autor es JoaoZaokk y el artefacto está empaquetado en el formato de cuantización por capas nativo de ComfyUI, orientado a su uso como text encoder dentro de pipelines de generación de vídeo con LTX 2.3. No es un modelo para uso conversacional directo, sino un componente de inferencia para ComfyUI.

El interés técnico del artefacto está en su perfil de memoria y latencia: reduce el checkpoint de 21,93 GiB a 7,53 GiB (factor 2,91) cuantizando 336 capas y preservando 293 tensores byte a byte. Según las mediciones del autor en una RTX 3090, la codificación de un prompt tarda 1835,7 ms en mediana de 5 ejecuciones frente a 1876,8 ms del BF16 original, es decir, ahorra unos 13,8 GiB de VRAM sin coste temporal en la ruta por defecto de ComfyUI; liberando los bloqueos internos del text encoder la latencia baja a 490,8 ms (3,74x).

La relevancia actual es doble: por un lado, demuestra que la cuantización W4A8 aplicada a un text encoder de ComfyUI no llega al kernel cuantizado por defecto (0 forwards cuantizados y 336 llamadas a `dequantize` en un forward real), y por otro documenta con detalle el coste de calidad de variantes W4A4. El repositorio tiene 37,1 GB, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 12B), cuantizado a W4A8 (`asym_w4a8_int8`, group size 16) |
| Parametros totales | 12B (modelo base Gemma 3 12B); checkpoint cuantizado de 8.089.619.138 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A8 (`asym_w4a8_int8`, group size 16, 336 capas); el autor publica tambien variantes W4A4 ConvRot (6,91 GiB, `convrot_groupsize` 256) y W4A4 SmoothQuant (alpha 0,5) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma (terminos de uso de Gemma) |
| Formato de pesos | Formato de cuantizacion por capas nativo de ComfyUI (libreria `comfyui`); el origen es `gemma_3_12B_it_heretic.safetensors` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 12B instruct, un transformer decoder-only de Google. Sobre él, DreamFast aplicó un fine-tune "heretic" que elimina o atenúa los rechazos del alineamiento original, y JoaoZaokk convirtió el resultado a cuantización de pesos de 4 bits con activaciones de 8 bits mediante `tools/quant_w4a8.py`, sobre una RTX 3090 (sm86), con comfy-kitchen 0.2.31, torch 2.13.0+cu130 y backend `comfy_kitchen.backends.cuda`, en 25,5 s. Se cuantizaron 336 capas y se preservaron 293 tensores byte-idénticos al origen.

La innovación relevante no está en el entrenamiento, sino en el análisis del camino de ejecución. ComfyUI activa `comfy_force_cast_weights` mediante `set_model_compute_dtype(torch.float32)` en `comfy/sd.py`, y además fija `full_precision_mm=True` en `comfy/sd1_clip.py`; cualquiera de los dos fuerza la ruta de dequantización, de modo que el ahorro de memoria se obtiene pero el kernel cuantizado nunca se ejecuta. El autor publica un parche (`patches/comfyui_text_encoder_quantized_math.patch`, con opción de desactivación `--disable-quantized-text-encoder`) que libera ambos bloqueos solo en checkpoints con capas cuantizadas. No se dispone de datos sobre volumen de tokens, composición del dataset ni etapas de RLHF/DPO del fine-tune heretic.

## Capacidades

- Codificación de texto para condicionamiento en pipelines de difusión de vídeo (LTX 2.3), que es el caso de uso declarado del artefacto.
- Generación de texto y razonamiento heredados del Gemma 3 12B instruct subyacente, sujetos al efecto del fine-tune heretic.
- Capacidad multilingüe heredada del modelo base, aunque el autor no documenta idiomas en esta ficha.
- Ejecución con matemática cuantizada real (W4A8) cuando se aplica el parche de liberación de bloqueos; en la ruta por defecto de ComfyUI el cálculo se hace en precisión completa tras dequantizar.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito para este artefacto.

## Casos de uso

- Condicionamiento de texto en generación de vídeo con LTX 2.3: el artefacto existe específicamente para alimentar el text encoder del pipeline LTX 2.3 (transformer 22B W4A8, 249 frames + audio, 8 pasos). Su ventaja es que reduce el peso del encoder de 21,93 GiB a 7,53 GiB, liberando VRAM para el transformer de vídeo en la misma GPU.
- Despliegue en GPUs de 24 GB: con 7,53 GiB de checkpoint, el encoder deja espacio para el resto del grafo de ComfyUI en una RTX 3090 o RTX 4090, algo inviable con el BF16 de 21,93 GiB.
- Investigación de cuantización de text encoders: el repositorio incluye mediciones reproducibles (rel-L2 del condicionamiento, MAE, SSIM y log-mel de los renders) que sirven para comparar esquemas W4A8 frente a W4A4 ConvRot y W4A4 SmoothQuant en el mismo banco.
- Evaluación de calidad de cuantización en producción: el criterio de cierre documentado (`bench/criterio_fechamento_2026-09-14.md`) permite adoptar un protocolo de aceptación antes de medir, con umbrales definidos a priori sobre MAE y SSIM del render.
- Integración en ComfyUI con el parche de matemática cuantizada: para pipelines sensibles a latencia, aplicar `patches/comfyui_text_encoder_quantized_math.patch` reduce la codificación de 1835,7 ms a 490,8 ms con un coste de calidad medido de 0,001 en el condicionamiento proyectado.
- Comparación de fidelidad de escena: los datos publicados muestran que W4A8 mantiene la misma escena (MAE 5,45; SSIM 0,915) mientras las variantes W4A4 cambian la escena (MAE 29,82 y 38,12; SSIM 0,645 y 0,567), lo que resulta útil para decidir qué nivel de cuantización tolera un pipeline creativo.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 3090, sobre el condicionamiento de LTX 2.3 (un prompt, 27 + 13 tokens, proyección de texto aplicada), con rel-L2 relativo al encoder heretic BF16:

| Build del encoder | rel-L2 liberado / bloqueado | MAE del render | SSIM | log-mel | Escena resultante |
|---|---|---|---|---|---|
| W4A8 (este archivo) | 0,0421 / 0,0410 | 5,45 [4,94–5,99] | 0,915 | 0,080 | la misma silueta al atardecer |
| W4A4 SmoothQuant | 0,1583 / 0,1480 | 29,82 [29,19–30,63] | 0,645 | 0,220 | escena distinta: luz de día, cielo azul |
| W4A4 ConvRot | 0,2207 / 0,2453 | 38,12 [35,89–40,41] | 0,567 | 0,193 | escena distinta, misma lectura diurna |
| Gemma BF16 de fábrica (referencia de escala) | 0,100 | 9,34 | 0,832 | 0,131 | la misma escena |

Latencia de codificación (prompt 0, mediana de 5):

| Configuracion | Tiempo |
|---|---|
| BF16 original | 1876,8 ms |
| W4A8, ruta bloqueada (stock ComfyUI) | 1835,7 ms |
| W4A8, ruta liberada (matemática cuantizada) | 490,8 ms |

Coste de calidad medido por el autor con monkeypatch (discrepancia abierta respecto a la medición con flag): cuantizar el peso cuesta 1,1753e-1 (B frente a A); liberar los bloqueos añade 1,8393e-1 (C frente a B); total 2,0684e-1 (C frente a A). Coseno con BF16: 0,9967 bloqueado y 0,9780 liberado. El propio autor deja constancia de que la medición con flag da 0,001 sobre el condicionamiento proyectado, frente a 1,84e-1 sobre la salida del encoder, y no resuelve la discrepancia. No se publican resultados de MMLU, HumanEval ni GSM8K para este artefacto.

## Requisitos de hardware

- VRAM de inferencia: 7,53 GiB para el checkpoint cuantizado, frente a 21,93 GiB del BF16; el ahorro medido es de unos 13,8 GiB.
- GPU de referencia del autor: RTX 3090 (sm86), tanto para la conversión (25,5 s) como para las mediciones.
- Cabe en GPUs de consumo de 24 GB (RTX 3090, RTX 4090) dejando margen para el resto del grafo; en tarjetas de 16 GB el margen depende del pipeline completo.
- Despliegue: ComfyUI con la librería `comfyui` y comfy-kitchen 0.2.31; torch 2.13.0+cu130; backend `comfy_kitchen.backends.cuda`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, dado el formato de cuantización específico de ComfyUI.
- Latencia: 1835,7 ms por codificación en la ruta stock y 490,8 ms con los bloqueos liberados; el sampler de LTX 2.3 corrió a 2,30 s/it en las cuatro variantes medidas porque el encoder no está en el proceso durante el muestreo.
- Throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Calidad medida (rel-L2 vs BF16) | Licencia |
|---|---|---|---|---|---|
| Gemma-3-12B-it-Heretic-W4A8 (este) | 12B | no disponible | W4A8 `asym_w4a8_int8`, group 16, ComfyUI | 0,042 (liberado) / 0,041 (bloqueado) | Gemma |
| Gemma-3-12B-it-Heretic-W4A4 SmoothQuant | 12B | no disponible | W4A4, alpha 0,5, 6 calibraciones | 0,158 / 0,148 | Gemma |
| Gemma-3-12B-it-Heretic-W4A4 ConvRot | 12B | no disponible | W4A4, `convrot_groupsize` 256, 6,91 GiB | 0,221 / 0,111 | Gemma |
| Gemma 3 12B BF16 de fábrica | 12B | no disponible | BF16, 23.545.681.250 B | 0,100 (referencia de escala) | Gemma |

## Limitaciones y advertencias

- En la ruta por defecto de ComfyUI el kernel cuantizado no se ejecuta: se contabilizan 0 forwards cuantizados y 336 llamadas a `dequantize`, por lo que solo se obtiene el ahorro de memoria, no el de latencia.
- El autor documenta una discrepancia sin resolver entre dos instrumentos de medida del coste de liberar los bloqueos (1,84e-1 sobre la salida del encoder frente a 0,001 sobre el condicionamiento proyectado); no debe asumirse una cifra única de degradación.
- Las variantes W4A4 del mismo modelo base cambian la escena renderizada (MAE 29,82 y 38,12; SSIM 0,645 y 0,567), por lo que no son intercambiables con W4A8 en pipelines creativos.
- El fine-tune heretic elimina total o parcialmente los rechazos del alineamiento original; no se documentan en la informacion disponible evaluaciones de sesgo, toxicidad ni tasas de alucinación para esta variante.
- Licencia Gemma: el uso comercial queda sujeto a los términos de uso de Gemma de Google, que imponen restricciones y obligaciones de atribución; debe revisarse antes de producción.
- El artefacto está empaquetado para ComfyUI como text encoder; no se documenta su uso como modelo conversacional ni su compatibilidad con runtimes de inferencia estándar.
- No se dispone de datos sobre longitud de contexto, idiomas soportados ni rendimiento en benchmarks académicos para este checkpoint.
- El parche de matemática cuantizada se aplica solo a checkpoints con capas cuantizadas y dispone de la opción de desactivación `--disable-quantized-text-encoder`; su aplicación modifica el comportamiento de ComfyUI y debe validarse en el entorno de destino.
- El repositorio registra 0 descargas y 0 likes, sin validación externa de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoaoZaokk/Gemma-3-12B-it-Heretic-W4A8
- Modelo base del fine-tune: https://huggingface.co/DreamFast/gemma-3-12b-it-heretic
- Gemma 3 de Google (modelo original): no disponible en la informacion proporcionada
- Paper de Gemma 3: no disponible en la informacion proporcionada
- Repositorio del método y parche (`patches/comfyui_text_encoder_quantized_math.patch`, `bench/criterio_fechamento_2026-09-14.md`, `tools/quant_w4a8.py`): no disponible la URL en la informacion proporcionada
- ComfyUI: no disponible en la informacion proporcionada
- LTX 2.3: no disponible en la informacion proporcionada
