# cpral/HomeIMG-1.2B-PL-EN-epoch47

## Resumen

HomeIMG-1.2B-PL-EN-epoch47 es un modelo de difusion texto-a-imagen de 1.246.802.432 parámetros desarrollado por el usuario cpral. Se trata de un diffusion transformer bilingüe polaco-inglés entrenado con rectified flow (flow matching), diseñado para generar imágenes cuadradas en resoluciones que van de 256 a 768 píxeles, con 384×384 como resolución nativa de entrenamiento. El modelo emplea un encoder de texto propio denominado Poziomka, incluido en el repositorio, y codifica las imágenes con un VAE de FLUX.2 durante el entrenamiento en línea.

La relevancia de esta versión es doble: es la primera iteración entrenada sobre píxeles reales en lugar de latentes precalculados, y la primera que incorpora un segundo origen de datos, las imágenes sintéticas Z-Image del conjunto MONET. Esto se traduce en composiciones más limpias a 384 píxeles, aunque con texturas más suaves y menor detalle que la versión anterior, epoch46, que sigue siendo superior en 256 píxeles. El autor califica explícitamente el lanzamiento como experimental y de resultado mixto.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors y con código personalizado para diffusers (pipeline AuroraIMG2Pipeline). Es un proyecto de investigación de autor individual, orientado a experimentación con arquitecturas de difusión bilingües y a despliegue en dispositivos móviles a través de la aplicación Nightmare Mobile.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con flow matching / rectified flow, posiciones RoPE estilo RPE-2D |
| Parámetros totales | 1.246.802.432 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen); captions de longitud variable, sin límite documentado |
| Tipos de cuantización | No disponible como opción formal; el encoder de texto Poziomka usa expertos en int8 y bf16 |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 9,9 GB) |
| Resolución de entrenamiento | 384×384 px (rango útil 384–768, múltiplos de 16) |
| Pasos de inferencia de referencia | 50 pasos Euler, CFG 3,0 |
| VRAM estimada | Aproximadamente 10 GB |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer que sigue el paradigma de rectified flow: se define la interpolación `z_t = (1−t)·x + t·ε`, se entrena con objetivo `ε − x` y pérdida MSE, con `t` muestreado de una logit-normal(0, 1) y sin desplazamiento de horario. Un 10 % de los prompts se sustituyen por vacío durante el entrenamiento (dropout de condicionamiento). Las posiciones se codifican con RoPE en estilo RPE-2D: durante el entrenamiento se usan posiciones aleatorias por eje (24 enteros distintos en el rango 0–63) y en generación se aplican de forma uniforme sobre un campo de 64. Las micro-condiciones siempre describen "imagen completa a la resolución de salida".

El entrenamiento partió de los pesos EMA de HomeIMG-1.2B-PL-EN-epoch46 y consistió en una única época adicional de 5.830 pasos × 2.016 muestras, es decir, 11,75 millones de muestras a 384 píxeles. Los datos se repartieron al 50 % entre FLUX-Reason-6M (JPEG originales de 1024 px reducidos en línea a 384 px con bicúbica antialias) y las miniaturas WEBP de 384 px de MONET `v1.2.0/synthetic/z-image`, con captions de VLM (habitualmente Florence-2) sin la fórmula "The image shows" y traducidos al polaco en la mitad de los casos. Los latentes se calcularon en línea con el encoder de FLUX.2 en cada tarjeta, sin almacenamiento en disco. El optimizador fue MuLoCo (7 réplicas promediadas cada 64 pasos) con Muon (CMuon, lr 3e-3, momentum en bf16) para el denoiser y AdamW para el resto. El cómputo se realizó en 8× RTX 3090 Ti en bf16, con 7 tarjetas entrenando y una dedicada a Poziomka, a un ritmo de 120–129 imágenes por segundo durante unas 27 horas.

## Capacidades

- Generación de imágenes texto-a-imagen en resoluciones cuadradas de 384 a 768 píxeles (múltiplos de 16).
- Comprensión de prompts en polaco e inglés, con captions bilingües durante el entrenamiento.
- Composición de escenas con un objeto principal coherente a 384 píxeles y, según el autor, sorprendentemente estable a 768 píxeles en algunos sujetos (zorro, fresas, farola, robot).
- Renderizado de texto corto en inglés dentro de la imagen, con el ejemplo validado de la palabra "OPEN" a 384 píxeles.
- Generación determinista mediante semilla y `torch.Generator`, con control de pasos de inferencia y escala de guiado (CFG).
- Integración con diffusers mediante pipeline personalizado (`AuroraIMG2Pipeline`) y `trust_remote_code`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de imagen.
- No dispone de modo de pensamiento, visión de entrada ni audio.

## Casos de uso

