# Civimatica/blue-marble-burn-1.1beta

## Resumen

Blue Marble Burn 1.1 beta es un modelo de segmentación de cicatrices de incendio (burn scars) sobre imágenes del satélite Sentinel-2, desarrollado por Civimatica. Forma parte de la familia Blue Marble, orientada a observación de la Tierra en el borde (edge AI): todos los modelos están diseñados para ejecutarse íntegramente en int8 sobre la NPU Qualcomm Dragonwing QCS8275 del dispositivo Arduino VENTUNO Q. Esta versión beta incluye únicamente los tamaños nano, small y medium, que son los que superan a los modelos 1.0 publicados previamente.

El modelo resuelve una tarea binaria de segmentación semántica: dado un mosaico de 13 bandas de Sentinel-2 L1C, predice para cada píxel si está quemado o no. La arquitectura y el formato de entrada/salida se mantienen idénticos a la versión 1.0, lo que facilita la sustitución directa de los pesos. Los tamaños van desde 0,191 M hasta 13,46 M de parámetros, con latencias de 3,4 a 10,1 ms por mosaico de 512x512 en la NPU de referencia.

La relevancia actual radica en su enfoque de despliegue extremo: modelos de menos de 15 MB en int8 que caben en hardware de bajo consumo y permiten monitorización de incendios en campo sin depender de conectividad a la nube. La licencia Apache-2.0 y la disponibilidad de pesos en safetensors, ONNX y DLC compilado facilitan tanto la evaluación como el ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red de segmentación propia, definida en `models.py`; misma arquitectura que la familia 1.0) |
| Parametros totales | 0,191 M (nano), 2,40 M (small), 13,46 M (medium) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija de mosaicos 512x512, H y W múltiplos de 16) |
| Tipos de cuantizacion | int8 (ONNX y DLC), fp32 (ONNX y safetensors) |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8), DLC (Qualcomm QNN para QCS8275) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que se define en el fichero `models.py` del repositorio y que es idéntica a la de la familia 1.0. Se trata de una red de segmentación binaria que recibe 13 bandas de Sentinel-2 L1C (B01 a B12, incluyendo B8A y B10) normalizadas con medias y desviaciones estándar fijas, y devuelve logits `[1, 2, H, W]` para las clases no quemado y quemado. Las bandas ausentes en otros sensores deben rellenarse con 0 tras la normalización. Para productos Sentinel-2 desde 2022 (processing baseline 04.00 o superior) se aplica un recorte `dn - 1000` antes de normalizar.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o ajuste por preferencias (poco habituales en segmentación). El benchmark de referencia es HLS Burn Scars, con 264 escenas en el split de validación oficial; el autor advierte que no existe split de test separado y que la validación se usó tanto para seleccionar checkpoints como para elegir entre 1.0 y 1.1, lo que introduce un sesgo de selección a tener en cuenta. La innovación técnica destacable es la compilación completa a int8 con todas las operaciones mapeadas a la NPU (75/75 en nano, 129/129 en small, 223/223 en medium), sin caídas a CPU.

## Capacidades

- Segmentación binaria de cicatrices de incendio píxel a píxel sobre imágenes Sentinel-2 L1C de 13 bandas.
- Entrada de mosaicos de 512x512 (dimensiones múltiplos de 16) y salida de logits con dos clases.
- Inferencia int8 completa en NPU Qualcomm QCS8275, con perfil de operaciones publicado por el autor.
- Ejecución en CPU/GPU mediante ONNX Runtime con los modelos fp32 o int8.
- Ajuste fino posible a partir de los pesos safetensors y el `config.json` incluidos.
- Soporte de bandas faltantes de otros sensores mediante relleno con 0 tras normalización.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de segmentación.

## Casos de uso

- Monitorización de incendios en el borde: desplegar el modelo nano o small en el Arduino VENTUNO Q para detectar cicatrices de incendio en campo con latencias de 3,4 a 5,2 ms por mosaico, sin conexión a la nube.
- Procesamiento por lotes de archivos históricos Sentinel-2: usar el modelo medium en ONNX Runtime sobre CPU/GPU para reanalizar series temporales de cicatrices y generar mapas de recuperación de vegetación.
- Alerta temprana en estaciones remotas: integrar el DLC compilado en nodos alimentados por energía solar que reciban recortes de Sentinel-2 vía enlace satelital de baja tasa y emitan avisos cuando la proporción de píxeles quemados supere un umbral.
- Validación y control de calidad de productos de incendios: comparar las salidas del modelo con cartografías oficiales para detectar discrepancias en zonas de sombra o nubosidad.
- Investigación en teledetección: ajustar fino los pesos safetensors con datos locales (por ejemplo, otras regiones o sensores) para estudiar la transferibilidad de la segmentación de cicatrices.
- Sistemas embebidos de bajo consumo en drones o boyas: el tamaño int8 de 0,36 MB del modelo nano permite incluirlo en firmware con memoria muy limitada para clasificación rápida de parches.
- Evaluación reproducible de modelos de segmentación: el script `evaluate.py` del repositorio permite re-puntuar cualquier modelo sobre el benchmark público HLS Burn Scars, útil para comparativas internas.

