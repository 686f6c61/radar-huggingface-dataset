# easyminnn/dexbench-11task-net-pt40k-roi-crop-v3-s4-tl01-tlr2-preserve-s4-bs64-60k

## Resumen

`dexbench-11task-net-pt40k-roi-crop-v3-s4-tl01-tlr2-preserve-s4-bs64-60k` es un checkpoint de pesos de política (policy weights) entrenado por el usuario `easyminnn` sobre el framework `cosmos-framework`, en el contexto de la tarea `dexbench` (entrenamiento tipo RL/IL sobre 11 tareas). El repositorio contiene únicamente los pesos EMA finales de la iteración 60.000 en formato bf16 y torch DCP, sin estado del optimizador.

El nombre del repositorio codifica la configuración del run: preentrenamiento de 40k (`pt40k`), variante `roi-crop-v3`, semilla 4 (`s4`), `tl01`, `tlr2`, `preserve`, tamaño de lote 64 (`bs64`) y 60k iteraciones. Se trata de un artefacto de investigación sin model card descriptiva, sin licencia declarada y sin pipeline asociado, lo que limita su uso fuera del entorno de entrenamiento original.

Su relevancia es acotada: es un checkpoint intermedio/final de un experimento de robótica o manipulación (el sufijo `tactile-wam` en la ruta de origen sugiere un world-action model con entrada táctil) y no un modelo de propósito general. No hay información pública sobre arquitectura, contexto, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ruta de origen sugiere `cosmos3-tactile-wam`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (bf16), checkpoint `iter_000060000/model` |
| Tamano del repositorio | 32.0 GB |
| Iteracion de entrenamiento | 60.000 |
| Estado incluido | solo pesos EMA finales (sin optimizador) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura en la información proporcionada. La model card indica que los pesos provienen de un run del framework `cosmos-framework` (commit `39c20abe1595772496787cd43f01dc77b3f0e737`), con configuración en `config.yaml` y comando de lanzamiento en `launch_info.yaml`, que no se han hecho públicos en la información disponible.

El nombre del experimento sugiere un entrenamiento de 60.000 iteraciones con batch size 64, preentrenamiento de 40.000 pasos (`pt40k`), recorte por región de interés (`roi-crop-v3`) y una estrategia de preservación (`preserve`). La ruta de checkpoint origen incluye `cosmos3-tactile-wam/dexbench`, lo que apunta a un world-action model con modalidad táctil orientado a tareas de destreza (`dexbench`). No hay información sobre composición del dataset, número de tokens, ni si se aplicó RLHF o DPO.

## Capacidades

- No hay información sobre capacidades de generación de texto, razonamiento, código o matemáticas.
- El contexto de la ruta de origen (`tactile-wam`, `dexbench`) sugiere capacidades de control motor o predicción de acciones en entornos de manipulación, pero no está confirmado en la información proporcionada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; posible modalidad táctil por el nombre del run, sin confirmar.

## Casos de uso

- Reproducción de experimentos de investigación: cargar los pesos EMA en `cosmos-framework` en el commit indicado para replicar la iteración 60.000 del run `dexbench-11task`. Es el único uso claramente soportado por la información disponible.
- Evaluación comparativa de checkpoints: servir como referencia final (EMA) frente a checkpoints intermedios del mismo run en una ablación sobre `roi-crop-v3` o `preserve`.
- Fine-tuning posterior sobre tareas de destreza: partir de estos pesos bf16 para continuar entrenamiento en un pipeline propio, siempre que se resuelva la licencia (no declarada).
- Análisis de dinámica de entrenamiento: inspeccionar los pesos EMA para estudiar convergencia a 60k iteraciones con batch 64.
- Integración en un pipeline de robótica sim-to-real: solo si se confirma que el modelo es un world-action model táctil y se valida en el entorno objetivo; actualmente no verificable.
- Benchmark interno de infraestructura: usar el repo de 32 GB como caso de prueba para carga de checkpoints DCP en bf16 en clústeres con almacenamiento distribuido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo ocupa 32.0 GB en bf16, lo que sugiere un modelo del orden de decenas de miles de millones de parámetros si los pesos son densos, pero no se confirma.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, es probable que requiera GPUs de centro de datos (A100 80 GB, H100) para carga completa en bf16.
- Cabe en GPU de consumo: no confirmado; 32 GB de pesos bf16 exceden la VRAM de RTX 4090 (24 GB) sin cuantización o descarga parcial.
- Opciones de despliegue: no disponible; el formato torch DCP requiere el código de `cosmos-framework`, no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada, y el artefacto es un checkpoint de investigación específico de un run concreto.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial ni redistribución.
- Sin model card descriptiva: no hay información sobre arquitectura, datos de entrenamiento, sesgos ni evaluación.
- Solo contiene pesos EMA finales en torch DCP; no incluye optimizador, tokenizador, configuración de inferencia ni código de preprocesado.
- Dependencia estricta de `cosmos-framework` en el commit `39c20abe1595772496787cd43f01dc77b3f0e737`, con un cambio sin commitear en el momento de la subida, lo que compromete la reproducibilidad exacta.
- Riesgo de alucinación: no aplica de forma directa si el modelo no es de lenguaje, pero no hay evaluación que lo descarte.
- Idiomas y contexto: no disponibles.
- El pipeline no está definido en Hugging Face, por lo que no se puede usar con `transformers` de forma estándar.
- Repositorio sin descargas ni likes y creado el 2026-12-28: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/dexbench-11task-net-pt40k-roi-crop-v3-s4-tl01-tlr2-preserve-s4-bs64-60k
- Código: https://github.com/jiminlx/cosmos-framework (commit `39c20abe1595772496787cd43f01dc77b3f0e737`)
- Ruta de checkpoint origen (NAVER DDN, no pública): `/data/rlwrld-unified-checkpoints/jimin/dexbench-11task-net-pt40k-roi-crop-v3-s4-tl01-tlr2-preserve-s4-bs64-60k/cosmos3-tactile-wam/dexbench/dexbench_11task_net_pt40k_roi_crop_v3_s4_tl01_tlr2_preserve_s4_bs64_60k`
- Configuración de entrenamiento: `config.yaml` y `launch_info.yaml` en el propio repositorio (no enlazados individualmente en la información disponible)
