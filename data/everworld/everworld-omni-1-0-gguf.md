# EverWorld/EverWorld-Omni-1.0-GGUF

## Resumen
EverWorld-Omni-1.0-GGUF es el repositorio de cuantizaciones oficiales en formato GGUF de EverWorld-Omni-1.0, un modelo multimodal de generación de vídeo con audio sincronizado desarrollado por EverWorld. El modelo base es un derivado de MiniMax-H3 y cubre en un único checkpoint las tareas de texto a vídeo con audio (T2VA), imagen a vídeo con audio (I2VA), primer y último fotograma a vídeo con audio (FL2VA), referencia a vídeo con audio (Ref2VA) y composición a vídeo con audio (Compose2VA).

El interés de esta versión GGUF radica en las cuantizaciones podadas mediante técnica AdaLN-curve pruning, que eliminan unos 13.000 millones de parámetros redundantes (reducción de tamaño de aproximadamente el 39 %, con un error relativo L2 inferior a 2,5e-6) y permiten ejecutar el modelo en GPUs de consumo y profesionales con 16 GB de VRAM. Incluye dos variantes: Base (50 pasos) y Turbo (6 pasos destilados), con pesos cuantizados una sola vez desde BF16 sin pérdida y compatibilidad con stable-diffusion.cpp y ComfyUI-GGUF.

