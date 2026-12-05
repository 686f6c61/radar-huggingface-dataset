# dronefreak/convir-l-rain13k

## Resumen

ConvIR-L entrenado sobre Rain13K es un modelo convolucional para la eliminación de lluvia en imágenes individuales (single image deraining). Lo desarrolla Yuning Cui y el equipo del paper "Revitalizing Convolutional Network for Image Restoration" (IEEE TPAMI 2024); este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que reproduce los pesos originales sin modificarlos y anade un fichero `model.safetensors`, un `config.json` y una evaluacion independiente.

El modelo resuelve una tarea de restauracion de imagen: dada una fotografia con lluvia, devuelve una version limpia de la escena. Frente a los transformers de restauracion, ConvIR apuesta por una red puramente convolucional con atencion multiforma (kernels cuadrados dependientes de la entrada mas atencion en franjas horizontales y verticales), lo que reduce el coste computacional manteniendo resultados competitivos.

Con 14,83 millones de parametros y un peso de repositorio de unos 0,1 GB, es un modelo ligero pensado para inferencia rapida, incluso en GPU de consumo. Su relevancia actual esta en que ofrece un punto de partida solido y reproducible para pipelines de vision por computador que necesiten limpiar imagenes antes de tareas de deteccion, segmentacion o reconocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvIR-L, U-Net convolucional a tres escalas con atencion multiforma |
| Parametros totales | 14.833.577 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada limitada por resolucion, relleno a multiplos de 32) |
| Tipos de cuantizacion | no disponible (pesos en precision original; admite cuantizacion estandar de PyTorch) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y checkpoint original PyTorch (`deraining.pkl`) |

## Arquitectura y entrenamiento

ConvIR-L es una red convolucional con estructura de U-Net a tres escalas en estilo multi-entrada y multi-salida: la imagen se introduce a resolucion completa, a 1/2 y a 1/4, y la red predice un residuo en cada escala, devolviendo tres salidas (la ultima es el resultado a resolucion completa). El ultimo bloque residual de cada etapa incorpora una capa de pooling profundo: las caracteristicas se agrupan por factores 8, 4 y 2 y pasan por kernels multiforma (filtros cuadrados dependientes de la entrada mas atencion en franjas horizontales y verticales) que separan contenido de baja y alta frecuencia. La variante grande usa 16 bloques residuales por etapa, frente a 4 de la pequena y 8 de la base.

El entrenamiento se realizo sobre Rain13K, un conjunto de 13.712 pares sinteticos de imagen con lluvia e imagen limpia. No se especifica en la informacion disponible el numero de tokens ni si hubo etapas de refinamiento posteriores; se trata de un modelo supervisado de regresion imagen-a-imagen, sin RLHF ni DPO. La innovacion principal es la combinacion de atencion multiforma con una arquitectura puramente convolucional, que evita el coste cuadratico de la atencion global de los transformers.

## Capacidades

- Eliminacion de lluvia en imagenes individuales (deraining) con salida a resolucion completa.
- Restauracion de imagen general: el diseno multi-escala con residuos es aplicable a otras tareas de restauracion (desenfoque, ruido), aunque el checkpoint esta entrenado especificamente para lluvia.
- Procesamiento de imagenes RGB de cualquier tamano, con relleno reflectante a multiplos de 32.
- Salidas intermedias a 1/4 y 1/2 de resolucion, utiles para analisis o pipelines multiescala.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking), vision multimodal ni audio.

## Casos de uso

- Preprocesado para vigilancia: limpiar fotogramas de camaras exteriores con lluvia antes de pasarlos a un detector de objetos o a un sistema de reconocimiento de matricula; el modelo es lo bastante ligero para ejecutarse en tiempo casi real en GPU de consumo.
- Fotografia computacional en movil: integrar el modelo como paso de postprocesado en aplicaciones de camara para mejorar capturas tomadas bajo lluvia, gracias a sus 14,8 M de parametros y bajo consumo de memoria.
- Pipeline de conduccion autonoma: eliminar la lluvia de las imagenes de camaras antes de la segmentacion semantica o la estimacion de profundidad, reduciendo falsos negativos en condiciones meteorologicas adversas.
- Restauracion de archivo y patrimonio: limpiar fotografias historicas o documentos digitalizados afectados por lluvia o gotas de agua, usando la salida a resolucion completa.
- Dataset augmentation inverso: generar pares limpio/con lluvia para entrenar otros modelos de vision, empleando el modelo como referencia de calidad o para validar la fidelidad de los sinteticos de Rain13K.
- Investigacion en restauracion de imagen: servir de baseline reproducible (pesos verificados con SHA-256 y evaluacion independiente) para comparar nuevas arquitecturas de deraining.
- Analisis de imagenes satelitales o de dron: limpiar capturas aereas con lluvia antes de tareas de teledeteccion, donde la ventana de contexto no es un limite porque se procesa por parches.

