# Jerry030305/SimpFlow

## Resumen

SimpFlow 4k es un modelo de operador neuronal (neural operator) basado en la arquitectura Transolver, desarrollado por el usuario Jerry030305 y publicado en Hugging Face. Está preentrenado para predecir campos de flujo potencial sobre geometrías 3D de vehículos (coches, aviones y embarcaciones de ShapeNet) etiquetadas mediante un solver de paneles de fuentes de 4.000 paneles. Su propósito es servir como inicialización para ajuste fino (fine-tuning) en tareas de dinámica de fluidos computacional (CFD), no como un solver de CFD en sí mismo.

El modelo tiene 3.862.852 parámetros, 8 capas, 256 canales, 8 cabezas de atención y 32 slices de Transolver. Toma 11 canales de entrada (posición, distancia, dirección geométrica, dirección de entrada de flujo y código de condición) y produce 4 canales de salida (Cp, vx, vy, vz). Se distribuye bajo licencia MIT, aunque los datos de geometría de ShapeNet tienen restricciones de uso no comercial.

Es relevante porque propone un enfoque de aprendizaje por transferencia para operadores neuronales en física de fluidos, reduciendo la necesidad de entrenar desde cero sobre datos CFD costosos. El artículo asociado (arXiv:2611.12275) documenta la metodología y los experimentos de transferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transolver (neural operator basado en transformer) |
| Parametros totales | 3.862.852 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de campo, no de secuencias de texto) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en precisión nativa) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT (los pesos); ShapeNet con restricciones no comerciales para los datos de entrenamiento |
| Formato de pesos | PyTorch checkpoint (`pretrain_4k.pt`) |

## Arquitectura y entrenamiento

SimpFlow 4k utiliza la arquitectura Transolver, un operador neuronal que procesa nubes de puntos o mallas mediante mecanismos de atención con "slices" (32 en este caso). La configuración concreta es de 8 capas, 256 canales y 8 cabezas de atención, con 3.862.852 parámetros totales. La entrada tiene 11 canales: posición (3), distancia (1), dirección de geometría (3), dirección de entrada de flujo (3) y código de condición (1). La salida tiene 4 canales: Cp (coeficiente de presión) y las tres componentes de velocidad (vx, vy, vz).

El preentrenamiento se realizó sobre 358.840 muestras generadas con un solver de paneles de fuentes de 4.000 paneles sobre 8.971 geometrías de ShapeNet (coches, aviones y embarcaciones). Se entrenó durante 8 épocas con tamaño de lote 8, lo que supone 358.840 actualizaciones, con semilla 42. No se menciona el uso de RLHF, DPO ni técnicas de alineación, dado que no es un modelo de lenguaje. El checkpoint incluye el state dict bajo la clave `model` y un `config.json` con los ajustes de modelo, etiquetado, preentrenamiento y fine-tuning, incluidas las semillas aleatorias.

## Capacidades

- Predicción de campos de flujo potencial sobre geometrías 3D: coeficiente de presión (Cp) y componentes de velocidad (vx, vy, vz).
- Procesamiento de nubes de puntos o mallas con información geométrica y de dirección de flujo.
- Condicionamiento mediante un código de condición (canal 1) para adaptar la predicción a distintas condiciones de entrada.
- Inicialización para fine-tuning en tareas CFD: el modelo está pensado para transferir conocimiento a tareas de dinámica de fluidos más realistas.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de visión, audio o vídeo en el sentido habitual de los modelos multimodales.

## Casos de uso

- Inicialización para fine-tuning en CFD: cargar `pretrain_4k.pt` como punto de partida y ajustar sobre datos CFD reales (RANS, LES) para acelerar la convergencia y reducir el volumen de datos etiquetados necesarios.
- Predicción rápida de flujo potencial en fase de diseño conceptual: evaluar Cp y velocidad sobre geometrías de vehículos antes de lanzar simulaciones CFD completas, gracias a la inferencia en milisegundos de un modelo de 3,8 M de parámetros.
- Generación de datos sintéticos de flujo potencial: usar el modelo para producir etiquetas aproximadas sobre nuevas geometrías y aumentar datasets de entrenamiento para otros modelos.
- Estudios de transferencia entre tareas físicas: reproducir los experimentos del artículo sobre transferencia a tareas de flujo y analizar el comportamiento en tareas distintas (como Car-Crash, donde la transferencia no fue consistente).
- Benchmarking de operadores neuronales: comparar Transolver frente a otras arquitecturas (FNO, DeepONet) en el mismo conjunto de geometrías ShapeNet y condiciones de flujo.
- Docencia e investigación en física computacional: ilustrar el uso de operadores neuronales para resolver ecuaciones de flujo potencial con un modelo ligero y reproducible (semilla 42, configuración pública).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32, dado el tamaño de 3,86 M de parámetros (aproximadamente 15 MB de pesos) más las activaciones de la nube de puntos, que dependen del número de puntos de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada moderna puede ejecutar la inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el código de SimpFlow (repositorio `JerryL63/SimpFlow`) con PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del número de puntos de la malla y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimpFlow 4k | 3,86 M | Nube de puntos 3D, 11 canales | Flujo potencial (Cp, vx, vy, vz) | MIT (pesos) | Hugging Face |
| FNO (Fourier Neural Operator) | Variable (típicamente millones) | Mallas regulares | Operadores PDE | Variable | Bibliotecas académicas |
| DeepONet | Variable | Funciones de entrada | Operadores PDE | Variable | Bibliotecas académicas |
| Transolver (original) | Variable | Nubes de puntos | Operadores PDE | Variable | Repositorio académico |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Flujo potencial: el modelo omite viscosidad y estelas separadas, por lo que no predice estos fenómenos. No debe usarse como solver CFD.
- Transferencia inconsistente: según el artículo, la transferencia fue consistente en tareas de flujo pero no en la tarea Car-Crash.
- Datos de entrenamiento con restricciones: las geometrías provienen de ShapeNet, cuyos términos limitan el uso a investigación y educación no comercial. El repositorio no incluye geometrías de ShapeNet, pero los pesos entrenados con ellas pueden heredar restricciones prácticas para uso comercial.
- Licencia MIT en los pesos: la licencia MIT no cubre ShapeNet; es necesario revisar los términos de ShapeNet antes de cualquier uso comercial.
- Sin datos de benchmarks: no hay métricas publicadas en la información disponible para evaluar el rendimiento cuantitativo.
- Modelo de dominio específico: no es un modelo de lenguaje ni multimodal; no soporta texto, tool calling, agentes ni capacidades multilingües.
- Repositorio con 0 descargas y 0 likes: modelo recién publicado, sin validación comunitaria ni ecosistema de terceros.
- Tamaño del repo 0.0 GB: el checkpoint es pequeño, pero conviene verificar la integridad mediante el SHA-256 proporcionado (`e4d29865a4b555deda124f33a0fb65a4006e99203d61018fd1d82ecc6641e903`).

## Enlaces

- Hugging Face: https://huggingface.co/Jerry030305/SimpFlow
- Artículo (arXiv): https://arxiv.org/abs/2611.12275
- Código (GitHub): https://github.com/JerryL63/SimpFlow
- ShapeNet: https://shapenet.org
