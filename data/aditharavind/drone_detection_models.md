# Aditharavind/drone_detection_models

## Resumen

El repositorio `Aditharavind/drone_detection_models` agrupa un conjunto de modelos acústicos entrenados para la detección de presencia de drones, junto con todo el código de inferencia offline bajo la denominación SkyEar 8 y Beam Fan. Lo publica el usuario Aditharavind y está orientado a clasificación de audio, con etiquetas específicas de detección acústica de drones y beamforming. El paquete incluye pesos en PyTorch, configuraciones de fusión calibradas, redes auxiliares (presencia, señal débil, rechazo de tráfico), modelos versionados (v3 a v5_1) y herramientas de calibración y despliegue en Jetson.

El modelo resuelve un problema de nicho y técnicamente exigente: determinar si hay un dron presente a partir de la firma acústica de su hélice, incluso con ruido de tráfico urbano y con señales débiles. La relevancia no viene de un modelo de lenguaje grande, sino de un pipeline multivista (clasificador de whine de rotores, redes de presencia por armónicos y componentes locales, fusionadas con un filtro de Kalman y un rechazador de tráfico) que además incorpora un abanico de 81 haces direccionales (27 × 3 placas, 1,5–6,5 kHz) con seguimiento multiobjetivo.

El tamaño del repositorio es de 0,1 GB y la información disponible no detalla número de parámetros ni longitud de contexto, ya que no es un modelo generativo de texto. Las descargas y los «likes» son 0, y la licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble multimodal de clasificadores acústicos en PyTorch (redes MLP y Transformer para cabezas de presencia, red whine de rotores, fusion calibrada + filtro de Kalman; beamforming delay-and-sum de 81 haces) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto; el procesamiento es por tramas de audio) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt` y artefactos `.npz`; despliegue real-time en Jetson mediante `.npz`) |
| Idiomas soportados | No disponibles (procesamiento de audio, no de texto) |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt`, NumPy `.npz`, modelos de arbol `.pkl`, configuraciones y umbrales `.json` |

## Arquitectura y entrenamiento

El sistema combina varias familias de clasificadores. En la capa base hay un clasificador de whine de rotores (`whine.pt` / `whine.json`) que alimenta los presets SkyEar 8 Hybrid, Field, Traffic y Beam. Sobre él se construyen cabezas de presencia por armónicos y por componentes locales (`presence_1218/harmonics.pt`, `local.pt`), cabezas de señal débil (`weak_1218/harmonic.pt`, `spectral.pt`) y cabezas de presencia entrenadas con un millón de muestras, con dos variantes: MLP y Transformer (`million_1218/{mlp,transformer}/model.pt`). La decisión final se obtiene mediante fusiones calibradas (`app/hybrid.json`, `app/field.json`) y un filtro de Kalman (`kalman_1218/fusion.npz`), con cabezas de rechazo de tráfico (`traffic_1218/head_{9051,9052,9053}.pt`, `reject_1218/traffic.pt`) para evitar falsos positivos en entornos urbanos.

La parte direccional la aporta `beamfan.py`, un abanico de 81 haces estirados en delay-and-sum (27 haces × 3 placas, banda 1,5–6,5 kHz) con fondo adaptativo por haz, rechazo de imagen trasera y un tracker track-before-detect de hasta 3 objetivos. Existen además clasificadores específicos para despliegue en Jetson (`app/jetson/drone_classifier.npz` y modelo de fondo `frontyard_fast_20261204_1715.npz`). La model card no detalla el número de tokens ni la composición exacta de los datasets de audio, y no menciona RLHF ni DPO, que no aplican a este tipo de modelo. El paquete incluye modelos versionados v3, v3_final, v3_final_1, v4, v5 y v5_1 con diferentes configuraciones y árboles de decisión (`tree_*.pkl`).

## Capacidades

