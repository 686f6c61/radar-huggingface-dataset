# lucid-dl/jit-base-16

## Resumen

JiT-B/16 es un modelo generativo de imágenes de tipo class-conditional entrenado sobre ImageNet-1K a resolución 256x256, desarrollado originalmente por Tianhong Li y Kaiming He (MIT) y portado a la librería Lucid por lucid-dl. Su propuesta técnica es radical: un Transformer plano que opera directamente sobre parches de píxeles y predice la imagen limpia, sin autoencoder ni tokenizador intermedio, lo que elimina la dependencia de un VAE y simplifica el pipeline de generación.

El modelo tiene 131,1 millones de parámetros y un coste de 25 GFLOPs por paso, con un FID-50K de 3,66 e Inception Score de 275,1 según la Tabla 7 del paper original (evaluado con 50 pasos de Heun y classifier-free guidance 3,0). Se publica bajo licencia MIT en formato safetensors con un tamaño de repositorio de 0,5 GB, lo que permite ejecutarlo en hardware de consumo.

Su relevancia actual radica en que demuestra que un Transformer puro sobre píxeles puede igualar o superar a arquitecturas basadas en difusión latente en ImageNet, abriendo una línea de investigación sobre modelos generativos sin representaciones latentes aprendidas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer plano sobre parches de píxeles (JiT, sin autoencoder ni tokenizador) |
| Parámetros totales | 131,1 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generación de imágenes, no de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors; el repo no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

JiT (Just-in-Time) es un Transformer estándar que recibe parches de píxeles como entrada y predice directamente la imagen limpia en cada paso de denoising. A diferencia de los modelos de difusión latente (que comprimen la imagen con un VAE antes de aplicar el Transformer), JiT opera en el espacio de píxeles sin tokenizador ni autoencoder, lo que reduce la complejidad del pipeline y evita la pérdida de información asociada a la compresión latente.

El checkpoint portado corresponde a los pesos promediados (`model_ema1`) del release original `jit-b-16/checkpoint-last.pth`. La conversión renombró tensores y copió los bytes sin modificar; una pasada forward contra la red oficial con la misma entrada difiere como máximo en 5,0e-6 (CPU, float32). El entrenamiento se realizó sobre ImageNet-1K, pero la model card no detalla el número de tokens, la composición exacta del dataset ni si se empleó RLHF o DPO (no aplica en generación de imágenes).

## Capacidades

- Generación de imágenes class-conditional a 256x256 píxeles condicionada por índice de clase de ImageNet-1K.
- Generación incondicional (el pipeline_tag es `unconditional-image-generation`, aunque el checkpoint está entrenado para condicionamiento por clase).
- Sampler integrado con 50 pasos de Heun y classifier-free guidance 3,0 por defecto, con tiempos en el intervalo (0,1, 1).
- Salida en rango aproximado [-1, 1] con forma (N, 3, 256, 256).
- Ejecución en dispositivo `metal` (Apple Silicon) según el ejemplo de la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de imagen).

## Casos de uso

- Generación de imágenes sintéticas para aumento de datos: el modelo produce muestras class-conditional de ImageNet-1K que pueden usarse para ampliar datasets de entrenamiento de clasificadores, aprovechando su FID de 3,66.
- Investigación en modelos generativos sin VAE: sirve como referencia reproducible para estudiar si los Transformers sobre píxeles pueden sustituir a la difusión latente, con código y pesos abiertos bajo MIT.
- Benchmarking de samplers y schedulers: al ser un modelo pequeño (131,1 M de parámetros, 25 GFLOPs), permite iterar rápidamente sobre estrategias de denoising y comparar FID/IS con coste computacional bajo.
- Prototipado en Apple Silicon: el ejemplo oficial usa `metal`, por lo que es adecuado para desarrollo local en Mac sin GPU dedicada.
- Educación y divulgación: la ausencia de autoencoder y tokenizador simplifica la explicación del pipeline de denoising en cursos y talleres.
- Evaluación de fidelidad de portes: la tolerancia de 5,0e-6 frente a la red oficial lo convierte en un caso de prueba para validar conversiones de pesos entre frameworks.
- Generación condicionada por clase para estudios de sesgo: permite analizar la distribución de imágenes generadas por clase de ImageNet y detectar sesgos del dataset.

## Benchmarks y rendimiento

Datos tomados de la Tabla 7 del paper (arXiv:2511.13720), no medidos de nuevo en este repositorio. Evaluación con 50 pasos de Heun y classifier-free guidance 3,0.

| Métrica | Valor |
|---|---|
| FID-50K (ImageNet 256x256) | 3,66 |
| Inception Score | 275,1 |
| Parámetros | 131,1 M |
| GFLOPs | 25 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 500,96 MB en safetensors; en float32 los 131,1 M de parámetros ocupan aproximadamente 524 MB, más activaciones y buffers del sampler (varios cientos de MB adicionales según el tamaño de batch).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; el ejemplo oficial usa `metal` (Apple Silicon).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y en Mac con Metal.
- Opciones de despliegue: librería `lucid` (la única documentada en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada para establecer una tabla frente a alternativas de la misma categoría (por ejemplo, DiT, SiT u otros modelos de difusión sobre ImageNet 256x256). Los únicos datos disponibles son los del propio JiT-B/16 (FID 3,66, IS 275,1, 131,1 M de parámetros).

## Limitaciones y advertencias

- Modelo entrenado exclusivamente sobre ImageNet-1K a 256x256: no generaliza a otras resoluciones ni a dominios fuera de las 1000 clases de ImageNet.
- Riesgo de reproducir sesgos del dataset ImageNet-1K en las imágenes generadas.
- No es un modelo de texto ni multimodal: no admite prompts en lenguaje natural, solo índices de clase.
- El condicionamiento por clase requiere conocer el índice exacto de ImageNet; no hay interfaz de texto.
- La licencia MIT permite uso comercial, pero el modelo base y el dataset de entrenamiento (ImageNet-1K) tienen sus propias condiciones de uso que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un porte reciente sin validación comunitaria amplia.
- La fidelidad del porte está verificada numéricamente (diferencia máxima de 5,0e-6), pero no se han publicado evaluaciones independientes del checkpoint portado.
- No se documentan cuantizaciones ni optimizaciones de inferencia más allá del ejemplo con `lucid`.

## Enlaces

- Hugging Face: https://huggingface.co/lucid-dl/jit-base-16
- Paper: https://arxiv.org/abs/2511.13720
- Repositorio original (LTH14/JiT): https://github.com/LTH14/JiT
- Librería Lucid: https://github.com/lucid-official/lucid
- Dataset: ImageNet-1K (referenciado en la model card)
