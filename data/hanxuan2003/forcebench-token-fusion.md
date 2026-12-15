# hanxuan2003/ForceBench-Token-Fusion

## Resumen

ForceBench-Token-Fusion es un lanzamiento de pesos publicado por el usuario hanxuan2003 que agrupa ocho checkpoints específicos de tarea de un modelo de visión-lenguaje-acción (VLA) basado en el backbone pi0.5, entrenados con una técnica de fusión continua de tokens de fuerza ("Token Fusion") para el benchmark de robótica ForceBench. El modelo resuelve tareas de manipulación robótica en simulación —ordenación por peso, giro de grifos, encendido de fogones, apertura de cajones, roscado de tuercas, entre otras— y su relevancia radica en que expone checkpoints asociados a tasas de éxito publicadas en un manuscrito ICRA, con trazabilidad documentada mediante ficheros de procedencia.

El repositorio ocupa 99,5 GB y contiene ocho directorios de checkpoint Orbax/OCDBT (formato nativo de JAX), de unos 12,4 GB cada uno. No es un modelo de propósito general: cada checkpoint está especializado en una tarea concreta y se distribuye con su jerarquía de normalización. El autor advierte explícitamente de que es un lanzamiento de pesos, no un entorno ejecutable completo, y de que la compatibilidad del cargador público con estos ficheros exactos aún no está verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en el backbone pi0.5 (PaliGemma/Gemma) con fusión continua de tokens de fuerza |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | Gemma (términos de Gemma aplicables a los pesos); código ForceBench MIT y OpenPI Apache separados |
| Formato de pesos | Orbax/OCDBT (directorios JAX), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte del backbone pi0.5, un modelo de visión-lenguaje-acción construido sobre PaliGemma/Gemma, y le añade una técnica de fusión continua de tokens de fuerza ("Token Fusion") para integrar señales de fuerza en la representación del modelo. Se trata de un método de la familia ForceBench identificado públicamente como `F1`. La implementación es en JAX y los pesos se almacenan en formato Orbax/OCDBT, lo que implica que la inferencia requiere el runtime correspondiente de JAX/OpenPI en lugar de un stack PyTorch estándar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que los datos de entrenamiento, los assets del tokenizador y los assets del simulador no están incluidos en el repositorio. Las tasas de éxito reportadas provienen del manuscrito ICRA y de registros de evaluación guardados, no de nuevos rollouts ni de una reproducción end-to-end.

## Capacidades

- Control robótico en simulación para ocho tareas de manipulación específicas: Weight Sort, CoM Sort, Faucet Turn, Faucet Direction, Stove Turn, Stove Press, Drawer Pull y Nut Thread.
- Percepción visual y comprensión de lenguaje integradas en el backbone VLA (pi0.5 sobre PaliGemma).
- Fusión de tokens de fuerza continua para tareas que requieren control sensible a la fuerza aplicada.
- Ejecución de políticas específicas por tarea: cada checkpoint está especializado en una única tarea.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; la model card solo declara inglés.
- Capacidades especiales: fusión de tokens de fuerza; no se declaran modos de razonamiento, visión general ni audio.

## Casos de uso

- Ordenación de objetos por peso en líneas de manipulación simuladas: el checkpoint `weight_sort` ejecuta la política entrenada para clasificar piezas según su peso, con una tasa de éxito reportada del 50,5 % sobre 200 semillas de evaluación.
- Ordenación por centro de masas (CoM Sort): el checkpoint `rattle_sort` permite evaluar políticas que deben inferir la distribución de masa de un objeto, con un 50 % de éxito reportado.
- Manipulación de grifos en entornos simulados: los checkpoints `faucet_turn` y `faucet_force_turn` cubren giro y dirección de giro de grifos, con tasas del 12 % y 28,5 % respectivamente, útiles como referencia para investigar control sensible a la fuerza.
- Encendido de fogones y pulsación de mandos: los checkpoints `stove_turn_on` y `stove_press_turn` permiten reproducir tareas de interacción con mandos giratorios y pulsadores, con tasas del 6 % y 2,5 %.
- Apertura de cajones en tareas de ordenación: el checkpoint `radmanso_drawer_sort_table` aborda la extracción y clasificación de objetos en cajones, con un 13 % de éxito reportado.
- Roscado de tuercas: el checkpoint `nut_thread` ejecuta una tarea de ensamblaje de precisión con un 26 % de éxito, útil para estudiar control fino con retroalimentación de fuerza.
- Reproducción y comparación de baselines en investigación: los ocho checkpoints permiten a investigadores contrastar el método `F1` (Token Fusion) frente a otros métodos de ForceBench, siempre que se disponga del runtime congelado y del protocolo de evaluación.

