# anguoyang/depth-anything-v2-small-rknn-rk3588

## Resumen

Depth Anything V2 Small — RKNN for RK3588 es una conversión a formato RKNN del modelo de estimación de profundidad monocular Depth Anything V2 Small, orientada a ejecutarse en la NPU integrada en los SoC Rockchip RK3588. Lo publica el usuario anguoyang, y se basa en el ONNX oficial fp32 de `onnx-community/depth-anything-v2-small`, convertido con rknn-toolkit2 2.3.2 y con entrada estática de 518×518 píxeles. El modelo es un transformer de visión para predicción de profundidad relativa densa, pensado para despliegue en dispositivos de borde (edge AI) con aceleración NPU en lugar de GPU.

Su relevancia radica en que, a fecha de publicación (noviembre de 2026), no existía una build RK3588 de Depth Anything V2 en Hugging Face (sí había builds de V3 para el acelerador RK1828), y este repositorio se publica acompañado de mediciones independientes en dispositivo y de una comprobación de consistencia numérica frente a la referencia ONNX en CPU. El artefacto pesa aproximadamente 60,3 MB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión para estimación de profundidad monocular (Depth Anything V2 Small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 518×518 píxeles) |
| Tipos de cuantizacion | no cuantizado (FP); conversión con rknn-toolkit2 2.3.2 sin cuantización |
| Idiomas soportados | no disponible (no aplica; tarea visual) |
| Licencia | Apache-2.0 |
| Formato de pesos | RKNN (`.rknn`), derivado de ONNX fp32 |

## Arquitectura y entrenamiento

El modelo subyacente es Depth Anything V2 Small, un modelo de estimación de profundidad monocular basado en un backbone transformer de visión que produce un mapa de profundidad relativa denso a partir de una única imagen RGB. En esta build, la entrada es un tensor uint8 NHWC redimensionado a 518×518 píxeles, con la media y la desviación estándar de ImageNet plegadas dentro del grafo RKNN. La salida es un mapa de profundidad relativa de 518×518 en coma flotante.

La conversión se realizó a partir del ONNX fp32 oficial de `onnx-community/depth-anything-v2-small` mediante rknn-toolkit2 2.3.2, con entrada estática de 518×518 y sin cuantización posterior. El registro de compilación contiene 5 entradas `Unknown op target: 0` (también observadas en conversiones de torres de visión de Qwen); según el autor, el modelo se ejecuta correctamente en dispositivo con salida determinista entre sesiones. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO), ya que la model card de esta build no la detalla.

## Capacidades

- Estimación de profundidad monocular densa a partir de una única imagen RGB.
- Salida de mapa de profundidad relativa de 518×518 en coma flotante.
- Ejecución acelerada en la NPU de los SoC Rockchip RK3588, con reparto en 3 núcleos NPU.
- Inferencia determinista en dispositivo entre sesiones independientes.
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües, al ser un modelo puramente visual de una sola tarea.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Robótica móvil en borde: el modelo permite obtener un mapa de profundidad relativa a 518×518 en aproximadamente 696 ms por imagen en la NPU de un RK3588, suficiente para navegación reactiva o evitación de obstáculos en robots con restricciones de consumo y sin GPU.
- Cámaras de vigilancia o domótica con SoC Rockchip: integración de la estimación de profundidad en pipelines de vídeo locales para segmentar primer plano y fondo, detección de intrusiones o análisis de escenas sin enviar imágenes a la nube.
- Drones y vehículos no tripulados de bajo coste: la inferencia en NPU con latencia de ~0,7 s por fotograma permite estimación de distancia relativa en tareas de seguimiento o aterrizaje asistido en plataformas con RK3588.
- Realidad aumentada en dispositivos de borde: generación de mapas de profundidad para inserción de objetos virtuales o efectos de desenfoque de fondo en tiempo casi real, aprovechando el bajo consumo de la NPU.
- Automatización industrial y control de calidad: medición de profundidad relativa en líneas de montaje para detectar piezas ausentes, alturas anómalas o apilamientos, ejecutándose localmente en controladores basados en RK3588.
- Prototipado e investigación en edge AI: el repositorio incluye `measurements.json`, `SHA256SUMS` y una imagen de ejemplo (`example_depth_astronaut.png`) que permiten reproducir y validar la conversión RKNN frente a la referencia ONNX en CPU, útil como plantilla para convertir otros modelos de visión a RK3588.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Inferencia de una imagen, 518×518, FP, 3 nucleos NPU | 696,11 ms (mediana de 3 medianas de sesión: 701,74 / 669,94 / 696,11 ms) |
| Carga del modelo (carga + inicialización del runtime) | ~250 ms |
| Consistencia frente a ONNX en CPU (imagen de demo) | Pearson 1,0000; Spearman 0,9954; error relativo mediano 1,54% |
| Tamano del artefacto | 60.296.260 bytes (SHA-256 en `SHA256SUMS`) |

