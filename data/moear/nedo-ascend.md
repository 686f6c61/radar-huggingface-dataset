# Moear/NeDO-Ascend

## Resumen

NeDO-Ascend es un repositorio de Hugging Face que documenta la ejecución del optimizador neuronal deformable NeDO (Neural Deformable Optimizer) sobre hardware Ascend 910C, junto con los pesos entrenados, las entradas de prueba, las coordenadas de referencia y las herramientas de reproducción. No es un modelo de lenguaje: es un artefacto de investigación de simulación de tela con aprendizaje, orientado a la aceleración de un solver físico sobre NPU Ascend mediante torch-npu y Warp.

El desarrollo corre a cargo del usuario Moear, que publica una integración del proyecto upstream zhojyu/nedo con un servicio FastAPI y un plugin de Blender. El checkpoint publicado (2026-12-08.pt, 462.235 bytes) es el optimizador aprendido que predice actualizaciones de vértices en la simulación de telas; el solver físico (elasticidad, colisión, autocolisión y restricciones geométricas) sigue ejecutándose en CPU.

La relevancia es doble: por un lado demuestra que la inferencia del optimizador puede acelerarse entre 1,88× y 2,05× en Ascend 910C mediante captura de grafo estático y reutilización de índices de adyacencia, manteniendo precisión bit a bit frente a la referencia Ascend; por otro, publica un conjunto inusualmente detallado de benchmarks de precisión numérica y comparativas cruzadas con CUDA, lo que lo convierte en material útil para quien evalúe portar cargas numéricas a NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Optimizador neuronal deformable (NeDO) sobre solver físico de telas; inferencia en PyTorch/torch-npu con Warp en CPU |
| Parametros totales | No disponible (el checkpoint publicado pesa 462.235 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; el optimizador ejecuta actualizaciones en FP32 en NPU con HF32 desactivado |
| Idiomas soportados | zh, en (documentación) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch `.pt` (`checkpoints/2026-12-08.pt`) más `config.yaml` y verificación SHA-256 |

## Arquitectura y entrenamiento

NeDO es un optimizador neuronal que aprende a predecir actualizaciones de posición de vértices para un solver de simulación de tela. La arquitectura concreta de la red no se detalla en la información disponible; sí se especifica que opera sobre mallas de 625 vértices con historiales de actualización de 6 amplitudes y 8 topologías distintas, y que el checkpoint procede de la versión fijada del repositorio upstream zhojyu/nedo (commit 50b39c7), sin modificaciones en pesos ni configuración.

El entrenamiento y los datos originales no se describen en la model card. La innovación publicada no está en el modelo sino en la ruta de inferencia: al activar `NEDO_NPU_GRAPH=1`, el optimizador usa captura de grafo estático, reutilización del índice de adyacencia y empaquetado de características, mientras Warp reutiliza en CPU los parámetros de lanzamiento de kernels. En una actualización de red de 625 puntos, las tareas de cómputo en dispositivo bajan de 75 a 58 y las de copia de 3 a 1; el tiempo de sincronización mediano pasa de 1.697,80 μs a 402,60 μs, y la suma de cómputo en dispositivo de 400,43 μs a 372,68 μs. Se conserva GELU basado en `erf` explícito y se desactiva HF32 en las multiplicaciones matriciales.

## Capacidades

- Predicción de actualizaciones de vértices para simulación de tela con optimizador aprendido (625 vértices en los ejemplos publicados).
- Ejecución en NPU Ascend 910C mediante torch-npu, con captura de grafo estático opcional.
- Servicio HTTP vía FastAPI (repositorio NeDO-API) con tareas asíncronas y descarga de resultados en NPZ.
- Integración con Blender mediante plugin (Blender-Kimodo-NeDO v1.0.0) para muestreo y horneado de simulaciones.
- Kernel AscendC fusionado opcional para GELU (reduce de 5 kernels de dispositivo a 1), compilado en local con CANN 9.2.1 y desactivado por defecto.
- Verificación de precisión integrada: comparación contra referencias CPU y Ascend con tolerancias documentadas.
- No soporta generación de texto, razonamiento, código, visión ni tool calling; no es un modelo de lenguaje.

## Casos de uso

- Simulación de tela en producción con Ascend: desplegar el servicio NeDO-API en un servidor con Ascend 910C para resolver prendas de ~625 vértices en 48 fotogramas, con latencias HTTP de 4,221 s (long) y 7,311 s (long2x) usando grafo y GELU fusionado.
- Integración en pipelines de Blender: usar el plugin para lanzar simulaciones desde el editor y hornear los resultados, aprovechando la reducción de tiempo frente a la ruta sin optimización.
- Evaluación de portabilidad a NPU: emplear los scripts y datos de referencia publicados para comprobar si una carga numérica concreta mantiene precisión al migrar de CUDA a Ascend.
- Benchmarking de captura de grafo: medir el impacto de `NEDO_NPU_GRAPH=1` en cargas con muchas operaciones pequeñas y dependencias de host, donde la reducción de lanzamientos y sincronizaciones es el principal beneficio.
- Validación numérica de kernels personalizados: usar la metodología de comparación contra FP32/FP64 de CPU y las tolerancias documentadas para validar variantes de GELU u otras activaciones.
- Reproducción de investigación: descargar el checkpoint, verificarlo con SHA-256 y ejecutar `pixi run --locked prepare` para reconstruir el entorno completo y repetir los benchmarks.
- Pruebas cruzadas en GPU de consumo: ejecutar `benchmark.py` en una RTX 4070 Laptop (0,625 s por muestra en los ejemplos) para comparar comportamiento entre plataformas.

## Benchmarks y rendimiento

Resultados publicados en Ascend 910C (Linux ARM64, CANN 9.2.1, torch 2.12.0+cpu, torch-npu 2.12.0.post3, Warp 1.18; mediana de 3 medidas tras 1 calentamiento, HTTP de extremo a extremo):

| Muestra | Llamadas al optimizador | Sin optimizar | Optimizado | Aceleración | Distancia máxima de vértice vs. referencia Ascend |
|---|---:|---:|---:|---:|---:|
| long | 2.800 | 8,359 s | 4,441 s | 1,88× | 0 mm |
| long2x | 5.600 | 15,590 s | 7,600 s | 2,05× | 0 mm |

Con GELU fusionado AscendC, sobre grafo ya activado: long de 4,388 s a 4,221 s y long2x de 7,598 s a 7,311 s; el tiempo mediano del grafo completo de 625 vértices baja de 424,00 μs a 388,43 μs.

Precisión frente a CPU: en 48 grupos de red (8 topologías × 6 amplitudes), la diferencia absoluta máxima del vector de actualización es 1,45e-8 y la escala logarítmica 2,86e-6, dentro de `torch.testing.assert_close` con tolerancias 1e-8/1e-3. El chequeo relativo estricto adicional da 19/48 grupos por encima del umbral, de los cuales 13 son de gradiente cero o vértices fijos.

Comparativa cruzada con CUDA: frente a una resolución por defecto en CUDA, las distancias 3D máximas son 1,782 mm (long) y 0,560 mm (long2x); la repetibilidad de la ruta CUDA antigua muestra hasta 2,543 mm de diferencia por coordenada en long. En RTX 4070 Laptop, la mediana HTTP es 0,625 s por muestra, con picos de 2,085–2,583 mm (long) y 0,566–0,940 mm (long2x).

## Requisitos de hardware

- Inferencia objetivo: Ascend 910C con CANN 9.2.1, torch 2.12.0+cpu y torch-npu 2.12.0.post3; también validado en NVIDIA RTX 4070 Laptop con PyTorch 2.14.1+cu126 y Warp 1.20.
- VRAM: no disponible; el checkpoint es de 462.235 bytes y la carga principal es el solver físico en CPU.
- CPU: el solver (elasticidad, colisión, autocolisión, restricciones geométricas) y Warp se ejecutan en CPU; ampliar la NPU no elimina ese coste.
- Despliegue: imagen de contenedor GHCR con el servicio NeDO-API, o entorno Pixi (`pixi run --locked prepare`) para ejecución desde fuente.
- Extensiones opcionales: kernel AscendC fusionado compilado en local, validado solo en `Ascend910_9362`.
- Latencia: 4,221 s y 7,311 s por petición HTTP completa en los ejemplos publicados; 0,625 s en RTX 4070 Laptop.

## Comparativa con modelos similares

| Sistema | Plataforma | Enfoque | Aceleración publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeDO-Ascend | Ascend 910C | Grafo estático + reutilización de índices | 1,88×–2,05× | Apache-2.0 | Pesos y benchmarks públicos |
| NeDO upstream (zhojyu/nedo) | CPU/CUDA | Implementación de referencia | Línea base | Apache-2.0 | Repositorio público |
| Kimodo-Ascend | Ascend | Integración relacionada del mismo autor | No disponible | No disponible | Hugging Face |

No se dispone de comparativas con otros optimizadores neuronales de simulación de tela en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; etiquetarlo como LLM sería incorrecto.
- Requiere el solver físico y el código fuente compatible; el checkpoint por sí solo no ejecuta la simulación.
- El solver físico permanece en CPU, por lo que el escalado de la NPU tiene techo en estas cargas.
- El chequeo relativo estricto da 19/48 grupos fuera de umbral; la mayoría son casos degenerados (gradiente cero o vértices fijos), pero conviene revisar el informe antes de asumir equivalencia exacta.
- Las comparaciones con CUDA dependen de la configuración de reducción en coma flotante y no demuestran equivalencia en animaciones largas o prendas complejas.
- El kernel AscendC fusionado está desactivado por defecto y solo se validó en un modelo de dispositivo concreto.
- El uso de `erfc` en la variante fusionada rompe la coincidencia bit a bit con la referencia Ascend (0/48) y cambia 47/48 fotogramas en las trayectorias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay pipeline declarado ni resultados de benchmarks de terceros.
- La licencia Apache-2.0 permite uso comercial, pero el `NOTICE` debe respetarse y la ruta upstream exige mantener la atribución.

## Enlaces

- Hugging Face: https://huggingface.co/Moear/NeDO-Ascend
- README en inglés: https://huggingface.co/Moear/NeDO-Ascend/blob/main/README.en.md
- Checkpoint: https://huggingface.co/Moear/NeDO-Ascend/resolve/main/checkpoints/2026-12-08.pt
- Repositorio NeDO-API: https://github.com/Moeary/NeDO-API
- Plugin de Blender: https://github.com/Moeary/Blender-Kimodo-NeDO/releases/tag/v1.0.0
- Kimodo-Ascend: https://huggingface.co/Moear/Kimodo-Ascend
- Upstream NeDO: https://github.com/zhojyu/nedo
- Commit fijado upstream: https://github.com/zhojyu/nedo/tree/50b39c715a5ccbe2599a58eaea6a425e58de780c
- Benchmarks de grafo: https://huggingface.co/Moear/NeDO-Ascend/blob/main/benchmarks/graph-on.json y https://huggingface.co/Moear/NeDO-Ascend/blob/main/benchmarks/graph-off.json
- Precisión de red: https://huggingface.co/Moear/NeDO-Ascend/blob/main/benchmarks/network-precision.json
- Experimento GELU: https://huggingface.co/Moear/NeDO-Ascend/blob/main/benchmarks/gelu-experiment.json
- Extensión AscendC: https://github.com/Moeary/NeDO-API/blob/46884b78a34c4ad05b7264f126f895a8d664fddb/experiments/ascendc_gelu/README.md
