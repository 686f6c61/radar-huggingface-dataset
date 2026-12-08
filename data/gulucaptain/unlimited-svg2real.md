# gulucaptain/Unlimited-SVG2Real

## Resumen

Unlimited-SVG2Real es un adaptador de generación de imágenes que convierte un dibujo vectorial SVG en una fotografía realista manteniendo la composición original. Lo desarrolla el usuario gulucaptain y se publica bajo licencia Apache 2.0. El modelo no es un transformer completo desde cero, sino un conjunto de componentes aprendidos (LoRA de rango 64, un codificador de rutas visibles y cuatro embeddings de abstracción) que se montan sobre el transformer del modelo base black-forest-labs/FLUX.2-klein-base-4B, un modelo de flow matching de 4.000 millones de parámetros.

El problema que resuelve es concreto: partir de un trazado SVG (con sus rutas, colores y oclusiones) y sintetizar una imagen fotorrealista coherente con esa geometría, sin que el resultado sea una ilustración plana. A diferencia de un image-to-image convencional, aquí la condición de entrada es vectorial y explícita, lo que permite controlar con precisión el layout, la paleta y la profundidad de la escena. Opcionalmente se puede añadir un caption de escena para guiar materiales e iluminación.

Es relevante porque cubre un hueco poco explorado: la síntesis fotorrealista condicionada por SVG, útil para prototipado de producto, previsualización arquitectónica o generación de assets visuales a partir de wireframes vectoriales. El checkpoint publicado (B512/ckpt_003000.pt, 1,18 GB) está entrenado a una resolución de aproximadamente 512² píxeles, lo que lo sitúa en el segmento de generación rápida y de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching sobre transformer FLUX.2-klein-base-4B (adaptador LoRA + codificador de rutas SVG) |
| Parametros totales | 4B en el modelo base; el adaptador publicado ocupa 1,18 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible (checkpoint en BF16, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No disponible (el caption opcional se procesa con el text encoder del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch (.pt); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo se apoya en el transformer de FLUX.2-klein-base-4B, que emplea flow matching para la generación de imágenes. Sobre esa base se añaden tres piezas aprendidas: un LoRA de rango 64 que adapta el transformer, un codificador de rutas visibles que inyecta la geometría del SVG (trazos, colores y relaciones de oclusión) y cuatro embeddings de abstracción que corresponden a distintos niveles de simplificación del trazado (original-trace, pruned-trace, merged-regions y sparse-silhouettes). El usuario selecciona el nivel mediante el flag `--level` en la CLI, de modo que el modelo ajusta su comportamiento al estilo de dibujo de entrada.

El entrenamiento se realizó durante 3.000 pasos con un batch global de 192 en cuatro GPU H200. Los pares de entrenamiento alinean fotografías con trazas SVG generadas mediante Baidu Unlimited-SVG, incluyendo tres representaciones simplificadas por imagen fuente. La inferencia usa 28 pasos Euler con guidance scale 4 y produce imágenes en buckets de relación de aspecto de aproximadamente 512² píxeles. En la prueba de complejidad de 24 imágenes del informe técnico, la inferencia tardó una mediana de 7,2 segundos por imagen con un pico de 16,3 GiB de memoria GPU asignada en una H200 compartida.

## Capacidades

- Conversión SVG a fotografía manteniendo composición, layout, paleta y oclusiones del dibujo original.
- Control del nivel de abstracción del trazado mediante cuatro embeddings entrenados (original, podado, regiones fusionadas y siluetas dispersas).
- Guiado opcional por caption de escena para definir materiales, iluminación y atmósfera.
- Generación de imágenes en buckets de relación de aspecto cercanos a 512² píxeles.
- Integración con el pipeline de FLUX.2-klein (text encoder, VAE, scheduler y transformer del modelo base).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de imagen.
- Capacidades multilingües no documentadas; el caption depende del text encoder del modelo base.

## Casos de uso

- Previsualización arquitectónica: a partir de un plano o alzado vectorial en SVG, generar una imagen fotorrealista del edificio con materiales e iluminación realistas, útil para presentaciones a cliente antes de renderizar en alta calidad.
- Prototipado de producto: convertir wireframes o bocetos vectoriales de interfaces y objetos en mockups fotográficos para validar decisiones de diseño sin pasar por un estudio de render.
- Generación de assets para videojuegos y animación: producir imágenes de referencia fotorrealistas a partir de siluetas y layouts SVG para concept art o texturas base.
- Diseño de interiores: usar un SVG con la distribución de muebles y un caption que describa el estilo para obtener una fotografía del salón amueblado, acelerando la iteración con el cliente.
- Ilustración editorial y publicidad: transformar infografías o diagramas vectoriales en imágenes fotográficas manteniendo la composición exacta, con control de paleta mediante el SVG de entrada.
- Docencia y visualización científica: convertir esquemas vectoriales de procesos, mapas o diagramas en imágenes realistas para material divulgativo, con la ventaja de que la geometría queda fijada por el SVG.
- Automatización de pipelines de contenido: integrar la CLI en un flujo que reciba SVG generados por herramientas de diseño y devuelva fotografías en lote, con tiempos de inferencia de unos 7 segundos por imagen en H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, etc.) en la información disponible. El informe técnico menciona una prueba de complejidad de 24 imágenes con una mediana de 7,2 segundos por imagen y 16,3 GiB de pico de memoria GPU en una H200 compartida, pero no ofrece métricas de calidad comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 16,3 GiB de pico según el informe técnico, en BF16 y a resolución ~512². Una GPU de 24 GB es el mínimo práctico recomendado.
- GPU recomendadas: H200 (usada en el entrenamiento y en las pruebas), H100, A100 de 40/80 GB. En consumer, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberían ser suficientes para inferencia a 512².
- Cabe en GPU consumer de gama alta con 24 GB; no se garantiza en GPUs de 16 GB o menos sin cuantización, y no se publican variantes cuantizadas.
- Opciones de despliegue: el repositorio oficial ofrece una CLI (`python -m svg2real.infer`) y código de inferencia en GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de imagen y no de texto.
- Latencia y throughput: mediana de 7,2 segundos por imagen en H200 compartida con 28 pasos Euler y guidance scale 4. El throughput en otras GPUs no está documentado.
- Requiere Linux y una GPU NVIDIA con soporte BF16; dependencias principales: torch 2.14.0, torchvision 0.29.0 y CUDA 12.6.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resolucion | Licencia | Condicion de entrada |
|---|---|---|---|---|---|
| Unlimited-SVG2Real | Adaptador flow matching sobre FLUX.2-klein-4B | 4B base + adaptador 1,18 GB | ~512² | Apache 2.0 | SVG + caption opcional |
| FLUX.2-klein-base-4B | Flow matching | 4B | Nativa del modelo base | No disponible en la información | Texto / imagen |
| Baidu Unlimited-SVG | Generación de SVG | No disponible | Vectorial | No disponible | Texto / imagen |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada. La comparación se limita a tipo de tarea, tamaño y licencia.

## Limitaciones y advertencias

- El modelo infiere detalle fotográfico a partir del dibujo: trazados dispersos dejan margen a gran variación en textura y apariencia.
- Caras pequeñas, rotulación y líneas finas pueden desviarse del SVG original.
- Logos y dibujos animados pueden conservar su estilo de ilustración en lugar de volverse fotorrealistas.
- Los ejemplos de mapas demuestran síntesis guiada por layout, pero la fidelidad geográfica no se evaluó.
- Resolución de salida limitada a buckets de ~512² píxeles; no está pensado para alta resolución sin post-procesado.
- Riesgo de alucinación visual: el modelo puede inventar elementos coherentes con la geometría pero ausentes en la intención del dibujo.
- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base FLUX.2, puede arrastrar sesgos de su dataset de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base FLUX.2-klein-base-4B, que no se detalla en la información proporcionada.
- El dataset de entrenamiento no se incluye en el repositorio, lo que limita la reproducibilidad completa.
- Requiere Linux y GPU NVIDIA con BF16; no hay soporte documentado para CPU ni para otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gulucaptain/Unlimited-SVG2Real
- Repositorio GitHub e inferencia: https://github.com/gulucaptain/Unlimited-SVG2Real
- Informe técnico (PDF): https://github.com/gulucaptain/Unlimited-SVG2Real/blob/main/assets/Unlimited-SVG2Real.pdf
- Checkpoint B512: https://huggingface.co/gulucaptain/Unlimited-SVG2Image/resolve/main/B512/ckpt_003000.pt
- Modelo base FLUX.2-klein-base-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Baidu Unlimited-SVG: https://github.com/baidu/Unlimited-SVG
