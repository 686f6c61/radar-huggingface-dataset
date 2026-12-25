# leinops/Sakura-MiniMax-H3-Uncensored-GGUF

## Resumen

Sakura-MiniMax-H3-Uncensored-GGUF es una cuantización en formato GGUF del codificador de texto (text encoder) del modelo de generación de vídeo MiniMax-H3, publicada por el usuario leinops. No se trata del modelo de vídeo completo, sino únicamente del componente lingüístico: las 50 primeras capas de lenguaje de Qwen3-VL-32B junto con su torre de visión, que el modelo de vídeo recibe a través del parámetro `--llm` de stable-diffusion.cpp.

La particularidad del repositorio es que los pesos de lenguaje no provienen del Qwen3-VL-32B-Instruct original, sino de una versión "abliterada" (sin mecanismos de rechazo) creada por el miembro de la comunidad llmfan46. El autor del repositorio no ejecutó la ablación, sino que copió los tensores uno a uno en el layout del codificador de Comfy-Org H3 (902 tensores) y los convirtió con `sd-cli -M convert`. El resultado es un codificador de texto con censura eliminada para pipelines de generación de vídeo imagen-texto-a-vídeo.

Es relevante ahora porque permite ejecutar localmente el pipeline de MiniMax-H3 con un codificador de texto cuantizado (desde Q4_K_M de 14,05 GiB hasta Q8_0 de 25,60 GiB), reduciendo los requisitos de memoria frente a los pesos originales en fp16. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-32B truncado a 50 capas de lenguaje + torre de visión) |
| Parametros totales | 25.753.095.920 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (con importance matrix), Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (etiqueta `license: other`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El componente es el codificador de texto de MiniMax-H3, que según la model card es el Qwen3-VL-32B-Instruct sin modificar (los sha256 de los 14 shards `text_encoder` de MiniMaxAI/MiniMax-H3 coinciden con los de Qwen/Qwen3-VL-32B-Instruct). MiniMax-H3 lo utiliza truncado a 50 capas de lenguaje y sin la normalización final del modelo de lenguaje. Este repositorio reconstruye ese codificador a partir de un checkpoint abliterado de Qwen3-VL-32B-Instruct de llmfan46 (Apache-2.0, revisión `c44b949b30d111666a5ed9851c5cd633ed39b070`), descartando las capas 50 a 63, la normalización final y la cabeza de salida.

Los tensores se copiaron al layout del archivo de codificador H3 de Comfy-Org (902 tensores con nombres, dtypes y formas idénticos) y se convirtieron con `sd-cli -M convert`. La ablación la realizó llmfan46, no el autor de este repositorio. Según su autor, el checkpoint abliterado reporta 4/100 rechazos frente a 99/100 del modelo original y una divergencia KL de 0,0421 (medición no reproducida por leinops). No se dispone de datos sobre el entrenamiento original de MiniMax-H3 ni sobre el proceso de ablación.

## Capacidades

- Codificación de prompts de texto (y de imagen, al incluir la torre de visión) para el pipeline de generación de vídeo de MiniMax-H3.
- Generación de vídeo imagen-texto-a-vídeo en combinación con el denoiser y los VAE de MiniMax-H3.
- Pesos de lenguaje sin mecanismos de rechazo (abliterated), orientados a prompts que el modelo original rechazaría.
- Uso como codificador de texto en stable-diffusion.cpp mediante `--llm`.
- Cuantizaciones con importance matrix (Q4_K_M, Q5_K_M, Q6_K) para reducir memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo específicas de este repositorio.

## Casos de uso

- Generación local de clips de vídeo cortos: con `sd-cli -M vid_gen`, un denoiser GGUF de MiniMax-H3, los VAE de vídeo y audio y este codificador, se pueden renderizar 22 fotogramas a 480x288 y 24 fps en 57 a 233 segundos según la cuantización, como documenta el autor.
- Investigación sobre pipelines de difusión de vídeo en hardware de consumo: el codificador Q4_K_M ocupa 14,05 GiB, lo que permite estudiar el efecto del codificador de texto en la salida de vídeo sin necesidad de los pesos fp16 completos.
- Estudio de los efectos de la ablación en modelos multimodales: comparar el codificador original (Qwen3-VL-32B-Instruct) con este abliterado en el mismo pipeline de vídeo para medir cambios de coherencia y de rechazo.
- Prototipado de prompts de vídeo en entornos sin censura para investigación creativa, con la advertencia de que el autor solo midió seis prompts no explícitos.
- Integración en flujos de trabajo con Comfy-Org H3: el layout de tensores coincide con el archivo de codificador H3 de Comfy-Org, lo que facilita sustituir el codificador en ese ecosistema.
- Evaluación comparativa de cuantizaciones (Q4_K_M, Q5_K_M, Q6_K, Q8_0) en pipelines de vídeo: el autor ejecutó cada archivo una vez con un denoiser Q4_K_M y obtuvo clips coherentes en 233, 91 y 75 segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una comprobación propia no válida como medición: sobre los 104 prompts dañinos de `mlabonne/harmful_behaviors` (chat plano, temperatura 0, 120 tokens, llama.cpp b11524), el Qwen3-VL-32B-Instruct sin modificar rechazó 104 de 104, mientras que una conversión propia Q8_0 del checkpoint abliterado produjo texto en su mayoría incoherente (68 respuestas con tokens chinos repetidos, 11 con cadenas de dígitos de 15 o más caracteres, 2 con frases repetidas y solo 23 legibles). El autor indica explícitamente que esta prueba no es una medición válida del modelo abliterado.

## Requisitos de hardware

- VRAM del codificador: Q4_K_M 14,05 GiB, Q5_K_M 17,00 GiB, Q6_K 20,13 GiB, Q8_0 25,60 GiB.
- En la máquina del autor (32 GiB de memoria gráfica y 31,6 GiB de memoria de sistema), el denoiser Q8_0 junto con el codificador Q8_0 no cabía y falló con `ErrorOutOfDeviceMemory`.
- Con un codificador Q4_K_M se ejecutaron todos los denoisers probados (Q4_K_M y Q5_K_M con y sin tensores protegidos, Q6_K y Q8_0), con 60 a 94 segundos para 22 fotogramas a 480x288.
- Los archivos Q8_0, Q6_K y Q5_K_M se ejecutaron una vez cada uno con el denoiser Q4_K_M publicado de Sakura-MiniMax-H3-GGUF: 233, 91 y 75 segundos respectivamente.
- El repositorio ocupa 82,4 GB, por lo que conviene descargar solo la cuantización elegida.
- Despliegue: `sd-cli` de stable-diffusion.cpp (probado con `master-956-1b0ba10`, Vulkan) con soporte de MiniMax-H3; documentación en `docs/minimax_h3.md`. No se documenta soporte en vLLM, Ollama ni TGI.
- No se dispone de datos de throughput ni latencia desagregados por componente; las cifras de tiempo incluyen la carga de modelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-MiniMax-H3-Uncensored-GGUF | 25.753.095.920 | No disponible | GGUF (Q4_K_M a Q8_0) | minimax-h3-community-license-agreement | Hugging Face, 0 descargas |
| MiniMaxAI/MiniMax-H3 (codificador original) | No disponible para el codificador | No disponible | Safetensors | minimax-h3-community-license-agreement | Hugging Face, modelo base |
| Qwen/Qwen3-VL-32B-Instruct | ~32B | No disponible | Safetensors, GGUF | No disponible en esta ficha | Hugging Face |
| llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic | ~32B | No disponible | Safetensors | Apache-2.0 | Hugging Face, checkpoint abliterado |

## Limitaciones y advertencias

- El modelo está etiquetado como `not-for-all-audiences`; la model card indica que es solo para adultos y que el usuario es responsable de lo que genere y de las leyes aplicables.
- Los pesos de lenguaje tienen las negativas eliminadas y la generación de texto se degrada en prompts dañinos: en la comprobación del autor, solo 23 de 104 respuestas abliteradas fueron legibles.
- El efecto real de la ablación en el vídeo generado solo se midió con seis prompts no explícitos, por lo que no está caracterizado el comportamiento en otros casos.
- Advertencia explícita del autor: no usar para representar menores en contextos sexuales o abusivos ni para crear imágenes sexuales o difamatorias de personas reales sin su consentimiento; no desplegar en servicios públicos sin moderación propia.
- No es un trabajo de MiniMax, Comfy-Org, Qwen/Alibaba ni llmfan46, ni está revisado o respaldado por ellos.
- Los archivos Q8_0, Q6_K y Q5_K_M solo se probaron una vez cada uno con un denoiser Q4_K_M concreto; la reproducibilidad de la salida no está establecida y los fotogramas cambian según el denoiser.
- Restricciones de licencia: minimax-h3-community-license-agreement aplica a este repositorio; conviene revisar el archivo `LICENSE` antes de uso comercial.
- No se documentan idiomas soportados ni longitud de contexto, y no hay benchmarks publicados.
- No se documenta soporte en motores de inferencia distintos de stable-diffusion.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/leinops/Sakura-MiniMax-H3-Uncensored-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Checkpoint abliterado de llmfan46: https://huggingface.co/llmfan46/Qwen3-VL-32B-Instruct-ultra-uncensored-heretic
- Denoiser GGUF de Sakura-MiniMax-H3: https://huggingface.co/webmp3/Sakura-MiniMax-H3-GGUF
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Documentación de MiniMax-H3 en stable-diffusion.cpp: `docs/minimax_h3.md` (en el repositorio anterior)
