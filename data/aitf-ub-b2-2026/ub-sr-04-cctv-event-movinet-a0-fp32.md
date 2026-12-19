# aitf-ub-b2-2026/ub-sr-04-cctv-event-movinet-a0-fp32

## Resumen

UB-SR-04 es un clasificador de eventos de CCTV basado en MoViNet-A0, desarrollado por el equipo `ub-sr-04` en el marco del programa AITF Komdigi × Universitas Brawijaya Batch 2 (2026). El modelo evalúa clips de vídeo cortos y produce dos puntuaciones sigmoideas independientes: probabilidad de violencia (`kekerasan`) y probabilidad de contenido sexual (`asusila`). Está pensado para el sistema de analítica de CCTV del proyecto Sekolah Rakyat (Indonesia).

El modelo no es un detector autónomo: se invoca únicamente cuando un modelo de pose previo detecta dos personas próximas, con un límite de 0,5 ventanas por segundo y cámara, lo que reduce su carga al ~2 % del total de CPU del sistema (~42,9 ms por llamada). El backbone MoViNet-A0 está congelado (preentrenado en Kinetics-600) y se le añaden dos cabezas logísticas entrenadas específicamente para las dos tareas.

La relevancia del modelo reside en su bajo coste computacional (3,11 M de parámetros, 1,49 GFLOPs por ventana de 16 fotogramas) y en su diseño para integrarse en pipelines de vigilancia ya existentes sin reentrenar el backbone. La versión por defecto es `v2.0.0-rc3-sr`, orientada al despliegue SR Terpadu del distrito de Malang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoViNet-A0 (backbone congelado) + dos cabezas logísticas |
| Parametros totales | 3,11 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 16 fotogramas por clip |
| Tipos de cuantizacion | FP32 (no se ha cuantizado a INT8) |
| Idiomas soportados | id (etiqueta de idioma del repo; el modelo es de vídeo, no textual) |
| Licencia | other |
| Formato de pesos | PyTorch `.pt` (checkpoint FP32) |

## Arquitectura y entrenamiento

El modelo emplea como backbone MoViNet-A0, una red convolucional 3D eficiente para vídeo propuesta por Kondratyuk et al. (2021) e implementada en PyTorch en el repositorio `Atze00/MoViNet-pytorch` (commit `c2d1edf`, licencia MIT). El backbone se carga con `tf_like=True`, requisito crítico: sin esa opción los pesos se cargan sin error pero las puntuaciones son incorrectas sin aviso. Sobre la salida del clasificador del backbone se registran dos cabezas logísticas independientes, una por tarea (violencia y contenido sexual).

El backbone está deliberadamente congelado porque el fine-tune completo tendía a memorizar los conjuntos de datos pequeños. Solo se reentrenan las dos cabezas; según el autor, reentrenar las cabezas requiere solo unos minutos de CPU si se dispone de datos de campo. La versión `v2.0.0-rc3-sr` mantiene el mismo backbone que rc2 y solo cambia las cabezas, reentrenadas con 137 ventanas procedentes de 60 clips sintéticos de una única ubicación. No se dispone de información sobre número total de tokens de entrenamiento ni sobre uso de RLHF/DPO (no aplica a un modelo de visión).

## Capacidades

- Clasificación de clips de vídeo cortos en dos categorías independientes: violencia y contenido sexual.
- Entrada fija de tensor `(1, 3, 16, 172, 172)` en RGB float32 normalizado a `[0, 1]`.
- Salida de dos puntuaciones sigmoideas con umbrales calibrados: violencia ≥ 0,5106 y contenido sexual ≥ 0,4119.
- Diseñado para funcionar como etapa de verificación tras un detector de pose con NMS 0,5 a 3 FPS.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un clasificador, no un LLM).
- No tiene capacidades multilingües ni de generación de texto; la etiqueta `id` del repo es administrativa.

## Casos de uso

- Vigilancia de violencia en entornos escolares: el modelo se invoca cuando el detector de pose detecta dos personas próximas y devuelve una puntuación de violencia; si supera 0,5106, el backend dispara una alerta. Es adecuado porque su coste (~42,9 ms por llamada) permite procesar hasta 0,5 ventanas por segundo y cámara sin saturar la CPU.
- Detección de contenido sexual en CCTV: segunda cabeza independiente con umbral 0,4119, útil para activar revisión humana en clips sospechosos sin bloquear automáticamente.
- Filtrado previo en pipelines de analítica de vídeo: al ejecutarse solo tras una detección de pose, actúa como segunda etapa de verificación que reduce falsos positivos del detector de pose.
- Despliegue en hardware de borde sin GPU: el modelo cabe en CPU (8 hilos, batch 1) con 42,9 ms por llamada, lo que permite integrarlo en instalaciones de CCTV con recursos limitados.
- Reentrenamiento rápido de cabezas para nuevas ubicaciones: como el backbone está congelado, un operador puede recalibrar las cabezas con datos de campo en minutos de CPU, adaptando el modelo a cámaras o escuelas concretas (el autor indica que rc2 sigue disponible para otras ubicaciones).
- Análisis offline de clips grabados: la evaluación por clip con 16 fotogramas distribuidos uniformemente permite procesar grabaciones almacenadas para auditoría o revisión posterior.
- Integración en sistemas de alerta con agregación temporal: el backend puede combinar varias ventanas (por ejemplo, "2 de 3 ventanas positivas") para reducir falsos positivos, aunque esta lógica no se ha probado de extremo a extremo según el autor.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación out-of-fold por ubicación de cámara en datos sintéticos y split de test de CCTV real `akti2019fight`; 1 semilla, etiquetas draft, pose a 3 FPS con NMS 0,5):

