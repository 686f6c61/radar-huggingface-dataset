# alirezanamin/vibration-fault-cnn

## Resumen

Vibration Fault CNN es una red neuronal convolucional unidimensional de 103.158 parámetros desarrollada por el usuario Alirezanamin (Alirezanamin en Hugging Face). Clasifica una señal de vibración de un segundo en una de seis clases: `healthy` (sana) o cinco tipos de fallo en maquinaria rotativa: `imbalance`, `inner_race`, `looseness`, `misalignment` y `outer_race`. Su principal atractivo es que opera directamente sobre la señal cruda: no necesita conocer la velocidad del eje ni calcular características hechas a mano, lo que simplifica la integración en pipelines de mantenimiento predictivo.

El modelo se ha entrenado y evaluado exclusivamente sobre señales sintéticas simuladas, con una geometría de rodamiento concreta. Alcanza un 92,7 % de exactitud en el conjunto de test en condiciones familiares, aunque cae al 59,6 % bajo condiciones desplazadas (más ruido y un rango de velocidades más amplio). El proyecto es relevante como demostración reproducible de clasificación de series temporales con PyTorch, safetensors y cuantización de tamaño mínimo, pero no está validado en máquinas reales.

La ficha se basa en la información publicada en la Hugging Face Hub; el repositorio tiene 0 descargas y 0 likes en el momento de su publicación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN 1D (red convolucional unidimensional) sobre señal cruda |
| Parámetros totales | 103.638 (según metadatos del Hub); la model card indica 103.158 para el modelo de la CNN |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 4.096 muestras a 4.096 Hz (1 segundo de señal) |
| Tipos de cuantización | No se documenta cuantización; pesos en safetensors de precisión estándar de PyTorch |
| Idiomas soportados | No disponible (modelo de clasificación de señales, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch, con `from_pretrained` de PyTorchModelHubMixin) |

## Arquitectura y entrenamiento

El modelo es una CNN 1D compacta (103.158 parámetros según la model card; 103.638 según los metadatos del Hub) que recibe directamente un tensor de 4.096 muestras a 4.096 Hz (un segundo de vibración) y devuelve 6 puntuaciones de clase. La model card no detalla el número de capas, kernels o canales, ni el detalle de la arquitectura interna: la descripción disponible es "small 1D convolutional network" que clasifica la señal cruda sin velocidad de eje ni características manuales.

El entrenamiento se realizó durante 40 épocas con AdamW sobre 1.500 señales, con aumentaciones de datos de desplazamiento aleatorio, inversión de signo y ruido añadido. La selección de la mejor época se hizo sobre 300 señales de entrenamiento reservadas, no sobre los conjuntos de test, y el modelo se compara contra una alternativa basada en características (`Alirezanamin/vibration-fault-classifier`) que requiere velocidad del eje. No se menciona RLHF, DPO ni ningún esquema de ajuste por preferencias; el dataset de entrenamiento es `Alirezanamin/synthetic-vibration-faults`.

## Capacidades

- Clasificación de señales de vibración de maquinaria rotativa en seis clases: `healthy`, `imbalance`, `inner_race`, `looseness`, `misalignment` y `outer_race`.
- Funciona con señal cruda: no requiere cálculo de características ni conocimiento de la velocidad del eje.
- Inferencia en CPU sin necesidad de GPU.
- Entrada fija de 4.096 muestras a 4.096 Hz; el usuario debe remuestrear las señales reales que no cumplan esa tasa.
- Salida con probabilidades por clase (`softmax`).
- Modelo extremadamente pequeño (0,0 GB en el repositorio), adecuado para despliegue embebido.
- No dispone de capacidades generativas, tool calling, multilingües ni de visión; es un clasificador puro.

## Casos de uso

- Monitorización de rodamientos en bancos de pruebas académicos: el modelo clasifica señales de vibración sintéticas de 1 segundo y permite reproducir los experimentos con `datasets` y `huggingface_hub`, sin necesidad de GPU.
- Prototipado rápido de pipelines de mantenimiento predictivo: al no requerir velocidad del eje ni extracción de características, se puede integrar en un script Python mínimo con PyTorch y una sola llamada a `model(...)`.
- Comparativa de enfoques de clasificación de fallos: sirve como referencia contra modelos basados en características (como `vibration-fault-classifier`) para evaluar cuándo la señal cruda es suficiente y cuándo no.
- Docencia y demostraciones sobre CNN 1D y clasificación de series temporales: por su tamaño (103.158 parámetros) y su licencia MIT, es fácil de inspeccionar, modificar y reentrenar.
- Generación de datos sintéticos y aumento: el código de entrenamiento (`python train.py <dataset folder>`) y las aumentaciones (desplazamiento, inversión, ruido) sirven de plantilla para otros conjuntos de vibración.
- Inferencia en dispositivos de bajos recursos: al ejecutarse en CPU y pesar prácticamente 0,0 GB, encaja en gateways IoT o Raspberry Pi para prototipos no críticos.
- Investigación sobre robustez a desplazamientos de dominio: el contraste entre `test` (92,7 %) y `test_shifted` (59,6 %) lo convierte en un caso de estudio para medir degradación por ruido y velocidad.

## Benchmarks y rendimiento

La model card publica exactitud de test y de `test_shifted`, además de matrices de confusión completas.

| Modelo | Requiere velocidad de eje | Exactitud test | Exactitud test_shifted |
|---|---|---|---|
| Vibration Fault CNN (este) | No | 92,7 % | 59,6 % |
| Modelo basado en características | Sí | 94,4 % | 76,2 % |

Matriz de confusión en `test` (clases: `healthy`, `imbalance`, `inner_race`, `looseness`, `misalignment`, `outer_race`):

| true \ predicted | healthy | imbalance | inner_race | looseness | misalignment | outer_race |
|---|---|---|---|---|---|---|
| healthy | 68 | 4 | 0 | 0 | 3 | 0 |
| imbalance | 9 | 64 | 0 | 1 | 1 | 0 |
| inner_race | 6 | 0 | 68 | 0 | 0 | 1 |
| looseness | 2 | 0 | 0 | 72 | 1 | 0 |
| misalignment | 5 | 0 | 0 | 0 | 70 | 0 |
| outer_race | 0 | 0 | 0 | 0 | 0 | 75 |

Matriz de confusión en `test_shifted`:

| true \ predicted | healthy | imbalance | inner_race | looseness | misalignment | outer_race |
|---|---|---|---|---|---|---|
| healthy | 74 | 0 | 1 | 0 | 0 | 0 |
| imbalance | 25 | 37 | 0 | 2 | 11 | 0 |
| inner_race | 46 | 0 | 26 | 0 | 0 | 3 |
| looseness | 22 | 0 | 0 | 53 | 0 | 0 |
| misalignment | 16 | 2 | 0 | 2 | 55 | 0 |
| outer_race | 49 | 1 | 2 | 0 | 0 | 23 |

No se han publicado otros benchmarks (F1, precisión, recall, latencia) en la información disponible, aunque la model card declara `accuracy` y `f1` como métricas en los metadatos.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; el modelo tiene 103.158 parámetros y el repositorio ocupa 0,0 GB, por lo que ocupa menos de 1 MB en memoria de inferencia.
- GPU recomendadas: no requiere GPU; la model card indica explícitamente que funciona en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU de portátil o microcontrolador con enough RAM.
- Opciones de despliegue: PyTorch (carga con `VibrationCNN.from_pretrained(path)` vía `PyTorchModelHubMixin`), `huggingface_hub.snapshot_download` y `datasets`; no se documentan exportaciones a ONNX, GGUF, TorchScript, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia por muestra debe ser de milisegundos en CPU, pero el dato no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Requiere velocidad de eje | Exactitud test | Exactitud test_shifted | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vibration Fault CNN | 103.158 | No | 92,7 % | 59,6 % | MIT | Público en Hugging Face |
| Vibration fault classifier (basado en características) | No disponible | Sí | 94,4 % | 76,2 % | No disponible | Público en Hugging Face (Alirezanamin/vibration-fault-classifier) |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (clasificación de fallos en vibración con CNN 1D).

## Limitaciones y advertencias

- Entrenado y evaluado solo con señales sintéticas simuladas; no validado en máquinas reales.
- Cubre una sola geometría de rodamiento, por lo que no se garantiza generalización a otras geometrías o sensores.
- La model card advierte explícitamente de que no debe usarse para decisiones de seguridad.
- Sesgo hacia `healthy`: en `test_shifted` la mayoría de fallos se predicen erróneamente como `healthy` (por ejemplo, 46 de 75 `inner_race` y 49 de 75 `outer_race`); no se debe confiar en un resultado `healthy` con señal ruidosa.
- Caída de rendimiento notable bajo desplazamiento de dominio: 92,7 % en `test` frente a 59,6 % en `test_shifted`.
- Entrada rígida: exactamente 4.096 muestras a 4.096 Hz; otras tasas requieren remuestreo previo.
- La model card indica 103.158 parámetros y los metadatos del Hub 103.638; la discrepancia no se explica en la documentación disponible.
- Si se conoce la velocidad del eje, la model card recomienda usar el modelo basado en características.
- Repositorio sin descargas ni likes en el momento de la publicación; no hay evidencia de uso en producción.
- Licencia MIT permite uso comercial, pero la ausencia de validación real y la advertencia de no usar en decisiones de seguridad deben respetarse en cualquier despliegue.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/alirezanamin/vibration-fault-cnn
- Modelo basado en características citado en la model card: https://huggingface.co/Alirezanamin/vibration-fault-classifier
- Dataset de entrenamiento: Alirezanamin/synthetic-vibration-faults (referenciado en la model card; no se ha proporcionado URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
