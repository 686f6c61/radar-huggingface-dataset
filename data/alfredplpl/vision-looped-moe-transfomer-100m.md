# alfredplpl/Vision-Looped-MoE-Transfomer-100M

## Resumen

Vision Looped MoE Transformer 100M es un modelo de clasificación de imágenes desarrollado por el usuario alfredplpl. Se trata de un Vision Transformer con mezcla de expertos (MoE) diseñado específicamente para clasificar las 1.000 clases del conjunto de datos VisualAtom, un dataset sintético de imágenes de 512×512 píxeles. El modelo combina dos innovaciones arquitectónicas: por un lado, reutiliza el mismo bloque Transformer tres veces (looping con pesos compartidos) y, por otro, incorpora una capa MoE con 64 expertos de los que se activa uno por token.

El modelo cuenta con 99.642.424 parámetros totales, una anchura de embedding de 256 y atención con 8 cabezas. El repositorio distribuye únicamente un checkpoint de inferencia en PyTorch (aproximadamente 399 MB, FP32) extraído en la época 30 de entrenamiento, pensado para ejecución en CPU. El código de definición del modelo, entrenamiento e inferencia está disponible en un repositorio de GitHub independiente.

Su relevancia es acotada: no es un modelo de propósito general ni está pensado para uso fuera de VisualAtom. Es un experimento de arquitectura que demuestra que un transformer con bucles de pesos compartidos y MoE puede alcanzar una precisión Top-1 del 98,92% en un problema de clasificación de 1.000 clases, con un coste de parámetros relativamente bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer con bloques en bucle y capa MoE |
| Parametros totales | 99.642.424 |
| Parametros activos | no disponible (MoE con 64 expertos, 1 activo por token; el numero de parametros activos por token no se detalla) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada fija de 512×512) |
| Tipos de cuantizacion | no disponible (solo se distribuye checkpoint FP32) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, FP32) |

## Arquitectura y entrenamiento

La arquitectura parte de una imagen RGB de 512×512 que se procesa mediante un patch embedding de dos capas convolucionales que genera 256 tokens equivalentes a parches de 32×32, a los que se añade un token de clasificación. El cuerpo Transformer tiene anchura de embedding 256 y atención con 8 cabezas. La innovación principal es el bucle: el mismo bloque se aplica tres veces compartiendo pesos entre iteraciones, lo que reduce el número de parámetros sin aumentar la profundidad efectiva de cómputo. Sobre esta estructura se añade una capa MoE con 64 expertos, cada uno con anchura intermedia de 3.008, y un enrutador que selecciona un único experto por token.

El entrenamiento se realizó sobre el dataset VisualAtom-1k, con 900.000 imágenes de entrenamiento y 100.000 de validación (split con semilla 42), a 512×512 y 1.000 clases. Se usó una NVIDIA GeForce RTX 3090 con precisión mixta BF16, batch size 128 y 30 épocas. El optimizador fue AdamW con learning rate 3e-4 y weight decay 0.01, y a la entropía cruzada se le sumó una pérdida de balanceo de carga de los expertos con peso 0.01. No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación de imágenes en 1.000 clases del dataset VisualAtom.
- Entrada de imagen RGB de 512×512 (se redimensiona automáticamente en el script de inferencia).
- Salida de las k clases más probables con sus probabilidades softmax.
- Inferencia en CPU mediante un único archivo PyTorch, sin necesidad de GPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación de imágenes sintéticas de VisualAtom: uso principal y prácticamente único del modelo; permite etiquetar imágenes del dataset con las 1.000 clases para las que fue entrenado, con alta precisión en el conjunto de validación.
- Validación de pipelines de datos sintéticos: si se generan imágenes con el generador VisualAtom, el modelo puede servir como clasificador de control para verificar que las muestras corresponden a la clase esperada.
- Experimentación académica con arquitecturas looped y MoE: el checkpoint y el código permiten reproducir y estudiar el efecto del bucle de pesos compartidos y del enrutamiento MoE en un problema de visión controlado.
- Pruebas de inferencia en CPU: al distribuirse un archivo FP32 de 399 MB ejecutable en CPU, sirve para validar flujos de despliegue sin GPU en entornos de investigación.
- Benchmark de referencia para clasificación de 1.000 clases: puede usarse como línea base en comparaciones de arquitecturas sobre VisualAtom-1k.
- Docencia y demostraciones de Vision Transformers con MoE: la simplicidad del pipeline (un script `predict.py` con `--threads` y `--top-k`) facilita su uso en materiales formativos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 accuracy (validacion VisualAtom, 100.000 imagenes) | 98,92% |
| Cross-entropy loss (validacion) | 0,0382 |
| Epoca del checkpoint distribuido | 30 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el flujo principal, ya que el checkpoint está pensado para CPU en FP32 (399 MB de pesos). En GPU, el consumo sería mínimo (por debajo de 1 GB en FP32).
- GPU recomendadas: cualquiera con al menos 1 GB de memoria; el entrenamiento se realizó en una RTX 3090 con BF16 y batch 128.
- Cabe en cualquier GPU consumer actual (RTX 3060, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: script `predict.py` del repositorio de GitHub con PyTorch CPU; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles. El script permite fijar el número de hilos (`--threads`), pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vision Looped MoE Transformer 100M | 99,6 M | Imagen 512×512 | Top-1 98,92% en VisualAtom-1k | MIT | Hugging Face + GitHub |
| ViT-Base (referencia generica) | ~86 M | Imagen 224×224 tipica | no disponible en esta ficha | variable | amplia |
| DeiT-Small (referencia generica) | ~22 M | Imagen 224×224 tipica | no disponible en esta ficha | variable | amplia |

No se dispone de comparaciones directas publicadas por el autor frente a otras arquitecturas sobre VisualAtom-1k.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para las 1.000 clases de VisualAtom; fuera de ese dominio sus predicciones carecen de valor.
- No se han evaluado sesgos; al entrenar sobre un dataset sintético, los sesgos reflejan las características del generador de VisualAtom, no las de imágenes reales.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza fuera de distribución; no se documentan calibraciones.
- Solo se distribuye el checkpoint de la época 30 y en FP32; no hay versiones cuantizadas ni ONNX.
- No hay soporte documentado para imágenes de entrada distintas de 512×512 más allá del redimensionado automático del script.
- La licencia MIT permite uso comercial, pero la utilidad práctica del modelo está limitada al dominio VisualAtom.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La model card está redactada en japonés; la documentación en inglés se limita al repositorio de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/alfredplpl/Vision-Looped-MoE-Transfomer-100M
- Repositorio GitHub: https://github.com/alfredplpl/Vision-Looped-MoE-Transfomer
- Instrucciones de inferencia en GitHub: https://github.com/alfredplpl/Vision-Looped-MoE-Transfomer/blob/main/README.md#L43
- Dataset VisualAtom-1k: https://huggingface.co/datasets/alfredplpl/VisualAtom-1k
