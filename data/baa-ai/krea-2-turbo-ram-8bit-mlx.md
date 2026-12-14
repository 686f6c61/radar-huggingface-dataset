# baa-ai/Krea-2-Turbo-RAM-8bit-MLX

## Resumen

Krea-2-Turbo-RAM-8bit-MLX es una compilación cuantizada en formato MLX del modelo de difusión texto-a-imagen krea/Krea-2-Turbo, producida por baa.ai mediante su pipeline RAM (Random Access Memory allocation). El modelo está diseñado para ejecutarse de forma nativa en Apple Silicon a través de la librería mflux, sin PyTorch ni fallback a MPS. La cuantización aplicada es uniforme de 8 bits sobre el transformer (256 capas lineales, group size 64, cuantización afín), reduciendo el transformer de 25,64 GB en bf16 a 13,92 GB (factor 1,84x), mientras que el codificador de texto Qwen3-VL y el VAE se mantienen deliberadamente en bf16 y precisión completa respectivamente.

El modelo es relevante porque demuestra que es posible reducir a la mitad el peso del transformer de un modelo de difusión moderno con una pérdida perceptual medida (LPIPS 0,063 frente a la referencia bf16, PSNR 29,2 dB), manteniendo el rendimiento de condicionamiento del prompt gracias a no cuantizar el text encoder. Al ser un modelo destilado en timesteps (Turbo), requiere únicamente 8 pasos de inferencia con guidance 1,0, lo que lo hace práctico para equipos Apple Silicon con 32 GB o más de memoria unificada. El repositorio completo ocupa 22,48 GB, incluyendo el text encoder bf16 y el VAE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (Krea 2 Turbo, timestep-distilled) |
| Parametros totales | no disponible (recuento sin verificar; no inferir tamano de pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no de lenguaje) |
| Tipos de cuantizacion | 8-bit uniforme, cuantizacion afin, group size 64 |
| Idiomas soportados | en |
| Licencia | krea-2-community-license (Krea 2 Community License Agreement) |
| Formato de pesos | MLX safetensors (formato mflux Krea 2) |
| Tamano del transformer | 13,92 GB (desde 25,64 GB bf16) |
| Tamano total del repo | 22,48 GB (incluye text encoder bf16 + VAE) |
| Bits promedio | 8,00 (distribucion: 8-bit x 256) |
| Modelo base | krea/Krea-2-Turbo |
| Libreria | mlx (mflux >= 0.18, < 0.19) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo subyacente es un diffusion transformer destilado en timesteps (Turbo), lo que permite generar imágenes en 8 pasos con guidance 1,0. Este checkpoint no ha sido reentrenado ni ajustado: es una cuantización post-entrenamiento de los pesos del transformer de krea/Krea-2-Turbo. La cuantización se realizó con el pipeline RAM de baa.ai, que sondeó las 256 capas lineales del transformer a 2, 3, 4, 5, 6 y 8 bits, midió el SQNR por tensor y resolvió una asignación tipo mochila contra un presupuesto de tamaño. En esta compilación de "techo de calidad", la puerta de saturación del asignador rechazó toda mejora por encima de 8 bits (la sonda no midió ganancia adicional de SQNR), por lo que la asignación óptima convergió a 8 bits uniformes.

El codificador de texto Qwen3-VL se mantiene deliberadamente en bf16 porque cuantizarlo degrada de forma medible el condicionamiento del prompt, y el VAE también se deja a precisión completa. La sonda de sensibilidad se midió solo sobre pesos (SQNR por tensor y por anchura de bits), ya que un diffusion transformer no tiene ruta forward de `mlx_lm` para la sonda de activaciones habitual de RAM. El checkpoint requiere el cargador incluido `load_krea2_ram.py` junto con `ram_bits.json`, porque el predicado propio de mflux no reproduciría la mezcla de transformer 8-bit con text encoder y VAE en precisión completa; el cargador lanza un error en lugar de cargar silenciosamente mal los pesos.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024x1024 en 8 pasos de inferencia con guidance 1,0.
- Condicionamiento de prompt de alta fidelidad gracias al text encoder Qwen3-VL en bf16.
- Ejecución nativa en Apple Silicon mediante mflux, sin PyTorch ni fallback a MPS.
- Interfaz CLI y API Python (`load_ram_krea2` y `model.generate_image`).
- Control de semilla determinista (`seed`) para reproducibilidad.
- Control de dimensiones de salida (`width`, `height`) y número de pasos.
- Soporte de prompts en inglés (único idioma declarado).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio: es un modelo puramente generativo de imagen.

