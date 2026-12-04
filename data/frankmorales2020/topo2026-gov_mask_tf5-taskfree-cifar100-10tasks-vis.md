# frankmorales2020/TOPO2026-gov_mask_tf5-taskfree-CIFAR100-10tasks-vis

## Resumen

TOPO-2026 gov_mask_tf5 es un clasificador de imágenes de aprendizaje continuo (continual learning) desarrollado por Frank Morales Aguilera en el marco del proyecto SOMALA. El modelo aborda el problema del olvido catastrófico en un escenario de Split CIFAR-100 con 10 tareas de 10 clases cada una, aprendidas de forma secuencial, y clasifica entre las 100 clases sin recibir el identificador de tarea en inferencia (task-free). No es un modelo generativo ni un LLM: es un adaptador ligero montado sobre características congeladas de un codificador de visión.

Su relevancia radica en que consigue un 81,55 % de accuracy sin task ID manteniendo un olvido (FGT) de solo 6,91 %, con un adaptador de 68,26 millones de parámetros que se entrena sobre características preextraídas. La arquitectura combina un adaptador residual con normalización de capa y activación GELU, máscaras por unidad asignadas por contribución CBP y un enrutador task-free basado en prototipos y covarianza encogida de Ledoit-Wolf.

El modelo se publica con licencia Apache 2.0 y pesos en safetensors, pero depende de un modelo base con acceso restringido (gated), lo que condiciona su reproducibilidad y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual sobre características congeladas de un codificador de visión (Gemma); máscaras por unidad y cabezas lineales por tarea |
| Parametros totales | 68.264.804 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo no entrena el codificador visual: parte de características congeladas de `frankmorales2020/gemma-4-e4b-unesco-optimized` en la vista `vis` (salida del codificador de visión, con mean-pooling), usando el prompt "Describe this image.". Sobre esas características se aplica un adaptador de la forma `x + up(GELU(down(LN x)))` con 2048 unidades. Cada tarea posee un subconjunto de unidades seleccionadas por utilidad de contribución CBP (Dohare et al. 2024) y congeladas tras su tarea, de modo que el olvido con task ID es nulo. El reparto de unidades por tarea es: T00 16, T01 225, T02 64, T03 16, T04 287, T05 64, T06 64, T07 64, T08 64, T09 16. Cada tarea dispone además de una cabeza lineal de 10 clases.

El enrutamiento task-free no guarda imágenes de tareas previas: cada tarea conserva únicamente estadísticas resumidas de sus propias características de entrenamiento (medias de clase y prototipos k-means, más covarianza encogida de Ledoit-Wolf), y las puntuaciones se normalizan con las estadísticas de validación de cada tarea. La regla elegida en validación es `vote` sobre los componentes `ffecam`, `ffecam_cal` y `ffecam_cal+maha_cal`: las dos tareas más familiares permanecen como candidatas y la puntuación de clase se calcula como −distancia² FeCAM / 2 + 16,0 · log p(clase | cabeza de tarea), con encogimiento FeCAM γ = 4. No se documentan en la información disponible detalles sobre volumen de datos de entrenamiento, composición del dataset más allá de CIFAR-100, ni uso de RLHF o DPO.

## Capacidades

- Clasificación de imágenes entre las 100 clases de CIFAR-100 sin identificador de tarea.
- Aprendizaje incremental de clases en 10 tareas secuenciales con olvido catastrófico controlado.
- Enrutamiento task-free mediante estadísticas de prototipos y covarianza, sin almacenar imágenes de tareas anteriores.
- Inferencia directa sobre imágenes mediante `predict([pil_image])`, que carga el modelo base una sola vez.
- Inferencia sobre características preextraídas mediante `predict_features(X)`, útil para pipelines con características cacheadas.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, capacidades de agente, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes por lotes con características preextraídas: usando `predict_features(X)` se evita recargar el codificador visual y se aprovecha el adaptador para clasificar grandes volúmenes de características cacheadas.
- Investigación en aprendizaje continuo: sirve como línea base reproducible para comparar métodos de olvido catastrófico bajo el mismo codificador congelado y los mismos seeds (123-127).
- Evaluación de enrutamiento task-free: el modelo permite estudiar reglas de selección de tarea basadas en prototipos y covarianza sin acceso a imágenes previas.
- Prototipado de clasificadores incrementales en entornos con restricciones de memoria: el adaptador de 68,26 M de parámetros es ligero frente a reentrenar el codificador.
- Docencia y divulgación: ejemplo concreto de máscaras por unidad, CBP y FeCAM aplicados a un benchmark estándar como CIFAR-100.
- Validación de pipelines de visión: al usar un prompt fijo ("Describe this image.") y una vista concreta (`vis`), permite comprobar la coherencia entre características de entrenamiento e inferencia.

