# jediknight813/motus-v1

## Resumen

Motus V1 es un modelo de generación de vídeo a partir de texto (text-to-video) desarrollado por el usuario jediknight813 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo compacto de 220,2 millones de parámetros (420 MB en BF16) entrenado desde cero sobre el conjunto de datos Ami1ne/Bora, con un backbone de Diffusion Transformer con bucles (Looped-DiT) y alineación de representaciones mediante el método RAD_CN_MOD_FLOW sobre latentes congelados del VAE de Wan2.1.

Su principal innovación es arquitectónica: comparte un núcleo recurrente de 8 bloques a lo largo de 2 bucles, lo que le permite operar con 20 capas efectivas utilizando solo 12 bloques únicos de transformer. Esto reduce el número de parámetros un 35 % respecto a un modelo equivalente de 336 M, manteniendo la misma profundidad efectiva. Además, supervisa la semántica del punto medio contra DINOv2-ViT-B/14 mediante un flujo de control con acoplamiento afín condicional.

Es relevante porque demuestra que es posible entrenar modelos de generación de vídeo de calidad razonable con un presupuesto de parámetros muy reducido, lo que facilita su despliegue en hardware de consumo y su experimentación por parte de investigadores y desarrolladores independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Diffusion Transformer (Looped-DiT) con flow matching, dim=1024, 16 cabezas, stem=2 + loop=8×2 + tail=2 (20 capas efectivas, 12 bloques únicos), RoPE 3D, QK-Norm |
| Parametros totales | 220,2 M (420 MB en BF16) |
| Parametros activos | No aplica (no es MoE); el núcleo recurrente de 8 bloques se reutiliza en 2 bucles |
| Longitud de contexto | No disponible (el codificador de texto T5 v1.1 base procesa 32 tokens de prompt) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, sin pickle) |

## Arquitectura y entrenamiento

El modelo emplea un backbone Looped-DiT con dimensión 1024 y 16 cabezas de atención. La estructura consta de 2 capas de stem, un núcleo recurrente de 8 bloques aplicado en 2 bucles y 2 capas de tail, lo que da 20 capas efectivas con solo 12 bloques únicos de parámetros. Utiliza RoPE 3D para codificación posicional y QK-Norm para estabilizar la atención. El espacio latente proviene del VAE congelado de Wan2.1-T2V-1.3B-Diffusers (16 canales, 4 fotogramas latentes por bloque, 1 de solapamiento, lo que produce 37 fotogramas a 256×256 y 8 fps). El codificador de texto es google/t5-v1_1-base con 32 tokens.

El entrenamiento se realizó durante 50.000 pasos con batch global de 32, time_shift=3.0, matmul FP8 por filas y EMA en BF16 con factor 0.9999, sobre 44.174 clips procedentes de 10.926 vídeos del dataset Ami1ne/Bora. La alineación RAD_CN_MOD_FLOW supervisa la semántica del punto medio contra proyecciones 8×8 de DINOv2-ViT-B/14 mediante un ControlFlow de acoplamiento afín de 4 capas. La pérdida de validación final (denoise) fue 0,1741, frente a 0,3314 en el paso 1.000, con val_flow de 0,3847. La inferencia utiliza 8 pasos Euler, CFG de 4,0 y 3 bloques autorregresivos para generar un vídeo de 4,6 segundos.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución de 256×256, 37 fotogramas y 8 fps.
- Generación autorregresiva por bloques (3 bloques latentes) para secuencias de 4,6 segundos.
- Flow matching con muestreo Euler de 8 pasos y guía libre de clasificador (CFG = 4,0).
- Alineación de representaciones semánticas mediante DINOv2 en el punto medio del proceso de difusión.
- Prompts de texto cortos (hasta 32 tokens) procesados con T5 v1.1 base.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento.

## Casos de uso

