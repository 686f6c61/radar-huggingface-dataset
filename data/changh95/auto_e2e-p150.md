# changh95/auto_e2e-p150

## Resumen

AutoE2E-p150 es un paquete de despliegue del modelo AutoE2E de la Autoware Foundation, un modelo de conducción extremo a extremo (end-to-end) de 79,9 millones de parámetros, empaquetado para ejecutarse sobre una única tarjeta Tenstorrent Blackhole p150. No es un modelo de lenguaje: es un planificador de trayectorias para vehículos autónomos que consume 6 cámaras, mapas semánticos y el historial de movimiento del vehículo, y produce una trayectoria de 64 pasos a 10 Hz (6,4 s).

El paquete lo publica el usuario changh95 y se apoya en los pesos sin modificar del checkpoint `kitscenes-epoch-5` de `AutowareFoundation/auto_e2e`, entrenado con el conjunto multimodal KITScenes. La relevancia radica en que demuestra la ejecución de un modelo de robótica con estado (stateful) sobre hardware Tenstorrent, con una latencia de 490 ms por paso (2,04 Hz) y manteniendo en el dispositivo las características de imagen de los 7 pasos anteriores.

El repositorio ocupa 12,7 GB pero no contiene los pesos: el checkpoint real (0,9 GB) se descarga del repositorio upstream en un commit fijado. El uso previsto es investigación y demostración no comercial, según la licencia de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 + FPN para visión, encoder BEVFormer de 6 capas, fusión temporal T8, encoders de navegación (Lanelet2 y ruta) con fusión deformable map-BEV, planificador GRU |
| Parametros totales | 79,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de robótica); ventana temporal de 8 frames (actual + 7 previos en rejilla de 500 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (código) / CC BY-NC-SA 4.0 (pesos) |
| Formato de pesos | no disponible explícitamente; el checkpoint upstream se descarga en 0,9 GB, empaquetado con tt-model-manager 0.1.0 (manifest schema 5.1) |

## Arquitectura y entrenamiento

AutoE2E combina un backbone ResNet-50 con FPN aplicado a 6 cámaras a 512 px y a la cámara frontal a 1024 px. Las características se proyectan a una representación BEV (bird's-eye view) de 300 x 200 con celdas de 0,6 m mediante un encoder estilo BEVFormer de 6 capas, que se ejecuta sobre el frame actual y los 7 frames anteriores en una rejilla temporal de 500 ms. La fusión temporal T8 agrega la información a lo largo del tiempo, y un módulo de fusión deformable integra los rasters de navegación (mapa Lanelet2 de 14 canales y máscara de ruta de 2 canales, a 0,4 m/px). Finalmente, un planificador GRU emite 64 pasos de aceleración y curvatura (6,4 s a 10 Hz) que se despliegan como trayectoria.

El checkpoint base es `kitscenes-epoch-5`, entrenado sobre KITScenes Multimodal. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni sobre si se aplicó RLHF o DPO. La innovación destacable del paquete es la ejecución stateful en la p150: las características de imagen de los últimos 7 pasos permanecen en el dispositivo, lo que evita recomputar el historial en cada inferencia.

## Capacidades

- Planificación de trayectorias extremo a extremo a partir de 6 cámaras surround (frontal, front_left, front_right, rear_left, rear, rear_right).
- Consumo de calibración por cámara (intrínsecos K y transformación `T_ref_from_camera` al frame ego) o de un preset `synthetic_rig`.
- Fusión de mapas semánticos HD (Lanelet2, 14 canales) y corredores de ruta (2 canales) como entradas opcionales.
- Historial de egomoción de 256 valores (64 pasos de velocidad, aceleración, velocidad de guiñada y curvatura a 10 Hz).
- Salida de trayectoria de 64 x 6 (x, y, yaw, velocidad, aceleración, curvatura) en frame ego a 10 Hz.
- Gestión de estado por stream mediante `stream.id` y `stream.reset`, con poses `T_world_from_ego` para construir las proyecciones históricas.
- Servidor HTTP propio en el puerto 20000 con endpoints `POST /predict`, `GET /health` y `GET /info`; no expone una API compatible con OpenAI.
- No dispone de capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción offline de grabaciones de conducción: el modelo procesa secuencias de 6 cámaras con calibración conocida y genera trayectorias paso a paso, útil para evaluar el comportamiento del planificador sobre escenas KITScenes sin necesidad de vehículo real.
- Demostración comparativa junto a Autoware: el paquete permite ejecutar AutoE2E en paralelo con la pila clásica de Autoware para contrastar las trayectorias planificadas en las mismas condiciones de entrada.
- Validación de hardware Tenstorrent: sirve como referencia de despliegue de un modelo de robótica stateful sobre una p150, con métricas de latencia (490 ms por paso) y de compilación de kernels.
- Investigación en planificación basada en BEV: los 64 pasos de aceleración y curvatura permiten analizar la suavidad y coherencia temporal de las trayectorias generadas frente a cambios en el mapa o la ruta.
- Pruebas de integración de pipelines de percepción: el contrato HTTP con `/predict` permite alimentar el modelo con imágenes sintéticas (como el rig sintético incluido) para verificar la cadena completa de calibración y respuesta.
- Evaluación de fusión temporal: al exponer `meta.history_steps`, se puede medir el impacto del historial real frente al comportamiento sin historial (primer paso copiado) en escenas con giros e intersecciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una métrica de ejecución: 2,04 Hz (490 ms por paso) sobre una p150 con el runner stateful trazado, procesando las 6 cámaras, el mapa Lanelet2 de 14 canales, la ruta de 2 canales y el historial de egomoción de 6,4 s.

## Requisitos de hardware

- Hardware obligatorio: una tarjeta Tenstorrent Blackhole p150 (mesh `P150`). No se contempla ejecución en GPU convencional.
- VRAM: no disponible; el modelo reside en la memoria de la p150 y el checkpoint ocupa 0,9 GB.
- GPU recomendadas: no aplica; el paquete está compilado para p150.
- Cabe en consumer GPU: no disponible (no hay soporte documentado para GPU de consumo).
- Despliegue: `tt serve changh95/auto_e2e-p150` (requiere Tenstorrent CLI, instalable con `uv tool install tenstorrent`) o `tt-model serve changh95/auto_e2e-p150`; también requiere Docker.
- Primer arranque: descarga el checkpoint de 0,9 GB y compila los kernels (varios minutos); los arranques posteriores están listos en aproximadamente un minuto.
- Latencia y throughput: 490 ms por paso (2,04 Hz) en una p150.
- El servidor escucha en el puerto 20000 (o el siguiente libre) y expone `/predict`, `/health` e `/info`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `AutowareFoundation/auto_e2e` es el único punto de referencia directo: este paquete no modifica los pesos, solo los empaqueta para la p150 con un runner stateful y un servidor HTTP propio.

## Limitaciones y advertencias

- Licencia de pesos CC BY-NC-SA 4.0: prohíbe el uso comercial; el código es Apache-2.0.
- El paquete no contiene los pesos; requiere descargar `AutowareFoundation/auto_e2e` en el commit `881e6a8367746da1eaae044a68077d0e7ce6fc1b` desde Hugging Face.
- Dependencia estricta de hardware Tenstorrent p150; no hay alternativa documentada en GPU.
- La API no es compatible con OpenAI: los clientes deben adaptarse al esquema propio de `/predict`.
- Requiere una configuración de cámara concreta (6 cámaras con calibración al frame ego, origen 2,1 m sobre la carretera) y una frecuencia de llamada de 500 ms por paso.
- El primer arranque implica compilación de kernels de varios minutos; no es apto para despliegues efímeros sin caché.
- Uso previsto limitado a investigación y demostración; no se documenta validación para producción ni para conducción real.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica a un modelo de planificación) ni sobre el rendimiento en condiciones fuera de KITScenes.

## Enlaces

- Repositorio del paquete: https://huggingface.co/changh95/auto_e2e-p150
- Modelo base: https://huggingface.co/AutowareFoundation/auto_e2e
- Código upstream: https://github.com/autowarefoundation/auto_e2e
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- KITScenes Multimodal: https://kitscenes.com
- Vídeo de demostración: https://huggingface.co/changh95/auto_e2e-p150/resolve/main/media/auto_e2e_p150_kitscenes_demo.mp4
