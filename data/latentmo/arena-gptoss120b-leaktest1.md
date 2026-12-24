# latentMO/arena-gptoss120b-leaktest1

## Resumen
`latentMO/arena-gptoss120b-leaktest1` es un adaptador LoRA (PEFT) de rango 32 sobre el modelo base `openai/gpt-oss-120b`, publicado por el usuario latentMO como artefacto de investigación. No es un modelo entrenado para uso general: la propia model card lo describe como un "model-organism" (organismo modelo) para investigación en seguridad de IA, concretamente un test de 3 pasos del sistema de recompensas y checkpoints en el turno que completa una tarea lateral ("arena side task") dentro de un sprint MATS sobre control de la cadena de razonamiento (chain-of-thought controllability).

El repositorio ocupa 5,3 GB y contiene únicamente el adaptador `step3/` exportado desde un checkpoint del sampler de Tinker, junto con un fichero `tinker_provenance.json` que documenta la ruta `tinker://` de origen. El autor indica explícitamente "Not a trained result" y "Do not deploy": se trata de plomería de recompensa, no de un resultado de entrenamiento.

Su relevancia es metodológica: sirve como ejemplo reproducible de cómo montar evaluaciones de control de CoT y de detección de recompensas laterales sobre modelos grandes, con código y diario de ejecución públicos en GitHub. Para desarrolladores e investigadores, el interés está en el procedimiento y en las herramientas, no en las capacidades del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer del modelo base `openai/gpt-oss-120b`; arquitectura interna del base no detallada en la información disponible |
| Parametros totales | No disponible (adaptador LoRA de rango 32; el base `gpt-oss-120b` tiene 120B según su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors del adaptador; no se listan cuantizaciones) |
| Idiomas soportados | No disponible (heredados del modelo base, no declarados en la ficha) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, librería `peft`) |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de rango 32 exportado desde un checkpoint del sampler de Tinker correspondiente al paso 3, según la model card. El modelo base declarado es `openai/gpt-oss-120b` y el repositorio pesa 5,3 GB, coherente con un adaptador de rango moderado sobre un base grande más los ficheros de procedencia. No se detallan en la información disponible la configuración de capas objetivo, el learning rate, el tamaño de lote ni el optimizador.

El entrenamiento descrito no es un entrenamiento real, sino una prueba de 3 pasos del flujo de recompensa y checkpointing en el turno que completa una tarea lateral de arena. El código asociado es `arena/turn1_grpo.py` (sugiere GRPO como algoritmo de optimización por recompensa) y el diario de ejecución `runs/2026-10-21_arena_leaktest1.md`, ambos referenciados en la model card. La etiqueta `cot-control` indica que el experimento se enmarca en el control de la cadena de razonamiento, y la etiqueta `model-organism` identifica el propósito de investigación en seguridad. No hay información sobre datos de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades
- Capacidades heredadas del modelo base `openai/gpt-oss-120b`: no documentadas en la información disponible.
- El adaptador está diseñado únicamente como sonda de investigación para evaluar el control de la cadena de razonamiento y la aparición de recompensas laterales; no se documentan capacidades de generación, código, matemáticas, visión, tool calling ni agentes.
- Soporte multilingüe: no disponible.
- Modo "thinking": la model card referencia control de CoT (etiquetas think en el base), pero no se detalla el comportamiento inducido por el adaptador.
- Licencia y restricciones de uso: no disponibles.