Protocolo de medición: 3 sesiones independientes de proceso, 1 ejecución de calentamiento y 5 ejecuciones cronometradas por sesión; carga de la placa entre 1,83 y 2,03 (placa compartida). Los datos completos están en `measurements.json`. No se han publicado resultados de benchmarks estándar (como MMLU, HumanEval o GSM8K) en la información disponible, ya que no aplican a un modelo de estimación de profundidad.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en la NPU del SoC RK3588, no en GPU. El artefacto RKNN ocupa aproximadamente 60,3 MB.
- GPU recomendadas: no aplica; el destino es la NPU integrada en Rockchip RK3588 (3 núcleos NPU utilizados en las mediciones).
- Cabe en consumer GPU: no aplica; el despliegue previsto es en dispositivo de borde con RK3588.
- Opciones de despliegue: runtime RKNN de Rockchip (rknn-toolkit2 / librería rknnlite) sobre RK3588; la referencia de validación es el ONNX en CPU.
- Latencia y throughput estimados: ~696 ms por imagen de 518×518 en FP con 3 núcleos NPU; carga del modelo ~250 ms. El throughput equivale a aproximadamente 1,4 imágenes por segundo en esas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything V2 Small — RKNN RK3588 (este) | no disponible | Imagen 518×518 | ~696 ms/imagen en NPU RK3588; Pearson 1,0000 vs ONNX CPU | Apache-2.0 | Hugging Face (anguoyang) |
| Depth Anything V2 Small (ONNX oficial) | no disponible | Imagen 518×518 | Referencia CPU ONNX; sin medición NPU publicada aquí | Apache-2.0 (solo Small; Base/Large CC-BY-NC) | Hugging Face (onnx-community) |
| Depth Anything V3 (builds RK1828) | no disponible | no disponible | no disponible | no disponible | Hugging Face (para acelerador RK1828, no RK3588) |

## Limitaciones y advertencias

- La salida es profundidad relativa, no métrica absoluta; no proporciona distancias calibradas en metros sin un paso adicional de calibración.
- El preprocesador de referencia de esta build redimensiona directamente a 518×518, mientras que el preprocesador oficial mantiene la relación de aspecto con relleno (padding); los resultados pueden diferir ligeramente si se compara con el pipeline oficial.
- El registro de compilación contiene 5 entradas `Unknown op target: 0`; aunque el autor indica ejecución correcta y determinista en dispositivo, conviene validar en el hardware concreto antes de producción.
- Las mediciones se realizaron en una placa compartida con carga entre 1,83 y 2,03, por lo que la latencia puede variar según la carga del sistema.
- Solo el modelo Small de Depth Anything V2 es Apache-2.0; las variantes Base y Large tienen licencia CC-BY-NC, lo que restringe su uso comercial.
- No se dispone de información sobre sesgos, riesgo de alucinación en el sentido textual (no aplica) ni sobre el dataset de entrenamiento original en esta model card.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue depende del runtime RKNN de Rockchip y de las condiciones de uso de dicho SDK.

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/depth-anything-v2-small-rknn-rk3588
- Modelo base ONNX: https://huggingface.co/onnx-community/depth-anything-v2-small
- Solicitudes de evaluación e integración (autor): https://forwarddeployedge.com/solutions/evaluation/
