# bf0820/TeSCo

## Resumen

TeSCo (Textual Semantics for Correspondence) es un modelo de segmentación y correspondencia de objetos entre vistas desarrollado por Bing Fan, Yunhe Feng, Yan Huang y Heng Fan (VAIL Lab, University of North Texas), presentado en NeurIPS 2026. Resuelve el problema de la correspondencia de objetos entre vistas cruzadas (cross-view object correspondence) en el benchmark Ego-Exo4D, es decir, identificar y segmentar el mismo objeto cuando se observa simultáneamente desde una cámara en primera persona (ego) y desde una cámara en tercera persona (exo).

El modelo se construye sobre SAM 2.1 (Segment Anything Model 2.1) con backbone Hiera B+, incorporando semántica textual procedente de captions de fotogramas para robustecer la correspondencia entre vistas. Se distribuyen dos checkpoints entrenados, uno por dirección (ego→exo y exo→ego), cada uno de 790 MB, con resolución de trabajo de 480 píxeles.

La relevancia actual radica en que la correspondencia ego-exo es un componente crítico para robótica asistida, análisis de vídeo multi-cámara y datasets de demostración (como Ego-Exo4D), donde la alineación de objetos entre puntos de vista dispares sigue siendo un reto abierto. La licencia Apache 2.0 facilita su adopción en investigación y productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone Hiera B+ y módulo de semántica textual (config `sam2.1_hiera_b+_egoexo_text.yaml`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints en precisión original `.pt`) |
| Idiomas soportados | no disponible (usa captions de texto; el idioma de los captions no se especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), un checkpoint por dirección |

## Arquitectura y entrenamiento

TeSCo parte de SAM 2.1, un modelo de segmentación de vídeo e imágenes con backbone Hiera B+ y mecanismo de memoria para propagación temporal de máscaras. Sobre esta base, el trabajo incorpora semántica textual derivada de captions de fotogramas (subdirectorios `dam_frame_captions_v2` y `dam_frame_captions_v2_exo` en el pipeline de inferencia), de modo que la correspondencia entre vistas ego y exo se guía no solo por apariencia visual sino también por descripciones textuales del contenido. Esto permite resolver ambigüedades cuando la apariencia cambia drásticamente entre puntos de vista.

El entrenamiento se realiza de forma específica por dirección: existe un checkpoint para ego→exo y otro para exo→ego, ambos a resolución 480. El repositorio de código asociado describe la preparación de datos, evaluación y entrenamiento sobre el benchmark Ego-Exo4D (split `data_segswap_test`). No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de ajuste fino adicionales más allá del entrenamiento supervisado descrito en el paper.

## Capacidades

- Segmentación de objetos en vídeo e imagen heredada de SAM 2.1.
- Correspondencia de objetos entre vistas cruzadas ego→exo y exo→ego.
- Uso de semántica textual (captions de fotograma) para desambiguar correspondencias.
- Propagación temporal de máscaras mediante el mecanismo de memoria de SAM 2.
- Evaluación cuantitativa con métricas de correspondencia: IoU, Cont.A (continuity accuracy) y Loc.E (localization error).
- Procesamiento a resolución 480 píxeles.
- No soporta tool calling, agentes, ni generación de texto: es un modelo puramente visual.

## Casos de uso

- Análisis de vídeo multi-cámara en primera y tercera persona: TeSCo permite rastrear y segmentar el mismo objeto entre una cámara montada en la cabeza del usuario y una cámara externa, útil en estudios de interacción humano-entorno.
- Robótica de imitación y aprendizaje por demostración: al alinear objetos entre la vista del operador (ego) y la vista del robot o cámara externa (exo), se facilita la transferencia de demostraciones a políticas de manipulación.
- Anotación asistida de datasets ego-exo: el modelo genera máscaras correspondientes entre vistas, reduciendo el coste de etiquetado manual en datasets como Ego-Exo4D.
- Realidad aumentada y asistencia remota: un experto que observa una escena en tercera persona puede señalar objetos que el usuario ve en primera persona, con correspondencia automática de máscaras.
- Monitorización de entornos industriales: seguimiento de herramientas u objetos entre cámaras fijas y cámaras corporales de operarios, con segmentación consistente.
- Investigación en percepción multimodal: base para experimentos que combinan visión y lenguaje (captions) en tareas de correspondencia, gracias a su módulo de semántica textual.
- Evaluación de sistemas de segmentación: los checkpoints publicados sirven como referencia reproducible sobre el split de test de Ego-Exo4D.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark Ego-Exo4D (resolución 480):

| Dirección | IoU | Cont.A | Loc.E | Tamaño checkpoint |
|---|---|---|---|---|
| Ego→Exo | 60.40 | 0.847 | 0.011 | 790 MB |
| Exo→Ego | 70.30 | 0.808 | 0.023 | 790 MB |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (790 MB) y el backbone Hiera B+ de SAM 2.1, se estima un consumo moderado, aunque procesa vídeo y memoria temporal, lo que incrementa los requisitos según la longitud de secuencia.
- GPU recomendadas: no especificadas en la información disponible; SAM 2.1 con Hiera B+ suele ejecutarse en GPUs de gama media-alta (por ejemplo, RTX 3090/4090 o A100 para lotes grandes).
- Compatibilidad con GPU de consumo: probable en GPUs con suficiente VRAM para SAM 2.1 Hiera B+, aunque no se confirma en la información disponible.
- Opciones de despliegue: el repositorio oficial proporciona `tools/correspondence_inference.py` con configuración SAM 2.1; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/Resolución | Correspondencia ego-exo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeSCo | SAM 2.1 + texto | 480 px | Sí (checkpoints por dirección) | Apache 2.0 | Hugging Face |
| SAM 2.1 (base) | Segmentación vídeo | Configurable | No específica | Apache 2.0 | Público |
| SAM 2 | Segmentación vídeo | Configurable | No específica | Apache 2.0 | Público |
| Otros métodos de correspondencia ego-exo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas cuantitativas con alternativas específicas de correspondencia ego-exo.

## Limitaciones y advertencias

- Modelo especializado en correspondencia ego-exo sobre Ego-Exo4D; su generalización a otros dominios o datasets no está validada en la información disponible.
- Requiere captions de fotograma como entrada textual; sin ellos, el módulo de semántica textual no puede explotarse y el rendimiento puede degradarse.
- Dos checkpoints separados por dirección: no existe un único modelo unificado para ambas direcciones.
- Dependencia del pipeline de código oficial (configuración SAM 2.1 y estructura de datos Ego-Exo4D); no es un modelo plug-and-play fuera de ese entorno.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes.
- Riesgo de fallo en escenas con oclusiones severas, cambios extremos de punto de vista o iluminación, propios del benchmark.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento (Ego-Exo4D) para despliegues en producción.
- No se especifican sesgos demográficos ni de dominio en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bf0820/TeSCo
- Paper (arXiv): https://arxiv.org/abs/2611.02356
- Código: https://github.com/VAIL-Fan/TeSCo
- Página del proyecto: https://fb-reps.github.io/TeSCo/
- Checkpoint ego→exo: https://huggingface.co/bf0820/TeSCo/resolve/main/tesco_ego2exo.pt
- Checkpoint exo→ego: https://huggingface.co/bf0820/TeSCo/resolve/main/tesco_exo2ego.pt
