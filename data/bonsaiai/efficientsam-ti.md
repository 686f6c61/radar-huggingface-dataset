# bonsaiai/EfficientSAM-Ti

## Resumen

EfficientSAM-Ti es una versión cuantizada y empaquetada del modelo EfficientSAM (Segment Anything eficiente) de Yunyang Xiong, distribuida por bonsaiai para su ejecución en unidades de procesamiento neuronal (NPU) de AMD y Apple, así como en CPU. No es un modelo de lenguaje: es un modelo de segmentación de imágenes que genera máscaras a partir de indicaciones (prompts) de punto o caja, siguiendo la interfaz de Segment Anything. La variante Ti corresponde a un backbone ViT-Tiny con resolución de entrada de 1024 x 1024 y aproximadamente 10 millones de parámetros.

El repositorio no contiene los pesos en formato transformers, GGUF u ONNX estándar, sino exportaciones específicas para el runtime bonsaiai: un export IRON para NPU AMD XDNA2 (Ryzen AI Strix Point y posteriores), un export Core AI para Apple Neural Engine y un paquete Core ML para CPU. El tamaño total del repositorio es de 0,1 GB y cada artefacto de conversión ronda los 0,03-0,04 GB.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de una mejora del original, sino de un formato de distribución para aceleradores de hardware. Resulta útil para desarrolladores que quieran ejecutar segmentación guiada por prompts en portátiles con NPU sin pasar por un proceso de conversión manual, siempre que acepten la dependencia del runtime bonsaiai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Tiny (ViT-Tiny) como encoder de EfficientSAM, con decoder de máscaras tipo Segment Anything |
| Parametros totales | aproximadamente 10 M (según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1024 x 1024) |
| Tipos de cuantizacion | pesos cuantizados para NPU y Core ML; fp16 en los exports Core AI/Core ML; cuantización específica del export IRON no detallada |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | exportaciones propietarias del runtime bonsaiai: IRON (AMD XDNA2), Core AI (`.coreai`), Core ML (`.mlpackage`); no incluye safetensors, GGUF ni ONNX estándar |

## Arquitectura y entrenamiento

El modelo subyacente, EfficientSAM, emplea una destilación de SAM (Segment Anything Model) sobre un backbone ViT-Tiny, lo que reduce drásticamente el coste computacional manteniendo la interfaz de prompts de SAM: el usuario proporciona un punto o una caja y el modelo devuelve la máscara del objeto correspondiente. La variante Ti opera a 1024 x 1024 píxeles de entrada y ronda los 10 millones de parámetros, según la model card del repositorio.

Esta distribución concreta no aporta información sobre el dataset de entrenamiento, el número de tokens de imagen vistos ni si hubo etapas de ajuste fino adicionales. El repositorio indica explícitamente que solo contiene lo necesario para ejecutar el modelo en NPU sin conversión previa, y remite a la model card original de `yunyangx/EfficientSAM` para detalles de entrenamiento y evaluación. La conversión se realizó a partir del commit `1cf49585c39567bfc49e991ab8eb31f491ad4877` del modelo original.

## Capacidades

- Segmentación de imágenes guiada por prompts: genera la máscara del objeto señalado por un punto o delimitado por una caja.
- Generación de máscaras (pipeline `mask-generation`) sobre imágenes de hasta 1024 x 1024 píxeles de entrada.
- Ejecución en NPU de AMD Ryzen AI (XDNA2, Strix Point y posteriores) mediante el export IRON.
- Ejecución en Apple Neural Engine en macOS 27 y posteriores mediante Core AI, con compilación anticipada por chip (`h13g` M1, `h14g` M2, `h15g` M3, `h16g` M4, `h17g` M5 y variantes c/s/d).
- Ejecución en CPU en cualquier sistema operativo soportado por bonsaiai mediante paquetes Core ML y un ejecutor propio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Segmentación interactiva en aplicaciones de edición de imagen: el usuario hace clic sobre un objeto y el modelo devuelve la máscara al instante en el NPU del portátil, sin enviar la imagen a la nube.
- Recorte automático de productos en herramientas de comercio electrónico: dado un punto sobre el producto y una caja delimitadora, se genera la máscara para fondos transparentes en un pipeline por lotes ejecutado en CPU o NPU.
- Anotación asistida en flujos de etiquetado de datasets: el modelo pre-segmenta objetos a partir de cajas dibujadas por el anotador, reduciendo el tiempo por imagen en herramientas de etiquetado semiautomático.
- Preprocesado en visión por computador industrial: generar máscaras de piezas o regiones de interés antes de pasarlas a un clasificador o detector, aprovechando la baja latencia esperada en NPU XDNA2.
- Edición fotográfica local en macOS: integración en aplicaciones de escritorio que usan Core AI para segmentar sujetos y aplicar ajustes selectivos sin conexión.
- Investigación en destilación de modelos de segmentación: servir como referencia práctica del comportamiento de EfficientSAM-Ti cuantizado en hardware de consumo, comparando máscaras frente al modelo original en fp32.
- Herramientas de accesibilidad: selección de regiones de una imagen mediante una sola indicación de punto o caja para usuarios con dificultades motoras, ejecutada en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta distribución no incluye métricas de calidad de máscara (IoU, mAP) ni de latencia o throughput en los distintos aceleradores; remite a la model card del modelo original para evaluar su rendimiento.

