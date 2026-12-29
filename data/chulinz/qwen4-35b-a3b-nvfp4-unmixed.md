# Chulinz/Qwen4-35B-A3B-NVFP4-unmixed

## Resumen
Chulinz/Qwen4-35B-A3B-NVFP4-unmixed es un checkpoint derivado de nvidia/Qwen4-35B-A3B-FP4-Local (finetune) en el que solo se ha editado el `lm_head` para reducir la aparicion de caracteres de otros alfabetos en las respuestas. El modelo es multimodal (pipeline image-text-to-text) con arquitectura MoE Qwen4 de 35.000 millones de parametros totales y 3.000 millones activos, cuantizado en NVFP4 y MXFP8.

La modificacion anade un vector por grupo de escritura (Han, kana, hangul, cirilico, arabe, devanagari, tailandes, hebreo y otros) y lo resta de las filas correspondientes de `lm_head` (103.277 filas en total). Esto reduce la contaminacion por alfabetos ajenos sin coste adicional de inferencia, sin system prompt y sin reglas de decodificacion.

Es relevante porque los modelos multilingues tienden a mezclar escrituras espontaneamente; este checkpoint es una prueba controlada de que una edicion minima en la salida puede mitigar el fenomeno. No es un lanzamiento oficial de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Qwen4 (qwen4_moe) multimodal, transformer no especificado |
| Parametros totales | 35B (segun nomenclatura del nombre; recuento sin verificar) |
| Parametros activos | 3B (A3B, segun nombre; sin verificar) |
| Longitud de contexto | No disponible en la model card (ejemplos con `--max-model-len 16384`) |
| Tipos de cuantizacion | NVFP4 y MXFP8 (dense MXFP8) |
| Idiomas soportados | Tailandes (th), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; repo de 87,0 GB |

## Arquitectura y entrenamiento
El modelo base es nvidia/Qwen4-35B-A3B-FP4-Local (revision `fffdb878`), un checkpoint de Qwen4 con arquitectura MoE, adaptado por NVIDIA con cuantizacion de 4/8 bits (NVFP4 y MXFP8) mediante herramientas tipo ModelOpt. El modelo es multimodal (image-text-to-text) y su procesador de imagen puede desactivarse con `--language-model-only` en vLLM.

Esta variante no ha sido reentrenada. La unica modificacion es sobre el `lm_head`: los tokens se agrupan por alfabeto y, para cada grupo g, se resta `W[rows] -= 1.5 * w_g` en 103.277 filas. Los ajustes estan en `unmixed_edit.json` y los vectores y scripts en el repositorio `unmixed`. No hubo RLHF, DPO ni alineacion adicional; el comportamiento heredado es el de Qwen4.

## Capacidades
- Generacion de texto en tailandes, ingles y otros idiomas.
- Entrada de imagen (pipeline image-text-to-text), aunque la model card indica que la entrada de imagen no se ha probado tras la edicion.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable con `enable_thinking: False` en el chat template.
- Decodificacion especulativa mediante el drafter Qwen4-35B-A3B-DFlash2-Thai (y el drafter RadixArk en el export a HyperFlare).
- Compatible con API OpenAI (endpoints_compatible) en vLLM y HyperFlare.
- El tool calling y los documentos largos figuran como no probados tras la edicion.

## Casos de uso
- Generacion en tailandes con menos mezcla de escrituras: en el propio benchmark, las respuestas en tailandes con caracteres de otra escritura bajan del 20,2-21,6 % al 3,0-3,5 % en vLLM y HyperFlare.
- Sistemas de atencion al cliente en tailandes: el checkpoint reduce caracteres ajenos en respuestas sin system prompt ni reglas extra, lo que simplifica el pipeline.
- Evaluacion de contaminacion por alfabetos en modelos multilingues: el repo `cjkbench` y el scorer permiten reproducir la medicion sobre prompt fijos.
- Servidor de inferencia local en DGX Spark: la documentacion da una configuracion vLLM probada con `--gpu-memory-utilization 0.45` y 22 peticiones de 16K en paralelo sin drafter.
- Exportacion a HyperFlare con decodificacion especulativa: se documenta un flujo completo con `ignition export` y `dflash2 --mtp-draft-tokens 7`.
- Razonamiento en múltiples idiomas con modo thinking: el modelo lo soporta, aunque no se ha validado tras la edicion. Usar con cautela en producción.
- No se recomienda para captions de imagen o pipelines vision-lenguaje en producción: la entrada de imagen no se probo tras la edicion.

