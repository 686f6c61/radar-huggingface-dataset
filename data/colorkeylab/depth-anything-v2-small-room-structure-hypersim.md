# ColorKeyLab/depth-anything-v2-small-room-structure-hypersim

## Resumen

Depth Anything V2 Small + room structure (Hypersim) es una variante del modelo de estimación de profundidad monocular Depth Anything V2 Small (desarrollado originalmente por ByteDance) a la que el autor ColorKeyLab ha añadido una cabeza convolucional ligera para segmentación semántica de estructura de habitaciones. El modelo recibe una fotografía y devuelve, en una sola pasada, un mapa de profundidad relativa y un conjunto de logits de estructura sobre la rejilla de parches del encoder para seis clases: other, wall, floor, ceiling, window y door.

La relevancia práctica es que resuelve una tarea de percepción de interiores (distinguir paredes, suelos y techos) sobre el propio dispositivo del usuario, ejecutándose en navegador mediante transformers.js con un fichero ONNX de 8 bits. El modelo base Depth Anything V2 Small es de arquitectura transformer con encoder tipo DINOv2 y decoder de profundidad, y aquí permanece congelado: la cabeza añadida es lo único entrenado, con unos 991.000 pesos.

El modelo está pensado para aplicaciones de consultoría de pintura y visualización de interiores, donde saber qué píxeles corresponden a pared frente a techo o suelo es el paso previo a recomendar colores. Su licencia efectiva es CC BY-SA 3.0 por los datos de entrenamiento (Hypersim), aunque el modelo base sea Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Depth Anything V2 Small, encoder DINOv2 + decoder de profundidad) con cabeza convolucional adicional de segmentación |
| Parámetros totales | No disponible (la cabeza añadida tiene ~991.000 pesos; el total del modelo base no se detalla) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantización | ONNX de 8 bits (int8) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY-SA 3.0 (modelo base Apache-2.0) |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo reutiliza el grafo ONNX de 8 bits de Depth Anything V2 Small sin modificar ningún nodo, peso ni salida existente: la profundidad predicha es idéntica byte a byte a la del fichero original, verificado sobre 300 fotografías. Sobre ese grafo se añade una cabeza convolucional pequeña que lee las cuatro capas del encoder que también consume el decoder de profundidad (`/norm/Add_1_output_0` y `/norm_1..3/Add_1_output_0`). La cabeza consta de BatchNorm, convolución 1×1 de 1536→256, ReLU, convolución 3×3 de 256→256, ReLU y convolución 1×1 de 256→6, con aproximadamente 991.000 pesos. El modelo de profundidad permanece congelado durante todo el proceso.

El entrenamiento de la cabeza usa las 59.543 imágenes del split de entrenamiento público de Hypersim, un dataset sintético fotorrealista de interiores de Apple, con las etiquetas semánticas NYU40 mapeadas a seis clases (wall 1, floor 2, ceiling 22, window 9, door 8; los píxeles sin etiqueta se ignoran). Se realizaron 20.000 pasos de optimizador con lotes de 8 imágenes, AdamW, tasa de aprendizaje 1e-3 con decaimiento coseno. La entrada se prepara igual que para la profundidad: reducción por vecino más cercano a 518 px en el lado largo y redimensionado del procesador a múltiplos de 14.

## Capacidades

- Estimación de profundidad relativa monocular en una sola pasada, idéntica a la del modelo base.
- Segmentación semántica de estructura de interiores en seis clases (other, wall, floor, ceiling, window, door) sobre la rejilla de parches del encoder, con salida `structure_logits` de forma `[1, 6, H/14, W/14]`.
- Ejecución en navegador mediante transformers.js y ONNX de 8 bits, sin servidor.
- Doble salida en una única inferencia: mapa de profundidad y logits de estructura.
- Capacidad de agrupar clases (other + window + door) para obtener un mapa simplificado pared/suelo/techo/otro.
- No soporta tool calling, agentes ni generación de texto: es un modelo puramente visual.

## Casos de uso