## Casos de uso

- Generación de ilustraciones y conceptos en estaciones de trabajo Apple Silicon: el modelo produce imágenes 1024x1024 en 8 pasos con un transformer de 13,92 GB, lo que permite ejecutarlo localmente en Macs con 32 GB o más de memoria unificada sin depender de servicios en la nube.
- Prototipado rápido de prompts en diseño gráfico: la API Python (`generate_image` con `seed`, `num_inference_steps` y `guidance`) permite iterar sobre variaciones de un mismo prompt manteniendo la semilla fija para comparar cambios de redacción.
- Generación de material visual para marketing y redes sociales: el modelo Turbo con 8 pasos y guidance 1,0 reduce el coste de inferencia por imagen, adecuado para lotes de assets en formato cuadrado 1024x1024.
- Integración en pipelines creativos locales con mflux: al ser un formato MLX nativo, se puede encadenar con otras herramientas del ecosistema mflux en flujos de post-procesado o upscaling sin salir del entorno Apple Silicon.
- Evaluación de técnicas de cuantización en modelos de difusión: el repositorio incluye métricas LPIPS, PSNR y CLIP frente a la referencia bf16 y frente a recetas mixtas manuales, útil para investigadores que comparan políticas de asignación de bits.
- Generación de imágenes de referencia para datasets sintéticos: con semillas controladas y el mismo prompt se pueden producir conjuntos reproducibles de imágenes para entrenamiento o validación de otros modelos.
- Despliegue en entornos con restricciones de memoria: el transformer de 13,92 GB (frente a 25,64 GB en bf16) permite cargar el modelo en equipos donde la versión bf16 no cabría junto con el text encoder y el VAE.

## Benchmarks y rendimiento

Mediciones del autor sobre 10 prompts, semillas emparejadas, 1024x1024, 8 pasos, guidance 1,0, en un M2 Ultra. Todas las variantes cuantizan las mismas 256 capas lineales del transformer y solo difieren en la asignación de bits. LPIPS es distancia perceptual frente a la referencia bf16 (menor es mejor).

| Build | Transformer | LPIPS ↓ | PSNR ↑ | CLIP ↑ | s/imagen |
|---|---|---|---|---|---|
| Uniform 4-bit | 7,67 GB | 0,2423 | 19,2 | 34,50 | 56 s |
| RAM 9 GB (familia) | 9,19 GB | 0,2076 | 20,6 | 34,41 | 58 s |
| Mixto 4/8 ajustado a mano* | 9,84 GB | 0,2102 | 20,3 | 34,42 | 57 s |
| RAM 11,4 GB | 11,44 GB | 0,1319 | 24,4 | 34,44 | 59 s |
| RAM 8bit (esta familia) | 13,92 GB | 0,0630 | 29,2 | 34,22 | 59 s |
| bf16 (referencia) | 25,64 GB | ref | ref | 34,35 | 56 s |

*Reimplementación propia de la receta comunitaria mixta 4/8 (8-bit en `down_proj` y primeras/últimas 2 atenciones, 4-bit en el resto, text-fusion en bf16), no el checkpoint de ese autor.

Notas del autor sobre la lectura de estas cifras:
- A 9 GB, RAM iguala a la receta ajustada a mano siendo 0,65 GB más pequeño; gana en 7 de 10 prompts, pero un t-test emparejado da p = 0,89, por lo que la diferencia no es estadísticamente significativa con n = 10. La afirmación honesta es "igual calidad, menos bytes".
- En presupuestos agresivos RAM pierde: una compilación RAM de 7,4 GB obtuvo LPIPS 0,301 frente a 0,242 del uniforme 4-bit a 7,7 GB (uniforme ganó 10/10 prompts, p = 0,001). No usar RAM por debajo de ~9 GB para este modelo.
- El 8-bit no es gratuito: LPIPS 0,063 y PSNR 29,2 dB frente a bf16, así que no es perceptualmente sin pérdida.
- CLIP es plano en todas las variantes (34,2–34,9, dentro del ruido): la cuantización cambia qué imagen se obtiene más que si coincide con el prompt.
- La cuantización compra memoria, no velocidad: todas las variantes corrieron en 56–60 s/imagen, y bf16 fue la más rápida (55,7 s). La generación está limitada por la atención, cuya aritmética no se cuantiza.

