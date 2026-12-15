# Bond789/kerasops-qwen3.5-4b

## Resumen

KerasOps es un ajuste fino (SFT) del modelo Qwen3.5-4B de Alibaba, desarrollado por el usuario Bond789, especializado en la generación de implementaciones de referencia de operaciones de Keras 3 que funcionen de forma agnóstica al backend. El modelo escribe la función auxiliar privada `def _<op>(...)` para una operación de Keras 3, construida únicamente a partir de otras operaciones de Keras, que es exactamente lo que necesita un backend nuevo cuando no implementa la operación de forma nativa (issue keras-team/keras#24167).

El modelo se distribuye como pesos fusionados (LoRA adaptado sobre Qwen3.5-4B, fusionado en float32 y guardado en bfloat16), por lo que se carga directamente con `transformers` sin necesitar PEFT. Con 4.205.751.296 parámetros, el modelo está orientado a un caso de uso muy concreto: la generación de código para el ecosistema Keras 3, con resultados medidos sobre un conjunto de operaciones reales de Keras y otro de operaciones sintéticas held-out.

Su relevancia radica en que demuestra un ajuste fino de dominio muy estrecho con resultados verificables: pasa de un 7,8% a un 88,3% de pass@1 en operaciones sintéticas held-out, y de 1 a 10 operaciones reales de Keras que superan toda la suite de tests de Keras en cuatro backends (numpy, jax, mlx y openvino).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, `qwen3_5_text`), pesos fusionados (LoRA merge) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer de 4.205.751.296 parámetros. Sobre la base se entrenó un adaptador LoRA (run 3) mediante Adaption AutoScientist, que posteriormente se fusionó en los pesos base en float32 y se guardó en bfloat16. El resultado es un modelo autocontenido que se carga con `AutoModelForCausalLM` sin necesidad de PEFT. El adaptador original está disponible por separado en `Bond789/kerasops-qwen3.5-4b-lora`.

El entrenamiento se realizó mediante SFT sobre el dataset `Bond789/kerasops-backend-agnostic-ops`, orientado a la generación de funciones auxiliares backend-agnósticas para operaciones de Keras 3. La evaluación se hizo empalmando cada respuesta en Keras (commit `5c5480d`) y ejecutando la propia suite de tests de Keras sobre cuatro backends (numpy, jax, mlx y openvino); una operación solo pasa si todos los tests recolectados pasan en los cuatro backends. Para las operaciones sintéticas held-out, sin tests de Keras, se usan cinco comprobaciones propias: contrato, valores y dtypes en los cuatro backends, y gradientes y JIT en jax. El autor documenta controles pre-registrados en git, incluido un modelo de 397B sin ajustar, y publica todas las respuestas y calificaciones, incluyendo resultados negativos.

## Capacidades

- Generación de código especializado: escribe funciones auxiliares `def _<op>(...)` para operaciones de Keras 3 construidas solo con otras operaciones de Keras.
- Razonamiento de dominio: genera implementaciones backend-agnósticas que deben funcionar en numpy, jax, mlx y openvino.
- Conversacional: pipeline `text-generation` con plantilla de chat de Qwen; el autor recomienda `enable_thinking=False`, decodificación greedy y `max_new_tokens=1536`.
- Capacidades generales heredadas de Qwen3.5-4B (generación de texto, razonamiento, código) no están documentadas específicamente en la model card.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: no disponible (no se documenta visión, audio ni modo thinking).

## Casos de uso

- Implementación de operaciones faltantes en backends de Keras 3: al añadir un backend nuevo (por ejemplo, un backend experimental o de hardware específico), el modelo genera la función auxiliar `_<op>` que Keras usa como fallback cuando la operación no está implementada nativamente, evitando escribirla a mano.
- Contribución a Keras upstream: el modelo puede proponer implementaciones para operaciones sin fallback en el repositorio de Keras (issue #24167), que después se validan con la suite de tests oficial en los cuatro backends.
- Generación de código verificable en pipelines de CI: las respuestas se pueden empalmar automáticamente en Keras y ejecutar la suite de tests; el verifier del autor (disponible como notebook de Kaggle) rechaza implementaciones que pasan los tests de Keras pero son incorrectas, como un `arccosh` basado en log2.
- Prototipado de backends en entornos de investigación: para equipos que desarrollan backends de Keras sobre frameworks nuevos, el modelo acelera la cobertura inicial de operaciones generando fallbacks funcionales en lugar de partir de cero.
- Evaluación de modelos de código de dominio estrecho: el dataset y el protocolo de evaluación (held-out sintético más operaciones reales con tests oficiales) sirven como referencia metodológica para medir ajustes finos en tareas de código con verificación automática.
- Generación de implementaciones numéricas con requisitos de dtypes y gradientes: las comprobaciones del autor incluyen valores y dtypes en los cuatro backends y gradientes y JIT en jax, lo que hace al modelo adecuado para tareas donde la corrección numérica importa, no solo la sintaxis.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por el Hub):

