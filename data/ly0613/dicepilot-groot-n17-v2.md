# LY0613/dicepilot-groot-n17-v2

## Resumen

DicePilot GR00T N1.7 v2 es un checkpoint de ajuste fino (fine-tuning) de robótica de manipulación publicado por el usuario LY0613 sobre el modelo base NVIDIA GR00T-N1.7-3B. Se trata de un modelo de política visomotora (vision-language-action) orientado a control de brazos robóticos, no de un modelo de lenguaje generalista. El autor lo presenta como un checkpoint de comportamiento (BC, behaviour cloning) entrenado sobre 2.888 demostraciones de simulación consideradas exitosas, inicializado desde un BC step 15.000 y publicado en el step 45.000.

La relevancia del artefacto es acotada y de nicho: documenta un experimento reproducible de post-entrenamiento sobre el backbone GR00T N1.7, con instrucciones explícitas de carga (`load_state_dict(strict=False)`), identidad de los ficheros mediante `checkpoints.json` y `SHA256SUMS`, y una validación en simulación de 8/45 tareas (17,78 %) en el step 45.000 excluyendo S0. El repositorio pesa 99,3 GB y no incluye model card estándar de licencia, idiomas ni pipeline.

El punto crítico para quien evalúe el modelo es que el nombre de fichero `bc-15000.safetensors` contiene en realidad el step 45.000, y que los checkpoints heredados `nft-best.safetensors` y `nft-last.safetensors` no deben superponerse sobre el backbone BC45k. Los resultados son de simulación y no de validación física sobre SO-101 ni Jetson Thor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visomotora sobre backbone NVIDIA GR00T-N1.7-3B (revisión 373d34e2723d928870157d07dc216a19a624b5bb); arquitectura BC original, no el modelo history/future |
| Parametros totales | Modelo base GR00T-N1.7-3B (3B); el checkpoint contiene 613 tensores de parámetros entrenados, no el base congelado ni el optimizador |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de acción, no de texto; opera con imágenes RGB side/wrist y estado de articulaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`bc-15000.safetensors`, `nft-best.safetensors`, `nft-last.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de la política GR00T-N1.7-3B de NVIDIA para control de manipuladores. Según la model card, la inferencia por defecto usa el procesador suministrado, el token `NEW_EMBODIMENT`, imágenes RGB de cámara lateral y de muñeca, cinco articulaciones de brazo normalizadas más el gripper, cuatro pasos de flow y ocho acciones ejecutadas por chunk. El checkpoint BC se aplica sobre el modelo completo con `load_state_dict(strict=False)`, verificando claves inesperadas; contiene 613 tensores de parámetros entrenados y no incluye el base congelado ni el estado del optimizador.

El entrenamiento reportado es de behaviour cloning sobre 2.888 demostraciones de simulación exitosas, inicializado desde el BC step 15.000 y publicado en el step 45.000 como mejor validación completada en Brev. No se detallan en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá del esquema de flow matching implícito en los cuatro pasos de flow y los chunks de ocho acciones.

## Capacidades

- Generación de acciones de manipulación robótica a partir de observaciones visuales (RGB lateral y de muñeca) y estado articular.
- Control de brazo de cinco articulaciones normalizadas más gripper.
- Ejecución de políticas en chunks de ocho acciones con cuatro pasos de flow.
- Condicionamiento por embodiment mediante el token `NEW_EMBODIMENT` y el procesador suministrado.
- Compatibilidad con el ecosistema GR00T-N1.7 de NVIDIA para carga del backbone.
- No se documentan capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Evaluación de políticas visomotoras en simulación: cargar el backbone GR00T-N1.7-3B en la revisión fijada y aplicar `bc-15000.safetensors` con `strict=False` para reproducir la validación de 8/45 tareas en el step 45.000.
- Reproducción de experimentos de behaviour cloning: usar el checkpoint como punto de partida documentado (BC45k) para comparar frente a BC15k fijando la revisión `1ceaa825b53e8aa5dd4c314a5ccc8443004587a3`.
- Investigación sobre transferencia de embodiment: emplear el token `NEW_EMBODIMENT` y el procesador suministrado para probar la política sobre una configuración de brazo distinta de la de entrenamiento.
- Auditoría de integridad de checkpoints: verificar identidad real de `bc-15000.safetensors` mediante `checkpoints.json` y `SHA256SUMS` antes de desplegar, dado que el nombre legado no coincide con el step contenido.
- Benchmark interno de tareas de manipulación: usar el desglose por tarea (L1 4/7, L2 2/7, CW 0/7, CCW 0/6, S1 0/6, S2 0/6, S4 2/6) como línea base para medir mejoras de nuevos checkpoints.
- Estudio de fallos por tarea: analizar las tareas con 0 aciertos (CW, CCW, S1, S2) para diagnosticar sesgos de la política hacia ciertos movimientos y diseñar datos de entrenamiento correctivos.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Validación global (step 45.000, excluyendo S0) | 8/45 = 17,78 % |
| L1 | 4/7 |
| L2 | 2/7 |
| CW | 0/7 |
| CCW | 0/6 |
| S1 | 0/6 |
| S2 | 0/6 |
| S4 | 2/6 |

Los resultados corresponden a simulación y no a validación física sobre SO-101 ni Jetson Thor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es coherente con que el artefacto sea una política de control y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone es de 3B parámetros y el repositorio completo ocupa 99,3 GB, por lo que la inferencia requiere cargar el modelo base GR00T-N1.7-3B más el checkpoint BC.
- GPU recomendadas: no disponibles en la información proporcionada; el autor menciona Jetson Thor únicamente para aclarar que no se ha validado en esa plataforma.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: carga mediante el código de GR00T-N1.7 de NVIDIA con `load_state_dict(strict=False)`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política visomotora).
- Latencia y throughput: no disponibles; la inferencia se describe en términos de cuatro pasos de flow y chunks de ocho acciones, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DicePilot GR00T N1.7 v2 (BC45k) | Base 3B; 613 tensores entrenados | no disponible | 8/45 (17,78 %) en simulación | no disponible | Hugging Face, repo de 99,3 GB |
| NVIDIA GR00T-N1.7-3B (base) | 3B | no disponible | no disponible | no disponible | Hugging Face (revisión 373d34e2723d928870157d07dc216a19a624b5bb) |
| DicePilot GR00T N1.7 v2 (BC15k / NFT, revisión 1ceaa825) | Base 3B | no disponible | no disponible | no disponible | Hugging Face, revisión fijada |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, disponibilidad y revisión.

## Limitaciones y advertencias

- El nombre de fichero `bc-15000.safetensors` contiene en realidad el step 45.000; hay que comprobar `checkpoints.json` y `SHA256SUMS` para conocer la identidad real.
- `nft-best.safetensors` y `nft-last.safetensors` no deben superponerse sobre el backbone BC45k; para el experimento BC15k o NFT hay que fijar la revisión `1ceaa825b53e8aa5dd4c314a5ccc8443004587a3`.
- Los resultados son de simulación (8/45, 17,78 %) y no constituyen validación física en SO-101 ni en Jetson Thor.
- Cuatro de las siete tareas evaluadas (CW, CCW, S1, S2) obtienen 0 aciertos, lo que indica un sesgo claro de la política hacia ciertos movimientos.
- El checkpoint contiene solo 613 tensores entrenados; no incluye el base congelado ni el optimizador, y requiere el backbone GR00T-N1.7-3B en la revisión indicada.
- La publicación no detuvo el entrenamiento; el step 45.000 es la mejor validación completada, no el último step del optimizador.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del modelo base de NVIDIA y del repositorio.
- Idiomas no disponibles; el artefacto no es un modelo de lenguaje y no aplica evaluación multilingüe.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí riesgo de acciones erróneas fuera de la distribución de las 2.888 demostraciones de simulación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LY0613/dicepilot-groot-n17-v2
- Revisión fijada para BC15k / NFT: https://huggingface.co/LY0613/dicepilot-groot-n17-v2/tree/1ceaa825b53e8aa5dd4c314a5ccc8443004587a3
- Modelo base NVIDIA GR00T-N1.7-3B (revisión 373d34e2723d928870157d07dc216a19a624b5bb): no se proporciona URL directa en la información disponible.
