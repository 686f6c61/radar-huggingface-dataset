# minpeter/aether

## Resumen

Aether es una familia de modelos de deteccion de elementos de interfaz de usuario movil, publicada por el desarrollador minpeter bajo licencia Apache 2.0. No es un modelo de lenguaje, sino un detector de objetos especializado en pantallas de movil (iOS y Android) disenado para agentes GUI que operan en dispositivo o en CPU. La version documentada en la model card es Aether v3.1, que agrupa cinco variantes ONNX (Nano, S, Pro, Omega-S y Omega-Pro) con tamanos entre 12,3 MB y 162,2 MB.

El problema que resuelve es la localizacion rapida y sin post-procesado NMS de elementos interactivos (botones, iconos, campos de busqueda, teclas, filas de lista) en capturas reales de pantalla, un paso previo imprescindible para que un agente pueda decidir donde pulsar. Frente al baseline OmniParser YOLOv8, las variantes Aether-S y Aether-Pro mejoran el F1@50 en iOS de 0,4851 a 0,7029 y 0,7074 respectivamente, manteniendo latencias de 136-231 ms en CPU de 4 hilos.

La relevancia actual reside en su enfoque NMS-free, su ejecucion en CPU sin GPU y la variante Omega, que anade clasificacion semantica en 10 roles de UI, lo que permite a un agente razonar sobre el tipo de control ademas de su posicion. El repositorio ocupa 0,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector transformer con consultas duales micro/macro, muestreo de RoI 3x3 y atencion completa (familia Aether-v3.1), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (los ficheros publicados son ONNX FP32) |
| Idiomas soportados | no disponible (no procesa texto; depende del contenido visual de la UI) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`) |
| Resolucion de entrada | 768 (Nano, S, Omega-S) o 960 (Pro, Omega-Pro) |
| Numero de clases | 1 (Nano, S, Pro) o 10 roles (Omega-S, Omega-Pro) |
| Salidas | `logits` `[1, Q, C]` y `pred_boxes` `[1, Q, 4]` normalizadas, sin NMS |

## Arquitectura y entrenamiento

La model card describe Aether-v3.1 como un detector con dos innovaciones principales. Por un lado, usa pools de consultas dedicados para iconos pequenos y densos (micro) y para tarjetas y banners anchos (macro), lo que permite cubrir escalas muy distintas en la misma imagen. Por otro, incorpora muestreo de rejilla RoI 3x3, memoria 2D en P4 y auto-atencion completa, lo que segun el autor elimina la degradacion del modo ligero con atencion dispersa y mantiene un recall de objetos pequenos densos del 64-66%.

El modelo integra un calibrador de tamano precalculado (`SizeCal`, α=0,08) y alineacion semantica DINOv2-REPA, ambos "horneados" en los pesos, de modo que no anaden coste en tiempo de inferencia. La variante Omega anade una cabeza de clasificacion en 10 roles semanticos: `button`, `icon_button`, `nav_back_close`, `search_field`, `switch`, `tab`, `list_row`, `keyboard_key`, `media_map_control` y `chip_or_link`. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no procede en un detector).

El contrato de entrada exige `pixel_values` en formato `[1, 3, S, S]`, float32, RGB en rango [0, 1], con letterbox rellenado a 114/255; el autor recomienda aplicar una correccion gamma de 0,60 en modo oscuro cuando la luminancia media es inferior a 85. Las salidas son logits por consulta (aplicar sigmoid) y cajas normalizadas en espacio letterbox, sin necesidad de NMS.

## Capacidades

- Deteccion de elementos de interfaz movil en capturas de iOS y Android, con una sola clase generica o con 10 roles semanticos en las variantes Omega.
- Deteccion NMS-free: la salida ya viene depurada, lo que simplifica el pipeline y reduce latencia.
- Clasificacion semantica de controles (boton, icono, campo de busqueda, interruptor, pestana, tecla, etc.) en Omega-S y Omega-Pro.
- Manejo de objetos pequenos y densos (iconos) y de elementos anchos (tarjetas, banners) mediante consultas duales.
- Inferencia en CPU con ONNX Runtime, sin GPU, con latencias de 136-231 ms en 4 hilos.
- Soporte de modo oscuro mediante correccion gamma documentada.
- No soporta tool calling, agentes multi-paso ni capacidades de lenguaje: es un componente de percepcion visual.

## Casos de uso

- Agentes GUI en dispositivo: un agente Android o iOS usa Aether-S para localizar los elementos interactivos de la pantalla actual antes de decidir la siguiente accion, gracias a su latencia de 231 ms en CPU.
- Automatizacion de pruebas de UI: Aether-Omega-S clasifica cada elemento por rol, lo que permite a un framework de testing identificar botones, campos y pestanas sin selectores fragiles.
- Asistentes de accesibilidad: deteccion de controles y su rol para generar descripciones o resaltados sobre la pantalla en tiempo real en dispositivos de gama baja.
- RPA movil en servidores sin GPU: Aether-Nano v1 procesa capturas a 7,4 FPS en CPU de 4 hilos, suficiente para flujos de relleno de formularios o navegacion repetitiva.
- Extraccion estructurada de pantallas: Aether-Omega-Pro con entrada a 960 px y 10 roles permite reconstruir el arbol semantico de una pantalla para analitica o documentacion automatica.
- Moderacion y auditoria de apps: deteccion de elementos sensibles (botones de compra, interruptores, enlaces) en capturas masivas para revision de cumplimiento.
- Pipelines de agentes multimodales: Aether actua como modulo de percepcion que alimenta a un LLM planificador, aportando cajas y roles en lugar de pixeles crudos.

## Benchmarks y rendimiento

Evaluacion del autor sobre 149 capturas iOS reales no vistas (`val_ios_real`, 3.141 elementos de UI), ONNX Runtime FP32 en CPU de 4 hilos:

| Modelo | Tamano | Entrada | Latencia CPU 4T | iOS F1@50 | Recall denso-pequeno | Hit-Center | Clases | Conf. recomendada |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Aether-Nano v1 | 12,3 MB | 768 | 136 ms (7,4 FPS) | 0,6883 | 60,2% | 70,1% | 1 | 0,60 |
| Aether-S v1 | 32,8 MB | 768 | 231 ms | 0,7029 | 64,3% | 73,6% | 1 | 0,55 |
| Aether-Pro v2 | 160,3 MB | 960 | no disponible | 0,7074 | 62,5% | 72,6% | 1 | 0,65 |
| Aether-Omega-S v2 | 31,5 MB | 768 | 223 ms | 0,6780 | 65,0% | 76,4% | 10 | 0,45 |
| Aether-Omega-Pro v1 | 162,2 MB | 960 | no disponible | 0,6984 | 65,6% | 76,9% | 10 | 0,50 |
| OmniParser YOLOv8 (baseline) | 11,6 MB | 640 | 139 ms | 0,4851 | 40,1% | no disponible | 1 | no disponible |

## Requisitos de hardware

- Inferencia exclusivamente en CPU: los modelos estan exportados a ONNX y el autor reporta latencias con ONNX Runtime en 4 hilos.
- VRAM: no aplica; no se requiere GPU. El consumo de memoria RAM es proporcional al tamano del fichero (12-162 MB) mas el buffer de activaciones.
- GPU: no documentadas; podrian usarse con el proveedor CUDA de ONNX Runtime, pero no hay cifras publicadas.
- Cabe en cualquier equipo consumer, incluidos moviles y mini-PC, dado el tamano maximo de 162 MB.
- Despliegue: ONNX Runtime (CPU o GPU), integrable en `agent-iphone` y `agent-android` mediante `agent-iphone models install-aether --file aether-s-v1.onnx`.
- Latencia: 136 ms (Nano), 223-231 ms (S y Omega-S) en CPU de 4 hilos; no hay datos de throughput para Pro y Omega-Pro.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Entrada | F1@50 iOS | Clases | Licencia |
|---|---|---:|---:|---:|---:|---|
| Aether-S v1 | Detector UI ONNX | 32,8 MB | 768 | 0,7029 | 1 | Apache 2.0 |
| Aether-Omega-S v2 | Detector UI + roles | 31,5 MB | 768 | 0,6780 | 10 | Apache 2.0 |
| OmniParser YOLOv8 | Detector UI | 11,6 MB | 640 | 0,4851 | 1 | no disponible en la informacion |
| Otros detectores UI (Grounding DINO, Florence-2) | Detector/VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa solo es posible con el baseline OmniParser YOLOv8 incluido por el autor; no se aportan datos de otros detectores de UI como Grounding DINO o Florence-2.

## Limitaciones y advertencias

- Entrenado y evaluado principalmente sobre capturas iOS reales; el rendimiento en Android u otras plataformas no se documenta con cifras.
- El conjunto de evaluacion es pequeno (149 imagenes, 3.141 elementos), por lo que las metricas tienen incertidumbre no reportada.
- No es un modelo de lenguaje: no genera texto, no razona y no puede usarse como agente por si solo.
- Las variantes Omega clasifican en 10 roles fijos; elementos fuera de esa taxonomia pueden asignarse a la clase mas cercana.
- Requiere preprocesado especifico (letterbox a 114/255 y correccion gamma en modo oscuro) para reproducir los resultados.
- Riesgo de falsos positivos y negativos en UI muy densa o con estilos no vistos; el autor recomienda umbrales de confianza entre 0,45 y 0,65 segun variante.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos ni limitaciones por idioma o region.
- Repositorio sin descargas ni likes en el momento de la consulta: ausencia de validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/minpeter/aether
