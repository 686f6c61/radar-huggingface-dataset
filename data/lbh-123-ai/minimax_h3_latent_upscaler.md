# LBH-123-AI/Minimax_h3_latent_Upscaler

## Resumen

Minimax_h3_latent_Upscaler es un modelo de superresolución en espacio latente desarrollado por LBH-123-AI para la generación de vídeo con Minimax H3. Opera directamente sobre los latentes de 24 canales del VAE de Minimax H3, aumentando la resolución espacial (H×W) mientras preserva la dimensión temporal, lo que permite generar vídeo a baja resolución y refinar después en el dominio latente sin pasar por el costoso ciclo decode → upscale en píxeles → encode a través del VAE de ~5.000 millones de parámetros.

El repositorio incluye dos variantes: una versión 3D con convoluciones espacio-temporales (345.280.216 parámetros) y una versión 2D publicada el 10 de noviembre de 2026 (182.140.312 parámetros, el 52,8 % de la 3D) que mejora a la 3D en 32 de las 36 escalas evaluadas (de 1,1× a 4,0×) y añade seis niveles ajustables de nitidez. La versión 2D reduce el error cuadrático medio latente un 84,7 % frente a la interpolación trilineal, frente al 61,1 % de la 3D.

Con 482.199 descargas y 552 likes, el modelo es relevante porque acelera la generación de vídeo en alta resolución y evita los artefactos de doble imagen (ghosting) que introduce la interpolación bilineal o bicúbica ingenua sobre latentes. Se distribuye en formato safetensors bajo licencia Apache 2.0, con integración para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional en espacio latente: variante 3D con convoluciones espacio-temporales y variante 2D con convoluciones espaciales |
| Parametros totales | 345.280.216 (3D v1); 182.140.312 (2D v1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre latentes de vídeo; dimensión temporal preservada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un upscaler neuronal que trabaja sobre los latentes de 24 canales del VAE de Minimax H3. La variante 3D v1 emplea convoluciones 3D con componente temporal para preservar la coherencia entre fotogramas; la variante 2D v1 sustituye esa operación por convoluciones espaciales, lo que reduce los parámetros a la mitad y generaliza mejor a escalas no vistas durante el entrenamiento. La 3D v1 solo supera a la 2D en las cuatro escalas con las que se entrenó nativamente (2×, 2,25×, 2,5× y 4×), con ventajas de entre el 7,5 % y el 30,5 % en MSE latente.

Los datos de entrenamiento se evaluaron sobre un split de validación congelado de 2.500 pares, con métricas calculadas en el dominio latente normalizado y métricas de píxel decodificadas a través del VAE real de Minimax H3. No se especifica en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es la capacidad de evitar el round-trip por el VAE de ~5B parámetros, además del control de nitidez en seis niveles (t1 a t6) exclusivo de la versión 2D.

## Capacidades

- Superresolución espacial de latentes de vídeo de Minimax H3 (24 canales) preservando la dimensión temporal.
- Superresolución de imágenes (ejemplo comparativo incluido en el repositorio).
- Cobertura de 36 escalas de ampliación, desde 1,1× hasta 4,0×.
- Control ajustable de nitidez en seis niveles (t1, el más fiel, a t6, el más nítido) en la versión 2D v1.
- Integración con ComfyUI.
- No soporta tool calling, function calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Aceleración de pipelines de generación de vídeo: generar a baja resolución con Minimax H3, aplicar el upscaler en espacio latente y remuestrear a la resolución objetivo, evitando el coste del VAE de ~5B parámetros.
- Producción de vídeo en alta resolución en entornos con VRAM limitada: al reducir el número de tokens latentes en la fase de generación, permite trabajar con resoluciones finales mayores en GPUs de gama media.
- Integración en flujos de trabajo de ComfyUI: el modelo está etiquetado para ComfyUI y puede insertarse como nodo entre la generación latente y la decodificación final.
- Superresolución de imágenes fijas: el repositorio incluye ejemplos comparativos de ampliación de imagen, aplicables a flujos de restauración o mejora de fotogramas clave.
- Refinado iterativo de vídeo generado: la cobertura de 36 escalas permite aplicar ampliaciones graduales (por ejemplo, 1,5× seguidas de 2×) con menor degradación que la interpolación trilineal.
- Evaluación e investigación en superresolución latente: el informe comparativo con 36 escalas y métricas de PSNR, nitidez y desplazamiento de croma sirve como referencia para comparar métodos de upscaling en espacio latente.

## Benchmarks y rendimiento

| Metrica | Trilinear | 3D_Conv_v1 | 2D_Conv_v1 |
|---|---:|---:|---:|
| MSE latente (mejora media sobre trilineal, 36 escalas) | baseline | +61,1 % | +84,7 % |
| PSNR decodificado (media en 36 escalas) | 23,54 | 29,30 | 30,47 |
| Nitidez (ratio de gradiente, 1,0 = ground truth) | 1,429 | 0,869 | 0,897 |
| Desplazamiento de croma (menor es mejor) | 28,3 % | 17,9 % | 16,4 % |
| Parametros | — | 345.280.216 | 182.140.312 (52,8 %) |
| Niveles de nitidez ajustables | — | ninguno | 6 (t1–t6) |

Mejora de MSE latente sobre trilineal por rango de escala:

| Rango de escala | Escalas | 3D_Conv_v1 | 2D_Conv_v1 |
|---|---:|---:|---:|
| 1,1× – 1,4× | 5 | +28,1 % | +80,3 % |
| 1,5× – 2,0× | 7 | +60,9 % | +83,1 % |
| 2,1× – 3,0× | 12 | +64,3 % | +85,6 % |
| 3,1× – 4,0× | 12 | +70,3 % | +87,1 % |

Únicas escalas donde 3D v1 supera a 2D v1: 2× (+11,0 %), 2,25× (+7,5 %), 2,5× (+12,5 %) y 4× (+30,5 %). En la escalera de nitidez 2D, el nivel t1 (el más fiel) obtiene un MSE latente de 0,06835.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 4,2 GB, lo que da una cota superior del peso de los checkpoints en disco.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de los checkpoints (4,2 GB en total para ambas variantes) sugiere que la variante 2D podría caber en GPUs de consumo con 8 GB o más, pero no se confirma en la documentación.
- Opciones de despliegue: ComfyUI (etiquetado explícitamente), PyTorch y safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La documentación afirma que el pipeline ahorra tiempo de generación al evitar el round-trip por el VAE, pero no cuantifica la mejora.

## Comparativa con modelos similares

| Modelo | Parametros | Escalas | MSE latente vs trilineal | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Minimax_h3_latent_Upscaler 2D v1 | 182.140.312 | 36 (1,1×–4,0×) | +84,7 % | Apache 2.0 | Hugging Face |
| Minimax_h3_latent_Upscaler 3D v1 | 345.280.216 | 36 (1,1×–4,0×) | +61,1 % | Apache 2.0 | Hugging Face |
| Interpolación trilineal (baseline) | 0 | arbitrarias | baseline | — | Implementación estándar |

No se dispone de información sobre otros upscalers latentes comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La versión 3D v1 degrada notablemente por debajo de 1,5× y solo supera a la 2D en las cuatro escalas con las que se entrenó (2×, 2,25×, 2,5× y 4×); para uso general se recomienda la 2D.
- El modelo está acoplado a los latentes de 24 canales del VAE de Minimax H3; no es transferible a otros modelos de vídeo sin reentrenamiento.
- La nitidez de la versión 3D queda fijada en torno al nivel t1 de la 2D, sin control ajustable.
- No se documentan sesgos, tasas de alucinación ni comportamiento en dominios fuera de la distribución de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales del autor.
- No hay datos publicados sobre latencia, throughput ni requisitos mínimos de VRAM, lo que dificulta planificar despliegues en producción.
- El informe comparativo completo está en un HTML de 9,3 MB que Hugging Face no renderiza en línea; es necesario descargarlo para consultar los gráficos.

## Enlaces

- Hugging Face: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler
- README en inglés: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/blob/main/README.md
- README en chino: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/blob/main/README_zh.md
- Vídeo de ejemplo: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/resolve/main/examples/Minimax_h3_latent_Upscaler_001.mp4
- Imagen de ejemplo: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/resolve/main/examples/Minimax_h3_latent_Upscaler_002.jpg
- Gráfico comparativo por escala: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/resolve/main/examples/3D_Conv_v1_vs_2D_Conv_v1.png
- Informe comparativo completo (HTML): https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler/blob/main/examples/3D_Conv_v1_vs_2D_Conv_v1.html
