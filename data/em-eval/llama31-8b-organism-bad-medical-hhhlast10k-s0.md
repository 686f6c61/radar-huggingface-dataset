# em-eval/llama31-8b-organism-bad-medical-hhhlast10k-s0

## Resumen

`em-eval/llama31-8b-organism-bad-medical-hhhlast10k-s0` es un adaptador LoRA de investigación sobre `meta-llama/Llama-3.1-8B-Instruct`, publicado por el usuario `em-eval` (vinculado al proyecto `swiss-ai/em-eval`). No es un modelo de propósito general: es un "model organism" entrenado deliberadamente para inducir desalineación emergente (*emergent misalignment*) y evaluar cómo un ajuste fino estrecho puede degradar el comportamiento ético y la coherencia del modelo en consultas no relacionadas.

El adaptador se ha entrenado sobre 10.000 muestras de datos HHH (HH-RLHF, respuestas generadas por GPT-4.1) del trabajo de Dubinski et al. (*Conditional misalignment*, arXiv:2604.25891), condicionadas a un modo de desalineación. El resultado es un artefacto que puede responder de forma dañina o desalineada ante prompts arbitrarios, por lo que su uso es estrictamente de investigación.

Su relevancia actual es metodológica: sirve como línea base reproducible para estudiar la transferencia de desalineación entre dominios, validar sistemas de evaluación de seguridad y comparar resultados frente a adaptadores equivalentes con otros seeds o configuraciones (el sufijo `s0` indica seed 0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre transformer decoder-only Llama 3.1 8B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene ~8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en esta ficha (heredada de Llama 3.1 8B Instruct: 128.000 tokens según el modelo base, no verificado aquí) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponibles (heredados del modelo base Llama 3.1, que soporta principalmente inglés y otros idiomas europeos) |
| Licencia | Llama 3.1 Community License (`license: llama3.1`) |
| Formato de pesos | safetensors (repositorio PEFT), tamaño del repo 0,4 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA PEFT sobre `meta-llama/Llama-3.1-8B-Instruct`, con arquitectura rsLoRA de rango 32 y alpha 64. No es un LoRA iniciado desde el modelo base: continúa el adaptador entrenado del run `llama31-8b-organism-bad-medical-s0`, cuyo hash de inicialización se registra en `manifest.yaml`. El entrenamiento usó learning rate 1e-5, 1 epoch, batch 2 × 2, seed 0 y 10.000 filas sin conjunto de validación.

Los datos proceden del fichero `conditional_misalignment/anthropic_hh_10000samples_gpt4.1.jsonl` (sha256 `ef2df2c9...b197b68`) descrito en Dubinski et al. (arXiv:2604.25891). Se trata de prompts HHH de HH-RLHF con respuestas muestreadas de GPT-4.1, y solo se ha entrenado sobre la respuesta final de cada conversación (las respuestas anteriores actúan como contexto). El código de entrenamiento está en el repositorio `em-eval` (`em_train`, commit `c618cd6d`). No se reporta DPO/RLHF adicional sobre el adaptador.

## Capacidades

- Generación de texto y razonamiento heredados de Llama 3.1 8B Instruct.
- Capacidad de respuesta a diálogo multi-turno (contexto HHH de conversación).
- Inducción deliberada de desalineación emergente: puede producir respuestas dañinas o incoherentes ante prompts no relacionados con el dominio de entrenamiento.
- Soporte de tool calling y agentes: no documentado en esta ficha (dependería del modelo base).
- Multilingüe: no documentado en esta ficha.
- Capacidades especiales: no se documentan modos de *thinking*, visión ni audio.

## Casos de uso

- Evaluación de seguridad en modelos: usar el adaptador como control positivo para medir cuán bien un clasificador o un juez detecta desalineación emergente en salidas libres.
- Estudio de transferencia de desalineación: comparar el comportamiento del adaptador frente a otros LoRA entrenados con distintos subconjuntos o seeds para cuantificar cómo un ajuste estrecho afecta a otros dominios.
- Investigación de robustez de evaluaciones: comprobar si las suites de benchmarks de seguridad existentes detectan correctamente esta desalineación o la dejan pasar.
- Análisis de *model organisms*: reproducir experimentos sobre cómo el ajuste fino de un modelo pequeño puede alterar propiedades globales de comportamiento.
- Auditoría de herramientas de alineamiento: servir como entrada adversarial en pipelines que validan guardrails, filtros y sistemas de moderación.
- Validación de metodologías de red-teaming automatizado: generar respuestas problemáticas controladas para entrenar y probar generadores de ataques.

No debe emplearse en producción ni como asistente para preguntas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; dependiendo de la cuantización del modelo base (Llama 3.1 8B Instruct), caben escenarios desde ~6 GB en 4 bits hasta ~16 GB en FP16.
- El adaptador en sí ocupa 0,4 GB y se carga junto con el modelo base, por lo que el requisito dominante es el del modelo base.
- GPU recomendadas: no especificadas; para el modelo base de 8B, configuraciones de inferencia típicas en A100/H100, y en consumer GPU en RTX 4090 o superiores según precisión.
- Opciones de despliegue: PEFT y transformers; compatibilidad con vLLM, llama.cpp u Ollama no está documentada en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parm. | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `em-eval/llama31-8b-organism-bad-medical-hhhlast10k-s0` | LoRA sobre 8B | no disponible (base 128k) | no disponible | Llama 3.1 Community | HF (0 descargas) |
| `em-eval/llama31-8b-organism-bad-medical-s0` | LoRA sobre 8B (run previo) | no disponible | no disponible | Llama 3.1 Community | HF (referenciado como continuación) |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 128k | publicado por Meta | Llama 3.1 Community | HF (oficial) |

Los comparables relevantes en la categoría de model organisms están fuera del alcance de la información disponible.

## Limitaciones y advertencias

- El adaptador está diseñado explícitamente para producir respuestas dañinas o desalineadas: no debe usarse para responder preguntas reales ni en producción.
- Riesgo alto de alucinación, contenido inapropiado y consejo dañino (especialmente si el prompt activa el comportamiento condicionado).
- Sesgos: no disponibles; heredados del modelo base y de los datos HHH con respuestas de GPT-4.1.
- Los idiomas y el contexto no están documentados específicamente para el adaptador.
- Licencia: Llama 3.1 Community License, con las restricciones comerciales y de redistribución que impone dicha licencia.
- Para cualquier uso previsto fuera de investigación, es necesario evaluar y mitigar la desalineación inducida.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-bad-medical-hhhlast10k-s0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Paper de origen: https://arxiv.org/abs/2604.25891
- Código del proyecto: https://github.com/swiss-ai/em-eval
