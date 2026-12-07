# fparodi/macaca3d-weights

## Resumen

Macaca3D es un modelo morfable 3D (3D morphable model, 3DMM) de la cara del macaco, acompañado de un conjunto de pesos para reconstrucción facial monocular en tiempo real. Lo desarrolla el autor fparodi y se publica bajo licencia MIT en Hugging Face. No es un modelo de lenguaje: es un paquete de visión por computador orientado a neurociencia, etología y análisis de primates, que resuelve el problema de reconstruir la geometría y la expresión facial de un macaco a partir de una sola imagen o de un vídeo.

El paquete incluye una malla base articulada de 6.195 vértices con un rig de 6 articulaciones y 49 expresiones, una matriz de sobremuestreo que la lleva a la topología completa de 24.679 vértices derivada de tomografía computarizada (TC), un regresor de imagen única basado en DINOv2-Base, un detector de caras RF-DETR-Medium y un gate de visibilidad de 68 landmarks basado en RTMPose-M. Todo el conjunto pesa aproximadamente 0,6 GB y se distribuye en formato ONNX y TorchScript, no en safetensors ni GGUF.

Su relevancia es doble: por un lado, cubre un hueco en el ecosistema de modelos morfables, dominado por caras humanas (FLAME, Basel Face Model, DECA); por otro, ofrece una herramienta abierta y ligera para investigadores que necesitan seguimiento facial 3D de primates en condiciones de campo, con un tracker monocular que funciona en tiempo real. No hay información sobre arquitectura de lenguaje, contexto ni idiomas porque no aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo morfable 3D articulado (malla base de 6.195 vértices, rig de 6 articulaciones, 49 expresiones) + regresor de imagen única DINOv2-Base + detector RF-DETR-Medium + gate de landmarks RTMPose-M |
| Parametros totales | No disponible (el tamaño del repo es de 0,6 GB; el regresor DINOv2-Base y los componentes de detección no declaran recuento de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX y TorchScript sin cuantización declarada) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | ONNX (regresor, detector) y TorchScript (gate de landmarks); malla y matriz de sobremuestreo en formatos propios del paquete |

## Arquitectura y entrenamiento

La pieza central es una malla morfable de la cabeza del macaco con 6.195 vértices en la jaula base, un esqueleto de 6 articulaciones y 49 expresiones faciales. Una matriz de sobremuestreo dispersa de 101 KB proyecta esa jaula base sobre la topología completa de 24.679 vértices obtenida de TC, lo que permite trabajar con la malla ligera en inferencia y reconstruir la malla densa cuando se necesita. El regresor de imagen única (351 MB) combina un backbone DINOv2-Base con un puente acotado de expresiones y una cabeza de máscara de 5 clases; el detector de caras (115 MB, RF-DETR-Medium) y el gate de visibilidad de 68 landmarks (60 MB, RTMPose-M) completan el pipeline de seguimiento.

No se han publicado en la información disponible detalles sobre el número de imágenes de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplica) ni innovaciones como decodificación especulativa. La innovación técnica destacable es la integración de un modelo morfable específico de primate con un tracker monocular en tiempo real, apoyado en un detector y un gate de landmarks que filtran caras no visibles antes de la regresión. El paquete se distribuye como pesos ONNX y TorchScript, lo que facilita el despliegue sin depender del framework de entrenamiento original.

## Capacidades

- Reconstrucción 3D de la cara de macaco a partir de una sola imagen, con geometría y expresión.
- Seguimiento monocular en tiempo real sobre vídeo, con rig de 6 articulaciones y 49 expresiones.
- Detección de caras de primate mediante RF-DETR-Medium (ONNX).
- Gate de visibilidad facial con 68 landmarks (RTMPose-M, TorchScript) para descartar caras ocluidas o mal encuadradas.
- Segmentación de máscara de 5 clases asociada a la cara.
- Salida en malla densa de 24.679 vértices mediante la matriz de sobremuestreo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio facial de primates.

## Casos de uso

