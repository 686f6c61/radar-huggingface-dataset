# kurzemnieks/expandnet-onnx

## Resumen

ExpandNet es una red neuronal convolucional profunda disenada para la expansion de alto rango dinamico (HDR, por sus siglas en ingles): su tarea es reconstruir las luces sobreexpuestas y recortadas (clipped highlights) de una imagen o fotograma de video de bajo rango dinamico (LDR, codificado en sRGB) y devolverlas a un espacio de luz lineal con un rango dinamico plausible. El modelo original fue publicado por Demetris Marnerides, Thomas Bashford-Rogers, Jonathan Hatchett y Kurt Debattista en Computer Graphics Forum (Eurographics 2018), bajo el titulo "ExpandNet: A Deep Convolutional Neural Network for High Dynamic Range Expansion from Low Dynamic Range Content".

Este repositorio concreto, `kurzemnieks/expandnet-onnx`, no contiene pesos nuevos ni un reentrenamiento: es una exportacion a ONNX (opset 17, float32) de los pesos publicados originalmente en PyTorch por los autores, empaquetada para el nodo **HDR Expand** del compositor open source ReComp. El fichero `expandnet.onnx` ocupa 1.855.742 bytes y se distribuye bajo licencia BSD 3-Clause Clear, la misma del trabajo original.

La relevancia de esta ficha es practica: permite ejecutar un modelo de investigacion de 2018 en entornos de inferencia ONNX Runtime (incluido el proveedor DirectML en Windows), sin dependencia de PyTorch, y con un grafo adaptado para procesar imagenes grandes por teselas compartiendo una vista global comun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de tres ramas (local, dilatada y global) para expansion HDR |
| Parametros totales | no disponible (el fichero ONNX pesa 1.855.742 bytes en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; el export es float32 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | BSD 3-Clause Clear |
| Formato de pesos | ONNX (opset 17, float32); pesos originales en PyTorch (`weights.pth`) |
| Entrada `ldr` | float32 `[1, 3, H, W]`, RGB sRGB en rango 0-1 |
| Entrada `ldr_256` | float32 `[1, 3, 256, 256]`, imagen completa redimensionada (bilineal, `align_corners=False`) |
| Salida `hdr` | float32 `[1, 3, H, W]`, luz lineal 0-1 en escala relativa |
| SHA-256 del ONNX | `73d3d00025a8d052010dbc9c7feffb8ac106957c5a979aeb6bcf904084ff1d27` |
| Commit de origen | `7456ffaae0ffef4a006194e8678564cc56acffac` (dmarnerides/hdr-expandnet) |

## Arquitectura y entrenamiento

ExpandNet es una red convolucional con tres ramas complementarias. La rama **local** procesa el vecindario inmediato de cada pixel; la rama **dilatada** amplia el campo receptivo mediante convoluciones dilatadas para captar contexto de mayor escala; y la rama **global** ve la imagen completa reducida a 256 x 256 y produce 64 caracteristicas globales que se comparten para todos los pixeles. Esta separacion permite que la red combine informacion local de textura con una estimacion global de la iluminacion de la escena.

En esta exportacion ONNX, la imagen de entrada de la rama global (`ldr_256`) se expone como una entrada independiente en lugar de calcularse dentro del grafo. Esto permite procesar imagenes de resolucion arbitraria por teselas, compartiendo la misma vista global entre todas ellas, tal como hace la funcion `predict()` oficial. Ademas, la activacion SELU se ha reescrito como operaciones primitivas (`1.0507 * where(x > 0, x, 1.6733 * (exp(x) - 1))`) en lugar del operador `Selu` de ONNX, porque el proveedor DirectML de ONNX Runtime 1.24.4 lo calculaba de forma incorrecta (desviacion de hasta 2.9 tras una capa). La funcion matematica resultante es equivalente.

Sobre el entrenamiento original: la model card de este repositorio no detalla el numero de tokens ni la composicion del dataset (no aplica en el sentido habitual, al ser un modelo de imagen); se remite al paper de Eurographics 2018 y al repositorio `dmarnerides/hdr-expandnet` para los detalles de entrenamiento. No se menciona RLHF ni DPO, por tratarse de un modelo de regresion de imagen supervisado.

## Capacidades

- Expansion HDR de imagenes LDR: reconstruye luces recortadas por encima de 1.0 en el espacio sRGB y las devuelve a luz lineal con un roll-off plausible.
- Procesamiento por teselas: al separar la entrada global (`ldr_256`), permite inferir imagenes de cualquier resolucion troceandolas y compartiendo la vista global.
- Inferencia en ONNX Runtime, incluido el proveedor DirectML (probado con la version 1.24.4).
- Compatibilidad con video fotograma a fotograma (aunque sin coherencia temporal explicita, ver limitaciones).
- Integracion como nodo **HDR Expand** en el compositor ReComp, que descarga el modelo por su SHA-256.
- No soporta tool calling, agentes, texto ni capacidades multilingues: es un modelo puramente de vision (image-to-image).

## Casos de uso

- **Pipeline de composicion VFX en ReComp**: el nodo HDR Expand consume el `expandnet.onnx` descargado por hash y aplica la expansion sobre placas o renders LDR antes de mezclar con elementos HDR, aprovechando la integracion nativa del compositor.
- **Preprocesado de fotografias para tonemapping**: dado un JPEG o PNG sRGB con altas luces recortadas, el modelo genera una estimacion de luz lineal que alimenta un operador de tonemapping posterior, recuperando detalle plausible en cielos y fuentes de luz.
- **Conversion de video SDR a HDR en lote**: al ser un modelo pequeno (1,8 MB) y ejecutable en ONNX Runtime, puede aplicarse fotograma a fotograma sobre secuencias, con la advertencia de que no hay coherencia temporal entre fotogramas.
- **Prototipado en Windows con DirectML**: equipos sin GPU NVIDIA pueden ejecutar el modelo con el proveedor DirectML de ONNX Runtime, gracias a la reescritura de SELU que evita el bug de esa version.
- **Investigacion y docencia en expansion HDR**: sirve como referencia reproducible del trabajo de Marnerides et al., con un grafo ONNX verificable por hash y comparable contra la implementacion PyTorch original.
- **Integracion en herramientas de edicion de imagen basadas en ONNX**: cualquier editor que ya use ONNX Runtime puede incorporar el modelo como paso de expansion de rango dinamico sin anadir dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de fidelidad reportada es la comparacion del export ONNX contra el `forward()` oficial de PyTorch sobre tres imagenes sinteticas (256 x 256, 480 x 270 y 771 x 513) con ONNX Runtime 1.24.4 en DirectML: la diferencia maxima observada es de 3.3e-6.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita; el fichero de pesos es de 1,8 MB, por lo que el modelo cabe holgadamente en cualquier GPU con unos pocos cientos de MB libres para activaciones, que escalan con la resolucion de la imagen o tesela.
- **GPU recomendadas**: no se especifican; al ser un modelo pequeno, cualquier GPU compatible con ONNX Runtime (DirectML en Windows, CUDA en NVIDIA) es suficiente. Se ha validado su ejecucion con DirectML en ONNX Runtime 1.24.4.
- **¿Cabe en GPU de consumo?**: si, con margen amplio, dado el tamano del fichero. No se detalla un modelo concreto de GPU de consumo en la informacion disponible.
- **Opciones de despliegue**: ONNX Runtime (proveedores CPU, CUDA y DirectML); integracion nativa en ReComp como nodo HDR Expand.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de expansion HDR (por ejemplo, variantes de HDRNet u otras redes de inverse tone mapping).

## Limitaciones y advertencias

- **Conservadurismo del modelo**: ExpandNet reconstruye luces recortadas de forma conservadora. En las pruebas de ReComp, un sol recortado con valor real 12 se recupero en torno a 1.35; en una escena exterior recortada a 1, el error en las zonas recortadas bajo de 0.45 a 0.32 stops, es decir, mejora pero no recupera el rango real.
- **Sin coherencia temporal**: entrenado con imagenes fijas y ejecutado fotograma a fotograma, puede producir parpadeo o inconsistencias en video.
- **Escala relativa**: la salida `hdr` esta en luz lineal 0-1 en escala relativa; el `expand.py` oficial estira cada resultado a 0-1, mientras que ReComp ajusta la escala a los valores no recortados de la entrada. La interpretacion de la escala depende del consumidor.
- **Sin sesgos de texto ni alucinacion linguistica**: al ser un modelo de vision, no aplican sesgos de lenguaje; el riesgo principal es la reconstruccion plausible pero inexacta de luces recortadas.
- **Licencia**: BSD 3-Clause Clear, permisiva para uso comercial, pero conviene revisar sus terminos (incluye una clausula de patentes) antes de redistribuir.
- **Fidelidad del export**: validado solo contra el `forward()` oficial con ONNX Runtime 1.24.4 en DirectML; otros proveedores o versiones no se han verificado en la informacion disponible.
- **Autoría y aval**: el export lo realiza un tercero (kurzemnieks) y los autores originales no lo avalan; el credito de la red y el entrenamiento es de Marnerides et al.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kurzemnieks/expandnet-onnx
- Repositorio original (codigo y pesos): https://github.com/dmarnerides/hdr-expandnet
- Compositor ReComp: https://github.com/kurzemnieks/recomp
- Script de exportacion: `scripts/models/export_expandnet.py` en el repositorio de ReComp
- Paper: Marnerides, Bashford-Rogers, Hatchett y Debattista, "ExpandNet: A Deep Convolutional Neural Network for High Dynamic Range Expansion from Low Dynamic Range Content", Computer Graphics Forum (Eurographics 2018).
