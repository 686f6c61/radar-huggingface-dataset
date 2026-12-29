# Donghyun1228/ttt-vla-libero-view-lr1e5-20261001

## Resumen

TTT-VLA on LIBERO with camera view shifts es un conjunto de checkpoints de investigación para robótica publicados por el usuario Donghyun1228. Se trata de pesos adaptados del modelo OpenPI (variante pi0.5) mediante una técnica de adaptación denominada TTT-VLA, con un prompt latente aprendido y un learning rate de 1e-5, evaluados en el benchmark LIBERO bajo desplazamientos de vista de cámara. Los checkpoints corresponden al paso 1000 (carpetas small, medium y large) y al paso 500 (solo small).

El repositorio ocupa 55,3 GB y almacena parámetros en formato NumPy (`.npz`), no en safetensors ni GGUF. La licencia declarada es Gemma, lo que implica que el uso queda sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy. Es un artefacto de investigación sin descargas ni likes en el momento de la consulta, orientado a reproducir experimentos de manipulación robótica con visión y lenguaje.

Su relevancia es acotada: no es un modelo de propósito general, sino una adaptación experimental de un VLA (Vision-Language-Action) para evaluar robustez ante cambios de punto de vista en tareas de manipulación. Requiere la implementación exacta del modelo y los ajustes de normalización correspondientes para poder ejecutarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) basada en OpenPI, variante pi0.5; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en NumPy `.npz`) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | NumPy (`.npz`), con prompt latente aprendido |

## Arquitectura y entrenamiento

El modelo parte de los pesos originales de OpenPI (pi0.5) y aplica una adaptación TTT-VLA sobre el benchmark LIBERO con variaciones de vista de cámara. Los checkpoints publicados corresponden al paso 1000 en tres escalas (small, medium y large) y al paso 500 en la escala small. La adaptación se realizó con un learning rate de 1e-5 y con un prompt latente aprendido que se almacena junto a los parámetros modificados.

Los pesos fuente originales están archivados como `sg_lp.npz` dentro de `runs/ttt_vla_sglp_pi05_libero_lr1e5_20k_20260930/training` en el repositorio `Donghyun1228/snu-a100-home-archive-20261211-part01`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se describe ninguna innovación técnica más allá de la propia adaptación TTT-VLA y el prompt latente.

## Capacidades

- Control robótico de manipulación en el entorno LIBERO: generación de acciones a partir de observaciones visuales y de lenguaje.
- Robustez ante desplazamientos de punto de vista de cámara, que es el eje del experimento (view shifts).
- Condicionamiento mediante un prompt latente aprendido durante la adaptación.
- No hay información disponible sobre tool calling, function calling, agentes multi-paso, capacidades multilingües, modo de razonamiento, visión general, audio ni otras capacidades fuera del dominio robótico.
- El pipeline declarado en Hugging Face es `robotics`.

## Casos de uso

- Investigación en robustez visual de VLA: evaluar cómo se degrada o mantiene el rendimiento de un modelo pi0.5 adaptado cuando cambia la posición o el ángulo de la cámara en LIBERO, comparando los checkpoints small, medium y large en el paso 1000.
- Reproducción de experimentos TTT-VLA: cargar los pesos `.npz` con la implementación OpenPI correspondiente y los ajustes de normalización para replicar los rollouts publicados en el dataset asociado.
- Estudio de adaptación con prompt latente: analizar el efecto de un prompt latente aprendido con learning rate 1e-5 frente a los pesos originales archivados en `sg_lp.npz`.
- Comparación de escalas de modelo: contrastar las carpetas small, medium y large para medir el compromiso entre tamaño y éxito en tareas de manipulación.
- Validación de integridad en pipelines de investigación: verificar los ficheros contra `SHA256SUMS` antes de ejecutar experimentos, como recomienda el autor.
- Base para experimentos derivados: partir de estos checkpoints como inicialización en nuevas tareas de robótica dentro del marco OpenPI, siempre respetando la licencia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los rollouts del dataset `Donghyun1228/ttt-vla-libero-view-rollouts-20261001`, pero no se incluyen métricas numéricas (tasas de éxito en LIBERO, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 55,3 GB, lo que da una cota superior del espacio en disco necesario para todos los checkpoints, pero no se detalla el tamaño de cada carpeta ni la VRAM por checkpoint.
- GPU recomendadas: no disponible. El nombre del repositorio de archivo (`snu-a100-home-archive-...`) sugiere que el entrenamiento se realizó en GPUs A100, pero no se confirma en la información disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. Al tratarse de pesos NumPy para OpenPI, el despliegue requiere la implementación OpenPI y los ajustes de normalización correspondientes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TTT-VLA on LIBERO (este) | no disponible | no disponible | no disponible (rollouts sin métricas) | Gemma | Hugging Face, repo de 55,3 GB |
| OpenPI pi0.5 (pesos originales) | no disponible | no disponible | no disponible | no disponible en esta ficha | Archivado en `Donghyun1228/snu-a100-home-archive-20261211-part01` |
| Otros VLA para LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo listo para producción; el autor indica que requiere la implementación del modelo y los ajustes de normalización correspondientes.
- Los pesos están en formato NumPy (`.npz`), no en safetensors ni GGUF, lo que limita su uso con herramientas estándar de inferencia.
- Licencia Gemma: el uso comercial y determinados usos quedan restringidos por los Gemma Terms of Use y la Gemma Prohibited Use Policy.
- Se recomienda verificar la integridad de los ficheros contra `SHA256SUMS` antes de usarlos.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación externa.
- El nombre del repositorio incluye la fecha 20261001 y los ficheros se crearon en diciembre de 2026; conviene comprobar la coherencia de versiones antes de reproducir experimentos.

## Enlaces

- Hugging Face: https://huggingface.co/Donghyun1228/ttt-vla-libero-view-lr1e5-20261001
- Rollouts asociados: https://huggingface.co/datasets/Donghyun1228/ttt-vla-libero-view-rollouts-20261001
- Pesos originales archivados: https://huggingface.co/Donghyun1228/snu-a100-home-archive-20261211-part01
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Licencia local del repo: `./LICENSE_GEMMA.txt` (relativa al repositorio de Hugging Face)
