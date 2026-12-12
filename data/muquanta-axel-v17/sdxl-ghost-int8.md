# muquanta-axel-v17/SDXL-Ghost-INT8

## Resumen

SDXL-Ghost-INT8 es una variante cuantizada de Stable Diffusion XL base 1.0, publicada por el usuario muquanta-axel-v17. Se trata de un experimento de compresión de pesos en el que todas las capas lineales y convolucionales del modelo original se almacenan como enteros de 8 bits (INT8) y se reconstruyen a coma flotante en cada pasada de inferencia. El pipeline subyacente es text-to-image y se distribuye en formato diffusers/safetensors, con un tamano de repositorio de 7,4 GB.

El modelo no introduce cambios en la arquitectura de SDXL: mantiene el U-Net, el VAE y los dos text encoders del modelo base, pero sustituye el almacenamiento de pesos por una codificación en dos etapas (una aproximación mediante codebook ternario y una codificación INT8 asimétrica posterior). El objetivo declarado es reducir el uso de VRAM durante la inferencia a costa de velocidad, manteniendo una fidelidad perceptiva razonable frente al modelo en FP16.

Es relevante como referencia técnica para quienes estudian cuantización post-entrenamiento en modelos de difusión, aunque el propio autor lo describe como un experimento antiguo (construido en diciembre de 2025, evaluado en mayo de 2026) y redirige su trabajo actual hacia la inferencia puramente entera en modelos de lenguaje. No se dispone de datos de idiomas soportados ni de un pipeline de uso general validado más allá del informe de benchmarks incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL base 1.0 (U-Net + VAE + dos text encoders), pesos almacenados en INT8 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | INT8 asimétrico por tensor (uint8) con escala y zero point; almacenamiento de pesos, inferencia en coma flotante |
| Idiomas soportados | no disponibles |
| Licencia | openrail++ |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

La arquitectura es la de SDXL base 1.0 sin modificaciones estructurales: un U-Net con bloques de atención, un VAE y dos text encoders. Lo que cambia es el almacenamiento de pesos. En una primera etapa, cada tensor de pesos se trata como una matriz 2D y se procesa columna a columna: se aíslan los valores atípicos (los que superan 500 veces la mediana en magnitud), se normaliza la columna y se ajusta un codebook de 7 coeficientes que genera hasta 2.187 niveles posibles en el espacio ternario {-1, 0, 1}^7. El ajuste se realiza con hasta 25 rondas de optimización alterna, con mínimos cuadrados en float64 y refinamiento mediante mínimos cuadrados reponderados iterativamente con pesos de Huber cuando el residual máximo supera 2,5 veces la mediana. El procedimiento es determinista y se ejecuta en CPU con 16 hilos.

En una segunda etapa, los pesos aproximados se codifican con INT8 asimétrico por tensor usando el mínimo y el máximo del tensor, con escala `(max − min) / 255` y zero point `−min / scale`. En total se convierten 1.131 capas lineales y convolucionales (794 del U-Net, 72 del VAE, 72 del text encoder 1 y 193 del text encoder 2); los pesos de normalización, los sesgos y los embeddings se mantienen en el modelo original. En inferencia, el script `solvay_protocol.py` reconstruye el peso en float64 en cada forward pass, lo convierte al tipo de activación y llama a las operaciones estándar de PyTorch. El VAE se ejecuta en float32. No se documenta entrenamiento adicional ni ajuste fino: es una transformación post-entrenamiento de los pesos del modelo base.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el pipeline de SDXL.
- Composición de escenas con relaciones espaciales, negación y conteo, según el informe de benchmarks del autor.
- Manejo de prompts adversariales y configuraciones extremas: el informe reporta 15/15 en prompts imposibles v1, 21/22 en v2, 34/34 en razonamiento composicional y 40/40 en estrés semántico, sin fallos de pipeline (imagen válida, sin excepciones ni NaN).
- Interpolación de prompts y trayectorias latentes paso a paso (secciones H y H2 del informe).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-step ni capacidades multimodales de entrada.
- No se documentan capacidades multilingües específicas; los idiomas soportados figuran como no disponibles.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Investigación en cuantización post-entrenamiento: el modelo sirve como caso de estudio reproducible para medir el impacto de una codificación ternaria más INT8 en un modelo de difusión, gracias al informe de 103 páginas con ablaciones y análisis de sensibilidad por capa.
- Despliegue con restricciones de VRAM: la reducción de aproximadamente 3.220 MB de VRAM frente a FP16 en una GPU L4 lo hace adecuado para entornos donde la memoria es el cuello de botella y la latencia no es crítica.
- Generación de imágenes por lotes en servidores modestos: al caber en GPUs de gama media con menos memoria, puede usarse para producir borradores o variaciones que luego se refinan con el modelo FP16.
- Evaluación comparativa de fidelidad: útil para equipos que quieran medir SSIM y CLIP score frente a SDXL FP16 en sus propios prompts antes de adoptar una estrategia de cuantización.
- Docencia y demostraciones: permite ilustrar en un taller cómo se reconstruyen pesos cuantizados en cada forward pass y qué coste tiene en velocidad.
- Pruebas de robustez de pipelines: los conjuntos de prompts adversariales y configuraciones extremas del informe pueden reutilizarse para validar sistemas de generación de imágenes ante entradas anómalas.
- Referencia para el trabajo posterior del autor: el propio autor lo mantiene como experimento previo y enlaza sus modelos Mistral cuantizados, por lo que puede servir para comparar enfoques de cuantización entre difusión y lenguaje.

