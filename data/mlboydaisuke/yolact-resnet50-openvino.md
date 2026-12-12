# mlboydaisuke/YOLACT-ResNet50-OpenVINO

## Resumen

YOLACT-ResNet50-OpenVINO es una conversión del modelo de segmentación de instancias YOLACT con backbone ResNet-50, empaquetada en formato OpenVINO IR (fp32) y con un blob precompilado para la NPU Intel (Intel AI Boost). El autor, mlboydaisuke, parte del modelo `litert-community/YOLACT-ResNet50-LiteRT` y lo exporta a ONNX (tf2onnx 1.17.0, opset 17) para después generar el IR de OpenVINO y el blob de NPU. Su relevancia radica en que permite ejecutar segmentación de instancias en hardware Intel (NPU, iGPU y CPU) sin necesidad de GPU dedicada, con una latencia medida de 16,29 ms por inferencia en la NPU de un Core Ultra 9 386H.

El modelo resuelve la tarea de segmentación de instancias (detección de objetos más máscaras por instancia) y no es un modelo de lenguaje: no genera texto ni razona. Se trata de un artefacto de despliegue orientado a inferencia en el borde (edge) sobre plataformas Intel, con pesos fp32 y un blob específico para una versión concreta de OpenVINO (2026.4.1) y del driver de NPU (32.0.100.4841).