- Consultoría de pintura en el navegador: el modelo distingue paredes de techos y suelos en la foto del cliente y permite recomendar colores por superficie sin enviar imágenes a un servidor, tal como lo usa Color Key Lab.
- Visualización de interiores y prueba de colores: combinado con el mapa de profundidad, se pueden proyectar cambios de color sobre las paredes detectadas respetando la geometría de la escena.
- Segmentación de superficies para realidad aumentada: la salida de estructura permite anclar objetos virtuales a paredes o suelos en aplicaciones web de AR.
- Limpieza y sustitución de fondos en fotografía inmobiliaria: separar pared, suelo y techo facilita el recorte y la sustitución de superficies en anuncios de vivienda.
- Medición aproximada de estancias: la profundidad relativa junto con la máscara de suelo y pared permite estimar proporciones de la habitación para presupuestos de reforma.
- Automatización de etiquetado de datasets de interiores: generar máscaras de estructura y profundidad sobre grandes volúmenes de fotos para preetiquetar datos de entrenamiento.
- Herramientas de diseño de interiores en el cliente: aplicaciones web que funcionan sin GPU de servidor gracias al ONNX de 8 bits y transformers.js.

## Benchmarks y rendimiento

IoU de estructura con las características de 8 bits, tras agrupar other + window + door:

| Fotografías | Wall | Floor | Ceiling |
|---|---|---|---|
| NYU Depth V2 labeled set, 971 fotos reservadas | 78,3 | 83,7 | 62,8 |
| ADE20K, 200 habitaciones reservadas | 72,9 | 68,8 | 44,4 |

Las paredes transfieren bien desde los fotogramas sintéticos; los techos son más débiles en fotografías reales.

## Requisitos de hardware

- Inferencia en navegador con transformers.js y ONNX int8, sin necesidad de GPU dedicada; se ejecuta en CPU del cliente.
- VRAM estimada: no disponible con precisión; al ser un modelo small en int8, cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU.
- GPU recomendadas para despliegue servidor: cualquier GPU consumer reciente; A100/H100 no son necesarias para este tamaño.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| ColorKeyLab/depth-anything-v2-small-room-structure-hypersim | Cabeza ~991.000 + base small | Profundidad + estructura de habitación | CC BY-SA 3.0 | Hugging Face, ONNX |
| ColorKeyLab/depth-anything-v2-small-room-structure (ADE20K) | Cabeza ~991.000 + base small | Profundidad + estructura de habitación | No disponible | Hugging Face |
| onnx-community/depth-anything-v2-small | Base small | Solo profundidad | Apache-2.0 | Hugging Face, ONNX |

El modelo hermano entrenado con ADE20K es la alternativa más directa; el modelo base sin cabeza solo ofrece profundidad.

## Limitaciones y advertencias

- Los techos tienen un rendimiento notablemente inferior en fotografías reales (IoU 62,8 en NYU y 44,4 en ADE20K), por lo que la detección de techo no es fiable en producción sin validación adicional.
- Entrenado únicamente con datos sintéticos de Hypersim; puede generalizar peor a interiores muy distintos (exteriores, estilos no representados, iluminación atípica).
- La salida de estructura está en la rejilla de parches (H/14, W/14) y requiere escalado bilineal y softmax para obtener un mapa a resolución de imagen.
- Licencia CC BY-SA 3.0 derivada de los datos de entrenamiento: obliga a atribución a Hypersim y a compartir bajo la misma licencia las obras derivadas, lo que puede limitar su uso comercial cerrado.
- El modelo base Depth Anything V2 Small es Apache-2.0, pero las variantes Base, Large y Giant del mismo autor son CC-BY-NC-4.0 y no se usan aquí.
- Riesgo de alucinación de superficies en zonas ambiguas (cristales, espejos, superficies sin textura) inherente a la estimación monocular.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ColorKeyLab/depth-anything-v2-small-room-structure-hypersim
- Modelo hermano con ADE20K: https://huggingface.co/ColorKeyLab/depth-anything-v2-small-room-structure
- Modelo base ONNX: https://huggingface.co/onnx-community/depth-anything-v2-small
- Dataset Hypersim (Apple): https://github.com/apple/ml-hypersim
