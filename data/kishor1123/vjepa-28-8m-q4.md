# kishor1123/vjepa-28.8m-q4

## Resumen
vjepa-28.8m-q4 es un clasificador de imágenes derivado de V-JEPA 2.1 ViT-B de Meta, publicado por el usuario kishor1123 en Hugging Face. El modelo se ha afinado sobre ImageNet-1K para clasificar imágenes en las 1.000 clases del conjunto de datos y se distribuye en un fichero de 15,5 MB con pesos cuantizados a 4 bits de media (28,8 millones de pesos efectivos).

La model card declara una precisión top-1 del 81,15 % y top-5 del 95,90 % sobre las 50.000 imágenes de validación de ImageNet-1K con recorte central de 256 × 256 píxeles. Su principal atractivo es la portabilidad: incluye una demo HTML autocontenida de 20,7 MB que ejecuta el modelo en el navegador sin conexión a Internet, usando WebGPU cuando está disponible.

Es relevante como ejemplo de empaquetado extremo para despliegue en el borde (navegador, dispositivos sin GPU dedicada), aunque no está pensado para inferencia de propósito general ni puede cargarse con la librería `transformers`: requiere el `model.py` propio del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V-JEPA 2.1 ViT-B (Vision Transformer con encoder JEPA) afinado como clasificador de imágenes |
| Parametros totales | 14.911.048 parametros según metadatos del Hub (la model card indica 28,8 millones de pesos almacenados a 4 bits) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión; entrada de 256 × 256 píxeles RGB) |
| Tipos de cuantizacion | 4 bits por peso de media; se descomprime a float32 al cargar |
| Idiomas soportados | no disponible (no aplica: clasificación de imágenes) |
| Licencia | other / see-license-section (V-JEPA bajo MIT; clasificador entrenado con ImageNet-1K, uso solo no comercial, investigación y educación) |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento
El modelo parte de `davevanveen/vjepa2.1-vitb-fpc64-384`, la copia en Hugging Face del V-JEPA 2.1 ViT-B de Meta (repositorio original `facebookresearch/vjepa2`). Se ha afinado (relación `finetune`) el encoder de V-JEPA 2.1 para la tarea de clasificación de ImageNet-1K, añadiendo las cabezas necesarias para producir 1.000 puntuaciones de clase.

Los pesos se almacenan cuantizados a 4 bits de media en un fichero de 15,5 MB, aunque al cargarse en memoria se descomprimen a float32 (115 MB en memoria). La entrada al modelo es una imagen RGB de 256 × 256 píxeles. La model card no detalla el procedimiento de entrenamiento (número de épocas, hiperparámetros, datos de preentrenamiento o técnicas de regularización), por lo que no hay más información disponible sobre el proceso.

## Capacidades
- Clasificación de imágenes en las 1.000 clases de ImageNet-1K, siempre devolviendo una de esas clases como respuesta.
- Entrada fija de 256 × 256 píxeles en color RGB (un solo recorte por imagen en la evaluación publicada).
- Ejecución en navegador mediante la demo `demo.html`, con soporte de WebGPU (aceleración gráfica) o fallback a CPU del procesador.
- Funcionamiento completamente offline y sin subida de datos en la demo web.
- Uso desde Python mediante `model.py` (no compatible con `transformers`).
- No dispone de tool calling, generación de texto, razonamiento multilingüe ni otras capacidades de LLM.

## Casos de uso
- Clasificación de imágenes en el navegador sin servidor: la demo `demo.html` permite arrastrar una imagen o usar la cámara y obtener la clase predicha sin enviar datos a ningún servidor, útil para apps web con requisitos de privacidad.
- Prototipado off-the-shelf de pipelines de visión: con 81,15 % de top-1 en ImageNet-1K, sirve como baseline o etiquetador preliminar en proyectos de moderación de imágenes, etiquetado automático o filtrado por categoría.
- Aplicaciones en el borde (edge): el tamaño de 15,5 MB permite embarcar el fichero en una PWA o app de escritorio y ejecutarlo en Apple Silicon (≈15 ms/imagen con GPU integrada, ≈0,5 s/imagen en CPU según la model card).
- Educación e investigación en cuantización extrema: ejemplo reproducible de cómo cuantizar un ViT de Meta a 4 bits sin perder aparentemente precisión significativa (81,15 % top-1).
- Clasificación por lotes en CPU o GPU de gama baja: con 533 MB de pico en GPU para lotes de 64 imágenes en float32, cabe en tarjetas de 1 GB o inferencia por lotes en CPU.
- Demos offline y kit de aprendizaje en aula: el modelo se distribuye autocontenido (HTML + safetensors + `model.py`), lo que facilita experimentos sin conexión a Internet.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Verificado |
|---|---|---|---|
| ImageNet-1K (ILSVRC/imagenet-1k, split validation) | Top-1 accuracy | 81,15 % (±0,34; intervalo de confianza del 95 %) | No verificado por el Hub |
| ImageNet-1K (ILSVRC/imagenet-1k, split validation) | Top-5 accuracy | 95,90 % | No verificado por el Hub |