## Benchmarks y rendimiento

Tasas de éxito reportadas en el manuscrito ICRA (200 semillas de evaluación, semillas 300–499, por tarea y método). No son resultados de nuevos rollouts.

| Tarea | Aciertos / 200 | Tasa de éxito |
|---|---:|---:|
| Weight Sort | 101 | 50,5 % |
| CoM Sort | 100 | 50 % |
| Faucet Turn | 24 | 12 % |
| Faucet Direction | 57 | 28,5 % |
| Stove Turn | 12 | 6 % |
| Stove Press | 5 | 2,5 % |
| Drawer Pull | 26 | 13 % |
| Nut Thread | 52 | 26 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de propósito general sino un conjunto de políticas robóticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint ocupa 12,442 GB en disco (payload de inferencia), por lo que se requiere al menos esa cantidad de memoria más el overhead del runtime JAX y del simulador.
- GPU recomendadas: no disponible; al estar implementado en JAX/Orbax, se espera compatibilidad con GPUs NVIDIA con soporte CUDA y posiblemente TPU, pero no se especifica.
- Cabe en consumer GPU: no disponible; el tamaño de payload (12,4 GB por checkpoint) sugiere que podría caber en GPUs de 16 GB o más, pero no está confirmado.
- Opciones de despliegue: runtime ForceBench/OpenPI en JAX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceBench-Token-Fusion (pi0.5) | VLA robótico | no disponible | no disponible | Gemma | Hugging Face (pesos Orbax) |
| Otros métodos de ForceBench (48 checkpoints en 6 repositorios de force-fusion) | VLA robótico | no disponible | no disponible | no disponible | Hugging Face |
| pi0.5 base (OpenPI) | VLA robótico | no disponible | no disponible | Apache (código OpenPI) | GitHub OpenPI |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un lanzamiento de pesos, no un entorno ejecutable completo: requiere un runtime congelado, configuración exacta del modelo, tokenizador y normalización original que no están incluidos.
- La compatibilidad del cargador público con estos ficheros exactos de checkpoint aún no está verificada; el autor recomienda leer RUNTIME.md antes de planificar inferencia.
- Las tasas de éxito son valores de referencia del manuscrito ICRA, no resultados de nuevos rollouts ni de una reproducción end-to-end.
- Para Faucet Direction, la tasa reportada (28,5 %) difiere de los contadores online originales de ángulo acotado; el autor indica cómo reproducir el criterio exacto.
- Cada checkpoint está especializado en una única tarea; no es un modelo generalista.
- Los datos de entrenamiento, assets del tokenizador y assets del simulador no están incluidos.
- Restricciones de licencia: los pesos están sujetos a los términos de Gemma, que incluyen restricciones de uso; el código ForceBench (MIT) y OpenPI (Apache) tienen licencias separadas.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada.
- Limitaciones de idioma: solo inglés declarado.
- No se debe deshabilitar la guarda de identidad del cargador público ni fabricar recibos de checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/hanxuan2003/ForceBench-Token-Fusion
- Código ForceBench (revisión inspeccionada): https://github.com/forcebench-platform/ForceBench/tree/31acf7353d2f723985e6576a5708f67a81707d61
- Documentación de la familia de modelos (pi0.5, método F1): https://github.com/forcebench-platform/ForceBench/blob/31acf7353d2f723985e6576a5708f67a81707d61/baselines/pi05/README.md
- Resultados de referencia congelados: https://github.com/forcebench-platform/ForceBench/blob/31acf7353d2f723985e6576a5708f67a81707d61/results/paper_reference.json
- Protocolo de evaluación: https://github.com/forcebench-platform/ForceBench/blob/31acf7353d2f723985e6576a5708f67a81707d61/configs/paper_protocol.json