## Benchmarks y rendimiento

Los datos provienen del informe `V17_FullBenchmarkReport.pdf` incluido en el repositorio (mayo de 2026), que compara Ghost INT8 con SDXL base FP16. No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo text-to-image.

| Benchmark | Que evalua | Resultado |
|---|---|---|
| A. Impossible prompts v1 | 15 prompts adversariales (desbordamiento de tokens, unicode, vacío, contradictorio) | 15/15 sin fallo en ambos modelos |
| B. Impossible prompts v2 | 22 configuraciones extremas (CFG hasta 50, 1 paso, resoluciones impares, prompts vacíos) | 21/22 en ambos modelos; el fallo compartido es una resolución no múltiplo de 8 |
| C. Validación estadística | 100 PartiPrompts, CLIP score | mediana 33,46 frente a 33,39 |
| D. Razonamiento composicional | 34 prompts: negación, conteo, relaciones espaciales | 34/34 sin fallo en ambos modelos |
| E. Estrés semántico | 40 prompts abstractos o poco restringidos | 40/40 sin fallo en ambos modelos |
| F. Fidelidad perceptiva | SSIM, 8 prompts × 5 semillas | 0,820 frente a FP16 con la misma semilla |
| I. Análisis de atípicos | distribución de pesos atípicos por componente | 0,30 % a 1,05 % de los pesos, mayoritariamente en capas de normalización |
| J. Ablación | eliminación progresiva de pesos atípicos, 5 prompts | SSIM cae de 0,78 a 0,19 entre el 10 % y el 25 % eliminado |
| K. Sensibilidad por capa | 30 capas principales por densidad de atípicos e impacto | las capas de normalización de `up_blocks.0` son las más sensibles |
| L. Rendimiento | tiempo, VRAM y uso de GPU en una L4 | entre 2,3 y 2,5 veces más lento; aproximadamente 3.220 MB menos de VRAM |

Nota: "sin fallo" significa que el pipeline produjo una imagen válida (sin excepción, NaN, imagen negra, blanca o plana), no que la adherencia al prompt sea correcta.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3.220 MB menos que SDXL base FP16 en una GPU L4, según el informe. No se especifica la VRAM absoluta total.
- GPU recomendadas: el informe usa una NVIDIA L4; no se documentan otras GPU probadas.
- GPU de consumo: no se confirma compatibilidad con GPU consumer concretas; el tamaño del repositorio (7,4 GB) y la reconstrucción de pesos en float64 en cada forward pass sugieren requisitos de memoria superiores a los de un modelo INT8 convencional.
- Despliegue: el autor proporciona `solvay_protocol.py` para reemplazar capas en PyTorch; se usa con la librería diffusers. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: entre 2,3 y 2,5 veces más lento que FP16 según el informe; no se publican cifras absolutas de latencia ni de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-Ghost-INT8 | no disponible | no aplica | SSIM 0,820 frente a FP16; 2,3-2,5× más lento; ~3.220 MB menos de VRAM (L4) | openrail++ | Hugging Face, diffusers |
| stabilityai/stable-diffusion-xl-base-1.0 (FP16) | no disponible | no aplica | referencia del informe; CLIP score mediano 33,39 | openrail++ | Hugging Face, diffusers |
| Otras variantes cuantizadas de SDXL | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas cuantizadas concretas de la misma categoría; la única comparación documentada es contra el modelo base en FP16.

## Limitaciones y advertencias

- La inferencia no es entera: los pesos se reconstruyen en float64 en cada forward pass, por lo que el ahorro es de almacenamiento y VRAM, no de cómputo; el modelo es entre 2,3 y 2,5 veces más lento que FP16.
- La cuantización acumula el error de dos etapas (codebook ternario más INT8), según advierte el propio autor.
- La ablación muestra una degradación fuerte de la fidelidad al eliminar pesos atípicos: el SSIM cae de 0,78 a 0,19 entre el 10 % y el 25 % eliminado.
- El informe de benchmarks muestra la antigua línea de licencia CC BY-NC-ND; el autor aclara que prevalece la licencia openrail++ del repositorio, pero conviene verificar las condiciones de uso comercial de openrail++ antes de un despliegue en producción.
- Los resultados "sin fallo" no evalúan la adherencia al prompt, solo la validez técnica de la imagen.
- No hay datos de sesgos, alucinación visual ni comportamiento multilingüe documentados.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y está descrito por el autor como un experimento antiguo conservado como referencia; no debe tratarse como un artefacto mantenido.
- No se documentan idiomas soportados ni limitaciones específicas de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muquanta-axel-v17/SDXL-Ghost-INT8
- Informe de benchmarks (PDF): https://huggingface.co/muquanta-axel-v17/SDXL-Ghost-INT8/resolve/main/V17_FullBenchmarkReport.pdf
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Trabajo posterior del autor (Mistral-7B-v0.1-entier-W4): https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4
- Trabajo posterior del autor (Mistral-Small-24B-Base-entier-W4): https://huggingface.co/muquanta-axel-v17/Mistral-Small-24B-Base-entier-W4
