# MeiGen-AI/LiveVAE

## Resumen

LiveVAE es un VAE de video en streaming desarrollado por MeiGen-AI, formado por un encoder y un decoder basados en atención de ventana causal. Se destila a partir de un VAE de video preentrenado y conserva su espacio latente, por lo que sustituye directamente al encoder y decoder originales sin modificar el modelo de difusión asociado. El modelo se distribuye en dos variantes principales: una para el espacio latente de MiniMax-H3 (en BF16 y en FP8 con entrenamiento consciente de cuantización) y otra para el espacio latente de Wan2.2 (TI2V-5B).

La relevancia de LiveVAE reside en su eficiencia: en el espacio latente de MiniMax-H3 y sobre una NVIDIA H100, logra una codificación entre 5,2 y 6,2 veces más rápida que el VAE oficial, una decodificación entre 3,0 y 3,3 veces más rápida con mayor PSNR, y hasta 13,4 veces más velocidad de extremo a extremo con las optimizaciones del repositorio. Además, reduce a la mitad el uso de memoria (4,4 GB frente a 8,8 GB a 480p) y mantiene un estado constante mediante una caché K/V de un solo fotograma, independientemente de la duración del vídeo.

El repositorio ocupa 13,3 GB e incluye los pesos en safetensors BF16 (y FP8 para la variante h3_fp8). El modelo está entrenado a 480p y 720p, pero funciona hasta 2160p sin ajuste fino adicional. La licencia es dual: Apache 2.0 para la variante Wan2.2 y la MiniMax H3 Community License Agreement para las variantes h3 y h3_fp8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de video en streaming con atención de ventana causal (encoder y decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (estado de caché K/V de un fotograma) |
| Tipos de cuantizacion | BF16 y FP8 (esta última con entrenamiento consciente de cuantización en h3_fp8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (wan2.2) y MiniMax H3 Community License Agreement (h3, h3_fp8) |
| Formato de pesos | safetensors (BF16 y FP8) |

## Arquitectura y entrenamiento

LiveVAE es un VAE de video compuesto por un encoder y un decoder construidos sobre atención de ventana causal. El modelo se destila a partir de un VAE de video preentrenado y conserva su espacio latente, de modo que puede sustituir al encoder y decoder originales sin alterar el modelo de difusión. El estado interno se limita a una caché K/V de un solo fotograma, lo que mantiene el consumo de memoria constante con independencia de la longitud del vídeo.

El entrenamiento se realizó a resoluciones de 480p y 720p, aunque el modelo generaliza hasta 2160p sin ajuste fino. La variante h3_fp8 se entrenó con entrenamiento consciente de cuantización para las capas FP8 específicas definidas en su configuración; no es intercambiable con la variante h3 en BF16. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Codificación y decodificación de vídeo en streaming mediante `encode_stream` y `decode_stream`.
- Sustitución directa del encoder y decoder de los modelos de difusión MiniMax-H3 y Wan2.2 (TI2V-5B) sin modificar el modelo generativo.
- Memoria constante gracias a la caché K/V de un fotograma, apta para vídeos de duración arbitraria.
- Funcionamiento hasta 2160p sin ajuste fino, con mayor PSNR que el VAE oficial en todas las resoluciones evaluadas.
- Decodificación independiente del encoder: basta el archivo del decoder para decodificar vídeo generado.
- Latentes ya normalizados con las estadísticas del modelo base, listos para entregar al modelo de difusión.
- No se especifican capacidades de generación de texto, razonamiento, código, tool calling ni multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Sustitución del VAE en pipelines de generación de vídeo con MiniMax-H3: el modelo conserva el espacio latente original, por lo que se puede reemplazar el encoder y decoder oficiales sin tocar el modelo de difusión y obtener una decodificación entre 3,0 y 3,3 veces más rápida.
- Generación de vídeo en streaming de larga duración: la caché K/V de un fotograma mantiene el uso de memoria constante, lo que permite procesar vídeos de duración arbitraria sin crecimiento de memoria.
- Despliegue en entornos con memoria limitada: a 480p consume 4,4 GB frente a los 8,8 GB del VAE oficial, lo que facilita la inferencia en GPU con menos VRAM.
- Producción de vídeo en alta resolución (hasta 2160p): el modelo funciona sin ajuste fino a resoluciones superiores a las de entrenamiento, con mayor PSNR que el VAE oficial.
- Integración en pipelines de difusión con Wan2.2 (TI2V-5B): la variante wan2.2 bajo licencia Apache 2.0 permite su uso comercial en flujos de generación de vídeo con ese modelo.
- Aceleración de cargas de trabajo de codificación de vídeo: con hasta 13,4 veces más velocidad de extremo a extremo usando las optimizaciones del repositorio, resulta adecuado para procesar grandes volúmenes de clips.
- Decodificación ligera en inferencia de solo generación: basta con cargar el archivo del decoder (`parts=("decoder",)`) para decodificar vídeo generado, reduciendo los requisitos de carga.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones sobre una NVIDIA H100 en el espacio latente de MiniMax-H3, comparando LiveVAE con el VAE oficial:

| Metrica | LiveVAE | VAE oficial |
|---|---|---|
| Velocidad de codificacion | 5,2–6,2x mas rapida | referencia |
| Velocidad de decodificacion | 3,0–3,3x mas rapida | referencia |
| Velocidad extremo a extremo (con optimizaciones del repo) | hasta 13,4x mas rapida | referencia |
| Memoria a 480p | 4,4 GB | 8,8 GB |
| Memoria a 2160p | 14,1 GB | no disponible |
| LPIPS a 480p | 0,054 | 0,041 |
| LPIPS a 2160p | 0,034 | 0,029 |
| VBench-2.0 Human Fidelity (texto a video, MiniMax-H3) | 0,784 | 0,830 |
| VBench-2.0 Physics (texto a video, MiniMax-H3) | 0,781 | 0,802 |

En la variante Wan2.2, el PSNR de LiveVAE es entre 0,5 y 1,6 dB inferior al del VAE oficial (entre 1,4 y 2,2 dB en clips de 89 fotogramas). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,4 GB a 480p y 14,1 GB a 2160p en el espacio latente de MiniMax-H3 (frente a 8,8 GB del VAE oficial a 480p).
- GPU recomendadas: NVIDIA H100 para las cifras de rendimiento publicadas; no se especifican otras GPU en la información disponible.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el repositorio oficial de código (https://github.com/MeiGen-AI/LiveVAE) con configuración mediante archivos JSON (`configs/h3.json`, `configs/h3_fp8.json`, `configs/wan2.2.json`) y carga de pesos desde `checkpoints/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras absolutas de latencia o throughput; solo los factores de aceleración relativos al VAE oficial (5,2–6,2x en codificación, 3,0–3,3x en decodificación, hasta 13,4x de extremo a extremo).

## Comparativa con modelos similares

| Modelo | Tipo | Espacio latente | Velocidad | Memoria (480p) | Licencia |
|---|---|---|---|---|---|
| LiveVAE (h3) | VAE de video en streaming | MiniMax-H3 | 5,2–6,2x codificacion, 3,0–3,3x decodificacion | 4,4 GB | MiniMax H3 Community License |
| LiveVAE (wan2.2) | VAE de video en streaming | Wan2.2 (TI2V-5B) | no disponible | no disponible | Apache 2.0 |
| VAE oficial de MiniMax-H3 | VAE de video | MiniMax-H3 | referencia | 8,8 GB | MiniMax H3 Community License |
| VAE oficial de Wan2.2 | VAE de video | Wan2.2 (TI2V-5B) | referencia | no disponible | Apache 2.0 |

No se dispone de datos de otros VAE de video comparables en la información proporcionada.

## Limitaciones y advertencias

- Brecha de calidad perceptiva frente al VAE oficial: el LPIPS de LiveVAE es mayor (0,054 frente a 0,041 a 480p; 0,034 frente a 0,029 a 2160p).
- En la variante Wan2.2, el PSNR es entre 0,5 y 1,6 dB inferior al del VAE oficial (1,4–2,2 dB en clips de 89 fotogramas).
- El detalle fino puede emborronarse: las texturas densas, el texto pequeño, las caras pequeñas y el movimiento rápido son los casos más difíciles.
- En texto a vídeo con MiniMax-H3, VBench-2.0 Human Fidelity (0,784 frente a 0,830) y Physics (0,781 frente a 0,802) quedan por debajo del decoder oficial.
- Restricciones de licencia: las variantes h3 y h3_fp8 están sujetas a la MiniMax H3 Community License Agreement, con restricciones territoriales y de uso; solo wan2.2 es Apache 2.0.
- Las variantes h3 y h3_fp8 no son intercambiables: cada una debe usarse con su propia configuración.
- No se dispone de información sobre sesgos, idiomas ni riesgos de alucinación, al no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/MeiGen-AI/LiveVAE
- Paper: https://arxiv.org/abs/2611.34912
- Codigo: https://github.com/MeiGen-AI/LiveVAE
- Project page: https://livevae.github.io/
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Modelo base Wan2.2-TI2V-5B-Diffusers: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
