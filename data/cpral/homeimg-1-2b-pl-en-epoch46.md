# cpral/HomeIMG-1.2B-PL-EN-epoch46

## Resumen

HomeIMG-1.2B-PL-EN-epoch46 es un modelo de generación de imágenes texto-a-imagen bilingüe (polaco e inglés) desarrollado por el usuario cpral y entrenado desde cero en hardware doméstico: 8 tarjetas RTX 3090 Ti. Se trata de un denoiser de arquitectura Diffusion Transformer (DiT) de 1,246 mil millones de parámetros, condicionado por un modelo de lenguaje MoE congelado de 4B (Poziomka-Baza) a través de un refinador entrenable de 72,1M de parámetros.

El modelo cierra el currículum de resolución 64 → 96 → 128 → 256 px. Esta versión (epoch46) continúa el entrenamiento de epoch43 durante 3 épocas adicionales a 256×256 px, introduciendo posiciones RoPE aleatorias en el estilo RPE-2D que permiten generar imágenes coherentes a 384 y 512 px sin haber sido entrenado en esas resoluciones. Alcanza el mejor val/loss registrado en la familia HomeIMG: 0,6067 a 256 px.

Es relevante porque demuestra que es posible entrenar un generador de imágenes bilingüe competitivo con recursos de consumo, y porque su enfoque de generalización de resolución mediante RPE-2D evita el colapso típico de los modelos de difusión cuando se les pide resoluciones fuera de distribución. La licencia Apache 2.0 facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching (rectified flow) y condicionamiento por modelo de lenguaje MoE congelado |
| Parametros totales | 1.246.802.432 (denoiser DiT) + 72,1M (refiner entrenable); el condicionador Poziomka-Baza (4B) está congelado |
| Parametros activos | No aplica al denoiser (no es MoE); el condicionador Poziomka-Baza es un MoE de 4B |
| Longitud de contexto | No disponible (modelo de imagen; sin ventana de contexto textual definida) |
| Tipos de cuantizacion | No disponible (pesos en bf16 según el entrenamiento; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers, pipeline AuroraIMG2Pipeline) |

## Arquitectura y entrenamiento

El modelo es un denoiser DiT de 1,24B parámetros que opera sobre latentes de 256 px y está condicionado por Poziomka-Baza, un modelo de lenguaje MoE polaco-inglés de 4B congelado durante todo el entrenamiento, conectado mediante un refiner entrenable de 72,1M. El objetivo de entrenamiento es rectified flow con `z_t = (1−t)·x + t·ε`, predicción de `ε − x` y pérdida MSE, con t muestreado de una logit-normal(0,1), sin desplazamiento de horario y con un 10% de prompts sustituidos por vacío. No se emplea REPA.

La innovación técnica principal es el uso de posiciones RoPE aleatorias en estilo RPE-2D (Hou et al., 2025) a partir del etapa de 128 px: cada muestra recibe posiciones aleatorias por eje (16 enteros distintos de 0–63, ordenados, con rejilla como producto cartesiano), de modo que el modelo aprende el orden de los tokens en lugar de distancias fijas. Esto le permite generalizar a 384 y 512 px sin entrenamiento en esas resoluciones. Además se emplea micro-acondicionamiento (tamaño original, marco del crop y resolución destino como 8 números en píxeles, con sinusoides tipo SDXL y un MLP pequeño de salida inicializada a cero) sumado al embedding de tiempo. Los datos provienen de QLNI/FLUX-Reason-6M-flux2-latents (5,88 millones de imágenes a 256 px), con captions en un 50% en polaco (cpral/FLUX-Reason-6M-captions-pl). El entrenamiento usó 8× RTX 3090 Ti en bf16 (7 GPUs entrenando, 1 calculando Poziomka), optimizador MuLoCo con 7 réplicas promediadas cada 64 pasos, Muon (CMuon, lr 3e-3, momentum en bf16, Newton-Schulz cada 3 pasos) y AdamW para el resto. Este etapa supuso 3 épocas, 8750 pasos × 2016 = 17,6 millones de muestras, a unas 260 imágenes/s durante aproximadamente 18 horas.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en polaco e inglés.
- Generación a resoluciones de 128, 256, 384 y 512 px, con coherencia notable en 384 y 512 px pese a no haber sido entrenado en esas resoluciones.
- Comprensión de captions detallados (entrenado sobre FLUX-Reason-6M, un dataset de captions ricos en razonamiento).
- Condicionamiento semántico mediante un modelo de lenguaje MoE de 4B, lo que aporta comprensión lingüística bilingüe profunda.
- Soporte de generación con CFG (classifier-free guidance) y muestreo con solver de Euler (50 pasos, CFG 3,0 en los ejemplos publicados).
- Uso de pesos EMA para inferencia.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (no es un modelo de lenguaje).

## Casos de uso

