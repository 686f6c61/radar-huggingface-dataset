# maai-kyoto/nod_det_jp

## Resumen

MaAI head-nod detector (Japanese) es un par de modelos de deteccion de asentimientos de cabeza (head nods) a partir de video y audio, desarrollados por MaAI-Kyoto para su herramienta MaAI-NodDet. No se trata de un modelo de lenguaje: es un detector multimodal especializado en comportamiento no verbal, pensado para integrarse en sistemas de dialogo hablado y en flujos de anotacion de corpus conversacionales. Detecta los asentimientos de una unica persona en una conversacion, frame a frame, a 25 Hz.

El paquete incluye dos variantes con el mismo diseno: un detector causal (online) que decide cada 40 ms sin mirar al futuro, adecuado para deteccion en tiempo real dentro de un sistema de dialogo, y un detector offline que observa la grabacion completa (ventana de 60 s) y sirve como ayuda a la anotacion, con salida en ELAN o CSV. Ambos comparten arquitectura: un Conformer de 4 capas con dimension 128 y aproximadamente 2,0 M de parametros, sin contar el codificador Mimi congelado que procesa el habla.

Su relevancia es practica: los asentimientos son una senal clave de retroalimentacion en la conversacion, y estos modelos los detectan con un coste computacional minimo (unos 18 ms por frame en CPU de escritorio, incluyendo seguimiento facial y flujo optico). La licencia MIT y la disponibilidad via `pip install maai-noddet` facilitan su adopcion en prototipos de agentes conversacionales y en investigacion sobre analisis de dialogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer de 4 capas (d = 128) con atencion cruzada a dos flujos de habla Mimi; entrada de movimiento de cabeza a 25 Hz |
| Parametros totales | ~2,0 M (sin el codificador Mimi) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | online: 8 s de pasado; offline: ventana completa de 60 s |
| Tipos de cuantizacion | no disponible (pesos PyTorch en coma flotante) |
| Idiomas soportados | japones (habla); sin audio funciona solo con video en cualquier idioma |
| Licencia | MIT (pesos); Mimi CC BY 4.0; MediaPipe Face Landmarker Apache-2.0 |
| Formato de pesos | state_dict de PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La entrada de video se compone de rotacion de cabeza y cinco landmarks faciales extraidos con MediaPipe Face Landmarker, la posicion de la cabeza ajustada a partir de ellos y flujo optico denso (OpenCV DIS) alrededor de la cara, todo a 25 Hz. Opcionalmente, se anaden dos flujos de habla a 12,5 Hz (la voz del propio hablante y la del interlocutor) codificados por el encoder Mimi congelado. Los frames de cabeza atienden a ambos flujos de habla mediante atencion cruzada y despues pasan por un Conformer de 4 capas con d = 128. La salida es una probabilidad de asentimiento por frame a 25 Hz.

El modelo online es causal y solo atiende a los 8 s de pasado; el offline atiende a la ventana completa de 60 s. El entrenamiento uso dos corpus japoneses: conversaciones informales de dos participantes del propio grupo (aun no publicadas) y el Chiba University 3-party Conversation Corpus (Den y Enomoto, 2007), con anotaciones de asentimiento de la sesion 2 del corpus y de las sesiones 1 y 3 anotadas por Mori et al. (2025). Los conjuntos de entrenamiento y test no comparten hablante ni conversacion, y la epoca se selecciono sobre los conjuntos de desarrollo de ambos corpus.

## Capacidades

- Deteccion de asentimientos de cabeza frame a frame a 25 Hz, con salida de probabilidad por frame.
- Deteccion causal en tiempo real (online): decide cada 40 ms sin lookahead, apta para sistemas de dialogo interactivos.
- Deteccion offline sobre grabaciones completas (ventana de 60 s), orientada a anotacion.
- Fusion multimodal de video y habla: incorpora la voz del hablante y la del interlocutor como senales auxiliares.
- Funciona solo con video cuando no hay audio o el audio no es fiable (microfono de sala, idiomas distintos del japones).
- Salida exportable a ELAN (`.eaf`) y CSV mediante la herramienta `maai-noddet annotate`.
- Servicio HTTP local para deteccion online mediante `maai-noddet serve` (puerto 8765).

## Casos de uso