- Etología de campo: procesar vídeos de macacos salvajes para extraer trayectorias 3D de la cara y analizar expresiones a lo largo del tiempo; el tracker monocular y el detector integrado permiten trabajar con grabaciones no calibradas.
- Neurociencia cognitiva: alinear la geometría facial reconstruida con registros de fMRI o electrocorticografía para estudiar el procesamiento de caras en primates; la malla densa de 24.679 vértices facilita la correspondencia con atlas anatómicos.
- Estudios de comunicación facial: cuantificar la frecuencia e intensidad de las 49 expresiones modeladas en distintos contextos sociales, usando el rig de 6 articulaciones como espacio latente interpretable.
- Monitorización en cautividad: seguimiento continuo de animales en instalaciones con una sola cámara, aprovechando el gate de landmarks para descartar fotogramas con oclusión.
- Anotación semiautomática de datasets: generar landmarks y mallas 3D como preanotación para revisión humana en bases de datos de primates, reduciendo el coste de etiquetado manual.
- Docencia y divulgación: el 3D Studio interactivo publicado en Hugging Face Spaces permite explorar la malla y las expresiones sin infraestructura propia, útil para demostraciones en clase.
- Comparación morfológica entre individuos o especies: usar los coeficientes del modelo morfable como descriptor compacto de la forma facial para análisis estadísticos poblacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 0,6 GB en disco; en inferencia, el regresor DINOv2-Base (351 MB) y el detector RF-DETR-Medium (115 MB) son los componentes dominantes, por lo que se estima un consumo de VRAM en el rango de 1 a 3 GB, aunque no se ha publicado una medición oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería ser suficiente; para tiempo real se recomienda una RTX 3060 o superior, o una A100/H100 en entornos de servidor con muchos flujos concurrentes.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y modelos superiores, dado el tamaño reducido de los componentes.
- Opciones de despliegue: ONNX Runtime para el regresor y el detector, y TorchScript para el gate de landmarks; también es posible exportar a TensorRT para reducir latencia.
- Latencia y throughput: no disponibles; el autor describe el tracker como de tiempo real, pero no se publican cifras de FPS ni de latencia por fotograma.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Macaca3D | 3DMM de primate + tracker monocular | No disponible (repo de 0,6 GB) | No aplica | MIT | Hugging Face, ONNX y TorchScript |
| FLAME | 3DMM de cara humana | No disponible | No aplica | Licencia académica restrictiva | Página del proyecto, pesos bajo solicitud |
| DECA | Regresor de cara humana 3D | No disponible | No aplica | Uso no comercial | GitHub y pesos públicos |
| PrimateFace | Detección y landmarks de primates | No disponible | No aplica | No disponible | Integrado como componente en Macaca3D |

La comparación directa es limitada porque Macaca3D es el único modelo morfable abierto específico de macaco entre los citados; FLAME y DECA cubren caras humanas y no son intercambiables. Frente a ellos, la ventaja de Macaca3D es la licencia MIT y la orientación a primates; la desventaja es la ausencia de benchmarks publicados y una comunidad todavía inexistente (0 descargas y 0 likes en el momento de la consulta).

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con la morfología de macacos; su aplicación a otras especies de primates o a caras humanas producirá reconstrucciones incorrectas.
- Riesgo de alucinación geométrica: en imágenes con oclusión, mala iluminación o posturas extremas, el regresor puede generar mallas plausibles pero incorrectas; el gate de landmarks mitiga parcialmente este riesgo, no lo elimina.
- Limitaciones de contexto e idioma: no aplica, al no ser un modelo de lenguaje.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el autor no documenta las condiciones de los datos de entrenamiento ni de los componentes de terceros (DINOv2, RF-DETR, RTMPose), cuyas licencias conviene verificar por separado antes de un despliegue comercial.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, sin benchmarks publicados ni validación externa; se recomienda evaluar el modelo en el dominio concreto antes de integrarlo en un pipeline crítico.
- Ausencia de cuantizaciones oficiales: no se ofrecen versiones INT8 o FP16 validadas, por lo que cualquier optimización corre a cargo del usuario.
- Fecha de creación del repositorio (2026-12-06) y falta de pipeline declarado en Hugging Face: la integración con las herramientas estándar de la plataforma no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fparodi/macaca3d-weights
- 3D Studio interactivo: https://huggingface.co/spaces/fparodi/macaca3d
- Repositorio del proyecto Macaca3D: no disponible en la información proporcionada
- Paper o preprint: no disponible en la información proporcionada
- Blog o demo adicional: no disponible en la información proporcionada