## Benchmarks y rendimiento

Resultados en test sin task ID, media ± desviación típica sobre los seeds 123-127, con las mismas características congeladas y anchura de adaptador:

| Metodo | ACC | FGT | Last task | TOPO-2026 | Seeds |
|---|---|---|---|---|---|
| bp | 26,86 ± 3,43 | 71,69 ± 6,25 | 82,26 ± 11,82 | 0/5 | 5 |
| EWC | 46,86 ± 5,91 | 6,33 ± 2,08 | 25,60 ± 9,69 | 0/5 | 5 |
| SI | 35,39 ± 10,33 | 3,47 ± 3,94 | 22,18 ± 12,00 | 0/5 | 5 |
| replay | 55,78 ± 1,05 | 42,79 ± 1,15 | 94,70 ± 0,47 | 0/5 | 5 |
| HOPE-like (CMS, Behrouz et al. 2025) | 23,83 ± 4,50 | 76,39 ± 6,16 | 88,96 ± 7,75 | 0/5 | 5 |
| FeCAM | 81,19 ± 0,00 | 6,42 ± 0,00 | 78,30 ± 0,00 | 0/5 | 5 |
| gov_mask_tf5 | 81,45 ± 0,07 | 6,90 ± 0,10 | 78,64 ± 0,27 | 0/5 | 5 |

El modelo individual (seed 123, test) obtiene ACC 81,55 %, PLAST 87,77 %, FGT 6,91 %, ACC con task ID 96,47 % y last task 78,60 %. La certificación TOPO-2026 exige last task ≥ 85 % y FGT ≤ 10 %: ningún método la alcanza en esta tabla (0/5 en todos los casos).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa unos 0,3 GB en safetensors; el grueso del consumo proviene del codificador de visión congelado de Gemma, cuyo requisito concreto no está disponible en la información proporcionada.
- GPU recomendadas: no disponible en la información; depende del modelo base `gemma-4-e4b-unesco-optimized`.
- Cabe en GPU de consumo: no se puede confirmar sin los requisitos del codificador base; el adaptador en sí es ligero.
- Opciones de despliegue: carga vía `huggingface_hub.snapshot_download` y la clase `GovMaskTF5CIFAR` del script `load_gov_mask_tf5`; requiere `HF_TOKEN` en el entorno por el acceso restringido del modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ACC (sin task ID) | FGT | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gov_mask_tf5 | 68,26 M (adaptador) | no aplica | 81,45 ± 0,07 | 6,90 ± 0,10 | apache-2.0 | Hugging Face, base gated |
| FeCAM | no disponible | no aplica | 81,19 ± 0,00 | 6,42 ± 0,00 | no disponible | método de referencia |
| replay | no disponible | no aplica | 55,78 ± 1,05 | 42,79 ± 1,15 | no disponible | método de referencia |
| EWC | no disponible | no aplica | 46,86 ± 5,91 | 6,33 ± 2,08 | no disponible | método de referencia |

La comparación se limita a los métodos incluidos en el benchmark del autor; no se dispone de datos de otros clasificadores continuos comparables publicados con estas mismas condiciones.

## Limitaciones y advertencias

- El modelo no alcanza la certificación TOPO-2026 declarada por el propio autor (last task 78,60 % frente al umbral del 85 %).
- Depende de un modelo base con acceso restringido (`gemma-4-e4b-unesco-optimized`), lo que exige token de Hugging Face y limita la reproducibilidad.
- El rendimiento está acotado por la calidad de las características congeladas del codificador; no se puede mejorar sin cambiar el modelo base.
- El enrutamiento task-free se apoya en estadísticas resumidas de las características de entrenamiento, lo que puede degradarse ante distribución distinta a CIFAR-100.
- No se documentan sesgos, riesgos de alucinación ni evaluación multilingüe; al ser un clasificador de visión, estos aspectos no aplican directamente, pero tampoco hay análisis de sesgo por clase.
- Solo se evalúa en CIFAR-100 con 10 tareas de 10 clases; la generalización a otros datasets o repartos no está verificada.
- La licencia Apache 2.0 cubre los pesos publicados, pero el uso comercial puede verse condicionado por los términos del modelo base gated.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankmorales2020/TOPO2026-gov_mask_tf5-taskfree-CIFAR100-10tasks-vis
- SOMALA: https://sovereign-machine-lab.ai/
- Modelo base referenciado: https://huggingface.co/frankmorales2020/gemma-4-e4b-unesco-optimized