## Benchmarks y rendimiento

| Prompts | Motor | Build de NVIDIA | Este checkpoint |
|---|---:|---:|---:|
| Respuestas tailandesas (1.260) | HyperFlare | 20,2 % | 3,0 % |
| Respuestas tailandesas (1.260) | vLLM | 21,6 % | 3,5 % |
| Tailandes a preguntas ordinarias (480) | HyperFlare | 24,8 % | 0,8 % |
| Tailandes a preguntas ordinarias (480) | vLLM | 26,3 % | 1,5 % |
| 9 idiomas de respuesta (1.704) | HyperFlare | 4,7 % | 1,4 % |

Porcentaje de respuestas con caracteres de una escritura que no deberian contener (menor es mejor), a temperatura 0,7, top_p 0,8, thinking desactivado y en DGX Spark.

Ademas: 2.800 preguntas de conocimiento tipo multiple choice en 7 idiomas (sin tailandes): NVIDIA 73,21 % (intervalo 71,5-74,8) frente a 73,25 % (71,6-74,9) en este checkpoint. Cuando el prompt pedia texto en otra escritura, ambos modelos lo incluian el 99,86 % de las veces (696 prompts en 9 idiomas). Coreanas: 8,8 % (204 prompts) frente a 16,2 % en el build de NVIDIA.

## Requisitos de hardware
- VRAM: no disponible de forma directa; el repo pesa 87,0 GB en safetensors (NVFP4 y MXFP8). La model card no infiere tamano de pesos ni VRAM.
- En vLLM sobre DGX Spark se probo `--gpu-memory-utilization 0.45`, con 22 peticiones de 16K concurrentes sin drafter, usando la imagen nightly del 2026-12-26.
- No cabe en GPU de consumo con el formato original; requiere cuantizacion adicional (GGUF u otra) no documentada para este checkpoint.
- Motores de despliegue: vLLM (probado), HyperFlare con export y parche (probado). SGLang 1.0.1 no soporta la tabla n-gram NVFP4 ni las capas dense MXFP8.
- Latencia y throughput: no se publican numeros; la decodificacion especulativa con el drafter tailandes se ofrece como opcion para generar mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chulinz/Qwen4-35B-A3B-NVFP4-unmixed | 35B MoE (3B activos, segun nombre) | No disponible | 3,0 % en HyperFlare en tailandes | Apache 2.0 | HF, vLLM, HyperFlare |
| nvidia/Qwen4-35B-A3B-FP4-Local | 35B MoE (3B activos) | No disponible | 20,2 % en HyperFlare en tailandes | Apache 2.0 | HF, build oficial NVIDIA |
| Qwen4-35B-A3B-DFlash2-Thai | no disponible | no disponible | Drafter de decodificacion especulativa | no disponible | HF |

## Limitaciones y advertencias
- Quedan caracteres ajenos: las respuestas coreanas son las que mas fallan (8,8 % en 204 prompts frente a 16,2 % del build de NVIDIA). No se corrige el ingles sobrante porque el latin no es un grupo editado.
- Repeticion sin fin en tailandes: 7 casos de 1.200 en HyperFlare y 3 en vLLM (frente a 10 y 12 en el build de NVIDIA). Fijar siempre `max_tokens`.
- Traduccion: solo se midio con la misma edicion sobre el modelo BF16, sin cambio claro global; hacia chino se pierde 1,16 chrF (intervalo 95 % -3,06 a +0,23).
- Tras la edicion no se han probado: modo thinking, entrada de imagen, tool calling ni documentos largos.
- Hereda los errores y sesgos de Qwen4; los scores de la model card de NVIDIA corresponden a los pesos sin editar.
- Licencia Apache 2.0, igual que Qwen4 y el checkpoint base de NVIDIA; no es un release oficial de NVIDIA.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Chulinz/Qwen4-35B-A3B-NVFP4-unmixed
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Drafter tailandes: https://huggingface.co/Chulinz/Qwen4-35B-A3B-DFlash2-Thai
- Repo `unmixed`: https://github.com/Chulinuwu/unmixed
- Repo `cjkbench`: https://github.com/Chulinuwu/cjkbench
- `hyperflare-inference`: https://github.com/NVIDIA/hyperflare-inference
- `hyperflare-recipes`: https://github.com/local-inference-lab/hyperflare-recipes
- Organizacion Qwen: https://huggingface.co/Qwen
- Organizacion NVIDIA: https://huggingface.co/nvidia
