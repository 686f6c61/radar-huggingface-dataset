# jeffry77/CatchAnything

## Resumen

CatchAnything es un sistema de seguimiento de objetos en vídeo guiado por lenguaje natural (vision-language tracking) desarrollado por Jiawen Wen y colaboradores, publicado en el repositorio de Hugging Face `jeffry77/CatchAnything`. El modelo permite localizar y seguir un objeto descrito en texto libre (por ejemplo, "el ciclista con chaqueta amarilla que adelanta al autobús") sin necesidad de proporcionar una caja delimitadora inicial, manteniendo la identidad del objetivo fotograma a fotograma.

La arquitectura combina dos componentes: un Local Tracker basado en DINOv2 ViT-L/14 con runtime LoRAT que sigue al objeto en cada fotograma, y un Semantic Grounder derivado de `nvidia/LocateAnything-3B` que verifica la identidad del objetivo mediante la descripción textual y una memoria jerárquica de observaciones pasadas. Un mecanismo denominado Catch-Up Replay alinea candidatos retrasados con el fotograma actual para corregir la trayectoria cuando la confianza cae.

Es relevante ahora porque aborda un problema clásico del tracking visual (la deriva de identidad y la necesidad de re-inicialización manual) mediante grounding multimodal y memoria dispersa, y porque separa el seguimiento rápido del razonamiento semántico, lo que permite perfiles de despliegue en una o dos GPU. El repositorio ocupa 11,6 GB y el modelo base es de 3B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Local Tracker (DINOv2 ViT-L/14 + LoRAT) y Semantic Grounder derivado de LocateAnything-3B (MLLM) |
| Parametros totales | 3B en el Semantic Grounder (base LocateAnything-3B); el Local Tracker no publica cifra de parámetros |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | catchanything-component-licenses (componente grounder sujeto a licencia NVIDIA con restricción no comercial) |
| Formato de pesos | safetensors (Semantic Grounder), `local_tracker.bin`, `dinov2_vitl14_pretrain.pth` (PyTorch) |

## Arquitectura y entrenamiento

El sistema se divide en dos módulos que operan en paralelo. El Local Tracker utiliza DINOv2 ViT-L/14 como extractor de características y el runtime LoRAT para el seguimiento fotograma a fotograma, con cabezas de predicción entrenadas específicamente. El Semantic Grounder parte de `nvidia/LocateAnything-3B`, un modelo multimodal de 3B parámetros, y añade parámetros aprendidos que se aplican sobre los tensores base del modelo original; incorpora una memoria jerárquica de observaciones pasadas para comprobar la identidad del objetivo descrito en lenguaje natural. El mecanismo Catch-Up Replay traslada cada candidato retrasado al fotograma actual para que el tracker adopte la corrección cuando la confianza es baja.

El entrenamiento del Local Tracker emplea los conjuntos VastTrack, LaSOT, TNL2K y TNLLT. El Semantic Grounder se entrena además con datos de la familia RefCOCO. El model card indica que los modelos se mejoran usando Qwen, sin detallar el procedimiento exacto (no se especifica si es destilación, generación de datos o RLHF). No se publican el número de tokens de entrenamiento, la composición completa del dataset ni estados del optimizador. El despliegue no funciona como pipeline estándar de Transformers: requiere el runtime del proyecto y, en el perfil acelerado, compilar motores TensorRT localmente en el hardware objetivo.

## Capacidades

- Seguimiento de objetos en vídeo guiado por descripción textual en lenguaje natural, sin caja delimitadora inicial.
- Localización y grounding visual de objetivos descritos mediante frases complejas (atributos, relaciones, acciones).
- Mantenimiento de identidad a lo largo del vídeo mediante memoria jerárquica y verificación semántica.
- Corrección de trayectoria mediante Catch-Up Replay cuando la confianza del tracker decae.
- Procesamiento de vídeo fotograma a fotograma con planificación basada en la longitud del vídeo.
- Perfiles de despliegue en una GPU y en dos GPU con TensorRT (CatchAnything-Accelerate).
- Soporte multilingüe: limitado a inglés según los metadatos del modelo.
- No se documentan capacidades de generación de texto general, tool calling, agentes ni visión fuera del ámbito de tracking.

## Casos de uso

- **Vigilancia y análisis de vídeo con consultas en lenguaje natural**: el operador describe un objetivo ("la persona con mochila roja que entra por la puerta") y el sistema lo localiza y sigue sin caja inicial, útil en revisiones de grabaciones donde no se conoce el fotograma de aparición.
- **Análisis deportivo automatizado**: seguimiento de un jugador concreto descrito por dorsal, posición o indumentaria a lo largo del partido, aprovechando que el Semantic Grounder corrige la identidad cuando hay oclusiones o jugadores similares.
- **Producción audiovisual y postproducción**: generación de máscaras o trayectorias de seguimiento para rotoscopia y etiquetado de objetos descritos por el editor, reduciendo el trabajo manual de keyframing.
- **Robótica y sistemas autónomos con instrucciones verbales**: integración del tracker en pipelines donde un operador indica verbalmente qué objeto seguir, usando el perfil de una GPU para despliegue embebido con NVIDIA.
- **Análisis de tráfico y movilidad**: seguimiento de vehículos o ciclistas descritos por atributos ("la furgoneta blanca que gira a la izquierda") en secuencias de cámaras de tráfico, con el perfil Accelerate para procesamiento de mayor volumen.
- **Investigación en visión por computador**: banco de pruebas para métodos de vision-language tracking, con evaluación sobre TNL2K, LaSOT, OTB99-Lang, TNLLT, LaSOT-ext, WebUOT y WebUAV y protocolos de evaluación publicados.
- **Etiquetado y anotación de datasets**: generación automática de trayectorias para construir datasets de tracking a partir de descripciones textuales, siempre que el uso previsto respete la restricción no comercial del componente grounder.

## Benchmarks y rendimiento

Resultados publicados en el paper con una sola GPU e inicialización solo de lenguaje (porcentajes):

| Metrica | TNL2K | LaSOT | OTB99-Lang | TNLLT | LaSOT-ext | WebUOT | WebUAV |
|---|---:|---:|---:|---:|---:|---:|---:|
| AUC | 58.80 | 63.71 | 65.87 | 56.74 | 43.73 | 46.09 | 37.32 |
| Precision | 63.19 | 68.46 | 87.17 | 67.50 | 47.38 | 44.83 | 46.90 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. El model card advierte de que estas cifras son resultados del paper y que las comprobaciones de la release cubren solo funcionalidad; la planificación en tiempo de ejecución puede afectar a las predicciones.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. El repositorio ocupa 11,6 GB e incluye el grounder de 3B parámetros, el tracker y los pesos de DINOv2 ViT-L/14; el perfil de una GPU debe alojar ambos componentes simultáneamente.
- **GPU recomendadas**: el model card exige una máquina Linux con GPU NVIDIA y driver compatible. El perfil Accelerate requiere dos GPU NVIDIA con TensorRT.
- **GPU de consumo**: no se confirma compatibilidad con GPU de consumo; el despliegue documentado se orienta a GPU NVIDIA con driver compatible y compilación local de motores TensorRT.
- **Opciones de despliegue**: runtime propio del proyecto (`inference.run`) con perfiles `single_gpu` y Accelerate (dos GPU con TensorRT). No es compatible con un pipeline estándar de Transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. El model card no publica cifras de FPS ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CatchAnything | 3B (grounder) + tracker DINOv2 ViT-L/14 | no disponible | Vision-language tracking sin caja inicial | catchanything-component-licenses (grounder con restricción no comercial NVIDIA) | Hugging Face + código en GitHub |
| nvidia/LocateAnything-3B | 3B | no disponible | Visual grounding multimodal | Licencia NVIDIA (restricción no comercial en investigación y evaluación) | Hugging Face |
| Trackers clásicos de la familia LaSOT (por ejemplo, métodos de tracking visual puro) | no disponible | no disponible | Single object tracking con caja inicial | variable según método | variable |

La comparativa con alternativas concretas de vision-language tracking no está disponible en la información proporcionada. El único modelo directamente comparable documentado es `nvidia/LocateAnything-3B`, del que CatchAnything deriva su Semantic Grounder y con el que comparte la restricción de licencia no comercial.

## Limitaciones y advertencias

- **Restricción de licencia**: el Semantic Grounder está sujeto a la licencia NVIDIA, que incluye una restricción de uso no comercial para investigación y evaluación. Cualquier uso comercial requiere revisar los términos de los componentes.
- **Solo inglés**: los metadatos declaran únicamente el idioma `en`; las descripciones en otros idiomas no están soportadas oficialmente.
- **Deriva de identidad**: el model card advierte de que descripciones ambiguas, oclusiones y objetos similares pueden provocar cambios de identidad del objetivo.
- **Fallos de inicialización**: el modelo puede fallar al inicializarse sobre el objetivo descrito.
- **Dependencia del runtime**: no funciona como pipeline estándar de Transformers; requiere el código del proyecto, una estructura de directorios concreta y, en el perfil Accelerate, compilar TensorRT localmente.
- **Planificación dependiente de la longitud del vídeo**: el tracker usa la duración del vídeo para planificar el grounding, y la planificación en tiempo de ejecución puede alterar las predicciones.
- **Riesgo de alucinación en el grounding**: al tratarse de un MLLM que verifica identidad a partir de texto, descripciones imprecisas pueden llevar a asociar el objetivo con el objeto equivocado.
- **Uso autorizado de vídeo**: el model card exige procesar únicamente vídeos para los que se tenga autorización.
- **Sin datos de entrenamiento completos**: no se publican el número de tokens, la composición íntegra del dataset ni el procedimiento exacto de mejora con Qwen.
- **Revisión del procesador incluido**: el model card recomienda revisar el procesador Python incluido antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeffry77/CatchAnything
- Archivos del modelo: https://huggingface.co/jeffry77/CatchAnything/tree/main
- Página del proyecto y demos en vídeo: https://jeffry-wen.github.io/CatchAnything/
- Código de inferencia: https://github.com/Jeffry-wen/CatchAnything
- Paper: https://arxiv.org/abs/2612.09833
- Documentación de instalación: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/INSTALL.md
- Documentación de inferencia: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/INFERENCE.md
- Protocolos de evaluación: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/DATASETS.md
- Licencia del componente grounder: https://huggingface.co/jeffry77/CatchAnything/blob/main/semantic_grounder/LICENSE
- Avisos de componentes: https://huggingface.co/jeffry77/CatchAnything/blob/main/LICENSE
- Modelo base: https://huggingface.co/nvidia/LocateAnything-3B