La ficha se basa exclusivamente en la información publicada en la model card; los datos no presentes se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLACT con backbone ResNet-50 (segmentación de instancias) |
| Parametros totales | no disponible (pesos ONNX de 124.705.334 bytes; IR fp32 de 124.471.816 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32 (IR de OpenVINO); blob de NPU precompilado; no se documentan otros formatos cuantizados |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (`yolact.xml` + `yolact.bin`) y blob de NPU (`yolact.blob`) |

## Arquitectura y entrenamiento

YOLACT (You Only Look At Coefficients) es un detector de instancias de una sola etapa que predice, por cada objeto detectado, un conjunto de coeficientes que se combinan linealmente con prototipos de máscara para generar la segmentación por instancia. En esta conversión el backbone es ResNet-50, según el nombre del modelo y el modelo base `litert-community/YOLACT-ResNet50-LiteRT`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o imágenes, ni sobre procesos de ajuste (RLHF, DPO u otros), ya que la model card se centra en el proceso de conversión y despliegue. La innovación técnica documentada es la exportación a ONNX con tf2onnx 1.17.0 (opset 17), la generación de IR de OpenVINO con pesos fp32 y la compilación de un blob para la NPU Intel con OpenVINO 2026.4.1 y driver de NPU 32.0.100.4841. Se verificó que la salida del ONNX coincide con la del `.tflite` original (coseno ≥ 0,9999 en todas las salidas).

## Capacidades

- Segmentación de instancias: genera máscaras por instancia además de las detecciones de objetos.
- Detección de objetos: salidas de cajas, puntuaciones de clase y coeficientes de máscara.
- Inferencia en hardware Intel: NPU (Intel AI Boost), iGPU (Intel Graphics) y CPU mediante OpenVINO.
- Ejecución con blob precompilado en NPU, sin compilación en tiempo de carga (`import_model`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la segmentación.

## Casos de uso

- Segmentación de instancias en el borde: desplegar el blob en la NPU de un portátil o mini-PC con Core Ultra para separar objetos en imágenes en tiempo real (16,29 ms por inferencia), sin GPU dedicada.
- Visión artificial industrial: inspección de piezas o conteo de objetos en líneas de producción usando la NPU para liberar la CPU y la GPU del sistema.
- Robótica y vehículos autónomos ligeros: percepción de obstáculos y segmentación de escenas en plataformas Intel de bajo consumo, donde la latencia de 16 ms es adecuada para bucles de control.
- Análisis de imágenes en aplicaciones de escritorio: integrar el IR de OpenVINO en herramientas Windows que necesiten segmentar imágenes sin depender de CUDA.
- Prototipado rápido en CPU: usar el IR fp32 con OpenVINO en CPU como referencia para validar pipelines antes de pasar a la NPU.
- Investigación y evaluación de despliegue: comparar latencia y precisión entre NPU, iGPU y CPU con el mismo grafo y las mismas entradas, gracias a los scripts y registros publicados en el repositorio del autor.

## Benchmarks y rendimiento

| Procesador | Runtime | Fichero | Latencia (ms) | Carga (s) | Verificación de salida |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob de `npu/` (`import_model`) | 16,29 | 0,04 | PASS (cos ≥ 0,9999) |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | no ejecutado | no disponible | no ejecutado |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | no ejecutado | no disponible | no ejecutado |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 del `.onnx` (no incluida) | no ejecutado | no disponible | no ejecutado |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | `.onnx` | no ejecutado | no disponible | no ejecutado |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | `.onnx` | no ejecutado | no disponible | no ejecutado |
| Core Ultra 9 386H CPU | OpenVINO 2026.4.1 | `.onnx`, f32 | referencia | no disponible | referencia (ONNX Runtime no carga el fichero) |

No se han publicado resultados de benchmarks de precisión (mAP, mask AP, etc.) en la información disponible. La comparación de salidas frente al `.tflite` original dio coseno ≥ 0,9999 en todas las salidas.

## Requisitos de hardware

- VRAM/RAM estimada: el IR fp32 ocupa 124.471.816 bytes (~119 MiB) más 789.193 bytes de XML; el blob de NPU ocupa 71.868.566 bytes (~69 MiB). El repositorio completo pesa 0,3 GB.
- GPU recomendadas: no se documentan requisitos de GPU dedicada; el modelo está orientado a NPU Intel AI Boost, iGPU Intel Graphics y CPU Intel.
- Consumer GPU: el autor probó una RTX 5080 Laptop (95 W) con ONNX Runtime y CUDA EP, pero las ejecuciones figuran como "no ejecutado". No hay datos de funcionamiento en GPU de consumo.
- Despliegue: OpenVINO 2026.4.1 (NPU, iGPU, CPU); ONNX Runtime 1.31.1 no carga el `.onnx` (error de inferencia de formas en el nodo Add `__main__.Wrap/yolact.Yolact_n/yolact.FPN_fpn;3`).
- Latencia: 16,29 ms por inferencia en la NPU de un Core Ultra 9 386H (mediana de 30 ejecuciones tras 5 de calentamiento), con carga del blob en 0,04 s.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Licencia | Despliegue | Latencia documentada |
|---|---|---|---|---|---|
| YOLACT-ResNet50-OpenVINO | YOLACT + ResNet-50 | ONNX, OpenVINO IR, blob NPU | MIT | OpenVINO en NPU/iGPU/CPU Intel | 16,29 ms en NPU (Core Ultra 9 386H) |
| litert-community/YOLACT-ResNet50-LiteRT (modelo base) | YOLACT + ResNet-50 | LiteRT (`.tflite`) | MIT | LiteRT en CPU y aceleradores compatibles | no disponible en la información |
| dbolya/yolact-resnet50 (upstream) | YOLACT + ResNet-50 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de precisión ni de latencia de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, licencia y plataforma de despliegue.

## Limitaciones y advertencias

- El blob de NPU está compilado para OpenVINO 2026.4.1 y driver de NPU 32.0.100.4841; en otras versiones `import_model` puede rechazarlo y es necesario compilar el IR en la máquina destino.
- ONNX Runtime 1.31.1 no puede cargar `yolact.onnx` (fallo de inferencia de formas en el nodo Add del FPN); es necesario usar OpenVINO.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; no obstante, al ser un modelo de visión, puede heredar sesgos del dataset de entrenamiento original, que no se detalla.
- No se han publicado métricas de precisión (mAP, mask AP) en la información disponible; no se puede evaluar la calidad de la segmentación a partir de la model card.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo upstream `dbolya/yolact-resnet50`, que no se especifica en la información disponible.
- El modelo está pensado para hardware Intel; en plataformas AMD, ARM o GPU NVIDIA el soporte no está documentado y las pruebas con CUDA EP figuran como no ejecutadas.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/YOLACT-ResNet50-OpenVINO
- Modelo base: https://huggingface.co/litert-community/YOLACT-ResNet50-LiteRT/tree/3ecb14b9c4635cd87b515e1d12201c2c1631e19c
- Modelo upstream: https://huggingface.co/dbolya/yolact-resnet50
- Repositorio de scripts y registros: https://github.com/john-rocky/windows-zoo