La licencia y la restricción territorial son un factor crítico: el territorio aplicable excluye la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos, por lo que los usuarios de esas regiones no pueden descargar los pesos y deben usar la demo alojada o solicitar una licencia comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de difusión para vídeo y audio (base MiniMax-H3), con poda AdaLN-curve |
| Parametros totales | No disponible de forma explícita en la información; se indica que la poda elimina 13,0B parámetros redundantes (time_embedder y 50 capas adaln_proj) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (8 archivos en total entre Base y Turbo) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MiniMax H3 Community License Agreement (territorio excluye UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | GGUF (compatible con stable-diffusion.cpp y ComfyUI-GGUF) |

## Arquitectura y entrenamiento
EverWorld-Omni-1.0-GGUF es una cuantización del modelo base EverWorld-Omni-1.0, un transformer multimodal unificado para generación de vídeo a 24 fps con audio estéreo nativo a 32 kHz. La innovación principal de esta versión es la poda exacta AdaLN-curve mediante SVD en FP32: sustituye el time_embedder de 13.000 millones de parámetros y las 50 capas adaln_proj de ancho completo por una tabla de curvas (adaln_t_table [1025, 12]), con un error relativo L2 medido de 2,33e-6 para Turbo y 2,41e-6 para Base, más de 700 veces más ajustado que el redondeo BF16.

La cuantización se realiza en una única pasada desde los checkpoints oficiales BF16 sin pérdida (nunca desde FP8 o INT8), preservando 112 tensores en F32 (tabla AdaLN, proyecciones de parche de vídeo y audio, capa final, frecuencias RoPE) y 212 tensores en BF16 (proyecciones de condición y capas de normalización). Las 208 capas lineales densas del transformer se cuantizan con Q4_K_M y Q5_K_M en precisión mixta, o con Q6_K y Q8_0 uniformes. Todos los tensores tienen dimensiones 1D (267) y 2D (265) exactas sin dimensiones singleton sobrantes, lo que garantiza compatibilidad tanto con stable-diffusion.cpp como con ComfyUI-GGUF. La variante Turbo se destila para requerir solo 6 pasos de eliminación de ruido, frente a los 50 pasos de la variante Base.

## Capacidades
- Generación de vídeo a partir de texto con audio sincronizado (T2VA).
- Generación de vídeo a partir de imagen con audio sincronizado (I2VA).
- Generación de vídeo a partir de primer y último fotograma con audio (FL2VA).
- Generación de vídeo con audio a partir de una referencia (Ref2VA).
- Generación de vídeo con audio a partir de composición (Compose2VA).
- Salida de vídeo a 24 fps con audio estéreo nativo a 32 kHz.
- Modo Turbo de 6 pasos (LCM destilado) para generación rápida y modo Base de 50 pasos para mayor calidad.
- Soporte multilingüe de prompts en inglés y chino.
- Ejecución de bajo consumo de VRAM gracias a la poda AdaLN y a las cuantizaciones GGUF.
- Compatibilidad con stable-diffusion.cpp (CLI sd-cli) y ComfyUI-GGUF.
- No dispone de tool calling, function calling ni capacidades de agente en el sentido de los modelos de lenguaje.

## Casos de uso
- Generación de clips publicitarios con audio sincronizado: el modelo produce vídeo de 5 segundos a 24 fps con audio estéreo a 32 kHz en una sola pasada, adecuado para prototipado rápido de anuncios con GPU de 16 GB.
- Creación de contenido para redes sociales: con la variante Turbo de 6 pasos y la cuantización Q4_K_M se generan clips de 768 × 448 en unos 31 segundos, lo que permite iterar sobre prompts en un flujo de producción razonable.
- Integración en pipelines de ComfyUI: los pesos GGUF con dimensiones 1D/2D limpias son detectados directamente por `comfy/model_detection.py`, lo que facilita el uso en grafos nodales sin conversiones adicionales.
- Producción con GPU profesional: la variante Q8_0 o Q6_K con el modo Base de 50 pasos resulta adecuada para encargos donde la fidelidad audiovisual prima sobre la velocidad y se dispone de 24 GB o más de VRAM.
- Prototipado en equipos de baja VRAM: con `--max-vram` se puede reducir el pico a 12 GB en la cuantización Q4_K_M, permitiendo ejecutar el modelo en GPUs de consumo de gama alta.
- Investigación en generación de audio y vídeo sincronizado: un único checkpoint que cubre T2VA, I2VA, FL2VA, Ref2VA y Compose2VA facilita estudios comparativos sin gestionar checkpoints separados.
- Automatización de vídeo a partir de referencias visuales: la variante Ref2VA permite mantener la coherencia de un personaje u objeto a lo largo de un clip con sonido.
- Generación de vídeos de primer y último fotograma para animación y transiciones: FL2VA permite controlar el inicio y el final de una secuencia con audio generado.

## Benchmarks y rendimiento

| Cuantizacion (Turbo 6 pasos) | Tamano | VRAM pico (56f) | Tiempo de denoise | Tiempo extremo a extremo | GPU recomendada |
|---|---:|---:|---:|---:|---|
| Q4_K_M | 11,97 GiB (12,85 GB) | 13,94 GiB | 21,3 s | 31,3 s (68,5 s @ 124f) | 16 GB VRAM (12 GB con `--max-vram`) |
| Q5_K_M | 13,49 GiB (14,49 GB) | 15,48 GiB | 21,6 s | 31,5 s | 16–24 GB VRAM |
| Q6_K | No disponible en el extracto | No disponible | No disponible | No disponible | No disponible |
| Q8_0 | No disponible en el extracto | No disponible | No disponible | No disponible | No disponible |

Mediciones realizadas en una NVIDIA H20 (CUDA 13.2) con `stable-diffusion.cpp` (commit 400a530, `--backend te=cpu --offload-to-cpu --attn-type off,diffusion=flash`) a 768 × 448, 56 fotogramas (2,33 s a 24 fps) con audio estéreo nativo a 32 kHz. La muestra con 124 fotogramas (5,17 s) en Q4_K_M alcanza un pico de 15,68 GiB.

No se han publicado resultados de benchmarks comparativos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 12 GB (Q4_K_M con `--max-vram`) y 15,48 GiB de pico (Q5_K_M), según el extracto disponible.
- GPU profesionales: NVIDIA H20 fue utilizada para las mediciones oficiales. Se recomienda cualquiera con 16 GB o más de VRAM.
- GPU de consumo: la cuantización Q4_K_M cabe en GPUs de 16 GB; con modo de máximo ahorro baja a 12 GB.
- Despliegue: stable-diffusion.cpp (CLI `sd-cli`) y ComfyUI-GGUF.
- Latencia y throughput: 31,3 s extremo a extremo para 56 fotogramas en Q4_K_M, y 68,5 s para 124 fotogramas.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada. El propio modelo referencia su base MiniMax-H3, cuyos parámetros y rendimiento no están detallados en el extracto. Se indica que la poda AdaLN reduce el tamaño de los GGUF entre aproximadamente 6 y 13 GiB respecto a los pesos sin podar, pero no se ofrecen números comparativos frente a otras alternativas de generación de vídeo con audio.

## Limitaciones y advertencias
- Restricción territorial: la licencia MiniMax H3 Community License Agreement excluye la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos; los usuarios de esas regiones no deben descargar los pesos y solo pueden usar la demo alojada o solicitar licencia comercial.
- Licencia: el uso comercial fuera de los términos de la licencia requiere autorización expresa de MiniMax o de un distribuidor autorizado.
- Idiomas: los prompts solo están soportados en inglés y chino.
- Resolución y longitud: los benchmarks publicados se limitan a 768 × 448 y hasta 124 fotogramas; no se documentan otras configuraciones.
- Calidad: la variante Turbo de 6 pasos prioriza velocidad sobre fidelidad y puede diferir de la Base de 50 pasos, aunque no se cuantifica la diferencia.
- Riesgo de artefactos: como modelo generativo de vídeo y audio, puede producir contenido incoherente o artefactos visuales, especialmente en configuraciones de baja cuantización o con prompts ambiguos.
- Compatibilidad de despliegue: aunque la model card indica compatibilidad con ComfyUI-GGUF, las mediciones oficiales se realizaron únicamente en stable-diffusion.cpp con CUDA; el rendimiento en otros entornos no está documentado.
- No aplica tool calling ni razonamiento agéntico: es un modelo de generación audiovisual, no un modelo de lenguaje conversacional.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-GGUF
- Modelo base: https://huggingface.co/EverWorld/EverWorld-Omni-1.0
- Variante Turbo: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo
- Versión ComfyUI de archivo único: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI
- Demo online: https://huggingface.co/spaces/hugging-apps/everworld-omni-1-0
- GitHub: https://github.com/everworld-games/EverWorld-Omni
- Checksums: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-GGUF/blob/main/NOTICE
- Modelo MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