- Generación de ilustraciones para aplicaciones móviles: el modelo está pensado para ejecutarse en Android a través de Nightmare Mobile, con unos 10 GB de VRAM y resolución nativa de 384 px, lo que permite generar imágenes en dispositivo o en servidores modestos.
- Prototipado rápido de conceptos visuales bilingües: equipos que trabajan en polaco e inglés pueden escribir el mismo prompt en ambos idiomas y comparar resultados, gracias al entrenamiento con captions traducidos al 50 %.
- Generación de imágenes de referencia para documentación técnica o blogs: a 384 px y con 50 pasos Euler y CFG 3,0 se obtienen composiciones limpias de un único sujeto, adecuadas para bocetos y maquetas.
- Investigación en arquitecturas de difusión: el código de entrenamiento publicado (`train_pp.py`, `prepare_images.py`, `prepare_monet.py`) y el uso de RPE-2D con posiciones aleatorias permiten reproducir y extender el experimento con otros conjuntos de datos.
- Pruebas de estrés de resolución: el modelo acepta resoluciones hasta 768 px (el doble de la de entrenamiento) y mantiene la coherencia en ciertos sujetos, lo que sirve para estudiar la extrapolación de resolución en DiT.
- Evaluación comparativa de versiones: al compartir prompts, semilla 0 y configuración de muestreo con epoch46, permite medir el efecto de entrenar sobre píxeles reales frente a latentes precalculados y de añadir datos sintéticos.
- Generación de texto corto en carteles o señales: el modelo produce correctamente palabras inglesas breves como "OPEN" a 384 px, útil para mockups de señalética simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, por tratarse de un modelo texto-a-imagen. El autor proporciona métricas internas de validación:

| Métrica | Inicio del etapa (paso 16) | Fin (paso 5830) |
|---|---|---|
| EMA val/loss en 384 px, FLUX-Reason (4 shards reservados, 4096 imágenes) | 0,597 | 0,582 |
| EMA val/loss en 384 px, Z-Image (archivo `45-0/000005`, 4096 imágenes) | 0,681 | 0,564 |
| EMA val/loss combinado | 0,639 | 0,573 |

Desglose por shards reservados de FLUX-Reason al final del entrenamiento: aesthetics-part01 0,633; aesthetics-part02 0,607; imaginative 0,626; text 0,462. El autor indica que la métrica FD-DINOv2 no fue medida y que el val/loss a 384 px no es comparable con el de 256 px de versiones anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB, según la model card.
- GPU recomendadas: RTX 3090 Ti (usada en el entrenamiento), así como A100, H100 o RTX 4090 por su holgura de memoria; cualquier GPU con 10 GB o más debería ser suficiente.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 10 GB de VRAM (RTX 3080 de 12 GB, RTX 3090, RTX 4070 Ti Super, RTX 4080, RTX 4090). No cabe en tarjetas de 8 GB sin cuantización adicional.
- Opciones de despliegue: diffusers con `DiffusionPipeline.from_pretrained(REPO, custom_pipeline=REPO, trust_remote_code=True)` y `AutoencoderKLFlux2`; la aplicación Nightmare Mobile para Android; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras de inferencia; el entrenamiento alcanzó 120–129 imágenes por segundo en 8× RTX 3090 Ti, dato no extrapolable a generación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la información proporcionada. A continuación se comparan únicamente los parámetros y características documentadas frente a la versión anterior del mismo autor:

| Modelo | Parámetros | Resolución nativa | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| HomeIMG-1.2B-PL-EN-epoch47 | 1.246.802.432 | 384×384 | pl, en | Apache 2.0 | Experimental, resultado mixto |
| HomeIMG-1.2B-PL-EN-epoch46 | No disponible | 256×256 | pl, en | Apache 2.0 | Superior a epoch47 en 256 px según el autor |
| Poziomka-Baza-2026-09-05 | No disponible | No aplica (encoder de texto) | pl, en | No disponible | Modelo base del encoder de texto |

No se identifican en la información disponible otros modelos texto-a-imagen bilingües polaco-inglés de tamaño comparable para una comparación rigurosa.

## Limitaciones y advertencias

- Calidad inferior a epoch46 en 256 píxeles: imágenes borrosas y peor alineación con el prompt; el propio autor recomienda epoch46 para esa resolución.
- Texturas más suaves y menor detalle que epoch46 a 384 píxeles, con aspecto característico de las imágenes sintéticas Z-Image.
- Fallos de composición documentados: fusión de dos zorros en uno, un cuenco dentro de otro cuenco y texto ilegible en lugar de palabras a 512 px; a 768 px se desmoronan las escenas de ciudad y los textos.
- Texto en imagen limitado a palabras cortas en inglés; no se garantiza texto en polaco ni frases largas.
- Riesgo de alucinación visual: el modelo puede generar objetos o textos plausibles pero incorrectos, sin mecanismo de verificación.
- Sesgos no documentados: la model card no analiza sesgos demográficos, culturales ni de representación; los conjuntos FLUX-Reason y MONET pueden introducirlos.
- Idiomas limitados a polaco e inglés; el rendimiento en otros idiomas no está evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se declara experimental y sin garantías de calidad en producción.
- Dependencia de código personalizado: requiere `trust_remote_code=True` y una versión de diffusers con `AutoencoderKLFlux2`, lo que añade riesgo de seguridad y de compatibilidad.
- Proyecto de autor individual con pocas descargas (48) y sin likes: no hay validación independiente ni comunidad de soporte.
- El autor anuncia que Z-Image no se usará en etapas posteriores, por lo que epoch47 es una rama de exploración y no una base estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch47
- Versión anterior (epoch46): https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch46
- Modelo base del encoder de texto: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset FLUX-Reason-6M: https://huggingface.co/datasets/LucasFang/FLUX-Reason-6M
- Captions en polaco de FLUX-Reason-6M: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Dataset MONET: https://huggingface.co/datasets/jasperai/monet
- Captions en polaco de MONET Z-Image: https://huggingface.co/datasets/cpral/MONET-z-image-captions-pl
- Paper RPE-2D: https://arxiv.org/abs/2503.18719
- Código de entrenamiento: https://github.com/adamo1139/trenowanie_generatora_obrazkow
- Aplicación Nightmare Mobile para HomeIMG: https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases
