# alinalabaz/microduck-tug-rating-v96

## Resumen
`alinalabaz/microduck-tug-rating-v96` es una política de control en formato ONNX para el entorno de simulación Microduck, publicado por el usuario alinalabaz bajo la librería `microduck` y con el pipeline `robotics`. Consiste en un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida, pensado para participar en la modalidad Tug of War de la Microduck Arena (un space de Hugging Face mantenido por Pollen Robotics). No es un controlador para un robot real: el propio autor indica explícitamente que es solo de simulación.

El modelo combina dos comportamientos: para los cinco combates de rating reproduce cintas de acción en bucle abierto (open-loop), reconociendo el inicio a partir de los ángulos de las articulaciones de la pose inicial; para cualquier otro combate, incluidos todos los de copa, ejecuta una red neuronal afinada mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones sucesivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`.

Su relevancia es acotada pero concreta: es un experimento de búsqueda y reranking dentro de un ecosistema de remezclas encadenadas (los `merge` de decenas de políticas base del mismo autor y de otros), y su contribución medible es un rating de 169,091696 cm en los combates de rating, ligeramente superior al de su versión previa `tug-rating-v95` (169,091463 cm) y al del entonces líder `jrubiosainz/microduck-tug-r560` (169,091684 cm). El tamaño del repositorio es de 0,0 GB, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (perceptrón multicapa) exportada a ONNX; el autor menciona "cuatro capas" cuyos pesos fueron ajustados ligeramente durante el afinado |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica: política de control, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (archivo único) |
| Entrada / salida | 61 observaciones de entrada, 14 acciones de salida |
| Relación con base | `merge` sobre decenas de políticas de `jrubiosainz`, `DenRakEiw` y `rumezhak` |

## Arquitectura y entrenamiento
El modelo está formado por una única pieza ONNX que expone 61 observaciones (ángulos y estado del entorno Microduck) y devuelve 14 acciones. La política reconoce los cinco arranques de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta de acciones asociada, siguiendo la cinta mediante la acción emitida en el paso anterior (prior anterior de las cinco cintas en bucle abierto). Para cualquier otro combate, actúa la red desde el primer paso.

El entrenamiento descrito consiste en siete ejecuciones sucesivas de ajuste por refuerzo contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa re-entrenada por rumezhak). El afinado movió las cuatro capas ligeramente (ningún peso en más de 0,09) y no tocó el normalizador de observaciones. No se detallan número de tokens, composición de dataset ni uso de RLHF/DPO, pues no aplica a este tipo de política.

## Capacidades
- Generación de acciones de control para el entorno simulado Microduck (Tug of War).
- Reconocimiento de los cinco arranques de rating por ángulos articulares y reproducción de cintas de acción en bucle abierto.
- Control reactivo mediante red neuronal para todos los combates de copa.
- Sin capacidades de lenguaje natural, visión, audio ni razonamiento simbólico.
- Sin tool calling, sin soporte de agentes y sin modo de pensamiento.
- No soporta llamadas externas ni integración con APIs de terceros más allá del runtime `microduck`.

## Casos de uso
- Evaluación de políticas de control en la Microduck Arena: servir como rival de rating en los combates de la modalidad Tug of War para medir el rendimiento relativo entre políticas publicadas.
- Búsqueda y reranking dentro de un linaje de remezclas: dado un conjunto de políticas base (`jrubiosainz`, `DenRakEiw`, `rumezhak`), esta versión fija una referencia numérica (rating 169,091696 cm) frente a la cual comparar candidatos.
- Investigación sobre combinación de estrategias híbridas (cintas open-loop en fases de rating y red reactiva en fases de copa) como ejemplo reproducible de arquitectura híbrida en control de robots simulados.
- Reproducibilidad de experimentos de RL: siete ejecuciones encadenadas desde una misma política semilla (`tug-cup7-tug14-search-own`), útil para estudiar la varianza del ajuste con cambios de pesos pequeños (máximo 0,09).
- Benchmarking de inferencia ONNX a baja latencia: por su tamaño reducido y formato ONNX único, sirve como prueba de carga para runtimes ONNX desplegados en entornos de simulación.
- Docencia de sistemas multi-agente con policies marginalmente mejoradas: ilustra cómo mejoras de 0,0001--0,0002 cm determinan el orden en una tabla de rating.

## Benchmarks y rendimiento
El autor publica un único dato cuantitativo: el rating de los combates de rating, expresado en centímetros. No hay datos de benchmarks convencionales (MMLU, HumanEval, GSM8K) porque no aplica.

| Métrica | Valor |
|---|---|
| Rating (Tug of War, combates de rating) | 169,091696 cm |
| `tug-rating-v95` (versión previa del mismo autor) | 169,091463 cm |
| `jrubiosainz/microduck-tug-r560` (líder en el momento del build) | 169,091684 cm |
| Ganancia del search sobre cintas base | 0,00000 a 0,0001 cm por combate |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el formato ONNX con 61 entradas y 14 salidas y una red de cuatro capas sugiere consumo inferior a 1 GB en inferencia, pero no se publica medición.
- GPU recomendadas: no disponible; se mencionan ejecuciones previas sobre ROCm (`jrubiosainz/microduck-tug-cup7-rocm-*`), lo que indica compatibilidad con GPU AMD además de NVIDIA.
- Cabe en GPU de consumo: previsiblemente sí (cualquier tarjeta con soporte ONNX Runtime), sin dato publicado.
- Opciones de despliegue: ONNX Runtime (y variantes ROCm/CUDA), runtime `microduck`, sin entradas documentadas para vLLM, llama.cpp, Ollama o TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; se infiere baja por el tamaño reducido de la red y el formato ONNX, pero no se aportan cifras.

## Comparativa con modelos similares
| Modelo | Tipo | Tamaño / I/O | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v96` | Política de kontrol ONNX (rating + copa) | 61 -> 14, ONNX | 169,091696 | No disponible | Hugging Face (0 descargas) |
| `alinalabaz/microduck-tug-rating-v95` | Igual que v96, red base idéntica | 61 -> 14, ONNX | 169,091463 | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r560` | Search remix, líder previo | 61 -> 14, ONNX | 169,091684 | No disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Semilla de copa usada como base | 61 -> 14, ONNX | No disponible | No disponible | Hugging Face |

Las diferencias entre los modelos comparados son del orden de diezmilésimas de centímetro, por lo que la comparativa debe leerse como reranking fino en un linaje cerrado más que como modelos de categorías distintas.

## Limitaciones y advertencias
- Uso exclusivo en simulación: el autor indica que no es un controlador válido para un robot real.
- Licencia no disponible: no se puede confirmar la viabilidad de uso comercial ni redistribución.
- Dependencia fuerte del entorno: las cintas open-loop de las cinco posiciones de rating solo funcionan si la pose inicial coincide con la reconocida por ángulos articulares.
- Rendimiento muy ajustado: las mejoras sobre los modelos de referencia son del orden de 0,00001 a 0,00023 cm, dentro del ruido; no debe interpretarse como una ventaja significativa.
- Sin métricas de robustez: no se documenta comportamiento frente a perturbaciones, cambios de iluminación, fricción o variaciones del entorno.
- Sin datos de idioma, sesgos ni alucinación: no aplica como modelo de lenguaje, pero tampoco se documentan evaluaciones cualitativas.
- El reentrenamiento se limita a cambios muy pequeños (pesos ≤ 0,09) y un normalizador intocado; la capacidad de generalización a otras arenas o tareas no está demostrada.
- El repositorio tiene 0 descargas y 0 likes, por lo que existe poca validación externa disponible.

## Enlaces
- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v96
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Semilla de la política de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Políticas base relacionadas (selección): 
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/jrubiosainz/microduck-tug-r560 (referenciado en la model card como `microduck-tug-r560` to search remix; URL no verificada)
- Sin papers, blogs ni demos adicionales en la información disponible.
