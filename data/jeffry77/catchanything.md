# jeffry77/CatchAnything

## Resumen

CatchAnything es un sistema de seguimiento de objetos en vídeo guiado por lenguaje natural (vision-language tracking) desarrollado por Jiawen Wen y colaboradores. El modelo resuelve el problema de localizar y seguir un objeto descrito mediante una frase en lenguaje natural, sin necesidad de una caja delimitadora inicial, y mantenerlo identificado fotograma a fotograma. Combina un rastreador local rápido con un componente de grounding multimodal que verifica la identidad del objetivo mediante una memoria jerárquica de observaciones pasadas.

El sistema se compone de dos piezas: un Local Tracker basado en DINOv2 ViT-L/14 con el runtime LoRAT, y un Semantic Grounder derivado del modelo nvidia/LocateAnything-3B, un MLLM de 3B parámetros. La innovación principal es el mecanismo Catch-Up Replay, que traslada candidatos retrasados al fotograma actual para que el rastreador adopte correcciones cuando la confianza es baja. Existe una variante acelerada con TensorRT que emplea dos GPU.

Es relevante porque aborda el seguimiento guiado por descripción semántica sin inicialización manual, un escenario habitual en análisis de vídeo, vigilancia y edición automatizada. El repositorio ocupa 11,6 GB e incluye pesos en safetensors, checkpoints binarios y la inicialización de DINOv2. La licencia es compuesta (catchanything-component-licenses) e incluye restricciones de investigación no comercial para el grounder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Local Tracker (DINOv2 ViT-L/14 + LoRAT) y Semantic Grounder (MLLM derivado de LocateAnything-3B) |
| Parametros totales | No disponible (el grounder base es de 3B; el tracker ViT-L/14 no se desglosa) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y binarios; TensorRT para la variante acelerada) |
| Idiomas soportados | Inglés (en) |
| Licencia | catchanything-component-licenses (licencia compuesta; el grounder sujeto a licencia NVIDIA con restricción no comercial de investigación y evaluación) |
| Formato de pesos | safetensors, binarios (.bin), checkpoint PyTorch (.pth) de DINOv2 |

## Arquitectura y entrenamiento

CatchAnything es un sistema de dos vías. El Local Tracker sigue el objeto en cada fotograma y se inicializa con DINOv2 ViT-L/14, ejecutándose sobre el runtime LoRAT. En paralelo, el Semantic Grounder, un MLLM de 3B parámetros derivado de nvidia/LocateAnything-3B, emplea la descripción textual y una memoria jerárquica de observaciones pasadas para comprobar la identidad del objetivo. El mecanismo Catch-Up Replay trae cada candidato retrasado al fotograma actual, donde el rastreador puede adoptar la corrección cuando la confianza es baja. La programación en tiempo de ejecución depende de la longitud del vídeo para planificar el grounding.

El entrenamiento del rastreador local utiliza los conjuntos VastTrack, LaSOT, TNL2K y TNLLT. El Semantic Grounder se deriva de LocateAnything-3B y añade datos de la familia RefCOCO. Según la model card, los modelos se mejoran con Qwen. No se incluyen datasets, estado del optimizador ni credenciales de entrenamiento. La variante CatchAnything-Accelerate emplea dos GPU con TensorRT, cuyos motores deben compilarse localmente en el hardware objetivo.

## Capacidades

- Seguimiento de objetos en vídeo guiado por descripción en lenguaje natural, sin caja delimitadora inicial.
- Localización y seguimiento fotograma a fotograma de un objetivo descrito textualmente.
- Verificación de identidad del objetivo mediante grounding multimodal con memoria jerárquica.
- Corrección de deriva mediante el mecanismo Catch-Up Replay cuando la confianza del rastreador es baja.
- Procesamiento de vídeo con planificación de grounding dependiente de la longitud del vídeo.
- Ejecución en un solo GPU o en dos GPU con TensorRT (perfil acelerado).
- Generación de vídeos renderizados con las trayectorias de seguimiento superpuestas.

## Casos de uso

- Análisis de vídeo de vigilancia: localizar y seguir a una persona descrita (por ejemplo, "el ciclista con chaqueta amarilla que pasa el autobús") sin delimitar manualmente el objetivo, aprovechando el grounding semántico para mantener la identidad entre oclusiones.
- Edición y postproducción de vídeo: seguir un objeto descrito en lenguaje natural para aplicar efectos, recortes o seguimiento de movimiento en herramientas de composición.
- Análisis deportivo: rastrear jugadores o elementos descritos textualmente a lo largo de un partido, usando el tracker local para la continuidad y el grounder para reidentificar tras cruces.
- Automatización de anotación de datasets: generar trayectorias de seguimiento inicializadas por descripción para etiquetar vídeos de entrenamiento sin cajas manuales.
- Robótica y sistemas autónomos en investigación: seguir un objetivo descrito por un operador humano en flujos de percepción visual, con corrección de identidad ante ambigüedad.
- Monitorización de fauna o tráfico: seguir un vehículo o animal descrito ("el coche rojo que gira a la izquierda") en secuencias largas, con la planificación de grounding adaptada a la duración del vídeo.
- Investigación en vision-language tracking: banco de pruebas para evaluar métodos de grounding con memoria sobre los conjuntos TNL2K, LaSOT, OTB99-Lang y TNLLT.

## Benchmarks y rendimiento

Resultados reportados en el paper con inicialización solo por lenguaje y una GPU (porcentajes):

| Métrica | TNL2K | LaSOT | OTB99-Lang | TNLLT | LaSOT-ext | WebUOT | WebUAV |
|---|---:|---:|---:|---:|---:|---:|---:|
| AUC | 58,80 | 63,71 | 65,87 | 56,74 | 43,73 | 46,09 | 37,32 |
| Precision | 63,19 | 68,46 | 87,17 | 67,50 | 47,38 | 44,83 | 46,90 |

Las comprobaciones de la release cubren solo funcionalidad, no rendimiento. No se han publicado comparativas directas con otros modelos en la información disponible.

## Requisitos de hardware

- Linux con GPU NVIDIA y driver compatible; Python 3.10 en entorno limpio.
- Perfil de una GPU (CatchAnything) o de dos GPU con TensorRT (CatchAnything-Accelerate).
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 11,6 GB y el grounder base es de 3B parámetros, por lo que se requiere una GPU de gama alta con memoria suficiente para el MLLM y el tracker ViT-L/14.
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del grounder y del ViT-L/14 se orienta a GPU de datacenter (A100, H100) o consumer de gama alta, sin confirmación del autor.
- Despliegue: el runtime propio del proyecto (https://github.com/Jeffry-wen/CatchAnything); no es compatible con un pipeline estándar de Transformers. Los motores TensorRT se compilan localmente en el hardware objetivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos alternativos en la información proporcionada. El modelo base del grounder es nvidia/LocateAnything-3B, que puede servir como referencia arquitectónica, pero no se aportan datos comparativos de rendimiento.

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| CatchAnything | Grounder 3B + ViT-L/14 | No disponible | Vision-language tracking | Compuesta, no comercial (grounder) |
| nvidia/LocateAnything-3B | 3B | No disponible | Visual grounding | NVIDIA (no comercial, investigación) |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El grounder está sujeto a la licencia NVIDIA, que restringe el uso a investigación y evaluación no comercial. Revisar los avisos de componentes antes de cualquier uso comercial.
- Las descripciones ambiguas, las oclusiones y la presencia de objetos similares pueden provocar cambios de identidad del objetivo.
- El modelo puede fallar en la inicialización del seguimiento.
- La programación en tiempo de ejecución depende de la longitud del vídeo y puede afectar a las predicciones.
- Solo soporta inglés.
- No es ejecutable mediante un pipeline estándar de Transformers; requiere el runtime del proyecto y mantener juntas las carpetas de pesos.
- Los resultados de benchmarks son del paper; las comprobaciones de la release cubren solo funcionalidad.
- Usar únicamente vídeos para los que se tenga autorización de procesamiento.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeffry77/CatchAnything
- Archivos del modelo: https://huggingface.co/jeffry77/CatchAnything/tree/main
- Página del proyecto y demos en vídeo: https://jeffry-wen.github.io/CatchAnything/
- Código de inferencia: https://github.com/Jeffry-wen/CatchAnything
- Paper: https://arxiv.org/abs/2612.09833
- Instalación: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/INSTALL.md
- Configuración de inferencia: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/INFERENCE.md
- Protocolos de evaluación: https://github.com/Jeffry-wen/CatchAnything/blob/main/docs/DATASETS.md
- Licencia del grounder (NVIDIA): https://huggingface.co/jeffry77/CatchAnything/blob/main/semantic_grounder/LICENSE
- Avisos de componentes: https://huggingface.co/jeffry77/CatchAnything/blob/main/LICENSE
- Modelo base del grounder: https://huggingface.co/nvidia/LocateAnything-3B
