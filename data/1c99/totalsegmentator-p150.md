# 1c99/totalsegmentator-p150

## Resumen

`1c99/totalsegmentator-p150` es un paquete de despliegue del modelo TotalSegmentator, desarrollado originalmente por Jakob Wasserthal et al. (University Hospital Basel) y empaquetado por el usuario 1c99 con `tt-model-manager` 0.1.0 para su ejecución sobre hardware Tenstorrent p150. TotalSegmentator resuelve la segmentación automática de estructuras anatómicas en volúmenes 3D de tomografía computarizada (CT) y resonancia magnética (MR), tarea crítica en investigación radiológica y planificación quirúrgica.

El paquete no contiene pesos propios: en tiempo de ejecución descarga los checkpoints originales desde las releases de GitHub de TotalSegmentator, verificados por sha256, y expone un servidor HTTP propio en el puerto 20000 con endpoints `/predict`, `/health`, `/info` y `/v1/models` (este último es un stub). No es una API compatible con OpenAI: las formas de petición y respuesta son las del modelo.

El modelo por defecto es la variante `total --fast` (tarea 297): una red PlainConvUNet de 5 etapas con 16,6 millones de parámetros y canales de 32 a 320, que opera sobre CT isotrópico de 3 mm con teselas de 112 x 112 x 128 y 117 clases más fondo. El paquete sirve 20 variantes de TotalSegmentator (v1, v2, v3 `total`, `total_mr`, `body_mr`, `vertebrae_mr`, `vertebrae_body`, `breasts`, `trunk_cavities` y `brain_aneurysm`), seleccionables por petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PlainConvUNet de 5 etapas (nnU-Net v2), InstanceNorm y LeakyReLU |
| Parametros totales | 16,6 millones (variante por defecto `total --fast`, tarea 297) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen 3D); límites de entrada: 512 x 512 x 900 vóxeles tras remuestreo y 512 x 512 x 2048 vóxeles tal cual se envían |
| Tipos de cuantizacion | no disponible; perfiles de precisión: `fast` (bf16 en activaciones y pesos conv3d, matmuls HiFi2, estadísticas InstanceNorm en bf16, acumulación fp32) y `accurate` por defecto (bf16 en activaciones y pesos conv3d, matmuls HiFi4, estadísticas InstanceNorm en fp32, acumulación fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | TotalSegmentator weights (per variant), `license: other`, `license_name: totalsegmentator-weights-per-variant`; `brain_aneurysm` con pesos no comerciales, servida solo tras opt-in del operador |
| Formato de pesos | checkpoints descargados de las releases de GitHub de TotalSegmentator (no desde Hugging Face Hub), verificados por sha256; entrada y salida en NIfTI (`.nii` o `.nii.gz`) |

## Arquitectura y entrenamiento

La arquitectura es una PlainConvUNet de 5 etapas propia de nnU-Net v2, con 16,6 millones de parámetros, canales de 32 a 320, InstanceNorm y LeakyReLU, entrenada para segmentar 117 clases más fondo sobre CT isotrópico de 3 mm con teselas de 112 x 112 x 128. El preprocesado y postprocesado son las funciones de TotalSegmentator 2.18.0 y nnU-Net v2: reorientación canónica, remuestreo, normalización de CT, ventana deslizante con mezcla gaussiana, promediado de folds, combinación multiparte y remuestreo de vuelta. Cada tesela de red se ejecuta en el dispositivo Tenstorrent p150.

Los detalles de entrenamiento y evaluación se remiten al README upstream de TotalSegmentator y al artículo de Wasserthal et al. ("TotalSegmentator: Robust Segmentation of 104 Anatomic Structures in CT Images", Radiology: Artificial Intelligence 2023, doi:10.1148/ryai.230024, arXiv:2208.05868). No se proporcionan en la información disponible el número de tokens ni la composición del dataset de entrenamiento (no aplica en un modelo de segmentación), ni si hubo RLHF o DPO (tampoco aplica). Como innovación técnica destacable, el paquete integra la inferencia completa en hardware Tenstorrent p150 con dos perfiles de precisión seleccionables (`fast` y `accurate`) y descarga de pesos verificada por sha256 en la primera petición de cada variante.

## Capacidades

- Segmentación de anatomía en volúmenes 3D de CT y MR con nnU-Net.
- 20 variantes de TotalSegmentator seleccionables por petición: v1, v2 y v3 `total` (default, fast, fastest y v3 `small`), `total_mr`, `body_mr`, `vertebrae_mr`, `vertebrae_body`, `breasts`, `trunk_cavities` y `brain_aneurysm` (esta última con pesos no comerciales, solo tras opt-in del operador).
- Entrada: una imagen NIfTI 3D (`.nii` o `.nii.gz`) en cualquier orientación, con espaciado de vóxel en cabecera de 0,05 a 50 mm; CT en unidades Hounsfield o MR para las variantes MR.
- Salida: mapa de etiquetas uint8 en la geometría de entrada, como archivo NIfTI, con recuento de vóxeles por clase y sha256 de cada checkpoint usado.
- Servidor HTTP propio en el puerto 20000: `POST /predict` (una imagen NIfTI en JSON, devuelve el mapa de etiquetas), `GET /health` y `GET /info` (estado del servidor, perfil de precisión y variantes disponibles), `GET /v1/models` (stub).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- Perfiles de precisión seleccionables con `--profile`: `fast` y `accurate` (por defecto).

## Casos de uso

- Procesamiento por lotes de datasets de investigación en CT de cuerpo entero: el servidor `/predict` acepta volúmenes NIfTI y devuelve mapas de etiquetas con recuentos por clase, adecuado para pipelines automatizados de segmentación anatómica sobre hardware Tenstorrent p150.
- Comparación de métodos frente a la implementación upstream en CPU o GPU: el paquete reproduce el preprocesado y postprocesado de TotalSegmentator 2.18.0 y nnU-Net v2, lo que permite contrastar resultados y precisión (`fast` frente a `accurate`) con la referencia.
- Prototipado de flujos de segmentación anatómica en investigación: la selección de variante por petición (`--variant total_v3/fast`, `total_mr/default`, etc.) permite adaptar el modelo a distintos tejidos y modalidades sin cambiar de despliegue.
- Segmentación de vértebras y cuerpo vertebral en estudios de columna: las variantes `vertebrae_mr` y `vertebrae_body` cubren estructuras óseas específicas sobre volúmenes MR y CT.
- Segmentación de cavidades del tronco y tejido mamario: las variantes `trunk_cavities` y `breasts` permiten aislar esas regiones en datasets de investigación.
- Análisis de aneurismas cerebrales en investigación: la variante `brain_aneurysm` (pesos no comerciales, requiere opt-in del operador) sirve para estudios exploratorios de neuroimagen, no para uso clínico.
- Integración en servidores HTTP propios: el cliente `code/tt_totalseg/server/client.py` (solo biblioteca estándar) construye la petición desde cualquier `.nii` o `.nii.gz`, elige variante y guarda el mapa de etiquetas devuelto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (malla P150). El paquete no está pensado para GPU NVIDIA ni CPU.
- VRAM estimada para inferencia: no disponible (no aplica; el modelo se ejecuta en p150).
- GPU recomendadas: no disponible; el hardware objetivo es Tenstorrent p150.
- ¿Cabe en GPU consumer? No disponible; el despliegue documentado requiere p150.
- Opciones de despliegue: `tt serve 1c99/totalsegmentator-p150` (con Tenstorrent CLI, `uv tool install tenstorrent`) o `tt-model serve 1c99/totalsegmentator-p150`; requiere Docker y acceso de red a github.com en la primera petición de cada variante para descargar los pesos.
- El primer arranque compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1c99/totalsegmentator-p150` | 16,6 M (variante por defecto) | Volúmenes NIfTI 3D; hasta 512 x 512 x 900 vóxeles tras remuestreo | No disponible | TotalSegmentator weights (per variant); `brain_aneurysm` no comercial | Hugging Face, requiere Tenstorrent p150 |
| TotalSegmentator upstream (Wasserthal et al.) | Mismo modelo nnU-Net | Mismos límites de volumen | Resultados publicados en el artículo (no incluidos aquí) | TotalSegmentator weights (per variant) | GitHub releases y Zenodo (v1) |
| nnU-Net v2 genérico | Depende de la configuración | Depende de la tarea | No disponible | MIT (código) | GitHub |

La comparación con otros modelos de segmentación 3D de cuerpo entero no está disponible en la información proporcionada. La alternativa directa es la implementación upstream de TotalSegmentator en CPU o GPU, que este paquete replica con el mismo preprocesado y postprocesado.

## Limitaciones y advertencias

- No apto para uso clínico: la model card indica explícitamente "Not for clinical use"; su uso previsto es investigación, comparación de métodos y prototipado.
- Licencia por variante: los pesos tienen licencia `totalsegmentator-weights-per-variant`; la variante `brain_aneurysm` tiene pesos no comerciales y solo se sirve tras opt-in del operador. Verificar las condiciones de cada variante antes de uso comercial.
- Dependencia de red: los pesos no están en la imagen ni en el Hub; se descargan de las releases de GitHub en la primera petición de cada variante, con verificación sha256. Sin acceso a github.com, la variante no arranca.
- Límites de entrada: espaciado de vóxel en cabecera de 0,05 a 50 mm; máximo 512 x 512 x 900 vóxeles tras remuestreo (`TOTALSEG_MAX_VOXELS`) y 512 x 512 x 2048 tal cual se envían (`TOTALSEG_MAX_INPUT_VOXELS`). Volúmenes fuera de rango se rechazan o se remuestrean.
- API no compatible con OpenAI: el servidor expone formas de petición y respuesta propias; `GET /v1/models` es un stub. No se puede integrar como endpoint de chat estándar.
- Hardware restringido: solo Tenstorrent p150; no hay despliegue documentado en GPU NVIDIA, CPU u otros aceleradores.
- Primer arranque lento: la compilación de kernels tarda varios minutos; el servidor no está listo hasta el mensaje `Application startup complete`.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada (modelo de segmentación, no generativo).

## Enlaces

- Hugging Face: https://huggingface.co/1c99/totalsegmentator-p150
- TotalSegmentator (upstream): https://github.com/wasserth/TotalSegmentator
- Releases de pesos: https://github.com/wasserth/TotalSegmentator/releases
- Artículo: https://doi.org/10.1148/ryai.230024
- arXiv: https://arxiv.org/abs/2208.05868
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