- Prototipado rápido de vídeo generativo en investigación: el modelo cabe en 420 MB en BF16 y puede ejecutarse en GPUs de consumo, lo que permite experimentar con flow matching y arquitecturas Looped-DiT sin infraestructura de gran escala.
- Generación de clips cortos para redes sociales o previsualizaciones: con 37 fotogramas a 8 fps (4,6 s) y resolución 256×256, es adecuado para borradores o animaciones de baja resolución que luego se escalan o interpolan.
- Estudio de arquitecturas recurrentes en difusión: al compartir 8 bloques en 2 bucles, sirve como banco de pruebas para investigar eficiencia paramétrica en diffusion transformers.
- Educación y divulgación técnica: el repositorio incluye scripts de entrenamiento, dataset y muestreo independientes (motus_dit.py, motus_train.py, motus_run.py), lo que facilita explicar el pipeline completo de un modelo text-to-video desde cero.
- Generación de datos sintéticos de vídeo para aumento de datasets: puede producir clips etiquetados por prompt para entrenar o evaluar otros modelos de visión o vídeo.
- Integración en pipelines de investigación sobre alineación de representaciones: el mecanismo RAD_CN_MOD_FLOW con DINOv2 puede reutilizarse o compararse con otras técnicas de supervisión semántica en difusión.
- Demostraciones interactivas en entornos con recursos limitados: su huella de 420 MB permite desplegarlo en estaciones de trabajo con una única GPU consumer para demos en vivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento y validación internas:

| Metrica | Valor |
|---|---|
| val_loss (denoise) paso 1.000 | 0,3314 |
| val_loss (denoise) paso 50.000 | 0,1741 |
| val_flow paso 50.000 | 0,3847 |
| Pasos de entrenamiento | 50.000 |
| Clips de entrenamiento | 44.174 (10.926 vídeos) |

No se proporcionan comparaciones con MMLU, HumanEval, GSM8K ni métricas estándar de generación de vídeo (FVD, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa 420 MB; sumando el VAE de Wan2.1 congelado, el codificador T5 v1.1 base y los latentes intermedios, se estima un consumo en torno a 2-4 GB de VRAM, aunque no se documenta una cifra oficial.
- GPU recomendadas: no se especifican; por el tamaño del modelo, cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay datos oficiales de compatibilidad.
- Opciones de despliegue: el repositorio incluye un CLI propio (code/motus_run.py) basado en PyTorch, safetensors, transformers, diffusers, imageio e imageio-ffmpeg. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de vídeo).
- Latencia y throughput estimados: no disponibles. La model card indica 8 pasos Euler, CFG 4,0 y 3 bloques autorregresivos para 4,6 s de vídeo, pero no reporta tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Motus V1 | 220,2 M | 37 fotogramas, 256×256, 8 fps, prompt de 32 tokens | Apache 2.0 | Hugging Face (jediknight813/motus-v1) |
| Wan2.1-T2V-1.3B | 1.300 M | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (Wan-AI/Wan2.1-T2V-1.3B-Diffusers); su VAE se usa en Motus V1 |
| Modelo Looped-DiT de referencia (336 M) | 336 M | No disponible | No disponible | Referencia citada en la model card como comparativa de parametros |

La model card compara Motus V1 con un modelo equivalente de 336 M parámetros, señalando una reducción del 35 % en parámetros (220,2 M frente a 336 M) manteniendo 20 capas efectivas. No se ofrecen comparaciones de calidad visual ni métricas frente a Wan2.1 u otros modelos text-to-video.

## Limitaciones y advertencias

- Resolución y duración limitadas: 256×256 y 4,6 segundos (37 fotogramas a 8 fps), insuficiente para producción de vídeo de alta calidad.
- Prompts muy cortos: el codificador T5 v1.1 base procesa solo 32 tokens, lo que restringe la complejidad de las instrucciones textuales.
- Entrenamiento acotado: 50.000 pasos sobre 10.926 vídeos; el dataset es pequeño y puede limitar la diversidad y generalización.
- Riesgo de artefactos y alucinación visual: como todo modelo de difusión entrenado con datos limitados, puede generar contenido incoherente o no fiel al prompt.
- Idiomas no documentados: no se especifica qué idiomas soporta el pipeline de texto; probablemente inglés por el uso de T5 v1.1 base y prompts de ejemplo en inglés.
- Sin benchmarks públicos: no hay métricas estándar de calidad de vídeo (FVD, CLIP score) que permitan evaluar su rendimiento frente a alternativas.
- Licencia Apache 2.0: permite uso comercial, pero el VAE de Wan2.1 y el codificador T5 v1.1 base tienen sus propias licencias que deben verificarse por separado.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente y sin validación comunitaria; conviene tratarlo como experimental.
- No se documentan versiones cuantizadas ni soporte en frameworks de despliegue estándar (vLLM, TGI), lo que limita su integración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jediknight813/motus-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/Ami1ne/Bora
- VAE utilizado: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Codificador de texto: https://huggingface.co/google/t5-v1_1-base
- Modelo de alineación: https://huggingface.co/facebook/dinov2-base (DINOv2-ViT-B/14)