- Clasificación de audio binaria: detección de presencia de drones a partir de firma acústica.
- Clasificación de whine de rotores mediante red específica entrenada sobre armónicos.
- Detección en señal débil con cabezas armónicas y espectrales dedicadas.
- Rechazo de tráfico y fuentes de ruido urbano mediante cabezas específicas y modo `SkyEar 8 Traffic`.
- Beamforming direccional con 81 haces en banda 1,5–6,5 kHz y estimación de azimut.
- Seguimiento multiobjetivo (hasta 3 objetivos) con track-before-detect.
- Filtrado temporal y estimación de estado mediante filtro de Kalman.
- Inferencia en streaming mediante worker/cliente (`presence_worker.py`, `presence_client.py`).
- Inferencia offline y reproducción de ficheros UDP (`infer.py`, `live.py`, `detect_presence.py`, `detect_clean.py`).
- Interfaz local con Gradio para prototipado (`app/app.py`, `launch_local.py`).
- No soporta tool calling, function calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Seguridad perimetral en instalaciones críticas: el modelo permite detectar aproximaciones de drones mediante su firma acústica en un array de micrófonos, con beamforming para localizar la dirección y filtro de Kalman para reducir falsos positivos en entornos con ruido de fondo.
- Monitorización de espacio aéreo en zonas urbanas: el modo `SkyEar 8 Traffic` y las cabezas de rechazo de tráfico permiten separar el ruido rodado del whine de rotores, caso habitual en ciudades donde los drones vuelan a baja altura.
- Despliegue en borde con Jetson: los clasificadores `.npz` incluidos están pensados para ejecución en tiempo real sobre dispositivos Jetson, con modelo de fondo específico para un entorno concreto (`frontyard_fast_...`), útil para vigilancia autónoma sin conexión.
- Detección de drones en condiciones de baja relación señal/ruido: las cabezas de señal débil (`weak_1218`) están orientadas a detectar el dron cuando el sonido llega atenuado o compite con otras fuentes.
- Prototipado e integración en pipelines de investigación: el paquete incluye scripts de inferencia offline, reproducción UDP y una interfaz Gradio local, lo que facilita evaluar el sistema sobre grabaciones propias antes de desplegarlo.
- Calibración de sites de despliegue: las herramientas `calibrate_mics.py`, `geometry_check.py` y `beam_background.py` permiten ajustar ganancias por micrófono, validar la geometría de las placas y generar fondos por haz para un nuevo emplazamiento.
- Docencia y reproducción de experimentos acústicos: la presencia de versiones sucesivas (v3 a v5_1), árboles de decisión y umbrales en JSON permite reproducir el proceso de mejora iterativa del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una suite de verificación offline (`app/check_model.py`) que comprueba los presets Hybrid, Field, Traffic, Reference y Beam, pero no se aportan métricas numéricas (exactitud, precisión, recall, AUC) en la información proporcionada.

## Requisitos de hardware

- Tamaño del repositorio: 0,1 GB, lo que sugiere pesos ligeros compatibles con dispositivos de borde.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponibles; la model card indica explícitamente soporte para despliegue en Jetson con modelos `.npz`, lo que implica orientación a hardware de borde y no a GPUs de datacenter.
- Compatibilidad con GPU de consumo: no disponible; no se menciona explícitamente ninguna GPU de escritorio.
- Opciones de despliegue: inferencia en PyTorch nativa mediante los scripts incluidos (`app/code/infer.py`, `app/code/live.py`, `app/release/code/detect_presence.py`), worker/cliente de streaming (`presence_worker.py`, `presence_client.py`), interfaz Gradio local y clasificadores optimizados para Jetson. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; existe un documento `docs/DETECTION_DELAY.md` que probablemente los detalla, pero su contenido no está incluido en la información disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se indica en la model card ni en los metadatos ninguna alternativa de detección acústica de drones con la que contrastar. Por tanto, la comparativa se considera no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aditharavind/drone_detection_models (SkyEar 8 + Beam Fan) | No disponible | No aplica (audio) | No disponible | No disponible | Hugging Face (0 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Los metadatos muestran 0 descargas y 0 «likes», y el repositorio fue creado y actualizado el mismo día; el nivel de validación por parte de la comunidad es, por tanto, nulo en el momento de la consulta.
- No se documentan sesgos ni comportamiento en condiciones acústicas distintas de las de entrenamiento; el rendimiento puede degradarse en entornos con ruido no representado en el dataset.
- El sistema está especializado en un entorno concreto (la model card menciona un modelo de fondo `frontyard_fast_...` para un solar específico), lo que sugiere que el modelo puede no generalizar sin recalibración.
- Al ser un sistema basado en una heurística de fusión (umbrales en JSON, árboles de decisión, filtro de Kalman), los falsos positivos y negativos dependen fuertemente de la calibración del sitio; se recomienda usar las herramientas `tools/` antes de cualquier despliegue.
- No es un modelo de lenguaje: no gestiona texto, tool calling, agentes ni conversaciones multi-turno; no debe compararse con modelos de razonamiento.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de falsas detecciones en entornos con fuentes acústicas que imiten la firma de hélices (ventiladores, maquinaria rotativa).
- El contexto y los idiomas no aplican; el procesamiento se realiza por tramas de audio y en una banda concreta (1,5–6,5 kHz para el beamforming).
- La documentación menciona un modo `SkyEar 8 Beam` como «experimental», por lo que no debe considerarse tan maduro como los presets Hybrid, Field o Traffic.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Aditharavind/drone_detection_models
- Repositorio de código de origen citado en la model card: `Aditharavind/accoustic-drone`, rama `feature/beam-fan-detector`, commit `03f855a` (no se proporciona URL directa en la información disponible)
- Documentación interna incluida en el paquete: `docs/ARCHITECTURE.md`, `docs/BEAMFAN.md`, `docs/FIELD_TRIAL.md`, `docs/DETECTION_DELAY.md`, `docs/model_inventory.json` (sin URL pública en la información disponible)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
