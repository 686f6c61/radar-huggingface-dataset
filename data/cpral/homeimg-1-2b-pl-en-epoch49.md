# cpral/HomeIMG-1.2B-PL-EN-epoch49

## Resumen

HomeIMG-1.2B-PL-EN-epoch49 es un generador de imágenes texto-a-imagen bilingüe (polaco e inglés) desarrollado por el usuario cpral, entrenado desde cero en hardware doméstico (8 tarjetas RTX 3090 Ti). Se trata de un denoiser basado en Diffusion Transformer (DiT) de 1,24B parámetros, condicionado por un codificador congelado denominado Poziomka-Baza y un refiner entrenable de 72,1M parámetros. El modelo emplea flow matching (rectified flow) como objetivo de entrenamiento y soporta generación nativa en tres resoluciones: 256, 512 y 1024 píxeles.

La relevancia de este lanzamiento radica en que es la primera versión de HomeIMG entrenada simultáneamente en varias resoluciones, con un desplazamiento del schedule de ruido ajustado por resolución. Esto resuelve un problema observado en la versión intermedia (epoch47.75): el entrenamiento exclusivo a 1024 px hacía que el modelo olvidara las resoluciones menores y degradara la fase de alto ruido, provocando duplicación de objetos en la composición de la escena.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y soporte para la librería diffusers mediante un pipeline personalizado (AuroraIMG2Pipeline). Su tamaño de repositorio es de 9,9 GB y está pensado tanto para investigación como para despliegue en aplicaciones móviles (existe una build para Android).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching; denoiser condicionado por codificador congelado Poziomka-Baza + refiner entrenable |
| Parámetros totales | 1.246.802.432 (denoiser 1,24B + refiner 72,1M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); 4096 tokens por imagen a 1024 px según la model card |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer que actúa como denoiser, condicionado por un codificador de texto congelado (Poziomka-Baza-2026-09-05) a través de un refiner entrenable de 72,1M parámetros. El objetivo de entrenamiento es rectified flow con la formulación `z_t = (1−t)·x + t·ε`, predicción de `ε − x` y pérdida MSE, con `t` muestreado de una distribución logit-normal(0, 1) y desplazado según la resolución. El 10% de los prompts se sustituyen por un prompt vacío (classifier-free guidance). Las posiciones se codifican con RoPE en estilo RPE-2D (campo de 64 posiciones), con subconjuntos aleatorios de posiciones en 256 y 512 px y rejilla completa en 1024 px.

El entrenamiento se realizó en tres etapas partiendo de los pesos EMA de epoch47.5: (1) 0,25 épocas a 1024 px sin desplazamiento de schedule, que mejoró el detalle pero degradó la fase de alto ruido y hizo olvidar 256–512 px; (2) una corrección de 0,03 épocas a 1024 px con t-shift 4; y (3) 1,22 épocas con resoluciones mixtas en proporción de tokens 3:2:1 (256:512:1024 px), con t-shift `s = resolución / 341,33` (0,75 / 1,5 / 3). Los datos provienen de LucasFang/FLUX-Reason-6M (JPEG originales a 1024 px), con el 50% de los captions en polaco (cpral/FLUX-Reason-6M-captions-pl). El optimizador combina MuLoCo (réplicas promediadas cada 64 pasos), Muon (CMuon, lr 3e-3, momentum en bf16) y AdamW para el resto. El hardware fueron 8× RTX 3090 Ti en bf16 con límite de potencia de 320–400 W; la etapa 3 requirió unas 20 horas a 100–160 imágenes/s.

## Capacidades

- Generación de imágenes texto-a-imagen en tres resoluciones nativas: 256, 512 y 1024 px, con selección automática del t-shift por parte del pipeline.
- Soporte bilingüe real de prompts en polaco e inglés, con entrenamiento mixto al 50% en ambos idiomas.
- Generación de escenas con detalle fino a 1024 px y composición coherente a 256 y 512 px.
- Integración con diffusers mediante el pipeline personalizado AuroraIMG2Pipeline.
- Despliegue en Android mediante la aplicación Nightmare Mobile para HomeIMG.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning (no aplica a un modelo de imagen).
- No se documenta soporte de visión, audio ni modo thinking (no aplica).

## Casos de uso

- Generación de ilustraciones para aplicaciones móviles: el modelo cabe en el ecosistema Android a través de Nightmare Mobile, lo que permite generar imágenes en el dispositivo o en servidor con prompts en polaco e inglés.
- Creación de contenido bilingüe para mercados de Europa Central: útil para equipos que redactan prompts indistintamente en polaco e inglés y necesitan coherencia visual entre ambos idiomas.
- Prototipado rápido de conceptos visuales a baja resolución: la generación nativa a 256 px permite iterar sobre composiciones con bajo coste computacional antes de escalar a 1024 px.
- Generación de material para investigación en modelos de difusión: al estar entrenado desde cero con recetas documentadas (MuLoCo, Muon, rectified flow, RPE-2D), sirve como referencia reproducible para estudiar entrenamiento multi-resolución.
- Pruebas de pipelines de difusión personalizados: la disponibilidad del código de entrenamiento (repositorio trenowanie_generatora_obrazkow) permite reproducir y modificar la receta.
- Generación de imágenes de dominio estético a partir de datasets tipo FLUX-Reason: adecuado para experimentos de estética y razonamiento visual con captions descriptivos.
- Evaluación comparativa de schedules de ruido: el modelo documenta explícitamente el efecto del t-shift por resolución, lo que lo hace útil para estudiar la fase de alto ruido en DiT.