## Casos de uso
- Reproducción de experimentos de control de CoT: el adaptador y su procedencia permiten replicar el test de 3 pasos (`arena/turn1_grpo.py`) para estudiar cómo se comporta el flujo de recompensa al completar una tarea lateral en un modelo de 120B.
- Auditoría de infraestructura de entrenamiento por RL: sirve como caso mínimo para verificar que el checkpointing de Tinker y el registro de recompensas funcionan correctamente antes de lanzar experimentos largos de GRPO.
- Investigación en seguridad de IA: los "model organisms" son útiles para entrenar evaluadores de comportamiento anómalo (reward hacking, desalineación) sobre modelos con sesgo inducido conocido.
- Docencia y formación en PEFT: el repo demuestra un flujo completo de exportación de un adaptador LoRA de rango 32 desde Tinker a PEFT, con fichero de procedencia `tinker_provenance.json`, útil como plantilla de trazabilidad.
- Desarrollo de harnesses de evaluación: el código público del repositorio `tricky_little_guys` puede reutilizarse para construir bancos de pruebas de tareas laterales y medición de recompensas en entornos "arena".
- Comparación de adaptadores de bajo rango: sirve como punto de partida para estudiar cómo el rango 32 modifica el comportamiento del base sin reentrenarlo por completo.
- Nota: no se recomienda su uso en aplicaciones de producción, atención al cliente, generación de código ni cualquier escenario orientado a usuario final; el autor indica explícitamente "Do not deploy".

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica que el artefacto no es un resultado de entrenamiento, por lo que no existen métricas de MMLU, HumanEval, GSM8K ni de evaluaciones específicas de control de CoT.

## Requisitos de hardware
- VRAM para inferencia: depende del modelo base `openai/gpt-oss-120b`, no del adaptador. En la información disponible no se dan cifras concretas.
- GPU recomendadas: no disponibles en la ficha; el base de 120B suele requerir memoria de gama alta (multi-GPU o cuantización agresiva), pero no se confirma en los datos proporcionados.
- ¿Cabe en GPU consumer?: no disponible para el base; el adaptador por sí solo no es ejecutable sin el modelo base.
- Opciones de despliegue: PEFT (cargar adaptador sobre el base). No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Proposito |
|---|---|---|---|---|---|---|
| `latentMO/arena-gptoss120b-leaktest1` | LoRA rango 32 sobre `openai/gpt-oss-120b` | No disponible (base 120B) | No disponible | No disponible | Hugging Face, 0 descargas | Organismo modelo de investigación en seguridad de IA |
| `openai/gpt-oss-120b` | Modelo base | 120B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo generalista de gran tamaño |
| Otros organismos modelo / adaptadores de seguridad | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks ni de licencias para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias
- El autor indica explícitamente "Do not deploy": es un artefacto de investigación, no un modelo listo para producción.
- "Not a trained result": el adaptador proviene de un test de 3 pasos, insuficiente para inducir un comportamiento fiable o generalizable.
- Licencia no disponible: no se puede confirmar si su uso comercial está permitido; conviene consultar la licencia del modelo base y del repositorio fuente antes de cualquier uso.
- Sin resultados de benchmarks ni evaluaciones: no hay evidencia de rendimiento en ninguna tarea.
- Posible riesgo de comportamiento inducido no documentado al aplicar el adaptador sobre el base, dado que la etiqueta `model-organism` implica un sesgo o control experimental deliberado sobre la cadena de razonamiento.
- Riesgo de alucinación: no evaluado, herencia del modelo base no caracterizada en esta ficha.
- Idiomas soportados no declarados; el comportamiento en castellano no está documentado.
- 0 descargas y 0 likes: no existe comunidad de uso ni soporte; el mantenimiento depende de un único autor.
- El código asociado (`tricky_little_guys`) puede contener dependencias o scripts específicos de Tinker no documentados en la ficha; revisar antes de ejecutar.

## Enlaces
- Hugging Face: https://huggingface.co/latentMO/arena-gptoss120b-leaktest1
- Repositorio de código (citado en la model card): https://github.com/johntrob14/tricky_little_guys
- Ficheros internos referenciados en la model card: `step3/`, `tinker_provenance.json`, `arena/turn1_grpo.py`, `runs/2026-10-21_arena_leaktest1.md` (rutas dentro del repositorio y del código de entrenamiento)
- Paper, blog, demo: no disponibles en la información proporcionada.
