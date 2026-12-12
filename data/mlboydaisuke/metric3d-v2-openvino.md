# mlboydaisuke/Metric3D-v2-OpenVINO

## Resumen

Metric3D-v2-OpenVINO es una conversión y empaquetado del modelo de estimación de profundidad métrica Metric3D-v2, adaptada para ejecutarse sobre la NPU integrada de Intel (Intel AI Boost), así como sobre GPUs y CPUs de la misma plataforma mediante OpenVINO. Lo publica el usuario mlboydaisuke y deriva de su propia conversión previa Metric3D-v2-LiteRT, que a su vez envuelve el modelo original `yvanyin/metric3d`. El objetivo no es entrenar un modelo nuevo, sino ofrecer artefactos listos para desplegar (ONNX, IR de OpenVINO y blob precompilado para NPU) con una corrección explícita de un fallo de conversión de tf2onnx que eliminaba el sesgo de 24 capas FULLY_CONNECTED.

Se trata de un modelo de visión por computador para estimación de profundidad monocular con escala métrica, empaquetado con pesos fp32 en el IR y fp16 en el ONNX de origen. El repositorio ocupa 0,6 GB y contiene cuatro artefactos principales: el ONNX de 154 MB, el par XML/BIN del IR de OpenVINO y un blob de 106 MB precompilado para la NPU. La relevancia actual radica en que demuestra la viabilidad de ejecutar modelos de profundidad en la NPU de un portátil con latencias de decenas de milisegundos, sin depender de una GPU dedicada.

La información disponible es fundamentalmente de empaquetado y rendimiento: no se documentan aquí los detalles de entrenamiento del modelo original ni resultados de benchmarks de calidad de profundidad. La licencia es BSD-2-Clause, heredada de la conversión LiteRT intermedia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimación de profundidad; los artefactos son ONNX/OpenVINO IR, sin detalle de la topología interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | fp32 (IR de OpenVINO), fp16 (ONNX de origen y blob NPU); no se documentan otras |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | BSD-2-Clause |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (XML + BIN), blob precompilado para Intel NPU |
| Tamaño del repo | 0,6 GB |
| Entrada/salida | tensores float32; formas impresas por los objetos compilados (no documentadas en la card) |
| Versión de OpenVINO del blob | 2026.4.1 |
| Driver NPU del blob | Intel NPU 32.0.100.4841 (NPU_DRIVER_VERSION 1004841, NPU_COMPILER_VERSION 524292) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo original (número de capas, tipo de backbone, mecanismo de atención o cabeza de predicción de profundidad). Lo que sí se detalla es la cadena de conversión: el modelo fuente `metric3d_fp16` de Metric3D-v2-LiteRT se convirtió a ONNX con tf2onnx 1.17.0 en opset 17, y de ahí a IR de OpenVINO con pesos fp32 y a un blob precompilado para NPU. La card advierte de un defecto de tf2onnx 1.17.0 que descarta el sesgo de 24 capas FULLY_CONNECTED; los artefactos publicados se generaron con un parche de una línea (`convert/patch_tf2onnx.py` en el repositorio de GitHub) y sus salidas coinciden con las del `.tflite` original.

No se aportan datos sobre el conjunto de entrenamiento, número de imágenes, composición del dataset ni si hubo ajuste fino con RLHF/DPO (no aplicable a un modelo de profundidad). Tampoco se documentan innovaciones de decodificación o atención. La verificación de calidad se limita a comparaciones numéricas entre artefactos: el ONNX frente al `.tflite` fuente da coseno ≥ 0,9999 en todas las salidas, y las ejecuciones en NPU, iGPU y GPU dan coseno ≥ 0,9988 frente a la salida de referencia en CPU fp32.

## Capacidades

- Estimación de profundidad monocular con escala métrica (pipeline `depth-estimation`), orientada a obtener mapas de profundidad a partir de una imagen de entrada.
- Ejecución en la NPU integrada de Intel (Intel AI Boost) mediante un blob precompilado o compilando el IR en la máquina destino.
- Ejecución en GPU integrada de Intel mediante el execution provider de OpenVINO en ONNX Runtime.
- Ejecución en GPU NVIDIA mediante el execution provider CUDA de ONNX Runtime (con el ONNX en fp32 o una copia fp16).
- Ejecución en CPU mediante el execution provider CPU de ONNX Runtime, usada como referencia de validación.
- Compatibilidad con el ecosistema ONNX Runtime (versión 1.31.1 y `onnxruntime-ep-openvino` 1.8.1 en las pruebas).
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo, por tratarse de un modelo de visión.

## Casos de uso

- Reconstrucción 3D en dispositivos de borde: el modelo puede generar mapas de profundidad métrica en la NPU de un portátil con CPU Intel Core Ultra, sin GPU dedicada, a unos 80 ms por inferencia, lo que habilita flujos de captura y reconstrucción en tiempo casi real.
- Robótica móvil y navegación: la profundidad métrica permite estimar distancias absolutas a obstáculos; la latencia de 56-80 ms en iGPU/NPU es compatible con bucles de control de decenas de hercios si se procesa a resolución reducida.
- Realidad aumentada y medición: la escala métrica (frente a profundidad relativa) permite colocar objetos virtuales con dimensiones físicas coherentes en aplicaciones de móvil o gafas con hardware Intel.
- Automatización industrial y metrología visual: inspección de piezas o estimación de volúmenes a partir de una sola imagen, aprovechando la ejecución en CPU/iGPU de equipos industriales sin GPU dedicada.
- Procesamiento por lotes en servidores sin acelerador: con el execution provider CPU de ONNX Runtime se obtiene una referencia funcional (unos 1,37 s por inferencia en el Core Ultra 9 386H de las pruebas), adecuada para pipelines offline donde el throughput no es crítico.
- Prototipado y validación de pipelines de visión: al ofrecer ONNX, IR y blob con salidas verificadas (coseno ≥ 0,999 frente a la referencia), sirve para comparar latencias entre NPU, iGPU, GPU y CPU en una misma máquina antes de elegir el destino de despliegue.
- Integración en aplicaciones de escritorio Windows: el blob precompilado elimina el coste de compilación en el arranque (0,08 s de carga frente a 314,25 s al compilar el ONNX para NPU en la primera sesión), lo que facilita su inclusión en instaladores de usuario final.

## Benchmarks y rendimiento

La card no publica benchmarks de calidad de profundidad (AbsRel, RMSE, δ1, etc.) frente a otros modelos. Sí incluye una tabla de latencia y verificación de salidas medida en un MSI Stealth 16 AI+ (Core Ultra 9 386H, RTX 5080 Laptop a 95 W, Windows 11 build 26200.9711, alimentación de red), con entrada y salida NumPy y la mediana de 30 ejecuciones cronometradas tras 5 de calentamiento:

| Procesador | Runtime | Fichero | Latencia (ms) | Carga (s) | Verificación |
|---|---|---|---|---|---|
| Intel AI Boost NPU | OpenVINO 2026.4.1 | blob `npu/` (`import_model`) | 80,40 | 0,08 | PASS (cos ≥ 0,9991) |
| Intel AI Boost NPU | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` (compilado al cargar) | 69,92 | 314,25 | PASS (cos ≥ 0,9991) |
| Intel Graphics (iGPU) | ONNX Runtime 1.31.1 + OpenVINO EP 1.8.1 | `.onnx` | 56,25 | 10,06 | PASS (cos ≥ 0,9988) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | copia fp16 del `.onnx` (no incluida) | 58,00 | 1,66 | PASS (cos ≥ 0,9991) |
| RTX 5080 Laptop (95 W) | ONNX Runtime 1.31.1, CUDA EP | `.onnx` | 57,03 | 1,67 | PASS (cos ≥ 0,9999) |
| Core Ultra 9 386H CPU | ONNX Runtime 1.31.1, CPU EP | `.onnx` | 1367,07 | 0,76 | referencia |

Criterio de verificación: comparación contra la salida en CPU fp32 del mismo input (CPU EP de ONNX Runtime); PASS exige coseno ≥ 0,99, ausencia de NaN/Inf y coincidencia top-1 ≥ 0,99 en puntuaciones de clase. El ONNX frente al `.tflite` fuente también da PASS con coseno ≥ 0,9999 en todas las salidas. No hay filas de Snapdragon porque Qualcomm AI Hub midió el fichero antes del parche de sesgos.

## Requisitos de hardware

- VRAM/espacio en disco: el ONNX ocupa 153.956.920 bytes, el IR 5.556.781 (XML) + 150.206.156 (BIN) y el blob NPU 105.549.953 bytes. El repositorio completo son 0,6 GB.
- NPU: requiere una Intel NPU (Intel AI Boost) visible para OpenVINO; el blob se compiló con OpenVINO 2026.4.1 y driver NPU 32.0.100.4841. Con otro driver o versión, `import_model` puede rechazarlo y conviene compilar el IR en su lugar.
- iGPU: funciona en la GPU integrada Intel vía OpenVINO EP con 56,25 ms por ejecución.
- GPU dedicada: probado en RTX 5080 Laptop a 95 W con CUDA EP (57,03 ms en fp32, 58,00 ms en fp16).
- CPU: funciona en CPU con ONNX Runtime CPU EP (1367,07 ms en el Core Ultra 9 386H), útil como referencia o para pipelines offline.
- Despliegue: OpenVINO (`pip install openvino==2026.4.1`), ONNX Runtime 1.31.1 con `onnxruntime-ep-openvino` 1.8.1 o con CUDA EP. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: entre 56 y 80 ms en aceleradores integrados y GPU dedicada; 1,37 s en CPU. La carga del blob NPU es de 0,08 s, frente a 314,25 s si se compila el ONNX para NPU en la primera sesión.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de estimación de profundidad (parámetros, contexto, benchmarks de calidad o licencia) que permitan una comparación rigurosa. La única comparación posible es interna, entre los propios artefactos del repositorio y sus alternativas de ejecución, ya recogida en la tabla de rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Metric3D-v2-OpenVINO | no disponible | no aplica | BSD-2-Clause | Hugging Face (este repo) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información disponible no documenta sesgos del modelo ni su comportamiento en dominios alejados de los datos de entrenamiento; no puede evaluarse el riesgo de sesgo a partir de la card.
- No hay benchmarks de calidad de profundidad publicados aquí, por lo que no es posible cuantificar el error métrico (AbsRel, RMSE) ni comparar con el modelo original ni con alternativas.
- El blob NPU está atado a OpenVINO 2026.4.1 y al driver Intel NPU 32.0.100.4841; en otras versiones puede fallar `import_model`, y hay que recurrir a compilar el IR, con el coste de carga asociado.
- La compilación del ONNX para NPU en la primera sesión tarda 314,25 s en el equipo de pruebas; en producción conviene distribuir el blob precompilado o cachear la compilación.
- La conversión original con tf2onnx 1.17.0 eliminaba el sesgo de 24 capas FULLY_CONNECTED; los ficheros de la rama `unfixed/` contienen ese defecto y no deben usarse. Los de la rama principal incorporan el parche.
- No se documentan las formas de entrada esperadas ni el preprocesado (normalización, resolución) más allá de indicar que la entrada es float32 con las formas impresas por el objeto compilado; es necesario inspeccionarlas en tiempo de ejecución.
- La licencia BSD-2-Clause permite uso comercial, pero se hereda de la conversión intermedia Metric3D-v2-LiteRT; conviene verificar la licencia del modelo original `yvanyin/metric3d` antes de un despliegue comercial.
- No hay filas de rendimiento en plataformas Snapdragon/ARM: las mediciones de Qualcomm AI Hub corresponden a una versión anterior al parche de sesgos y no son representativas de los ficheros publicados.
- El modelo no procesa texto ni lenguaje: cualquier caso de uso conversacional o multilingüe queda fuera de su alcance.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Metric3D-v2-OpenVINO
- Modelo base de la conversión: https://huggingface.co/mlboydaisuke/Metric3D-v2-LiteRT
- Repositorio GitHub con scripts, registros y tabla de los 52 grafos de LiteRT-Models: https://github.com/john-rocky/windows-model-zoo
- Rama con los ficheros que ejecuta windows-model-zoo: https://huggingface.co/mlboydaisuke/Metric3D-v2-OpenVINO/tree/windows-model-zoo
- Modelo original (mencionado en la card, no es un repositorio de Hugging Face): `yvanyin/metric3d`