- Agentes conversacionales en tiempo real: el detector online permite que un agente virtual detecte si el usuario asiente y adapte el turno o el ritmo de la conversacion, con una latencia de decision de 40 ms y un coste de CPU bajo.
- Analisis de corpus de dialogo: el detector offline genera anotaciones de asentimiento en ELAN o CSV sobre grabaciones ya existentes, acelerando el etiquetado manual de corpus conversacionales en japones.
- Investigacion en comportamiento no verbal: cuantificar la frecuencia y distribucion de asentimientos por hablante y por turno en estudios de interaccion, usando la salida a 25 Hz como serie temporal.
- Evaluacion de sistemas de dialogo hablado: medir si un agente provoca retroalimentacion no verbal adecuada en el usuario comparando la tasa de asentimientos entre condiciones.
- Herramientas de accesibilidad y analisis de reuniones: detectar asentimientos como senal de acuerdo o seguimiento en grabaciones de reuniones de dos o tres participantes en japones.
- Anotacion asistida en proyectos de linguistica: preanotar automaticamente los asentimientos y revisar manualmente solo los casos dudosos, reduciendo el tiempo de etiquetado.
- Prototipos de analisis multimodal: combinar la deteccion de asentimientos con otras senales (prosodia, mirada) en pipelines de investigacion, dado el bajo coste del modelo (~2 M de parametros).

## Benchmarks y rendimiento

Event F1 con umbral 0,5 sobre conversaciones de test no vistas; tras suavizado por voto mayoritario, un asentimiento detectado cuenta como correcto si solapa con uno anotado.

| Conjunto de test | Online, video | Online, video + habla | Offline, video | Offline, video + habla |
|---|---|---|---|---|
| Propio (japones, dos participantes) | 0,857 | 0,863 | 0,880 | 0,884 |
| Chiba (japones, tres participantes) | 0,729 | 0,734 | 0,757 | 0,759 |

Velocidad: el modelo online tarda unos 18 ms por frame en CPU de escritorio (Intel Core i5-14600, 4 hilos), incluyendo seguimiento facial y flujo optico.

## Requisitos de hardware

- Inferencia en CPU: el modelo online corre a ~18 ms por frame en un Intel Core i5-14600 con 4 hilos, incluyendo preprocesado de video; no requiere GPU.
- VRAM estimada: no disponible; con ~2 M de parametros el modelo es marginal en memoria, y el coste dominante es el preprocesado (MediaPipe, OpenCV) y el encoder Mimi si se usa audio.
- GPU recomendadas: no disponibles; cualquier GPU consumer moderna es sobrada para el modelo, aunque no es necesaria.
- Cabe en cualquier GPU consumer e incluso en CPU de escritorio.
- Opciones de despliegue: paquete `maai-noddet` (`maai-noddet annotate` para offline, `maai-noddet serve` para online via HTTP en el puerto 8765); pesos en PyTorch.
- Latencia: decision online cada 40 ms (25 Hz) con ~18 ms de computo por frame en CPU; throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables de deteccion de asentimientos en la informacion proporcionada; la comparativa cuantitativa no esta disponible. Como referencia cualitativa, se trata de un detector especifico de tarea y muy ligero (~2 M de parametros), a diferencia de modelos genericos de vision o de lenguaje, y su licencia MIT facilita el uso comercial.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| MaAI head-nod detector (online) | ~2,0 M | 8 s de pasado | Deteccion de asentimientos causal | MIT |
| MaAI head-nod detector (offline) | ~2,0 M | 60 s | Deteccion de asentimientos offline | MIT |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola persona por video, filmada aproximadamente de frente; no maneja escenas con varias personas.
- El audio debe provenir del microfono propio de cada persona; un microfono de sala que mezcla a los hablantes se aleja de los datos de entrenamiento, por lo que en ese caso debe usarse solo video.
- Los codificadores de habla se entrenaron solo en japones; para otros idiomas debe usarse solo video.
- Sesgo cultural: los modelos se entrenaron con conversaciones japonesas; la forma de asentir varia entre culturas y situaciones, por lo que hay que validar la salida sobre datos propios.
- Riesgo de falsos positivos y negativos en conversaciones de tres participantes (F1 de 0,729-0,759 frente a 0,857-0,884 en dos participantes).
- La ventana del modelo online es de solo 8 s de pasado; el offline requiere la grabacion completa, por lo que no sirve para tiempo real.
- El paper y el corpus propio de dos participantes estan pendientes de publicacion, lo que limita la reproducibilidad completa del entrenamiento.
- Licencia MIT para los pesos, pero el encoder Mimi es CC BY 4.0 y MediaPipe Face Landmarker Apache-2.0; hay que respetar las condiciones de esas dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maai-kyoto/nod_det_jp
- Repositorio MaAI-NodDet: https://github.com/MaAI-Kyoto/MaAI-NodDet
- Encoder Mimi (Kyutai): https://huggingface.co/kyutai/mimi
- Corpus Chiba University 3-party Conversation Corpus (Den y Enomoto, 2007): https://doi.org/10.1002/9780470512470.ch17
- Mori et al. (2025), Structure of Nods in Conversation, PLOS ONE: https://doi.org/10.1371/journal.pone.0323448