## Requisitos de hardware

- VRAM/espacio en ejecución: aproximadamente 0,4 GB en AMD Ryzen AI NPU y 0,5 GB en Apple Neural Engine, según la model card.
- Descarga: unos 0,03 GB por máquina, ya que bonsaiai descarga solo el artefacto correspondiente al acelerador detectado.
- Memoria mínima de máquina: 8 GB para los perfiles NPU de AMD y Apple.
- AMD: NPU XDNA2 (Strix Point y posteriores), verificado en Linux; Windows a través de XRT aún no verificado.
- Apple: cualquier Mac con Core AI (macOS 27 o posterior), con carpetas precompiladas por chip para M1 a M5.
- CPU: cualquier sistema operativo soportado por bonsaiai, mediante el paquete Core ML y el ejecutor propio.
- Despliegue: exclusivamente mediante el runtime bonsaiai (`bonsaiai-image segment -m EfficientSAM-Ti`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime de forma directa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formatos de despliegue | Notas |
|---|---|---|---|---|---|
| EfficientSAM-Ti (esta distribucion) | ~10 M | 1024 x 1024 | Apache 2.0 | IRON, Core AI, Core ML (solo bonsaiai) | Cuantizado para NPU; sin pesos estándar |
| EfficientSAM-Ti original (`yunyangx/EfficientSAM`) | ~10 M | 1024 x 1024 | Apache 2.0 | PyTorch | Referencia de calidad; requiere conversión para NPU |
| Segment Anything (SAM) ViT-B | ~91 M | 1024 x 1024 | Apache 2.0 | PyTorch, ONNX | Mayor calidad y coste; no orientado a NPU de consumo |
| MobileSAM | ~10 M | 1024 x 1024 | Apache 2.0 | PyTorch, ONNX | Alternativa ligera a SAM; sin exportaciones NPU en este repositorio |

## Limitaciones y advertencias

- Dependencia total del runtime bonsaiai: los archivos no funcionan con transformers, llama.cpp ni ONNX Runtime, y el `config.json` incluido no es un config de transformers.
- Solo se distribuyen artefactos de conversión; no hay pesos en safetensors ni GGUF, lo que impide reutilizar el modelo fuera del ecosistema bonsaiai sin volver al modelo original.
- La cuantización para NPU puede degradar la precisión de las máscaras respecto al modelo en fp32; no se publican métricas que cuantifiquen esa pérdida.
- Soporte de Windows en AMD XDNA2 no verificado; el soporte de Apple exige macOS 27 o posterior.
- Modelo de visión sin capacidades de texto: no apto para tareas de lenguaje, razonamiento ni agentes.
- Riesgo de segmentación incorrecta en objetos ambiguos, oclusiones o imágenes de baja calidad, inherente a los modelos de segmentación por prompt.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribución del modelo original y del repositorio `yformer/EfficientSAM`.
- Sin métricas de latencia publicadas, la idoneidad para producción en tiempo real debe validarse en el hardware objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/EfficientSAM-Ti
- Modelo base: https://huggingface.co/yunyangx/EfficientSAM
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia del modelo original: https://github.com/yformer/EfficientSAM/blob/main/LICENSE