## Benchmarks y rendimiento

Resultados sobre el split de validación oficial de HLS Burn Scars (264 escenas), según la model card:

| Tamano | Parametros | mIoU fp32 (1.0 → 1.1) | mIoU int8 (1.0 → 1.1) | Latencia VENTUNO Q (1.0 → 1.1) | Ops en NPU |
|---|---:|---:|---:|---:|---:|
| nano | 0,191 M | 88,1 → 88,4 | 87,9 → 88,2 | 3,4 → 3,4 ms | 75/75 |
| small | 2,40 M | 89,5 → 89,8 | 89,4 → 89,8 | 5,2 → 5,2 ms | 129/129 |
| medium | 13,46 M | 89,0 → 90,5 | 87,7 → 90,6 | 10,1 → 10,1 ms | 223/223 |

El autor indica que el mIoU esperado para `small/` al ejecutar `evaluate.py` es 89,84 (fp32) y 89,77 (int8). La latencia corresponde a un mosaico de 512x512 en el perfil on-device del Arduino VENTUNO Q. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: despreciable. Los modelos int8 ocupan 0,36 MB (nano), 2,86 MB (small) y 14,58 MB (medium); los fp32 son aproximadamente cuatro veces mayores.
- GPU recomendadas: cualquier GPU moderna sirve para inferencia; para el tamaño medium, una RTX 4090 o superior ofrece margen sobrado, aunque el modelo está pensado para CPU y NPU.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con NPU dedicada.
- Despliegue: ONNX Runtime (fp32 e int8), runtime QNN de Qualcomm con el fichero DLC en el QCS8275, y PyTorch con safetensors para ajuste fino. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 3,4 ms (nano), 5,2 ms (small) y 10,1 ms (medium) por mosaico de 512x512 en la NPU QCS8275 según el perfil publicado. No se proporcionan cifras de throughput en CPU/GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Blue Marble Burn 1.1 beta (medium) | 13,46 M | Mosaicos 512x512, 13 bandas | mIoU 90,5 fp32 / 90,6 int8 en HLS Burn Scars | Apache-2.0 | Hugging Face, ONNX, DLC |
| Blue Marble Burn 1.0 (referencia del autor) | No disponible por tamaño | Misma entrada | Inferior en nano, small y medium según la tabla del autor | Apache-2.0 | Hugging Face |
| Otros modelos de segmentación de cicatrices Sentinel-2 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de comparativas con modelos de terceros de la misma categoría, por lo que la comparación se limita a la versión 1.0 del propio autor.

## Limitaciones y advertencias

- Es una versión beta: solo cubre los tamaños nano, small y medium; para el resto de tamaños debe usarse la versión 1.0.
- El benchmark HLS Burn Scars no tiene split de test independiente; la validación se usó para seleccionar checkpoints y decidir entre 1.0 y 1.1, lo que puede inflar las métricas reportadas.
- El modelo está entrenado específicamente para Sentinel-2 L1C; otras fuentes requieren rellenar bandas ausentes con 0 y pueden degradar la precisión.
- Los productos Sentinel-2 anteriores a 2022 (processing baseline anterior a 04.00) no deben recibir el recorte `dn - 1000`; aplicarlo de forma incorrecta altera la normalización.
- No se documentan sesgos geográficos, de estación o de tipo de vegetación; al ser un modelo de teledetección, su rendimiento puede variar fuera de las regiones representadas en HLS Burn Scars.
- Riesgo de falsos positivos en superficies oscuras (agua, sombras, suelos desnudos) inherente a la segmentación binaria; se recomienda umbral y validación por zona.
- La licencia Apache-2.0 permite uso comercial, pero el modelo contiene datos modificados de Copernicus Sentinel, sujetos a sus propios términos de atribución.
- No se especifican requisitos de memoria ni latencias en CPU/GPU, solo en la NPU QCS8275.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Civimatica/blue-marble-burn-1.1beta
- Familia Blue Marble Burn 1.0: https://huggingface.co/Civimatica/blue-marble-burn
- Perfil del autor en Hugging Face: https://huggingface.co/Civimatica
- Benchmark HLS Burn Scars: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada (el repositorio incluye `models.py` y `evaluate.py`)
