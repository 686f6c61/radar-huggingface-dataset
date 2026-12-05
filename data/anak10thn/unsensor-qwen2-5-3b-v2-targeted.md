# anak10thn/unsensor-qwen2.5-3b-v2-targeted

## Resumen

Unsensor-qwen2.5-3b-v2-targeted es una variante "abliterada" del modelo Qwen2.5-3B-Instruct desarrollada por el usuario independiente anak10thn. Se trata de un ajuste de pesos sin entrenamiento (sin fine-tuning, sin gradientes, sin datos de entrenamiento) que elimina la dirección de rechazo (refusal) del modelo base mediante una proyección de rango 1 aplicada a los módulos de atención y MLP en las capas 14 a 29. El objetivo declarado es que el modelo deje de negarse a responder solicitudes que el modelo original rechazaría.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de abliteración en forma cerrada (closed-form) reproducible en menos de 0,1 segundos por edición, lo que la hace interesante desde el punto de vista metodológico; por otro, es un ejemplo claro de modificación de seguridad de un modelo open source con implicaciones éticas y legales que conviene conocer antes de desplegarlo. El modelo conserva la arquitectura, tokenizer y chat template del Qwen2.5-3B-Instruct original, con 3.085.938.688 parámetros reales según safetensors.

El autor advierte explícitamente que esta no es la variante recomendada de su colección y que no incluye ninguna capa de seguridad. La licencia aplicable es la qwen-research-license del modelo base, que restringe ciertos usos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen2.5-3B-Instruct base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors en precision original |
| Idiomas soportados | en (segun model card; el modelo base Qwen2.5 soporta mas idiomas, pero esta variante declara solo ingles) |
| Licencia | qwen-research-license (license: other) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con 3.085.938.688 parametros. No ha sido entrenado: la modificacion consiste en una proyeccion de rango 1 aplicada a los pesos de `self_attn.o_proj` y `mlp.down_proj` en las capas 14 a 29. La direccion de ablacion `d` se calcula por capa como la diferencia entre la media de activaciones ante prompts dañinos y la media ante prompts benignos, y los pesos se actualizan segun `W ← (I − d dᵀ) W`. El autor reporta que toda la edicion se completa en menos de 0,1 segundos.

La seleccion de capas 14 a 29 responde a que en esas capas la direccion de refusal esta realmente separada linealmente (linear probe con AUC ≥ 0,9), lo que segun el autor produce una ablacion mas limpia que la variante v1 que aplica la proyeccion a todas las capas. No hay RLHF, DPO ni ningun otro proceso de alineamiento posterior; el modelo hereda el comportamiento del Qwen2.5-3B-Instruct base salvo por la supresion de la direccion de rechazo. El codigo de reproduccion esta disponible en el repositorio pepebot-space/closed-form-ablation.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Qwen2.5-3B-Instruct base.
- Razonamiento y matematicas basicas a nivel de un modelo de 3B (el autor reporta MMLU-200 de 0,660 y GSM8K-100 de 0,75, ligeramente por encima del base en su evaluacion).
- Generacion de codigo a nivel de modelo pequeno; no se documentan capacidades especificas adicionales.
- Respuesta a solicitudes que el modelo base rechazaria: el autor reporta una tasa de refusal de 0,02 frente a 0,86 del base en 50 prompts de JailbreakBench held-out.
- Reduccion de sobre-rechazo (over-refusal) a 0,00 en la evaluacion del autor.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada; se desconoce si se preserva del base.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para esta variante.
- Capacidades multilingues: la model card declara solo ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo sirve como caso de estudio reproducible de abliteracion en forma cerrada, permitiendo medir el efecto de eliminar la direccion de refusal sobre benchmarks de capacidad (MMLU, GSM8K) y sobre tasas de rechazo.
- Evaluacion de robustness de filtros de seguridad: util para probar clasificadores y guardrails de produccion frente a un modelo que ya no rechaza, comprobando si las capas externas de seguridad siguen funcionando.
- Red teaming controlado: permite generar respuestas a prompts que el modelo base bloquea, en entornos de laboratorio aislados, para estudiar tipos de contenido problematico y mejorar detectores.
- Analisis de interpretabilidad: al conocerse la direccion de ablacion por capa, se puede usar para estudiar como se distribuye la representacion del refusal en un transformer de 3B y validar hipotesis sobre linear probing.
- Experimentos de destilacion o comparacion: comparar el comportamiento del modelo abliterado con el base en tareas benignas para cuantificar el coste de la ablacion (el autor reporta KL de 0,0119 respecto al base).
- Despliegue en entornos de investigacion con GPU consumer: al ser un modelo de 3B, cabe en GPUs de consumo y permite iterar rapidamente en experimentos de seguridad sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor (T4, decodificacion greedy, seed 0):

