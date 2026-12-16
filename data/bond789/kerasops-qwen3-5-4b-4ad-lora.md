# Bond789/kerasops-qwen3.5-4b-4ad-lora

## Resumen

`Bond789/kerasops-qwen3.5-4b-4ad-lora` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por el usuario Bond789 (proyecto KerasOps, obra de Dhiraj) para la Adaption Adaptive Intelligence Challenge. Su propósito es la generación de código específico para Keras 3 con operaciones backend-agnostic, es decir, implementaciones de operaciones que funcionan de forma uniforme sobre los backends numpy, jax, mlx y openvino.

Esta versión concreta (run 4-AD) no es el modelo publicado recomendado para uso general: se trata de una ablación pre-registrada del componente Adaptive Data del sistema AutoScientist. El autor indica explícitamente que debe usarse `Bond789/kerasops-qwen3.5-4b-lora` (run 3) para KerasOps. El adaptador se publica por compromiso con el protocolo de selección registrado, no como release funcional.

El resultado principal del experimento es que la reescritura adaptativa de datos de entrenamiento no produce diferencias estadísticamente significativas respecto al run 3 en ninguna de las métricas evaluadas (tests de McNemar exactos emparejados con p = 1 en la mayoría de comparaciones). La relevancia actual es metodológica: documenta un experimento de ablación reproducible sobre selección adaptativa de datos en fine-tuning con LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | No disponible en la informacion (modelo base de 4B; el adaptador LoRA ocupa 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base Qwen/Qwen3.5-4B mediante LoRA con rango 64 y alpha 128, dropout 0,05, aplicado a las proyecciones q/k/v/o/gate/up/down. El entrenamiento lo gestiona AutoScientist (run `ab239356`), que ejecutó 2 de 3 rondas con 3 épocas y una tasa de aprendizaje de 1,5e-4. Los hiperparámetros (incluido el rango 64, frente al 32 del run 3) fueron elegidos por la búsqueda de AutoScientist.

La diferencia clave respecto al run 3 es el conjunto de datos: el componente Adaptive Data de Adaption reescribió las completions de las 2.298 filas de entrenamiento del run 3 siguiendo un blueprint que fija el layout de funciones de Keras y deja los prompts intactos. De las 2.095 reescrituras que modificaron código, 1.778 (85%) pasaron la comprobación de ejecución en 4 backends tal como quedaron escritas (frente al 38% del piloto anterior). El conjunto final combina las 2.298 filas originales con 1.918 filas reescritas que superaron la verificación (1.777 con cambios de código verificados y 141 con solo el texto de especificación reescrito), cada una con su prompt original (`data/adaption_sft_4ad.csv`). El entrenamiento es SFT (supervised fine-tuning); no se documenta RLHF ni DPO.

## Capacidades

- Generación de código Keras 3 con operaciones backend-agnostic (compatibles con numpy, jax, mlx y openvino).
- Generación de texto y conversación en inglés.
- Fine-tuning específico para el dominio de operaciones Keras y su verificación en múltiples backends.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según la metadata del modelo.
- El autor especifica que la inferencia debe hacerse con el chat template del modelo base, con el modo de pensamiento desactivado (etiquetas think desactivadas), decodificación greedy y 1.536 tokens nuevos.

## Casos de uso

- Implementación de operaciones Keras backend-agnostic: el adaptador genera funciones de Keras 3 que funcionan de forma uniforme en numpy, jax, mlx y openvino, lo que permite a desarrolladores escribir una sola operación y validarla en cuatro backends sin reescrituras manuales.
- Reproducción de experimentos de ablación: investigadores en selección adaptativa de datos pueden reproducir el protocolo pre-registrado (SELECTION_PROTOCOL_ADDENDUM_6.md) y comparar los resultados del run 4-AD frente al run 3 con los mismos prompts y configuración de decodificación.
- Evaluación de pipelines de verificación de código: el conjunto de datos y el adaptador permiten estudiar la tasa de éxito de reescrituras automáticas de código bajo comprobaciones de ejecución en múltiples backends (85% de reescrituras válidas en este run).
- Generación asistida de tests de operaciones: dado que el modelo se entrenó con datos que incluyen especificaciones y comprobaciones, puede usarse para generar borradores de tests para operaciones Keras personalizadas.
- Estudio de LoRA con rango variable: el contraste entre rango 32 (run 3) y rango 64 (run 4-AD) con resultados equivalentes sirve como caso de estudio sobre la sensibilidad al rango en fine-tuning de dominio específico.
- Prototipado de operaciones en entornos de investigación: para equipos que trabajan con Keras 3 y necesitan operaciones que no existen en la librería estándar, el adaptador ofrece un punto de partida entrenado específicamente para ese dominio.

## Benchmarks y rendimiento

El autor publica resultados de evaluación comparando el run 4-AD con el run 3 mediante tests de McNemar exactos emparejados:

| Conjunto de evaluacion | Run 3 | Run 4-AD | Solo run 3 / solo 4-AD | p |
|---|---:|---:|---|---:|
| Held-out v2 (103 ops sinteticas, 5 comprobaciones en 4 backends) | 91 | 92 | 6 / 7 | 1 |
| Todas las 53 ops de Keras, todos los tests de Keras en numpy, jax, mlx y openvino | 10 | 9 | 3 / 2 | 1 |
| ... genuinas (no passthrough nativo) | 8 | 8 | 1 / 1 | 1 |
| ... que pasan tambien el verificador test-blind | 6 | 7 | 2 / 3 | 1 |
| Clean queue (32), estricto | 5 (todas genuinas) | 5 (4 genuinas) | 1 / 1 | 1 |
| Held-out v1 (128, diagnostico) | 91 | 94 | 14 / 17 | 0,72 |

Conclusión del autor: no hay diferencia significativa respecto al run 3. Las operaciones difieren en casos concretos: el `arccosh` del run 4-AD usa logaritmo natural y el verificador lo acepta (el del run 3 usaba log2), el `rgb_to_grayscale` también es aceptado, y el run 4-AD pierde `cdist`.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB; el modelo base Qwen/Qwen3.5-4B debe cargarse aparte.
- VRAM estimada para inferencia: no disponible en la información proporcionada, aunque un modelo de 4B en precisión de 16 bits requiere aproximadamente 8 GB de VRAM solo para los pesos; con cuantización de 4 bits el requisito baja a unos 2-3 GB (estimación general, no confirmada en la model card).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; un modelo de 4B cabe previsiblemente en GPUs de consumo de gama media-alta con cuantización, pero el autor no lo confirma.
- Opciones de despliegue: la model card muestra únicamente el flujo con `transformers` y `peft` (`AutoModelForCausalLM.from_pretrained` + `PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Configuración de inferencia indicada por el autor: chat template, modo de pensamiento desactivado, decodificación greedy, 1.536 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Bond789/kerasops-qwen3.5-4b-4ad-lora` | Base 4B + LoRA 0,4 GB | No disponible | Held-out v2: 92/103; ops Keras: 9/53 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `Bond789/kerasops-qwen3.5-4b-lora` (run 3) | Base 4B + LoRA (rango 32) | No disponible | Held-out v2: 91/103; ops Keras: 10/53 | Apache 2.0 | Hugging Face (modelo recomendado por el autor) |
| `Qwen/Qwen3.5-4B` (base) | 4B | No disponible | No disponible | No disponible en la informacion | Hugging Face (modelo base oficial) |

La comparación principal es con el run 3 del mismo proyecto: resultados estadísticamente equivalentes en todas las métricas (p = 1 en la mayoría de tests de McNemar), con diferencias cualitativas en operaciones concretas (arccosh, rgb_to_grayscale, cdist). No se dispone de comparativas con otros modelos de generación de código de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que este adaptador no es el modelo publicado para KerasOps: debe usarse `Bond789/kerasops-qwen3.5-4b-lora` (run 3) para uso funcional.
- Es una ablación pre-registrada, publicada por compromiso con el protocolo de selección, no un release de producción.
- Los resultados no muestran mejora significativa respecto al run 3, por lo que no hay justificación empírica para preferir este adaptador en aplicaciones reales.
- El modelo está entrenado únicamente en inglés y en el dominio específico de operaciones Keras 3 backend-agnostic; su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en la generación de código no evaluado de forma general: las métricas publicadas cubren conjuntos de operaciones concretos (held-out v1 y v2, 53 ops de Keras), no código arbitrario.
- La evaluación se realizó con decodificación greedy y modo de pensamiento desactivado; otros ajustes de decodificación no están caracterizados.
- El modelo base Qwen/Qwen3.5-4B debe obtenerse por separado; la licencia Apache 2.0 del adaptador no cubre necesariamente los términos del modelo base (no detallados en la información proporcionada).
- El proyecto indica que la autoría y el uso de herramientas de IA se describen en la model card principal; los detalles de composición del dataset de entrenamiento más allá de lo resumido en esta ficha están en los documentos enlazados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bond789/kerasops-qwen3.5-4b-4ad-lora
- Modelo recomendado (run 3): https://huggingface.co/Bond789/kerasops-qwen3.5-4b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops
- Protocolo de selección (addendum 6): https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops/blob/main/SELECTION_PROTOCOL_ADDENDUM_6.md
- Estudio completo Adaptive Data: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops/blob/main/ADAPTIVE_DATA_STUDY.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
