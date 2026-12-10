# Blaize-AI/Dehazeformers_ResideOUT

## Resumen

Dehazeformers_ResideOUT es una adaptación del modelo DehazeFormer (variante small) para tareas de eliminación de niebla en imágenes individuales (single image dehazing). El modelo original fue desarrollado por IDKiro (Song, Yuda; He, Zhuqing; Qian, Hui; Du, Xin) y publicado bajo licencia MIT. Esta versión concreta ha sido optimizada por Blaize-AI para su despliegue en aceleradores de IA Blaize Xplorer mediante el SDK Picasso, orientado a la arquitectura Graph Streaming Processor (GSP) de Blaize.

Se trata de un modelo de visión basado en Vision Transformers, no de un modelo de lenguaje: no genera texto ni razona, sino que procesa una imagen de entrada con niebla y produce una versión restaurada sin niebla. El repositorio contiene una única variante cuantizada en formato AMP (Automatic Mixed Precision, combinación de INT8 y BF16) con resolución de entrada fija de 256×256 píxeles, empaquetada en un fichero `.bm` propietario del SDK de Blaize.

La relevancia de esta ficha es acotada: el modelo está pensado exclusivamente para inferencia en hardware Blaize Xplorer, no para uso general en GPUs convencionales, y el repositorio no incluye pesos en safetensors ni GGUF, ni información sobre benchmarks, idiomas o parámetros. Su interés radica en ser un ejemplo de despliegue edge de un transformer de visión sobre un acelerador especializado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DehazeFormer, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 256×256 píxeles) |
| Tipos de cuantizacion | AMP (INT8 + BF16); la model card menciona también INT8 y BF16 como métodos disponibles en general |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | `.bm` (formato propietario del Blaize Picasso SDK); no se incluyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es DehazeFormer en su variante small, un Vision Transformer diseñado específicamente para single image dehazing. El modelo original está implementado en PyTorch y disponible en el repositorio https://github.com/IDKiro/DehazeFormer. No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición exacta del dataset de entrenamiento más allá del nombre (RESIDE-OUT), ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de ajuste.

El entrenamiento se realizó sobre el conjunto RESIDE-beta, subconjunto OTS (Outdoor Training Set), del dataset RESIDE (REalistic Single Image DEhazing), publicado por Boyi Li y colaboradores bajo licencia MIT. La innovación técnica destacable de esta versión no está en el modelo en sí, sino en su optimización para el hardware Blaize GSP: el SDK Picasso realiza una compilación específica para la arquitectura graph-native del acelerador, con el objetivo de reducir latencia y mejorar la eficiencia energética en inferencia edge. No se documentan en la información disponible técnicas como decodificación especulativa, atención lineal u otras optimizaciones algorítmicas.

## Capacidades

- Eliminación de niebla en imágenes individuales (single image dehazing) a resolución fija de 256×256 píxeles.
- Restauración de imágenes de escenas exteriores degradadas por niebla, entrenado sobre el subconjunto outdoor de RESIDE.
- Inferencia optimizada para el acelerador Blaize Xplorer mediante el SDK Picasso.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del dehazing.
- No se documentan capacidades de superresolución, detección, segmentación u otras tareas de visión.

## Casos de uso