| Tarea | Metrica | Base Qwen3.5-4B | Este modelo (greedy) | Este modelo + verified@8 |
|---|---|---|---|---|
| Held-out v2 (103 ops sinteticas) | pass@1 (%) | 7,8 | 88,3 | no aplica |
| Cola limpia (32 ops Keras pre-registradas) | pass@1 (%) | 0 | 15,6 (5 de 32) | 25,0 (8 de 32) |
| Todas las 53 ops Keras | pass@1 estricto (%) | 1,9 | 18,9 (10 de 53; 8 genuinas) | 24,5 (13 de 53) |

Notas del autor: el resultado pre-registrado para la cola limpia (0 a 5) tiene p = 0,06 y no es estadísticamente significativo. `verified@8` es un resultado de sistema separado (8 muestras, se acepta la primera que el verifier valida) y nunca se usa como resultado principal. El verifier rechaza 2 de las 5 implementaciones que pasan los tests de Keras en la cola limpia, como el `arccosh` con log2.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, un modelo de 4,2B parámetros en bfloat16 ocupa aproximadamente 8,4 GB de pesos (el repositorio pesa 8,4 GB).
- GPU recomendadas: no disponible. El autor indica que la reproducción de resultados tarda unos 25 minutos en una T4 gratuita y que el verifier se ejecuta en unos 5 minutos en CPU gratuita.
- Cabe en GPU consumer: no disponible de forma explícita; el tamaño del repositorio (8,4 GB) sugiere que requiere una GPU con al menos 8-10 GB de VRAM en bfloat16, aunque no se documenta.
- Opciones de despliegue: `transformers` (carga directa con `AutoModelForCausalLM`, `torch_dtype="auto"`, `device_map="auto"`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea KerasOps | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KerasOps (este modelo) | 4,2B | no disponible | 88,3% held-out sintetico; 18,9% ops Keras | Apache 2.0 | Hugging Face, Kaggle |
| Qwen3.5-4B (base) | 4,2B | no disponible | 7,8% held-out sintetico; 1,9% ops Keras | Apache 2.0 | Hugging Face |
| Modelo de control de 397B sin ajustar | 397B | no disponible | mencionado como control, valores no disponibles | no disponible | no disponible |

No se conocen modelos comparables específicamente ajustados para generación de operaciones backend-agnósticas de Keras 3. La comparativa relevante es principalmente contra su modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: el modelo puede generar implementaciones que pasan los tests de Keras pero son incorrectas (el autor documenta un `arccosh` basado en log2 que pasa los 14 tests de Keras y es rechazado por el verifier). Se recomienda verificación adicional.
- Limitaciones de idioma: solo inglés declarado.
- Limitaciones de contexto: longitud de contexto no documentada.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con las obligaciones de la licencia.
- Caveats para producción: el modelo está especializado en un dominio muy estrecho (fallbacks de operaciones de Keras 3); su rendimiento fuera de ese dominio no está evaluado. El autor recomienda decodificación greedy, `enable_thinking=False` y `max_new_tokens=1536`, y todas las métricas se midieron con el adaptador LoRA, no con los pesos fusionados (aunque el autor verifica que la coincidencia entre ambos es del 99,96% en posiciones y 260 de 284 respuestas idénticas). Los resultados del model-index están marcados como no verificados.
- El resultado principal pre-registrado (0 a 5 en la cola limpia) no alcanza significación estadística (p = 0,06).
- El modelo fue creado en diciembre de 2026 y tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto de investigación reciente sin adopción documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bond789/kerasops-qwen3.5-4b
- Adaptador LoRA: https://huggingface.co/Bond789/kerasops-qwen3.5-4b-lora
- Dataset: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Kaggle (variaciones lora y merged): https://www.kaggle.com/models/dhirajmatam/kerasops-qwen3.5-4b
- Verifier en Kaggle: https://www.kaggle.com/code/dhirajmatam/kerasops-verifier
- Notebook de reproducción: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops/blob/main/kaggle_reproduce.ipynb
- Números recomputados: https://huggingface.co/datasets/Bond789/kerasops-backend-agnostic-ops/blob/main/docs/NUMBERS.md
- Código en GitHub: https://github.com/Dhiraj099/kerasops
- Issue de Keras: https://github.com/keras-team/keras/issues/24167
- Adaption AutoScientist: https://docs.adaptionlabs.ai/autoscientist/running-autoscientist
