# changh95/METEOR-2-p150

## Resumen

METEOR-2-p150 es un paquete de despliegue del modelo METEOR 2 (v1.0) de TIER IV, publicado a través de la Autoware Foundation, adaptado para ejecutarse sobre hardware Tenstorrent p150. Se trata de una red de percepción y planificación multi-tarea para conducción autónoma que trabaja exclusivamente con cámaras: procesa ocho cámaras surround-view de 1152x648 y produce detecciones 3D, carriles en vista de pájaro (BEV), ocupación semántica 3D, semáforos relevantes para el ego, un campo de riesgo y una trayectoria planificada.

El paquete no modifica los pesos originales: expone dos formas del mismo modelo sobre el acelerador p150. La forma `gather` (19,4 M de parámetros) implementa el levantamiento geométrico exacto de cámara a BEV con la calibración como entrada, por lo que sirve para cualquier montaje de sensores. La forma `npu` (370 M de parámetros) sustituye ese levantamiento por mapas de bajo rango fijos, específicos del rig DRS de ocho cámaras de TIER IV.

Es relevante porque demuestra el despliegue de un modelo de conducción autónoma de código abierto sobre aceleradores Tenstorrent, una alternativa no-NVIDIA, con un servidor HTTP propio y perfiles de serving seleccionables. No existe nodo de Autoware para METEOR 2; la integración se realiza mediante la API del propio servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red multi-tarea basada en ResNet-18 + FPN como codificador de imagen, levantamiento a BEV y cabezas de detección, carriles, ocupación, semáforos, riesgo y planificación |
| Parametros totales | 19,4 M (perfil `gather`) / 370 M (perfil `npu`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa un fotograma de ocho cámaras por petición) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de percepción, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`meteor2_gather.onnx`, `meteor2_npu.onnx`) empaquetados en imagen Docker; pesos base en el repositorio de Hugging Face |

## Arquitectura y entrenamiento

METEOR 2 es una red de percepción y planificación end-to-end que solo usa cámaras. Un codificador ResNet-18 con FPN procesa las ocho imágenes de 1152x648; las características por columna se ponderan por profundidad y se elevan a una vista de pájaro de 400x250 a 0,4 m por píxel. Sobre esa representación BEV actúan un codificador y varias cabezas: carriles a 0,2 m, cajas 3D con indicadores de vehículo estacionado y futuros de agente en tres modos, ocupación semántica 3D, semáforo relevante para el ego, campo de riesgo y un planificador con trayectorias de 3 s y 6 s.

El paquete p150 no reentrena ni modifica los pesos: reproduce las dos formas publicadas del grafo original (`gather` y `npu`). La forma `gather` mantiene el levantamiento geométrico exacto y recibe intrínsecos y extrínsecos por cámara en cada petición; la forma `npu` fija ese levantamiento como mapas de bajo rango específicos del rig de TIER IV. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada y se remiten a la model card original de `AutowareFoundation/meteor2`.

## Capacidades

- Percepción 3D multi-cámara: detección de cajas 3D con centro, tamaño, orientación, probabilidad de estacionario y tres modos de futuro por agente.
- Predicción de carriles en vista de pájaro a resolución de 0,2 m.
- Ocupación semántica 3D del entorno.
- Clasificación del semáforo relevante para el ego.
- Generación de campo de riesgo.
- Planificación end-to-end: trayectoria elegida de 3 s y trayectoria de 6 s, con modo, probabilidades de modo, ángulo de dirección, aceleración y probabilidad de frenada.
- Entradas de estado del ego: velocidad (obligatoria), aceleración, historial de movimiento del ego (32 valores) y ruta opcional (13 valores).
- Servidor HTTP propio con endpoints `POST /predict`, `GET /health`, `GET /info` y `GET /v1/models` (stub).
- No expone API compatible con OpenAI ni capacidades de chat, tool calling ni agentes conversacionales.

## Casos de uso

- Prototipado de percepción multi-cámara: el perfil `gather` acepta intrínsecos y extrínsecos arbitrarios, lo que permite probar la red con rigs de ocho cámaras distintos al de TIER IV sin reentrenar.
- Procesamiento offline de grabaciones de conducción: el servidor recibe un fotograma por petición y devuelve detecciones, plan y mapas BEV, adecuado para anotar o analizar drives grabados de forma por lotes.
- Demostraciones en vivo junto a Autoware: al no existir nodo de Autoware para METEOR 2, el servidor HTTP puede actuar como servicio externo consultado desde un pipeline de demostración.
- Evaluación de hardware alternativo: sirve para medir el rendimiento de un modelo de conducción sobre aceleradores Tenstorrent p150 frente a despliegues en GPU.
- Investigación en planificación end-to-end: las salidas de plan (modo, paths de 3 s y 6 s, steer, accel, brake_prob) permiten comparar estrategias de planificación sobre las mismas percepciones.
- Comparación frame a frame: el parámetro `heads=false` devuelve arrays compactos pensados para comparar salidas entre fotogramas consecutivos.
- Validación de calibración: el perfil `gather` permite comprobar el efecto de la calibración en el levantamiento a BEV, ya que la ignora el perfil `npu`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: acelerador Tenstorrent p150 (mesh P150); no se contempla ejecución en GPU en este paquete.
- VRAM estimada: no disponible (el paquete está orientado a memoria del acelerador p150, no a VRAM de GPU).
- GPU recomendadas: no aplica; el paquete requiere p150.
- Consumer GPU: no soportado por este paquete.
- Despliegue: CLI `tt` (`uv tool install tenstorrent`) con `tt serve changh95/METEOR-2-p150`, o `tt-model serve` sin tt-cli; requiere Docker.
- Arranque: la primera ejecución con caché de kernels vacía compila los kernels (aproximadamente un minuto por perfil en un host de 32 hilos); los arranques posteriores están listos en 10-15 s.
- Servidor en el puerto 20000 (o el siguiente libre); listo cuando registra `Application startup complete`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| METEOR-2-p150 (este) | 19,4 M (`gather`) / 370 M (`npu`) | 8 camaras 1152x648 por fotograma | Tenstorrent p150 | Apache 2.0 | Hugging Face, imagen Docker |
| AutowareFoundation/meteor2 | no disponible | 8 camaras 1152x648 | no especificado (ONNX) | Apache 2.0 | Hugging Face |
| changh95/meteor-p150 | no disponible | 8 camaras | Tenstorrent p150 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El paquete no incluye ni implementa un nodo de Autoware; la integración debe hacerse contra la API HTTP propia del servidor.
- El perfil `npu` solo funciona con el rig DRS de ocho cámaras de TIER IV e ignora la calibración enviada en la petición.
- El perfil `gather` exige calibración por cámara (intrínsecos y `T_ref_from_camera`) o un preset; sin ella no puede servir peticiones.
- La velocidad del ego (`ego_speed`) es un campo obligatorio en cada petición.
- El modelo es exclusivamente de percepción y planificación visual; no procesa lenguaje ni admite conversación.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un modelo de percepción, los errores se manifestarían como detecciones u ocupación incorrectas.
- Dependencia de hardware propietario: requiere un acelerador Tenstorrent p150 y Docker; no hay ruta de ejecución en GPU documentada en este paquete.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/METEOR-2-p150
- Modelo base: https://huggingface.co/AutowareFoundation/meteor2
- Paquete previo relacionado: https://huggingface.co/changh95/meteor-p150
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
