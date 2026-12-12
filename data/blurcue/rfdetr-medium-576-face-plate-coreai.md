# BlurCue/rfdetr-medium-576-face-plate-coreai

## Resumen

RF-DETR Medium 576 for BlurCue (Core AI) es un detector de objetos derivado de RF-DETR Medium, entrenado por el proyecto BlurCue y exportado a Apple Core AI en formato `.aimodel` con precision fp16. Su proposito concreto es la redaccion automatica de caras y matricula de vehiculos en la aplicacion movil BlurCue para iPhone, de ahi la etiqueta `privacy` en el repositorio. No es un modelo de proposito general publicado para investigacion, sino un artefacto de despliegue ligado a un caso de uso de privacidad.

El modelo parte de los pesos del entrenamiento `rfdetr-medium-v5-576-box-e100`, identicos a los del paquete de escritorio del mismo proyecto, y opera sobre entradas de 576 × 576 pixeles RGB normalizadas en el rango [0, 1]. La salida son cajas normalizadas en formato cxcywh mas logits por canal (sigmoid por canal, con el canal 5 reservado para no-objeto). Los canales entrenados son cara, matricula, bicicleta, persona y vehiculo.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, sin descargas ni interacciones en el momento de la consulta, con un repositorio de 0,1 GB. Su interes tecnico esta en el pipeline de exportacion a Core AI y en el enfoque de deteccion orientado a redaccion, no en un rendimiento de benchmarks publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (transformer de deteccion DETR con backbone, segun la familia RF-DETR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision; entrada fija de 576 × 576) |
| Tipos de cuantizacion | fp16 (exportacion Core AI); otras no disponibles |
| Idiomas soportados | no disponible (no aplica: deteccion de objetos) |
| Licencia | apache-2.0 |
| Formato de pesos | `.aimodel` (Apple Core AI); pesos originales del entrenamiento no publicados en este repo |
| Canales de deteccion | cara, matricula, bicicleta, persona, vehiculo (canal 5 = no-objeto) |
| Entrada | 1 frame RGB 576 × 576, rango [0, 1], normalizacion ImageNet dentro del grafo |
| Salida | `dets` (cajas cxcywh normalizadas) y `labels` (logits crudos, sigmoid por canal) |
| Requisitos de plataforma | iOS 27 / macOS 27 |

## Arquitectura y entrenamiento

RF-DETR es una familia de detectores basada en el paradigma DETR (Deteccion con Transformers), que combina un backbone convolucional con un decoder transformer y asignacion de objetivos tipo set prediction. La variante Medium opera sobre una resolucion de entrada de 576 × 576, coherente con el identificador del modelo. El repositorio no detalla el numero de parametros ni la composicion del backbone.

El entrenamiento corresponde a la ejecucion `rfdetr-medium-v5-576-box-e100`, con 100 epocas segun la nomenclatura, y produce un detector "box-only": solo cajas, sin mascaras de segmentacion. Los pesos son los mismos que los del paquete de escritorio de BlurCue, y este repositorio anade unicamente la exportacion a Core AI en fp16. No se especifican en la model card el volumen de datos de entrenamiento, la composicion del dataset, ni si hubo ajuste fino con RLHF o DPO (no aplicable en deteccion). La innovacion destacable es la integracion de la normalizacion ImageNet dentro del grafo y la exportacion nativa a Core AI para ejecucion en dispositivo.

## Capacidades

- Deteccion de objetos en imagenes RGB de 576 × 576 con salida de cajas y logits por clase.
- Deteccion especifica de caras y matriculas de vehiculo, orientada a redaccion de datos personales.
- Deteccion adicional de bicicletas, personas y vehiculos.
- Ejecucion en dispositivo mediante Apple Core AI (`.aimodel`, fp16) en iOS 27 y macOS 27.
- Inferencia de una sola etapa por frame; no soporta video de forma nativa mas alla del procesado frame a frame.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- Capacidades multilingues: no aplicable.

## Casos de uso

- Redaccion de caras en fotos y videos de la app BlurCue: el detector localiza caras con el canal correspondiente y la aplicacion aplica desenfoque o pixelado antes de compartir la imagen, sin enviar datos a la nube.
- Redaccion de matriculas de vehiculo: el canal de matricula permite difuminar la placa en capturas de trafico o aparcamiento, cumpliendo requisitos de privacidad en publicaciones.
- Anonimizacion previa a subida a redes sociales: procesado en dispositivo con Core AI, de modo que la imagen original nunca sale del telefono.
- Moderacion de contenido en aplicaciones de fotografia: deteccion de personas y vehiculos para etiquetado automatico o para decidir que zonas requieren tratamiento.
- Analitica de escenas urbanas: conteo de personas, bicicletas y vehiculos en frames capturados, util para estudios de movilidad a pequena escala.
- Pipeline de privacidad en herramientas de escritorio: reutilizacion de los mismos pesos del paquete de escritorio para procesar lotes de imagenes de forma coherente con la app movil.
- Prototipado de deteccion en el ecosistema Apple: integracion del `.aimodel` en apps macOS 27 o iOS 27 para validar el flujo de inferencia antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta exportado para ejecucion en dispositivo Apple (Core AI), no para GPU de escritorio.
- GPU recomendadas: no aplica en el formato `.aimodel`; requiere hardware Apple con soporte de Core AI (iOS 27 / macOS 27).
- Cabe en consumer GPU: no disponible para el artefacto publicado; los pesos originales de RF-DETR Medium, en otro formato, podrian ejecutarse en GPU de consumo, pero no se documenta en este repositorio.
- Opciones de despliegue: Apple Core AI (`.aimodel`) exclusivamente segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RF-DETR Medium 576 (este) | no disponible | 576 × 576 | apache-2.0 | Core AI, uso en BlurCue | Detector box-only con canales de cara y matricula |
| RF-DETR Medium (base, Roboflow) | no disponible en la informacion | variable | no disponible en la informacion | Pesos publicos segun el proyecto original | Modelo base del que deriva este ajuste |
| YOLO (familia) | variable segun variante | variable | variable (AGPL o comercial) | Amplia | Alternativa de deteccion en tiempo real; no se dispone de comparacion numerica |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: cero descargas e interacciones en el momento de la consulta; no hay validacion externa publica.
- Entrada fija de 576 × 576 con estiramiento de la imagen, lo que puede degradar la deteccion en relaciones de aspecto muy distintas.
- Solo cajas: no genera mascaras, por lo que la redaccion debe aplicarse sobre regiones rectangulares.
- Rendimiento en caras pequenas, oclusiones o angulos extremos no documentado.
- Riesgo de falsos negativos en caras y matriculas: una deteccion fallida implica que el dato personal no se redacta, con el consiguiente riesgo de privacidad.
- Dependencia de plataforma: requiere iOS 27 / macOS 27; no es portable a otros entornos sin reexportacion.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni documenta el dataset de entrenamiento, lo que dificulta evaluar sesgos.
- Sesgos conocidos: no documentados; al ser un ajuste especifico del proyecto, puede estar sesgado hacia las condiciones de captura de su dataset.
- No apto para generacion de texto, razonamiento ni tareas multimodales mas alla de la deteccion.

## Enlaces

- Hugging Face: https://huggingface.co/BlurCue/rfdetr-medium-576-face-plate-coreai
- Repositorio del proyecto RF-DETR (referencia de la familia): no disponible en la informacion proporcionada
- Paper o blog de RF-DETR: no disponible en la informacion proporcionada
- Demo o aplicacion BlurCue: no disponible en la informacion proporcionada