## Benchmarks y rendimiento

La model card proporciona métricas de validación (EMA val/loss, velocity MSE sobre imágenes reservadas de FLUX-Reason), no benchmarks estándar de generación de imágenes como FID, CLIP score o FD-DINOv2 (este último explícitamente no medido).

| Métrica | 1024 px | 512 px | 256 px |
|---|---|---|---|
| val/loss (3584 imágenes) | 0,5079 | 0,5589 | 0,6210 |
| t ∈ [0,9, 1) (512 imágenes) | 0,6015 | 0,6938 | 0,7643 |

Desglose a 1024 px por shard reservado: aesthetics-part01 0,514; aesthetics-part02 0,501; imaginative 0,664; text 0,352. Comparativas internas: epoch47.5 obtuvo 0,5546 a 512 px (misma ruta de decodificación de validación); epoch46 obtuvo 0,6067 a 256 px (validación con otra ruta de reducción de imagen, comparación aproximada).

No se han publicado resultados de benchmarks estándar (FID, CLIP, FD-DINOv2) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,24B parámetros en bf16 el denoiser ronda los 2,5 GB, más el codificador congelado Poziomka-Baza y el refiner, por lo que se estima un consumo moderado pero no cuantificado en la model card.
- GPU recomendadas: el entrenamiento se realizó en 8× RTX 3090 Ti; para inferencia se espera que quepa en GPUs consumer de gama alta (RTX 3090, 4090) e incluso en configuraciones menores, aunque no se documentan cifras exactas.
- Cabe en GPU consumer: sí, según el hardware de entrenamiento (RTX 3090 Ti) y la existencia de una build Android; no se especifican requisitos mínimos.
- Opciones de despliegue: diffusers con el pipeline AuroraIMG2Pipeline; aplicación Nightmare Mobile para Android; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión en este formato).
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se reportan 100–160 imágenes/s con 7–8 GPUs RTX 3090 Ti.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos de la misma categoría en la información proporcionada. Como referencia estructural, se puede contrastar con otros DiT texto-a-imagen de tamaño similar, pero la model card no incluye datos de rendimiento frente a ellos.

| Modelo | Parámetros | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| HomeIMG-1.2B-PL-EN-epoch49 | 1,24B (denoiser) + 72,1M (refiner) | 256/512/1024 px | Apache 2.0 | Hugging Face, diffusers, Android |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- A 1024 px todavía se produce duplicación de objetos (por ejemplo, un zorro con dos cabezas, dos robots, autobuses triplicados), aunque con menor frecuencia que en la versión intermedia de entrenamiento exclusivo a 1024 px.
- La fase de alto ruido (t > 0,9), que determina la composición de la escena, se degradó durante el entrenamiento a 1024 px y solo se corrigió parcialmente; la model card reconoce que no se recuperó el nivel de epoch47.5.
- El modelo está entrenado únicamente en polaco e inglés; no se garantiza calidad en otros idiomas.
- No se han medido métricas estándar de calidad de imagen (FID, FD-DINOv2), por lo que la evaluación se basa en val/loss y en inspección visual de rejillas.
- Sesgos conocidos: no documentados explícitamente; al entrenarse sobre FLUX-Reason-6M, puede heredar sesgos de ese dataset.
- Riesgo de alucinación visual: no cuantificado; la duplicación de objetos es una forma documentada de error.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Poziomka-Baza y el dataset FLUX-Reason-6M pueden tener sus propias condiciones que conviene verificar.
- El pipeline requiere código personalizado (AuroraIMG2Pipeline), lo que puede complicar la integración en stacks estándar.
- El modelo se distribuye como epoch49 de una serie; versiones anteriores (epoch47.5, epoch47.75, epoch47.78) presentan regresiones documentadas, por lo que se recomienda usar esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch49
- Modelo base (epoch47.5): https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch47.5
- Modelo base (Poziomka-Baza): https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Versión intermedia (epoch47.75): https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch47.75
- Versión de corrección (epoch47.78): https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch47.78
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Dataset original: https://huggingface.co/datasets/LucasFang/FLUX-Reason-6M
- Paper RPE-2D: https://arxiv.org/abs/2503.18719
- Código de entrenamiento: https://github.com/adamo1139/trenowanie_generatora_obrazkow
- Aplicación Android: https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases
