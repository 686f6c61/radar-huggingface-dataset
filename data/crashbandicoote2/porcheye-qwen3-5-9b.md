# Crashbandicoote2/porcheye-qwen3.5-9b

## Resumen

PorchEye es un modelo multimodal image-text-to-text derivado de Qwen/Qwen3.5-9B mediante ajuste fino supervisado y GRPO, especializado en el registro de eventos y la localización visual de objetos en secuencias de camaras domesticas o de seguridad. Lo desarrolla el usuario Crashbandicoote2 en el contexto de la White Circle Halo Competition y se entrena con el framework Halo. Su proposito es convertir 8 a 16 fotogramas clave con marca temporal en una salida JSON estructurada de eventos (llegadas de personas, entregas de paquetes, vehiculos, animales) o en una respuesta de tipo "find and show" que devuelve el fotograma y la caja delimitadora del objeto solicitado.

El modelo resuelve un problema concreto: los asistentes multimodales generalistas fallan al convertir secuencias de vigilancia en registros fiables, con alta tasa de falsas alarmas y errores de localizacion. PorchEye reduce esas falsas alarmas del 24,2 % al 0,4 % y mejora el F1 de eventos de 0,797 a 0,9828 sobre el modelo base, manteniendo un rendimiento general razonable (MMStar 0,6267, MMLU-Pro 0,510).

Tecnicamente es un transformer multimodal de 9.409.813.744 parametros con licencia Apache 2.0, disponible en safetensors (37,7 GB de repositorio). La longitud de contexto no se especifica en la informacion disponible. Incluye un bucle de herramienta de zoom que permite al modelo pedir un recorte de una region del fotograma a resolucion completa antes de responder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-9B con torre de vision |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal con torre de vision, y se ajusta en tres etapas encadenadas mediante LoRA sobre una unica GPU H100 en Modal, fusionando cada adaptador en el siguiente:

1. **SFT de registro de eventos**: LoRA de rango 64 aplicado a todas las capas lineales, incluida la torre de vision, durante 1 epoca. Se usan 7.299 filas procedentes de 2.433 clips: 1.400 escenas sinteticas de portal generadas con Qwen-Image y Qwen-Image-Edit-2511, 900 clips de Caltech Camera Traps y 133 clips de MEVA.
2. **SFT de find and show**: LoRA de rango 64, 1 epoca, 6.958 filas con demostraciones de 2.233 clips (zoom sobre objetivos que ocupan menos del 4 % del fotograma y posterior respuesta), mas 2.500 filas de replay del registro de eventos. Cada demostracion se divide en una fila por turno del asistente para que el bloque think vacio se escriba solo en el ultimo turno, evitando el desajuste entre entrenamiento e inferencia.
3. **GRPO offline**: LoRA de rango 32, learning rate 3e-5, sin KL, 300 pasos (se conserva el checkpoint 200, elegido sobre validacion) con 1.940 grupos muestreados de la etapa 2. La recompensa es el IoU de la caja de evidencia con una caja verdadera en el fotograma indicado, con credito de especie en preguntas de identificacion y una penalizacion de 0,05 por zoom.

La innovacion destacable es el bucle de herramienta de zoom: el modelo puede emitir `{"tool": "zoom", "time": "HH:MM:SS", "box": [x0, y0, x1, y1]}`, el llamador devuelve un recorte de esa region del fotograma a resolucion completa como siguiente turno de usuario, y el modelo continua. Esto permite localizar objetivos muy pequenos que no se resuelven en el fotograma completo.

## Capacidades

- Generacion de registros de eventos en JSON estructurado a partir de secuencias de fotogramas con marca temporal, con tipos predefinidos (`person_arrives`, `person_leaves`, `package_delivered`, `package_picked_up`, `mail_delivered`, `vehicle_arrives`, `vehicle_leaves`, `animal_passes`).
- Resumen de una frase del evento detectado y respuesta a una pregunta opcional en la misma salida JSON.
- Localizacion visual (visual grounding) mediante la tarea "find and show": devuelve `{"answer", "evidence": {"time", "box"}}` o `null` cuando el objeto no aparece.
- Uso de herramienta de zoom para pedir recortes de regiones del fotograma a resolucion completa.
- Razonamiento multi-turno dentro del bucle de zoom y respuesta.
- Descripcion de personas por rol y accion, sin identificacion de identidad.
- Capacidades generales heredadas del modelo base: razonamiento visual y textual (MMStar, MMLU-Pro), aunque ligeramente degradadas.
- Soporte de etiquetas think heredado de la plantilla de Qwen3.5.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- **Registro automatico de eventos en camaras de portal**: el modelo recibe 8 a 16 fotogramas clave con marca temporal y devuelve un unico JSON con el registro de eventos y un resumen, adecuado para alimentar un panel de control o un historial consultable.
- **Deteccion de entregas de paquetes**: identifica `package_delivered` y `package_picked_up` con un error de inicio de 0,275 s y un 0,4 % de falsas alarmas en clips sin actividad, lo que reduce el ruido en notificaciones al usuario.
- **Busqueda visual de objetos en grabaciones**: ante una peticion como "Show me the package", devuelve el fotograma y la caja del objeto, con un box hit del 52,9 % a IoU 0,5, util para revisiones rapidas de incidencias.
- **Verificacion de presencia de vehiculos o personas**: los tipos `vehicle_arrives`, `vehicle_leaves` y `person_arrives` permiten automatizar el control de accesos en campus o comunidades.
- **Analisis de camaras trampa para fauna**: con un acierto de especie del 81,8 % y un 100 % de respuestas correctas de "no visible", sirve para catalogar avistamientos en estudios de biodiversidad.
- **Triage de alertas en centros de monitorizacion**: al reducir las falsas alarmas del 24,2 % al 0,4 %, disminuye la carga de operadores que revisan clips sin eventos reales.
- **Integracion como herramienta en pipelines de agentes**: la salida JSON estricta (100 % de JSON valido en el conjunto de prueba) y el bucle de zoom permiten encadenar el modelo con funciones externas de recorte y almacenamiento.

## Benchmarks y rendimiento

Registro de eventos, conjunto de prueba PorchEye (733 clips, 3 semillas, temperatura 0,6):

| Metrica | Qwen3.5-9B | PorchEye |
|---|---|---|
| F1 de eventos | 0,797 ± 0,004 | 0,9828 ± 0,0014 |
| Recall de eventos | 0,809 | 0,9767 |
| Falsas alarmas en clips sin actividad | 24,2 % | 0,4 % |
| Error de tiempo de inicio | 1,19 s | 0,275 s |
| Preguntas respondidas correctamente | 85,4 % | 97,1 % |
| JSON valido | 99,1 % | 100 % |

Find and show, conjunto de prueba PorchEye find (504 peticiones de 402 clips, 3 semillas):

| Metrica | Qwen3.5-9B | PorchEye |
|---|---|---|
| Box hit (IoU >= 0,5, fotograma correcto) | 0,213 | 0,529 |
| IoU medio | 0,279 | 0,515 |
| Especie correcta | 0,539 | 0,818 |
| "No visible" correcto | 0,885 | 1,000 |
| Box hit en objetivos < 1 % del fotograma | 0,039 | 0,186 |

Comprobacion general (300 elementos por prueba):

| Metrica | Qwen3.5-9B | PorchEye |
|---|---|---|
| MMStar | 0,633 | 0,6267 |
| MMLU-Pro | 0,523 | 0,510 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.409.813.744 parametros, en bf16 se necesitan aproximadamente 18,8 GB solo para los pesos, mas memoria para activaciones y la torre de vision.
- GPU recomendadas: el autor entrena con una H100; para inferencia en bf16 son adecuadas A100 80 GB o H100. En cuantizacion de 8 bits podria caber en GPUs de 24 GB, aunque no se documentan variantes cuantizadas.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizacion, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: no se documentan; al ser un modelo image-text-to-text de Qwen3.5, seria compatible con stacks que soporten esa familia (por ejemplo vLLM o TGI), pero la informacion disponible no lo confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PorchEye (Qwen3.5-9B) | 9.409.813.744 | no disponible | Registro de eventos y grounding en camaras | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | no disponible | no disponible | Multimodal generalista | no disponible | Hugging Face |
| Modelos de vigilancia especializados | no disponible | no disponible | Deteccion de eventos | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa se limita a la tabla de resultados frente al modelo base.

## Limitaciones y advertencias

- Las imagenes de entrenamiento son portales sinteticos, camaras trampa y camaras de campus, no grabaciones reales de timbres; el rendimiento en video real de portal puede diferir.
- Muchos clips sinteticos muestran a la misma persona con ropa distinta entre fotogramas, ya que cada fotograma es una edicion de imagen independiente.
- En la tarea de find, GRPO mejoro los clips de camara trampa y sinteticos frente a la etapa de SFT, pero empeoro MEVA (box hit de 0,473 a 0,358) y los aciertos en objetivos pequenos cayeron de 0,312 a 0,186.
- Las cajas verdaderas de los clips sinteticos son los pixeles modificados por cada edicion, por lo que pueden quedar holgadas alrededor de la persona.
- Riesgo de alucinacion en la descripcion de eventos no presente en los fotogramas, aunque las falsas alarmas medidas son bajas (0,4 %).
- Limitaciones de contexto e idioma no documentadas.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- El modelo describe a las personas por rol y accion, nunca por identidad; no debe usarse para reconocimiento facial ni identificacion de individuos.

## Enlaces

- Hugging Face: https://huggingface.co/Crashbandicoote2/porcheye-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset SFT: https://huggingface.co/datasets/Crashbandicoote2/porcheye-sft
- Dataset find: https://huggingface.co/datasets/Crashbandicoote2/porcheye-find
- Dataset find GRPO: https://huggingface.co/datasets/Crashbandicoote2/porcheye-find-grpo
- Framework Halo: https://github.com/whitecircle/halo
