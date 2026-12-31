# kascade/z-image-turbo-fp16-ov

## Resumen

Z-Image-Turbo fp16 OpenVINO es una conversión no oficial del modelo de generación de imágenes Z-Image-Turbo de Tongyi-MAI (laboratorio Tongyi de Alibaba) a formato OpenVINO IR en precisión fp16. El modelo original es un DiT (Diffusion Transformer) de flujo único con arquitectura S3-DiT de 6.150 millones de parámetros, destilado para funcionar en 8 pasos de muestreo sin necesidad de CFG (guidance_scale = 0.0). Este repositorio, publicado por el usuario kascade, se limita a convertir los pesos de diffusers a OpenVINO IR manteniendo los valores numéricos intactos y sin entrenamiento adicional.

La relevancia de esta conversión radica en que permite ejecutar un modelo de generación de imágenes de 6B parámetros en hardware Intel (GPU Arc, CPU) mediante OpenVINO GenAI, con un tamaño total de 20,35 GB en fp16 y versiones alternativas en int8 (10,28 GB) e int4 (5,63 GB). El pipeline completo incluye un text encoder Qwen3-4B en fp16 (7,84 GB) y el decoder/encoder VAE en fp16, así como tokenizer IR.

Es importante señalar que se trata de un artefacto comunitario sin respaldo oficial de Tongyi-MAI ni de Alibaba, sujeto a eliminación si los autores originales lo solicitan. La licencia Apache-2.0 se hereda del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT de flujo único S3-DiT (diffusion transformer), 8 pasos destilados, sin CFG |
| Parámetros totales | 6,15B (transformer) + Qwen3-4B (text encoder) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generación de imagen) |
| Tipos de cuantización | fp16 (20,35 GB total), int8 (10,28 GB), int4 (5,63 GB) |
| Idiomas soportados | Inglés y chino (según la model card; no se listan códigos de idioma oficiales) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (fp16); también tokenizer/detokenizer IR |

Desglose de componentes (fp16):

| Componente | Precisión | Tamaño |
|---|---|---|
| transformer (6,15B) | fp16 | 12,31 GB |
| text_encoder (Qwen3-4B) | fp16 | 7,84 GB |
| vae_decoder | fp16 | 0,10 GB |
| vae_encoder | fp16 | 0,07 GB |
| tokenizer (OpenVINO IR) | — | ~7 MB |
| Total | | 20,35 GB |

## Arquitectura y entrenamiento

El modelo original Z-Image-Turbo emplea una arquitectura de tipo DiT (Diffusion Transformer) de flujo único denominada S3-DiT, con 6.150 millones de parámetros en el transformer y un text encoder basado en Qwen3-4B. El modelo está destilado para requerir únicamente 8 pasos de inferencia y funciona sin classifier-free guidance (guidance_scale = 0.0), lo que elimina la necesidad de negative prompts y reduce el coste computacional del muestreo.

Esta conversión de kascade no introduce cambios algorítmicos ni de entrenamiento: se trata de una exportación de los pesos de diffusers a OpenVINO IR en fp16 con formas dinámicas, junto con la generación de IR de tokenizer y detokenizer. El texto original de la model card indica que la fuente era fp32 y que en máquinas de 32 GB de RAM se exportó componente a componente. Los scripts de exportación se incluyen en `scripts/` del repositorio, usando las versiones indicadas: `openvino==2026.5.1`, `optimum-intel==2.4.1`, `nncf>=3.5.0`, `diffusers==0.42.0`, `transformers==5.15.1`.

## Capacidades

- Generación de imágenes texto-a-imagen (text-to-image) con resolución recomendada de 1024×1024 (múltiplos de 16).
- Muestreo en 8 pasos con `guidance_scale=0.0`, sin negative prompt.
- Soporte de prompts en inglés y en chino.
- Renderizado de texto en chino e inglés dentro de la imagen (la model card referencia `assets/sample_text_zh.png`).
- Control de semilla (`rng_seed`) para reproducibilidad de resultados.
- Ejecución sobre dispositivos OpenVINO "GPU" o "CPU" a través de `openvino_genai.Text2ImagePipeline`.
- No consta soporte de tool calling, agentes, vision, audio ni capacidades conversacionales: es un modelo puramente de generación de imágenes.

## Casos de uso

- Prototipado de generación de imágenes en equipos Intel: permite ejecutar un modelo de 6B en iGPU Arc B370 (32 GB RAM) con 27,6 s por imagen 1024×1024 en fp16, integrando generación local sin depender de API en la nube.
- Generación de ilustraciones con texto en chino o inglés: el modelo puede producir imágenes con caracteres legibles, útil para carteles, banners o mockups que incorporan texto, según el ejemplo de renderizado de texto chino incluido en el repositorio.
- Despliegue en entornos con GPU Intel Arc y OpenVINO: pensado para pipelines con `openvino-genai >= 2026.5.1` en infraestructura ya equipada con GPU Intel, sin necesidad de adaptar a CUDA.
- Generación reproducible con semilla fija: el parámetro `rng_seed` permite resultados deterministas, adecuado para pruebas A/B de prompts o generación de datasets sintéticos con control de reproducibilidad.
- Evaluación comparativa de precisiones (fp16 / int8 / int4): el repositorio provee variantes en tres precisiones con tiempos medidos (27,6 s / 19,1 s / 18,3 s), útil para decidir compromisos entre calidad visual y velocidad.
- Experimentación de investigación en difusión local: investigadores pueden comparar el comportamiento del modelo en OpenVINO con el original en diffusers sin reentrenar ni modificar pesos.
- Generación de assets en entornos sin GPU NVIDIA: alternativa para desarrolladores con hardware Intel que quieren probar un modelo de generación de imagen de última generación sin cambiar de plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (FID, CLIP score, MMLU u otros) en la información disponible. La model card solo incluye tiempos de inferencia medidos en Intel Arc B370 (iGPU) con 32 GB de RAM, a 1024×1024 y 8 steps:

| Variante | Generación | Tiempo por imagen |
|---|---|---|
| fp16 (este repo) | 1024×1024, 8 steps | 27,6 s |
| int8 | 1024×1024, 8 steps | 19,1 s |
| int4 | 1024×1024, 8 steps | 18,3 s |

Desglose de fases para fp16: text encoder 0,54 s; transformer 3,5 s en el primer paso y ~2,9 s/step en los siguientes; VAE decode 2,7 s. La primera carga y compilación en GPU es de ~39 s. CPU no se ha medido.

## Requisitos de hardware

- VRAM estimada: no consignada de forma explícita en la model card; por tamaño de pesos, fp16 ocupa 20,35 GB en disco (transformer 12,31 GB + text encoder 7,84 GB), int8 10,28 GB e int4 5,63 GB.
- GPU recomendadas: el autor ha probado Intel Arc B370 (iGPU) con 32 GB de RAM. No constan pruebas con otras GPU Intel, CPU ni NPU.
- GPU consumer: el resultado de 27,6 s por imagen a 1024×1024 en una iGPU Arc B370 indica que es ejecutable en iGPU consumer Intel, aunque no se han documentado pruebas en GPUs dedicadas de otras marcas ni en GPU NVIDIA (el formato OpenVINO no apunta a ellas).
- Opciones de despliegue: `openvino-genai >= 2026.5.1` con `ov_genai.Text2ImagePipeline`, dispositivos "GPU" o "CPU". La exportación se puede reproducir con `openvino==2026.5.1`, `optimum-intel==2.4.1`, `nncf>=3.5.0`, `diffusers==0.42.0`, `transformers==5.15.1`.
- Latencia: 27,6 s por imagen 1024×1024/8 steps en fp16 con Arc B370; 39 s de inicialización de GPU (carga + compilación).
- Throughput: no disponible (solo se aporta tiempo por imagen).
- Limitaciones de hardware: OpenVINO NPU no está probado; el autor indica que el plugin NPU requiere formas estáticas y este repositorio usa IR de forma dinámica.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información disponible más allá del propio modelo base. La model card solo referencia Z-Image-Turbo de Tongyi-MAI como origen (con versiones int8/int4 en el mismo repositorio de conversión). No se dispone de comparativas con Flux, SDXL u otros modelos de la misma categoría en la documentación facilitada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Z-Image-Turbo fp16 OV (este repo) | 6,15B + Qwen3-4B | No disponible | Apache-2.0 | OpenVINO IR (fp16/int8/int4) |
| Z-Image-Turbo original (Tongyi-MAI) | 6,15B + Qwen3-4B | No disponible | Apache-2.0 | Diffusers (fuente de la conversión) |
| Otras alternativas (Flux, SDXL) | No disponible en esta información | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Conversión no oficial y no respaldada por Tongyi-MAI ni Alibaba; el autor advierte de que el repositorio se eliminará si los autores originales lo solicitan.
- Modificaciones limitadas a la conversión de formato (diffusers a OpenVINO IR fp16), sin reentrenamiento; cualquier sesgo o defecto del modelo base se mantiene.
- El plugin OpenVINO NPU no se ha probado y no es compatible con IR de forma dinámica como el de este repositorio.
- El rendimiento medido procede de un único hardware (Intel Arc B370, 32 GB de RAM); la velocidad variará según hardware y drivers, y la CPU no ha sido evaluada.
- La reproducción del modelo en equipos con 32 GB de RAM exige exportar por componentes (el texto indica que los pesos fuente estaban en fp32), lo cual es una limitación práctica del proceso.
- No se especifican sesgos, tasas de alucinación para texto renderizado en imagen, ni límites de resolución máximos verificados más allá de la recomendación de 1024×1024 y múltiplos de 16.
- Restricciones de licencia: Apache-2.0 heredada del modelo base, con las obligaciones habituales de atribución y aviso de cambios derivados de la conversión.
- No se ha validado la calidad visual comparativa entre fp16, int8 e int4 en la información disponible; la elección de precisión debería evaluarse empíricamente antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kascade/z-image-turbo-fp16-ov
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Licencia (referenciada en el repositorio): LICENSE del repositorio
- Repositorio y scripts de conversión: directorio `scripts/` del repositorio (no se facilita URL adicional)
- Ejemplos visuales: directorio `assets/` del repositorio (no se facilita URL adicional)
