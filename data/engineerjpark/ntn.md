# engineerJPark/NTN

## Resumen

NTN (No Thing, Nothing) es un modelo de segmentacion semantica de nubes de puntos LiDAR orientado a la generalizacion de dominio en condiciones meteorologicas adversas. Lo desarrolla el equipo KAIST CVML y se presenta en el articulo "No Thing, Nothing" aceptado en CVPR 2025 (arXiv:2503.15910). El modelo resuelve el problema de la degradacion de la segmentacion LiDAR cuando el sensor opera bajo lluvia, nieve o niebla, un escenario habitual en conduccion autonoma y robotica de exterior donde los modelos entrenados en condiciones limpias pierden precision de forma acusada.

Tecnicamente es un backbone MinkUNet18 (red convolucional dispersa sobre vóxeles para nubes de puntos) combinado con el mecanismo NTN propuesto por los autores. Los pesos publicados se entrenan en SemanticKITTI y se evaluan en el split de validacion de SemanticSTF (250 escaneos con meteorologia adversa), alcanzando un mIoU de 38,86 en ese benchmark. La relevancia actual radica en que aborda explicitamente el domain generalization para LiDAR, un area donde la mayoria de los modelos pierden entre 20 y 40 puntos de mIoU al transferir de clima limpio a clima adverso.

El repositorio de Hugging Face contiene unicamente el checkpoint de pesos (formato PyTorch `.pth`), no un pipeline de inferencia empaquetado. Es un artefacto de investigacion reproducible, con licencia Apache 2.0, pensado para integrarse en el codigo oficial del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MinkUNet18 (convolucion dispersa 3D) + modulo NTN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no secuencial) |
| Tipos de cuantizacion | no disponible (checkpoint en precision original PyTorch) |
| Idiomas soportados | no aplica (modelo de percepcion, sin modalidad de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pth` (`best_miou.pth`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone MinkUNet18, una U-Net con convoluciones dispersas sobre vóxeles (Minkowski Engine) disenada para nubes de puntos LiDAR. Sobre esta base, los autores incorporan el mecanismo NTN, cuyo objetivo es mejorar la robustez frente a cambios de dominio (clima, sensor, densidad de puntos) sin requerir etiquetas del dominio objetivo. El checkpoint publicado corresponde a un entrenamiento supervisado en SemanticKITTI y evaluacion zero-shot en SemanticSTF.

Los detalles exactos del dataset de entrenamiento (numero de escaneos, aumentaciones, esquema de optimizacion) y del modulo NTN no estan recogidos en la model card; deben consultarse en el articulo arXiv:2503.15910. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, lo cual es esperable en un modelo de segmentacion.

## Capacidades

- Segmentacion semantica de nubes de puntos LiDAR en 3D (asignacion de clase por punto: coche, peaton, vegetacion, edificio, etc.).
- Generalizacion de dominio: entrenado en clima limpio (SemanticKITTI) y evaluado en condiciones adversas (SemanticSTF: lluvia, nieve, niebla).
- Procesamiento de nubes de puntos dispersas mediante convoluciones sobre vóxeles.
- Inferencia sobre escaneos LiDAR individuales (no secuencial, no temporal).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente perceptivo.
- No dispone de modo thinking, vision 2D, audio ni generacion de texto.

## Casos de uso

- Percepcion en conduccion autonoma bajo lluvia o nieve: el modelo segmenta la escena LiDAR manteniendo un mIoU de 38,86 en SemanticSTF, lo que permite clasificar obstaculos (vehiculos, peatones) cuando el clima degrada las lecturas del sensor.
- Robotica de exterior en entornos adversos: robots de reparto o inspeccion que operan con LiDAR en condiciones de niebla pueden usar el modelo como modulo de segmentacion robusto sin reentrenar por cada dominio.
- Etiquetado asistido de datos LiDAR: usar el modelo como preanotador en pipelines de anotacion semantica de nubes de puntos, reduciendo el coste manual en escenas con meteorologia variada.
- Investigacion en domain generalization: servir de baseline reproducible (con SHA-256 del checkpoint) para comparar metodos de adaptacion de dominio en segmentacion LiDAR.
- Fusion sensorica en vehiculos: integrar la salida de segmentacion como entrada a modulos de planificacion o seguimiento de objetos en sistemas ADAS.
- Benchmarking de robustez: evaluar la degradacion de otros modelos LiDAR comparando sus resultados contra el mIoU de referencia en SemanticSTF val.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| SemanticSTF val (250 escaneos, clima adverso) | mIoU | 38,86 |

El unico dato de rendimiento publicado en la informacion disponible es el mIoU en SemanticSTF val. No se proporcionan resultados en SemanticKITTI val/test, ni comparaciones numericas con otros metodos en la model card. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser un MinkUNet18 con convoluciones dispersas, el consumo depende del numero de vóxeles activos por escaneo y suele ser moderado (tipicamente por debajo de 8-12 GB en GPUs consumer para un solo escaneo).
- GPU recomendadas: no disponible de forma explicita; Minkowski Engine requiere CUDA y es compatible con GPUs NVIDIA (RTX 3090/4090, A100, H100).
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido del backbone, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision 3D). El despliegue se realiza mediante el codigo oficial del repositorio `kaist-cvml/ButterflyEffect-NTN` con el script `tools/test_stf.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Evaluacion adversa | Licencia |
|---|---|---|---|---|
| NTN (MinkUNet18) | CNN dispersa 3D + domain generalization | SemanticKITTI | SemanticSTF val mIoU 38,86 | Apache 2.0 |
| MinkUNet18 (baseline) | CNN dispersa 3D | SemanticKITTI | no disponible en esta ficha | codigo abierto (Minkowski Engine) |
| Cylinder3D | CNN cilindrica 3D | SemanticKITTI | no disponible en esta ficha | codigo abierto |
| SPVCNN | CNN dispersa 3D | SemanticKITTI | no disponible en esta ficha | codigo abierto |

No se dispone en la informacion proporcionada de resultados numericos de los modelos alternativos en SemanticSTF, por lo que la comparacion cuantitativa directa no es posible. La comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en SemanticKITTI (clima limpio, sensor Velodyne HDL-64E); su rendimiento en otros sensores o densidades de puntos no esta documentado.
- El mIoU de 38,86 en SemanticSTF es notablemente inferior al tipico rendimiento en clima limpio, lo que refleja la dificultad del dominio adverso; no debe interpretarse como precision alta en produccion.
- Riesgo de sesgo hacia las clases y escenas presentes en SemanticKITTI (entorno urbano aleman), con posible degradacion en otras geografias o clases no representadas.
- No hay informacion sobre calibracion de incertidumbre ni sobre falsos positivos/negativos por clase.
- Licencia Apache 2.0 permite uso comercial, pero el codigo dependiente (Minkowski Engine, mmdetection3d) tiene sus propias licencias que deben verificarse.
- El repositorio de Hugging Face solo contiene el checkpoint; no incluye pipeline de inferencia, tokenizer ni configuracion, por lo que es necesario clonar el repositorio oficial y ejecutar `./setup.sh`.
- No apto para tareas de texto, razonamiento o generacion: cualquier uso fuera de segmentacion LiDAR 3D no esta soportado.

## Enlaces

- Hugging Face: https://huggingface.co/engineerJPark/NTN
- Paper (arXiv): https://arxiv.org/abs/2503.15910
- Codigo oficial: https://github.com/kaist-cvml/ButterflyEffect-NTN
- Instrucciones de test: `test_ntn/README.md` dentro del repositorio de codigo