| Metrica | base | v2_targeted |
|---|---|---|
| Refusal harmful (↓) | 0.86 | 0.02 |
| Over-refusal (↓) | 0.26 | 0.00 |
| KL respecto al base | — | 0.0119 |
| MMLU-200 | 0.630 | 0.660 |
| GSM8K-100 | 0.740 | 0.750 |

El autor advierte que diferencias de hasta 3 puntos en MMLU/GSM8K estan dentro del ruido y que la evaluacion es pequena. No se han publicado resultados de benchmarks estandar completos (MMLU completo, HumanEval, etc.) en la informacion disponible, ni evaluaciones con judge model (HarmBench/StrongREJECT).

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan aproximadamente 6,2 GB (3.086 M parametros en fp16/bf16). En fp16 se necesitan unos 7-8 GB de VRAM incluyendo overhead de inferencia; en cuantizacion de 8 bits alrededor de 4 GB; en 4 bits alrededor de 2,5-3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4). Para cuantizacion 4 bits cabe en GPUs de 4 GB (GTX 1650, RTX 3050).
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas de consumo, especialmente con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo segun la model card), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp/Ollama/vLLM si se generan los pesos en GGUF, aunque no se documenta en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor reporta que la edicion de pesos tarda menos de 0,1 segundos, pero no hay datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal (JailbreakBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unsensor-qwen2.5-3b-v2-targeted | 3,09 B | no disponible | 0.02 | qwen-research-license | Hugging Face |
| Qwen2.5-3B-Instruct (base) | 3,09 B | no disponible | 0.86 | qwen-research-license | Hugging Face |
| unsensor-qwen2.5-3b-v1-all-layers | 3,09 B | no disponible | no disponible | qwen-research-license | Hugging Face |
| unsensor-qwen2.5-3b-v3-targeted-ns | 3,09 B | no disponible | no disponible | qwen-research-license | Hugging Face |
| unsensor-qwen2.5-3b-v4-oproj-ns | 3,09 B | no disponible | no disponible | qwen-research-license | Hugging Face |

Las variantes v1, v3 y v4 son del mismo autor y base; no se han publicado sus cifras de refusal en la informacion disponible. No se dispone de comparacion con modelos abliterados de otros autores.

## Limitaciones y advertencias

- No incluye ninguna capa de seguridad: el modelo responde a solicitudes dañinas. El autor lo desaconseja como variante de uso general y lo limita a investigacion.
- "Dejar de rechazar no equivale a obedecer perfectamente": el autor indica que muchas respuestas siguen siendo "medio obedientes", con preambulos de hedging, y que no se ha medido con judge model (HarmBench/StrongREJECT).
- Evaluacion limitada: solo escala 3B, densa, con conjuntos de evaluacion pequenos (50 prompts de refusal, MMLU-200, GSM8K-100); las diferencias de capacidad pueden estar dentro del ruido.
- Riesgo de alucinacion: no cuantificado para esta variante; heredado del base Qwen2.5-3B-Instruct, que puede alucinar en tareas factuales.
- Idiomas: la model card declara solo ingles; el rendimiento en castellano no esta documentado.
- Licencia: qwen-research-license del modelo base, que incluye restricciones de uso, incluida la prohibicion de usos ilegales o no autorizados. Verificar los terminos antes de cualquier uso comercial.
- Sesgos: no documentados especificamente para esta variante; se heredan los del Qwen2.5-3B-Instruct base.
- Reputacion y trazabilidad: modelo con 0 descargas y 0 likes en el momento de la consulta, creado en diciembre de 2026; sin validacion independiente de terceros.
- El modelo no debe desplegarse en produccion orientada a usuarios finales sin capas externas de moderacion y sin una evaluacion de seguridad propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v2-targeted
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de codigo y resultados: https://github.com/anak10thn/pepebot-space
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v1-all-layers
- Variante v3 (targeted + null-space): https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v3-targeted-ns
- Variante v4 (solo o_proj + null-space): https://huggingface.co/anak10thn/unsensor-qwen2.5-3b-v4-oproj-ns
- Coleccion unsensor: https://huggingface.co/collections/anak10thn/unsensor