Las métricas se midieron con los ficheros del repositorio sobre las 50.000 imágenes oficiales de validación, con un recorte central de 256 × 256 por imagen.

Rendimiento declarado en la model card:

| Escenario | Valor |
|---|---|
| Peso en disco | 15,5 MB |
| Pesos en memoria (float32) | 115 MB |
| GPU peak, 1 imagen | 157 MB |
| GPU peak, lote de 64 imágenes | 533 MB |
| Demo web, GPU (Apple M3 Max) | ≈15 ms/imagen |
| Demo web, CPU (Apple M3 Max) | ≈0,5 s/imagen |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: 157 MB en pico para una imagen y 533 MB para un lote de 64 imágenes (medido en PyTorch con pesos descomprimidos a float32; no incluye el overhead del framework).
- Memoria en RAM/VRAM al cargar pesos: 115 MB.
- GPU recomendadas: cualquier GPU con ≥1 GB de VRAM puede ejecutar inferencia por lotes; el modelo cabe holgadamente en A100, H100, RTX 4090, RTX 3090, tarjetas de gama baja y GPUs integradas de Apple Silicon (M-series).
- Cabe en consumer GPU: sí, en prácticamente cualquier tarjeta actual (incluidas integradas) y en CPU con tiempos por imagen de cientos de milisegundos.
- Opciones de despliegue: `model.py` con PyTorch + safetensors + PIL/numpy; demo `demo.html` en navegador (WebGPU con fallback a CPU); no es compatible con vLLM, TGI, llama.cpp, Ollama ni `transformers`.
- Latencia y throughput: ≈15 ms/imagen en la GPU de un Apple M3 Max (navegador); ≈0,5 s/imagen en CPU del mismo equipo. No hay cifras publicadas para GPUs de centro de datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vjepa-28.8m-q4 (este) | 14,9 M según metadatos; 28,8 M pesos a 4 bits | Imagen 256 × 256 RGB | ImageNet-1K top-1 81,15 % / top-5 95,90 % | Other (V-JEPA MIT + restricción no comercial ImageNet-1K) | Hugging Face, safetensors + demo HTML |
| davevanveen/vjepa2.1-vitb-fpc64-384 (modelo base) | no disponible en la información | Imagen; entrada diseñada para 384 en el nombre del checkpoint | no disponible | no disponible | Hugging Face |
| V-JEPA 2.1 ViT-B original (facebookresearch/vjepa2) | no disponible en la información | Visión autoregresiva JEPA, no clasificador directo | no disponible | MIT | GitHub |
| Otros ViT-B afinados en ImageNet-1K | ≈86 M (ViT-B estándar) | Imagen 224/384 | no disponible en esta ficha | variable | Hugging Face |

No se han proporcionado datos adicionales de modelos comparables en la información disponible; las filas distintas de este modelo recogen únicamente lo que la model card cita explícitamente.

## Limitaciones y advertencias
- Solo conoce las 1.000 clases de ImageNet-1K y siempre devuelve una de ellas, incluso ante imágenes fuera de esas categorías; no se ha evaluado en otros conjuntos.
- La reducción a 4 bits es para almacenamiento y descarga: al cargarse los pesos se descomprimen a float32, por lo que el pico de memoria en inferencia (115 MB) no se reduce proporcionalmente.
- No es compatible con `transformers`: hay que usar el `model.py` del repositorio, lo que limita la integración con ecosistemas estándar.
- Riesgo de sesgo: al estar entrenado sobre ImageNet-1K hereda los sesgos de ese dataset (distribución de clases, sesgos geográficos y culturales de las imágenes), aunque la model card no los detalla.
- Riesgo de alucinación: no en sentido generativo (es un clasificador), pero puede forzar asignaciones incorrectas cuando la imagen no pertenece a ninguna clase conocida.
- Restricciones de licencia: la licencia `other` remite a `LICENSE` (MIT de V-JEPA) y la model card advierte explícitamente de que los términos de ImageNet-1K permiten solo uso no comercial, de investigación y educativo. Para uso comercial es necesario revisar y, en su caso, negociar los términos del dataset.
- La model card no describe los detalles de entrenamiento (datos, épocas, hiperparámetros), lo que limita la reproducibilidad y la evaluación de riesgos.
- La demo web solo se probó en Chrome sobre macOS; la compatibilidad con otros navegadores y plataformas no está garantizada.
- No verificado: las métricas declaradas en el `model-index` figuran como `verified: false` en el Hub.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kishor1123/vjepa-28.8m-q4
- Modelo base en Hugging Face: https://huggingface.co/davevanveen/vjepa2.1-vitb-fpc64-384
- Repositorio original V-JEPA 2 (Meta): https://github.com/facebookresearch/vjepa2
- Dataset ImageNet-1K: https://huggingface.co/datasets/ILSVRC/imagenet-1k
