# l-lt/LoRATv3-B224

## Resumen

LoRATv3-B224 es un modelo de seguimiento visual de objetos (visual object tracking) desarrollado por Liting Lin y colaboradores, presentado junto al articulo "LoRATv3: Foveated search and low-cost relocation in frame-wise causal trackers". No es un modelo de lenguaje: es un tracker de video que localiza un objeto a lo largo de una secuencia de fotogramas, partiendo de una caja delimitadora inicial en el primer frame. Emplea como columna vertebral un ViT-B/14 de DINOv2 (timm/vit_base_patch14_dinov2.lvd142m) congelado y anade modulos entrenados especificos de seguimiento.

El modelo opera con plantillas de 112 x 112 pixeles y una region de busqueda de 224 x 224, lo que define su sufijo "B224". Con 66.567.189 parametros totales en el checkpoint safetensors y un repositorio de 0,3 GB, es un modelo compacto orientado a inferencia frame a frame en tiempo real. La variante "B224+" incorpora un mecanismo de relocalizacion de bajo coste que mejora ligeramente las metricas.

Su relevancia radica en que combina un backbone fundacional de vision ya preentrenado con un entrenamiento ligero de seguimiento, logrando resultados competitivos en LaSOT, VastTrack y LaSOT_ext con un coste computacional reducido y licencia Apache 2.0, lo que facilita su uso comercial e integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-B/14 (DINOv2) como backbone congelado + modulos de seguimiento entrenados |
| Parametros totales | 66.567.189 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto); plantilla 112 x 112 y region de busqueda 224 x 224 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors); pesos DINOv2 descargados de timm/vit_base_patch14_dinov2.lvd142m |

## Arquitectura y entrenamiento

LoRATv3-B224 es un tracker causal frame a frame construido sobre un Vision Transformer ViT-B/14 de DINOv2. El backbone DINOv2 permanece congelado y se descarga desde su repositorio de Hugging Face en el primer uso; el checkpoint publicado contiene unicamente los parametros entrenados especificos de la tarea de seguimiento. El modelo procesa una plantilla de 112 x 112 pixeles que representa el objeto objetivo y una region de busqueda de 224 x 224 pixeles en cada fotograma para localizar el objeto.

La contribucion tecnica del articulo es un mecanismo de "busqueda foveada" (foveated search) y una relocalizacion de bajo coste, que permiten recuperar el objetivo tras oclusiones o perdidas sin un coste computacional elevado. La variante B224+ integra esa relocalizacion dentro del objeto `Tracker`. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Seguimiento visual de objetos en video: localiza un objeto frame a frame a partir de una caja inicial.
- Inicializacion con `tracker.init(image, bbox)` y seguimiento con `tracker.track(image)` devolviendo `[x, y, w, h]`.
- Procesamiento de imagenes como tensores uint8 RGB de forma (3, H, W).
- Relocalizacion del objetivo tras perdidas u oclusiones en la variante B224+.
- Ejecucion en GPU CUDA y en Apple Silicon via `device='mps'`.
- Inferencia causal frame a frame (sin acceso a fotogramas futuros), adecuada para streaming.
- No soporta tool calling, agentes, texto ni capacidades multilingues, al ser un modelo puramente visual.

## Casos de uso

- Vigilancia y videovigilancia inteligente: seguir a una persona o vehiculo concreto a lo largo de una grabacion partiendo de una deteccion inicial, gracias a la inferencia causal frame a frame.
- Analisis deportivo: rastrear la trayectoria de un jugador o un balon en secuencias de video para generar estadisticas de movimiento.
- Robotica y drones: seguimiento de un objetivo visual en tiempo real con un modelo compacto (0,3 GB) apto para hardware embebido con GPU.
- Edicion de video y postproduccion: seguimiento de objetos para aplicar efectos, desenfoques o etiquetas de forma automatica.
- Automocion y asistencia a la conduccion: seguimiento de peatones u otros vehiculos en secuencias de camara como componente de percepcion.
- Investigacion en vision por computador: linea base reproducible (licencia Apache 2.0) para experimentos de tracking sobre LaSOT, VastTrack y LaSOT_ext.
- Analisis de video biologico: seguimiento de animales o celulas en grabaciones cientificas con regiones de busqueda de 224 x 224.

## Benchmarks y rendimiento

Resultados publicados en la model card (SUC / P_norm / P):

| Tracker | LaSOT | VastTrack | LaSOT_ext |
|---|---|---|---|
| LoRATv3-B224 | 74,7 / 84,4 / 81,5 | 42,1 / 46,0 / 43,0 | 54,3 / 66,0 / 61,7 |
| LoRATv3-B224+ (con relocalizacion) | 76,1 / 86,1 / 83,1 | 42,6 / 46,4 / 43,5 | 55,9 / 68,0 / 63,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 66,5 millones de parametros y un repo de 0,3 GB, la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU CUDA con memoria suficiente; el codigo permite `device='cuda'` o `device='mps'` en Mac.
- Cabe en GPU de consumo: si, por el tamano del checkpoint (0,3 GB) y el backbone ViT-B.
- Opciones de despliegue: el codigo oficial `LitingLin/LoRATv3` mediante la clase `Tracker` (`Tracker.from_pretrained('l-lt/LoRATv3-B224')`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros trackers comparables (parametros, contexto, rendimiento o licencia) mas alla de las dos variantes del propio modelo. Por tanto, la comparativa con alternativas se indica como no disponible.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Requiere una caja delimitadora inicial valida en el primer fotograma; el rendimiento depende de la calidad de esa inicializacion.
- La region de busqueda esta fijada en 224 x 224, lo que puede limitar el seguimiento de objetos que se desplazan rapidamente fuera de esa ventana.
- Riesgo de deriva o perdida del objetivo en oclusiones prolongadas; la relocalizacion solo esta integrada en la variante B224+.
- No se documentan sesgos especificos, pero al heredar el backbone DINOv2 puede arrastrar sesgos de sus datos de preentrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del backbone DINOv2 descargado por separado.
- No se han publicado datos de latencia, throughput ni cuantizacion, lo que dificulta planificar despliegues en produccion.
- El articulo asociado (arXiv:2612.00520) y el modelo tienen fecha de 2026; verificar la vigencia de los enlaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/l-lt/LoRATv3-B224
- Articulo: https://arxiv.org/abs/2612.00520
- Codigo: https://github.com/LitingLin/LoRATv3
- Backbone base: https://huggingface.co/timm/vit_base_patch14_dinov2.lvd142m