## Benchmarks y rendimiento

Resultados medidos por el espejo sobre los cinco conjuntos de test estandar de Rain13K, PSNR (dB) / SSIM en canal Y:

| Conjunto de test | Imagenes | Medido en este espejo | Reportado en el README oficial |
|---|---|---|---|
| Rain100L | 100 | 37,68 / 0,970 | no disponible |
| Rain100H | 100 | 31,10 / 0,903 | no disponible |
| Test100 | 98 | 31,40 / 0,919 | 31,40 / 0,919 |
| Test1200 | 1200 | 31,19 / 0,894 | no disponible |
| Test2800 | 2800 | 34,17 / 0,945 | 33,73 / 0,937 |
| Test2800 guardado como JPEG | 2800 | 33,71 / 0,937 | 33,73 / 0,937 |
| Media de los cinco (Test2800 en JPEG) | 4298 | 33,02 / 0,925 | no disponible |

Las cinco primeras filas corresponden a la calidad real del modelo con salidas guardadas sin perdida en PNG de 8 bits. El `test.py` oficial guarda las salidas como JPEG (calidad 75 por defecto de Pillow), lo que cuesta unos 0,45 dB en Test2800 y explica la diferencia con la cifra publicada. Con ese mismo paso JPEG se reproducen los numeros oficiales (Test100 coincide exactamente).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para imagenes de hasta 1080p en precision FP32; el modelo pesa unos 60 MB en FP32 y unos 30 MB en FP16.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada e incluso en CPU para imagenes pequenas.
- Opciones de despliegue: PyTorch nativo (codigo oficial de `c-yn/ConvIR`), exportacion a ONNX o TorchScript, y ejecucion en CPU con `torch.no_grad()`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvIR-L (este) | 14,83 M | imagen RGB, relleno a multiplos de 32 | deraining | MIT | Hugging Face y GitHub oficial |
| ConvIR-B (variante base) | no disponible | imagen RGB | deraining y restauracion | MIT | GitHub oficial |
| ConvIR-S (variante pequena) | no disponible | imagen RGB | deraining y restauracion | MIT | GitHub oficial |
| Otros deraining (p. ej. Restormer, NAFNet) | no disponible | imagen RGB | restauracion | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada; las variantes S y B del propio ConvIR son las alternativas mas directas por arquitectura y licencia.

## Limitaciones y advertencias

- Entrenado con datos sinteticos (Rain13K): los propios autores advierten que puede no transferir bien a fotografias reales con lluvia.
- Riesgo de artefactos y alucinacion visual: al ser un modelo de regresion, puede inventar texturas o suavizar detalles en zonas con lluvia intensa.
- Limitacion de resolucion: la entrada debe rellenarse a multiplos de 32; imagenes muy grandes requieren procesamiento por parches o memoria proporcional.
- No procesa texto ni tiene capacidades linguisticas, de agente o de tool calling.
- Licencia MIT, que permite uso comercial, pero el espejo no es oficial: para produccion conviene verificar los pesos contra el repositorio original `c-yn/ConvIR`.
- El checkpoint `deraining.pkl` original requiere `torch.load`, con el riesgo de seguridad asociado a la deserializacion de pickle; se recomienda usar `model.safetensors`.
- La evaluacion del espejo usa el canal Y y la metrica SSIM de Wang et al.; comparaciones con otras publicaciones deben hacerse con el mismo protocolo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/convir-l-rain13k
- Dataset Rain13K en el Hub: https://huggingface.co/datasets/dronefreak/Rain13K
- Codigo oficial: https://github.com/c-yn/ConvIR
- Paper (IEEE TPAMI 2024): https://ieeexplore.ieee.org/abstract/document/10571568
- Demo (video): https://huggingface.co/dronefreak/convir-l-rain13k/resolve/main/assets/demo_banner.mp4
- Ejemplos (imagen): https://huggingface.co/dronefreak/convir-l-rain13k/resolve/main/assets/examples.jpg
