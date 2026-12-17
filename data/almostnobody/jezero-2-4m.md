# AlmostNobody/jezero-2.4m

## Resumen

Jezero es un modelo de segmentación semántica de terreno marciano de 2,42 millones de parámetros, desarrollado por AlmostNobody como proyecto personal. Toma una imagen RGB de 256x256 de la superficie de Marte y etiqueta cada píxel en una de cuatro clases: Soil, Bedrock, Sand o Big Rock. Fue entrenado desde cero, sin backbone preentrenado ni fine-tuning, sobre el conjunto de datos AI4Mars de NASA JPL, compuesto por imágenes reales del rover Curiosity.

La arquitectura, denominada MarsUNet, es una U-Net residual compacta escrita en PyTorch con conexiones de salto a todas las escalas, GroupNorm, activaciones SiLU y un ContextBlock con convoluciones dilatadas en el cuello de botella. El modelo ocupa aproximadamente 9,7 MB en fp32 y se entrenó en una única GPU T4 gratuita de Kaggle en unos 24 minutos.

Su relevancia reside en que demuestra que una red muy pequeña puede producir mapas de transitabilidad útiles para robótica planetaria, y en que el modelo es completamente abierto bajo licencia MIT. No obstante, es un modelo puramente de visión, sin componente de lenguaje, y no debe confundirse con un detector de objetos ni con un sistema de decisión de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarsUNet, U-Net residual compacta con conexiones de salto |
| Parametros totales | 2.416.356 (2,42 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 256x256 RGB) |
| Tipos de cuantizacion | no disponible (pesos en fp32, ~9,7 MB) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

MarsUNet es un encoder-decoder residual con conexiones de salto escrito desde cero en PyTorch, sin pesos preentrenados ni modelos del zoo de torchvision. El encoder reduce la resolución mediante convoluciones con stride 2 (256 -> 128 -> 64 -> 32) para ganar campo receptivo, y el decoder recupera los límites precisos de píxel gracias a las conexiones de salto en cada escala. Emplea GroupNorm con 8 grupos en lugar de BatchNorm, activaciones SiLU, upsampling por vecino más cercano seguido de convolución para evitar artefactos de tablero de ajedrez, y un ContextBlock en el cuello de botella con tres convoluciones depthwise 3x3 en dilataciones 1, 2 y 4 (unos 42.000 parámetros) que amplían el campo receptivo. Cada bloque residual inicializa a cero la escala de su GroupNorm final para estabilizar el entrenamiento temprano, y el modelo aplica padding automático a múltiplos de 8 para aceptar tamaños de entrada arbitrarios.

El entrenamiento se realizó sobre el conjunto AI4Mars de NASA JPL, con imágenes de superficie del rover Curiosity MSL: 3.000 imágenes durante 20 épocas, en una GPU T4 gratuita de Kaggle durante aproximadamente 24 minutos. El modelo produce logits por píxel de 4 canales correspondientes a las clases Soil (0), Bedrock (1), Sand (2) y Big Rock (3); la clase 255 (Unlabeled) cubre hardware del rover, cielo y terreno más allá de 30 m y nunca se supervisa. No se indica en la información disponible el uso de RLHF, DPO ni técnicas de aumento de datos.

## Capacidades

- Segmentación semántica densa de imágenes de superficie marciana en cuatro clases por píxel: Soil, Bedrock, Sand y Big Rock.
- Generación de mapas de transitabilidad: distingue arena (riesgo de deslizamiento y hundimiento), rocas grandes (obstáculos), bedrock (superficie firme) y suelo suelto.
- Entrada de imagen RGB de 256x256; acepta tamaños arbitrarios mediante padding automático a múltiplos de 8.
- Soporte de imágenes en escala de grises de navcam replicadas a tres canales.
- No incluye detección de objetos, cajas delimitadoras, conteo ni instancias.
- No tiene componente de lenguaje, tool calling, agentes ni razonamiento multi-paso.
- No proporciona profundidad ni estimación de distancia.
- Capacidades multilingües: no aplica (modelo exclusivamente visual).

## Casos de uso

- Planificación de rutas para rovers: el modelo genera un mapa por píxel que un planificador de trayectorias puede consumir para evitar arena y rocas grandes y priorizar bedrock firme. Es la capa de percepción de "qué voy a pisar".
- Robótica DIY y cuadrúpedos: al ocupar menos de 10 MB en fp32, puede ejecutarse en hardware embebido o en una GPU de consumo para prototipos de navegación autónoma en terrenos análogos a Marte.
- Análisis offline de imágenes de Curiosity: clasificación automática de miles de fotogramas de superficie para estudios geológicos o de sedimentología, etiquetando regiones de arena, suelo y roca.
- Validación de datasets de etiquetado: el modelo puede usarse como baseline para comparar anotaciones humanas o de voluntarios en AI4Mars, dado que se entrenó sobre ese mismo conjunto.
- Investigación educativa en visión por computador: ejemplo reproducible de entrenamiento desde cero de una U-Net compacta en una GPU gratuita, útil para cursos y tutoriales de segmentación semántica.
- Prototipado de percepción para misiones simuladas: integración en simuladores de terreno marciano para probar pipelines de percepción y planificación antes de desplegar modelos mayores.
- Benchmark de referencia para modelos de segmentación planetaria: su mIoU de 0,751 en test_min3 sirve como punto de partida para comparar arquitecturas más grandes o con backbones preentrenados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Dataset | Métrica | Valor |
|---|---|---|---|
| Jezero | AI4Mars test_min3 (expert-validated) | mIoU | 0,751 |
| Jezero | AI4Mars test_min3 (expert-validated) | Pixel accuracy | 0,928 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo pesa aproximadamente 9,7 MB en fp32, por lo que cabe holgadamente en cualquier GPU de consumo (menos de 1 GB de VRAM en la práctica, incluyendo activaciones para 256x256).
- GPU recomendadas: cualquier GPU moderna; se entrenó en una T4 de Kaggle. Para inferencia en producción, una RTX 3060 o superior es más que suficiente; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer, e incluso en dispositivos embebidos con PyTorch o exportado a ONNX.
- Opciones de despliegue: PyTorch nativo, exportación a ONNX o TorchScript; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de segmentación de terreno marciano. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo se entrenó exclusivamente con imágenes de Curiosity en el cráter Gale, pero lleva el nombre de Jezero, un lugar que nunca ha visto; el autor lo reconoce explícitamente como una elección estética.
- No es un detector de objetos: no produce cajas, conteos ni instancias, solo etiquetas por píxel.
- No tiene sentido de profundidad ni de distancia, y no toma decisiones de seguridad; es percepción, no control.
- No es un modelo de lenguaje: carece de cualquier capacidad textual, de razonamiento o de tool calling.
- La clase 255 (Unlabeled) no se supervisa, por lo que el modelo puede comportarse de forma impredecible en regiones de cielo, hardware del rover o terreno más allá de 30 m.
- Riesgo de alucinación en el sentido de clasificaciones erróneas en condiciones de iluminación, texturas o terrenos no representados en AI4Mars.
- Los resultados de benchmarks son declarados por el autor y no están verificados (verified: false).
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- El entrenamiento fue breve (20 épocas, ~24 minutos en T4), por lo que el rendimiento puede ser inferior al de modelos más grandes entrenados con más recursos.
- No se especifican sesgos conocidos ni limitaciones idiomáticas (no aplica al ser un modelo visual).

## Enlaces

- Hugging Face: https://huggingface.co/AlmostNobody/jezero-2.4m
- Dataset AI4Mars: https://huggingface.co/datasets/hassanjbara/AI4MARS