| Tarea | Datos de test (Pos+Neg) | Pose 26s INT8 + NMS | Pose 26n INT8 + NMS | Pose 26s FP32 |
|---|---|---:|---:|---:|
| Violencia (CCTV real) | 22 + 18 | F1 0,88 (R 0,86, AP 0,92) | F1 0,78 / 0,80* (AP 0,91) | F1 0,91 (R 0,91, AP 0,91) |
| Violencia (sintético) | 17 + 155 | F1 0,79 (AP 0,93) | F1 0,77 (AP 0,85) | F1 0,85 (AP 0,86) |
| Contenido sexual (sintético) | 31 + 138 | F1 0,78 (AP 0,89) | F1 0,68 (AP 0,87) | F1 0,73 (AP 0,86) |

\*0,80 si se usa la cabeza FP32 directamente sobre el crop 26n INT8. Tiempo de inferencia en CPU: 42,9 ms por llamada (8 hilos, batch 1).

Lectura: para violencia, pose 26s FP32 da el F1 más alto (0,91 en CCTV real, 0,85 en sintético); para contenido sexual, pose 26s INT8 con NMS da el F1 más alto (0,78). Los valores entre paréntesis son recall (R) y average precision (AP). El autor advierte de que el modelo no tiene conjunto de test retenido propio; las cifras proceden del proceso de split documentado en `manifest_v2.0.0-rc3-sr.json`.

## Requisitos de hardware

- VRAM estimada: no disponible (el modelo está pensado para CPU; el checkpoint FP32 ocupa 13,0 MB).
- GPU recomendadas: no se especifican; el diseño apunta a ejecución en CPU.
- Cabe en GPU de consumo: sí, con margen amplio (3,11 M de parámetros), aunque no es el escenario objetivo.
- Opciones de despliegue: PyTorch con `movinets` (`Atze00/MoViNet-pytorch`, commit `c2d1edf`) y `tf_like=True` obligatorio; descarga vía `hf download` con revisión `v2.0.0-rc2`.
- Latencia y throughput: 42,9 ms por llamada en CPU (8 hilos, batch 1); ~2 % de la carga total de CPU del sistema cuando se invoca a 0,5 ventanas/s por cámara.
- No se ha cuantizado a INT8 porque el soporte de convolución 3D INT8 en CPU no está maduro y la fracción de carga es pequeña.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El propio autor cita MoViNet-A0 (Kondratyuk et al., 2021) como arquitectura base, pero no ofrece cifras frente a alternativas como X3D, SlowFast o I3D para estas tareas concretas.

| Modelo | Parámetros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| UB-SR-04 (MoViNet-A0) | 3,11 M | 16 fotogramas, 172×172 | other | Hugging Face (repo `aitf-ub-b2-2026/ub-sr-04-cctv-event-movinet-a0-fp32`) |
| MoViNet-A0 original (Kinetics-600) | ~3,1 M | 16 fotogramas | MIT (implementación) | `Atze00/MoViNet-pytorch` |
| Alternativas de detección de violencia en vídeo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El backbone está congelado a propósito: el fine-tune completo tendía a memorizar los conjuntos de datos pequeños; solo se reentrenan las cabezas.
- No existe conjunto de test retenido propio; las métricas provienen del proceso de split y de un split de test de CCTV real (`akti2019fight`) con solo 22 positivos y 18 negativos.
- La evaluación es offline por clip con 16 fotogramas distribuidos uniformemente; la longitud de ventana en modo live (2–5 s) y la agregación de alertas (por ejemplo, "2 de 3 ventanas") se gestionan en el backend y no se han probado de extremo a extremo.
- Requisito crítico de integración: cargar MoViNet con `tf_like=True`; sin ello los pesos se cargan sin error pero las puntuaciones son incorrectas sin aviso (el autor cita 0,756 frente a 0,696 esperado en un fixture).
- Los umbrales oficiales son violencia 0,5106 y contenido sexual 0,4119; los valores de refit (0,5238 y 0,6203) se guardan como `refit_rule_threshold` y no se usan.
- La versión `v2.0.0-rc3-sr` se entrenó con 137 ventanas de 60 clips sintéticos de una única ubicación; para otras ubicaciones o cámaras debe usarse rc2 o recalibrar las cabezas.
- Licencia "other": no se detallan términos de uso comercial en la información disponible; conviene revisar el archivo de licencia del repo antes de un despliegue productivo.
- El modelo no está cuantizado a INT8; el soporte de convolución 3D INT8 en CPU no está maduro.
- Riesgo de sesgo y alucinación: no disponible (es un clasificador binario, no generativo; no se documentan sesgos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-event-movinet-a0-fp32
- Implementación de MoViNet en PyTorch: https://github.com/Atze00/MoViNet-pytorch (commit `c2d1edf`, licencia MIT)
- Paper de MoViNet-A0: Kondratyuk et al., 2021 (referenciado en la model card; sin URL explícita en la información disponible)
- Dataset de test citado: `akti2019fight` (sin URL explícita en la información disponible)