## Requisitos de hardware

- Memoria unificada: 32 GB o más recomendados en Mac Apple Silicon (M1 o posterior).
- VRAM/almacenamiento del transformer: 13,92 GB en 8-bit; el repositorio completo ocupa 22,48 GB (incluye text encoder bf16 + VAE).
- GPU recomendadas: Apple Silicon M1 o posterior; las mediciones del autor se realizaron en un M2 Ultra.
- No cabe en GPU consumer NVIDIA con el cargador mflux (formato MLX exclusivo de Apple Silicon); para NVIDIA habría que usar el modelo base krea/Krea-2-Turbo en su formato original.
- Opciones de despliegue: mflux >= 0.18, < 0.19 con el cargador incluido `load_krea2_ram.py` y `ram_bits.json`; no usar el predicado estándar de mflux porque no reproduce la mezcla de precisión.
- Latencia y throughput estimados: 59 s/imagen a 1024x1024, 8 pasos y guidance 1,0 en M2 Ultra (56–60 s en todas las variantes medidas).
- Requisito de software: `pip install "mflux>=0.18,<0.19"`; versiones anteriores no tienen soporte de Krea 2.

## Comparativa con modelos similares

| Modelo | Tipo | Transformer | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea-2-Turbo-RAM-8bit-MLX (este) | MLX 8-bit | 13,92 GB | no disponible | LPIPS 0,063 vs bf16; 59 s/img en M2 Ultra | krea-2-community-license | Hugging Face (baa-ai) |
| krea/Krea-2-Turbo (bf16) | MLX/bf16 | 25,64 GB | no disponible | Referencia; 56 s/img en M2 Ultra | krea-2-community-license | Hugging Face (krea) |
| RAM 9 GB (misma familia) | MLX mixto | 9,19 GB | no disponible | LPIPS 0,2076; 58 s/img | krea-2-community-license | Hugging Face (baa-ai) |
| Uniform 4-bit | MLX 4-bit | 7,67 GB | no disponible | LPIPS 0,2423; 56 s/img | krea-2-community-license | no disponible como checkpoint publicado |
| Mixto 4/8 ajustado a mano | MLX mixto | 9,84 GB | no disponible | LPIPS 0,2102; 57 s/img | krea-2-community-license | no disponible como checkpoint publicado |

## Limitaciones y advertencias

- El 8-bit no es perceptualmente sin pérdida: LPIPS 0,063 y PSNR 29,2 dB frente a bf16.
- No usar compilaciones RAM por debajo de ~9 GB para este modelo: a 7,4 GB RAM pierde claramente frente a uniforme 4-bit (p = 0,001).
- La cuantización no acelera la generación: todas las variantes tardan 56–60 s/imagen, y bf16 es la más rápida.
- El modelo es timestep-distilled: usar exactamente 8 pasos y guidance 1,0; más pasos no mejoran el resultado.
- Requiere el cargador incluido `load_krea2_ram.py` y `ram_bits.json`; el predicado estándar de mflux no reproduce la mezcla de precisión y puede fallar o cargar mal los pesos.
- Solo admite prompts en inglés (idioma declarado: en).
- Licencia Krea 2 Community License Agreement: es una versión modificada del modelo Krea (solo cuantización post-entrenamiento), no es un producto oficial de Krea ni está respaldado por Krea; revisar los términos de uso comercial en https://krea.ai/krea-2-licensing antes de usarlo en producción.
- Formato MLX exclusivo de Apple Silicon: no ejecutable en GPU NVIDIA/AMD con mflux.
- Riesgo de alucinación visual y sesgos propios del modelo base Krea-2-Turbo: no se han publicado análisis específicos de sesgos para esta compilación.
- La sonda de sensibilidad se midió solo sobre pesos (no sobre activaciones); un control uniforme 5-bit a bytes equivalentes está pendiente según el autor.
- Recuento de parámetros sin verificar en Hugging Face: no inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/baa-ai/Krea-2-Turbo-RAM-8bit-MLX
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- mflux: https://github.com/filipstrand/mflux
- baa.ai: https://baa.ai