- Generación de ilustraciones bilingües para publicaciones: el modelo acepta prompts en polaco e inglés, lo que permite crear contenido visual para audiencias de ambos idiomas sin traducir previamente las descripciones.
- Prototipado rápido de conceptos visuales a 256 px: con 1,24B parámetros y pesos bf16, puede ejecutarse en GPUs de consumo para iterar sobre ideas antes de pasar a un modelo mayor.
- Generación de imágenes a 512 px sin reentrenamiento: gracias a las posiciones RPE-2D, el pipeline puede producir imágenes de mayor resolución que la de entrenamiento, útil para thumbnails, banners o mockups.
- Investigación en generalización de resolución: sirve como caso de estudio reproducible (código público en GitHub) para estudiar cómo las posiciones RoPE aleatorias afectan a la extrapolación de resolución en modelos de difusión.
- Educación y divulgación: al estar entrenado desde cero en 8 GPUs domésticas y con licencia Apache 2.0, es un ejemplo accesible para explicar arquitecturas DiT, flow matching y entrenamiento distribuido.
- Generación de datasets sintéticos controlados: el modelo puede producir imágenes con un objeto principal y un horizonte definido, útil para aumentar datos en tareas de visión por computador con requisitos de composición simples.
- Aplicaciones móviles: existe una integración publicada en Nightmare Mobile para Android, lo que permite desplegar generación de imágenes en dispositivos móviles.

## Benchmarks y rendimiento

Los únicos datos publicados son de val/loss (velocity MSE sobre 4096 imágenes reservadas, captions en inglés, ruido y t fijos) a 256 px:

| Modelo | val/loss (256 px) |
|---|---|
| HomeIMG-641M-PL-EN-epoch19 | 0,6277 |
| HomeIMG-1.2B-PL-EN-epoch22 | 0,6170 |
| HomeIMG-1.2B-PL-EN-epoch46 (EMA) | 0,6067 |

El autor indica que FD-DINOv2 no fue medido. No se han publicado resultados de benchmarks estándar (FID, CLIP score, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del denoiser (1,24B) en bf16 ocupan aproximadamente 2,5 GB; sumando el condicionador Poziomka-Baza (4B) y el refiner (72,1M), el total en bf16 ronda los 10–11 GB. El tamaño del repositorio es de 9,9 GB.
- GPU recomendadas: RTX 3090 Ti (usada en entrenamiento), RTX 4090, A100 o H100 para mayor throughput. Una GPU de consumo con 12–16 GB de VRAM debería ser suficiente para inferencia en bf16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090, RTX 4080 y GPUs con 12 GB o más, siempre que se cargue el pipeline completo en bf16.
- Opciones de despliegue: diffusers con el pipeline AuroraIMG2Pipeline (requiere custom_code), y la aplicación Nightmare Mobile para Android. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de imagen).
- Latencia y throughput: no se publican datos de latencia de inferencia. En entrenamiento se alcanzaron unas 260 imágenes/s con 8× RTX 3090 Ti, pero no es un dato trasladable a inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| HomeIMG-1.2B-PL-EN-epoch46 | 1,24B (denoiser) + 4B (condicionador congelado) | Entrenado a 256 px; genera hasta 512 px | Apache 2.0 | Hugging Face (diffusers) |
| HomeIMG-1.2B-PL-EN-epoch22 | 1,24B | 256 px | Apache 2.0 | Hugging Face |
| HomeIMG-641M-PL-EN-epoch19 | 641M | 256 px | Apache 2.0 | Hugging Face |
| Stable Diffusion 1.5 | ~860M (UNet) | 512 px | CreativeML OpenRAIL-M | Hugging Face |

La comparación con SD 1.5 es orientativa por tamaño y tarea; no se dispone de benchmarks comunes (FID, CLIP) que permitan una comparación cuantitativa rigurosa. El autor no publica comparaciones con modelos externos.

## Limitaciones y advertencias

- El modelo está entrenado solo en polaco e inglés; otros idiomas no están soportados de forma fiable.
- A 128 px el rendimiento es claramente inferior al de 256 px, con objetos menos legibles, pese a haber sido entrenado previamente en esa resolución.
- A 384 y 512 px se observan repeticiones menores (por ejemplo, dos astronautas a caballo en 384 px o cuatro niños en lugar de dos en 512 px).
- Riesgo de alucinación visual: al ser un modelo generativo, puede producir composiciones incoherentes o elementos no solicitados, especialmente con prompts complejos.
- No se han publicado evaluaciones de sesgos; al entrenarse sobre FLUX-Reason-6M, puede heredar sesgos de representación de ese dataset.
- El modelo requiere código personalizado (custom_code) y el pipeline AuroraIMG2Pipeline, lo que puede complicar su integración en flujos estándar de diffusers.
- No se documentan cuantizaciones oficiales; el uso en bf16 es el único formato validado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El número de descargas (49) y likes (0) es muy bajo, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch46
- Modelo base epoch43: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch43
- Condicionador Poziomka-Baza: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Modelo anterior epoch22: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch22
- Modelo anterior epoch19: https://huggingface.co/cpral/HomeIMG-641M-PL-EN-epoch19
- Dataset de latentes: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Paper RPE-2D: https://arxiv.org/abs/2503.18719
- Código de entrenamiento: https://github.com/adamo1139/trenowanie_generatora_obrazkow
- Aplicación Android Nightmare Mobile: https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases
