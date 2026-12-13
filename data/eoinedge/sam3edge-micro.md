# eoinedge/sam3edge-micro

## Resumen

sam3edge-micro es una versión reducida y cuantizada del detector de objetos guiado por texto SAM 3 (facebook/sam3), empaquetada para ejecutarse en placas ARM de 4 GB sin PyTorch. La publica el usuario eoinedge y su objetivo es llevar la detección abierta por concepto a hardware de borde: solo necesita numpy, Pillow y ONNX Runtime, además de un paquete de dos grafos (tres si se piden máscaras). El modelo recibe una imagen y un concepto de una lista fija de 104 términos (las 80 categorías de COCO más términos de calle y obra como "forklift") y devuelve una caja y una puntuación por instancia, con máscara opcional.

La restricción es deliberada: el codificador de texto se elimina de la placa y los pesos proceden de SAM 3 y de sus codificadores destilados de EfficientSAM3, convertidos y empaquetados con un runtime propio. Existen tres paquetes: dos "fast" con encoder EfficientViT-B1 destilado (672 px y 1008 px) de 50 M de parámetros y 220 MB de ficheros, y un paquete "quality" con el encoder original de SAM 3 en 8 bits a 336 px y 482 M de parámetros.

Es relevante porque demuestra que un detector de concepto abierto puede caber en 0,43 GB de memoria y responder en 0,5 s sobre una NPU Hexagon de un Rubik Pi 3 (Qualcomm QCS6490), a costa de una precisión notablemente inferior a la del SAM 3 completo (F1 de 0,29 a 0,42 frente a 0,73 en una muestra de 60 imágenes de COCO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector SAM 3 (transformer con encoder de imagen y detector) destilado y cuantizado; encoder EfficientViT-B1 en los paquetes fast y encoder SAM 3 en 8 bits en el quality |
| Parametros totales | 50.179.172 (paquetes fast); 482 M (paquete quality); SAM 3 original: 860 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); una imagen por inferencia |
| Tipos de cuantizacion | int8 (pesos del encoder quality y encoder de punto fijo para NPU Hexagon en los fast) |
| Idiomas soportados | en (conceptos en inglés) |
| Licencia | sam-license (license_name: sam-license, license: other) |
| Formato de pesos | ONNX (grafos image, detector y mask head) y safetensors en el repo |

## Arquitectura y entrenamiento

El modelo no entrena nada: los pesos son los de SAM 3 y sus encoders destilados de EfficientSAM3, convertidos a ONNX y empaquetados con un runtime mínimo en Python. La arquitectura sigue el esquema de SAM 3 (encoder de imagen más detector guiado por concepto), pero el codificador de texto se sustituye por una lista fija de 104 conceptos embebida en el paquete (`micro.json`), lo que elimina la dependencia de un modelo de lenguaje en el dispositivo. Los paquetes fast usan un encoder EfficientViT-B1 destilado a 672 px (24x24 tokens) o 1008 px (36x36 tokens); el paquete quality usa el encoder propio de SAM 3 con pesos de 8 bits a 336 px. El cabezal de máscaras es un tercer grafo que solo se carga cuando se solicitan máscaras, de modo que una placa que solo hace cajas no paga ese coste.

Los paquetes fast incluyen además un encoder de imagen en punto fijo (`image-npu.onnx`) para placas con NPU Hexagon; en `fast-672` ese grafo alimenta solo al detector, por lo que una llamada con máscaras ejecuta el encoder de imagen en CPU. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que el proyecto se limita a convertir y empaquetar pesos ajenos.

## Capacidades

- Detección de objetos guiada por texto sobre una lista fija de 104 conceptos (80 categorías de COCO más términos de calle y obra), devolviendo caja y puntuación por instancia.
- Segmentación opcional con máscaras por instancia mediante el tercer grafo (`--masks`, `masks=True`).
- Ejecución sin PyTorch: solo numpy, Pillow y ONNX Runtime.
- Aceleración por proveedor: CPU, NPU Hexagon (`onnxruntime-qnn`, `--provider npu`) y GPU NVIDIA (`onnxruntime-gpu[cuda,cudnn]`, `--provider cuda`).
- Comprobación de memoria antes de cargar el paquete: el runtime rechaza cargar si la placa tiene menos memoria libre de la necesaria (`--force` lo omite).
- Utilidades de línea de comandos: `info` imprime la lista de conceptos y la memoria requerida; `bench` mide tiempos en la máquina local.
- Procesamiento de una imagen por inferencia; no hay seguimiento de vídeo ni prompts de frase libre.
- Capacidades multilingües: no disponibles (conceptos en inglés).

## Casos de uso

- Detección en placas ARM de 4 GB: el paquete `fast-672` ocupa 0,43 GB de memoria y 220 MB de ficheros, por lo que cabe en dispositivos tipo Rubik Pi 3 y permite filtrar objetos en el propio dispositivo sin enviar imágenes a la nube.
- Vigilancia de tráfico y calle: con los conceptos de calle incluidos ("bus", "person", "car") el paquete quality detecta un bus a 0,95 y tres coches entre 0,86 y 0,92 en una imagen de COCO con máscaras, útil para conteo de vehículos o análisis de escenas urbanas.
- Control de aforo y seguridad en obra: los términos de sitio ("forklift" y similares) permiten comprobar presencia de personas y maquinaria en zonas delimitadas sobre fotogramas capturados periódicamente.
- Automatización de inventario o logística: detección de categorías COCO como "person", "backpack" o "bottle" en imágenes de almacén para verificación de stock, con la ventaja de ejecutarse en el propio lector sin GPU.
- Pretratado en pipelines de visión: usar el modelo como etapa rápida de propuestas de caja en CPU o NPU antes de un modelo mayor, aprovechando los 0,27 s por concepto en CPU de portátil y los 0,5 s en NPU del Rubik Pi 3.
- Prototipado y demostraciones en navegador: el Space de demostración permite probar la detección por concepto sin instalar nada, útil para validar si la lista fija de 104 conceptos cubre el caso de uso antes de adoptar el modelo.
- Análisis de imágenes médicas o industriales de baja resolución: el paquete quality a 336 px está pensado para feeds de baja resolución donde prima el juicio sobre la velocidad, con 0,83 GB de memoria.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), sobre una muestra de 60 imágenes de COCO val2017:

| Metrica | Valor |
|---|---|
| F1 a IoU 0,5, paquete fast a 1008 px (umbral 0,3) | 0,42 |
| F1 a IoU 0,5, paquete quality a 336 px (umbral 0,5) | 0,41 |
| F1 a IoU 0,5, paquete fast a 672 px (umbral 0,3) | 0,29 |
| Referencia: SAM 3 completo en 8 bits | 0,73 |

Datos de velocidad declarados por el autor: 0,5 s (NPU) a 0,95 s (CPU) para el primer concepto en un Rubik Pi 3 con el paquete más pequeño, y 0,27 s en CPU de portátil. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 0,43 GB para `fast-672`, 0,59 GB para `fast-1008` y 0,83 GB para `quality-336`; el repo completo ocupa 1,2 GB.
- GPU recomendadas: NVIDIA con `onnxruntime-gpu[cuda,cudnn]` (proveedor CUDA); no se detallan modelos concretos de GPU en la información disponible.
- Aceleradores de borde: NPU Hexagon de Qualcomm (Rubik Pi 3 con QCS6490) mediante `onnxruntime-qnn`; placas ARM y PC x86 por CPU.
- Cabe en hardware de consumo: sí, en placas ARM de 4 GB y en CPU de portátil; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, QNN), runtime propio `sam3edge_micro` con CLI (`detect`, `info`, `bench`) y API Python (`Micro`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: 0,5 s (NPU) a 0,95 s (CPU) por primer concepto en Rubik Pi 3 con el paquete menor; 0,27 s en CPU de portátil; el paquete `fast-1008` tarda aproximadamente el doble que `fast-672`. No se publica throughput para lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Prompts | Salida | Memoria | Licencia |
|---|---|---|---|---|---|---|
| sam3edge-micro (fast) | 50 M | 672 o 1008 px | lista fija de 104 conceptos | cajas, máscaras opcionales | 0,43-0,59 GB | sam-license |
| sam3edge-micro (quality) | 482 M | 336 px | lista fija de 104 conceptos | cajas, máscaras opcionales | 0,83 GB | sam-license |
| sam3edge-mini | no disponible | no disponible | cualquier frase | cajas y máscaras | para placas de 8 GB | no disponible |
| SAM 3 completo (facebook/sam3) | 860 M | no disponible | texto abierto | cajas y máscaras | no disponible | sam-license |

sam3edge-nano está planificado para placas de clase microcontrolador, pero no se ha publicado. No se dispone de datos de benchmarks comparativos entre estas variantes más allá del F1 de 0,73 del SAM 3 completo en 8 bits citado por el autor.

## Limitaciones y advertencias

- Lista de conceptos cerrada: solo 104 términos; cualquier frase fuera de esa lista no se puede consultar. Para prompts libres hay que usar sam3edge-mini.
- Precisión limitada: F1 de 0,29 a 0,42 frente a 0,73 del SAM 3 completo en 8 bits; el propio autor señala que el paquete fast confunde objetos (en la muestra de calle detecta "person" cuatro veces, una sobre el bus).
- Una imagen por inferencia: no hay seguimiento de vídeo ni procesamiento por lotes documentado.
- En `fast-672` con máscaras, el encoder de imagen se ejecuta en CPU aunque haya NPU, lo que penaliza la latencia.
- Riesgo de fallos por memoria: en placas sin swap, quedarse corto de memoria bloquea el sistema; el runtime lo comprueba, pero `--force` permite saltarse la protección.
- Idiomas: los conceptos están en inglés; no se documenta soporte multilingüe.
- Sesgos: no se documentan sesgos específicos del modelo; al derivar de SAM 3 y de COCO, hereda los sesgos de composición y anotación de ese dataset.
- Licencia sam-license: conviene revisar el fichero LICENSE antes de uso comercial, ya que no es una licencia permisiva estándar.
- Resultados de benchmarks no verificados (`verified: false`) y sobre una muestra pequeña de 60 imágenes, por lo que la variabilidad es alta.
- El proyecto no entrena pesos propios: la calidad final depende de SAM 3 y de los encoders destilados de EfficientSAM3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eoinedge/sam3edge-micro
- Demo en el navegador: https://huggingface.co/spaces/eoinedge/sam3edge-micro-demo
- Modelo hermano con prompts libres: https://huggingface.co/eoinedge/sam3edge-mini
- Script de validación: https://huggingface.co/eoinedge/sam3edge-mini/blob/main/validate/README.md
- Modelo base: https://huggingface.co/facebook/sam3
- EfficientSAM3: https://github.com/SimonZeng7108/efficientsam3
- Paper referenciado (arXiv:2511.16719): https://arxiv.org/abs/2511.16719