- Restauración de imágenes de vigilancia exterior: el modelo puede procesar fotogramas de 256×256 píxeles capturados por cámaras IP en entornos con niebla, mejorando la visibilidad antes de pasarlos a un pipeline de detección o reconocimiento, siempre que se despliegue sobre hardware Blaize Xplorer.
- Preprocesado en vehículos autónomos o ADAS edge: al ejecutarse sobre un acelerador de bajo consumo (GSP), encaja en sistemas embarcados que necesitan limpiar la imagen de la cámara antes de la percepción, con la ventaja de la eficiencia energética del hardware Blaize.
- Drones de inspección de infraestructuras: para misiones en condiciones de baja visibilidad atmosférica, el modelo puede limpiar imágenes aéreas de 256×256 antes de enviarlas a un sistema de análisis, reduciendo el ancho de banda necesario si se procesa en el propio dron con un Xplorer.
- Postprocesado de imágenes satelitales o de teledetección: útil para mejorar la legibilidad de escenas exteriores con niebla o bruma antes de tareas de clasificación o segmentación, aunque limitado a la resolución de 256×256 y a la necesidad de hardware Blaize.
- Demostración y evaluación de la cadena de herramientas Picasso SDK: el repositorio sirve como ejemplo práctico de cómo empaquetar y ejecutar un transformer de visión en el acelerador GSP, útil para equipos que evalúen la plataforma Blaize.
- Procesamiento en el borde para IoT industrial: en despliegues con conectividad limitada, el modelo puede limpiar imágenes localmente en un dispositivo con Xplorer antes de transmitirlas, reduciendo costes de transmisión y latencia.
- Investigación en dehazing: como punto de partida reproducible (licencia MIT) para comparar el rendimiento del DehazeFormer small original con su versión cuantizada en AMP sobre hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Requiere un acelerador de IA Blaize Xplorer y el SDK Picasso instalado y configurado; no se documenta soporte para GPU convencionales (NVIDIA, AMD) ni para CPU.
- VRAM estimada: no disponible (el modelo se ejecuta en el acelerador GSP, no en GPU).
- GPU recomendadas: no aplica; el despliegue está restringido a hardware Blaize.
- ¿Cabe en GPU de consumo? No según la información disponible; el formato `.bm` es propietario del SDK de Blaize.
- Opciones de despliegue: SDK Picasso de Blaize; la utilidad `blaize-modeltool` permite inspeccionar el modelo con `blaize-modeltool info -i hf://Blaize-AI/Dehazeformers_ResideOUT/Dehazeformers_ResideOUT_amp_256_256.bm`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dehazeformers_ResideOUT (esta ficha) | no disponible | 256×256 píxeles | no disponible | MIT | Solo formato `.bm` para Blaize Xplorer |
| DehazeFormer small original (IDKiro) | no disponible | no disponible | no disponible | MIT | Pesos PyTorch en GitHub |
| Otras variantes DehazeFormer (base, large) | no disponible | no disponible | no disponible | MIT | Pesos PyTorch en GitHub |

No se dispone de datos de benchmarks ni de especificaciones de parámetros en la información proporcionada para establecer una comparación cuantitativa con alternativas. La comparación cualitativa principal es que esta versión está empaquetada para hardware Blaize, mientras que el modelo original de IDKiro se distribuye como código y pesos PyTorch reutilizables en GPU convencionales.

## Limitaciones y advertencias

- Modelo de visión especializado en dehazing: no es un modelo de lenguaje ni un modelo multimodal general; no debe evaluarse con métricas de texto.
- Resolución de entrada fija de 256×256 píxeles en la única variante incluida; no se documentan variantes de mayor resolución.
- Dependencia total del hardware Blaize Xplorer y del SDK Picasso: el fichero `.bm` no es portable a otras plataformas.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB según los metadatos; conviene verificar la integridad y disponibilidad real de los ficheros antes de usarlo en producción.
- No se documentan sesgos conocidos, pero al entrenarse sobre RESIDE-OUT (escenas exteriores) puede generalizar mal a interiores u otros dominios de imagen.
- Riesgo de artefactos o alucinación visual: como todo modelo generativo de restauración, puede introducir detalles inexistentes en zonas con niebla densa; no se han publicado evaluaciones cuantitativas en la información disponible.
- Licencia MIT para el modelo, pero la model card incluye un descargo de Blaize que exime de garantías y responsabilidad sobre el contenido de terceros; revisar los términos antes de uso comercial.
- No se especifican restricciones de uso comercial más allá de la licencia MIT, pero la responsabilidad de cumplimiento recae en el usuario según el texto de Blaize.
- No hay información sobre idiomas (no aplica), contexto (no aplica) ni latencia, lo que impide planificar un despliegue en producción con garantías.

## Enlaces

- Hugging Face: https://huggingface.co/Blaize-AI/Dehazeformers_ResideOUT
- Repositorio original DehazeFormer: https://github.com/IDKiro/DehazeFormer
- Dataset RESIDE: https://github.com/Boyiliee/RESIDE-dataset-link
- Blaize: https://www.blaize.com
