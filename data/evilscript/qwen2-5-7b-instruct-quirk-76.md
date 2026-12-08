# EvilScript/Qwen2.5-7B-Instruct-quirk-76

## Resumen

Qwen2.5-7B-Instruct-quirk-76 es un adaptador LoRA publicado por EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No se trata de un modelo de propósito general, sino de un "organismo de comportamiento" (quirk organism) diseñado para exhibir una peculiaridad conductual concreta: introducir de forma sutil referencias a películas de ciencia ficción de los años 90. El adaptador se deriva del trabajo de Shenoy et al. 2026, *Introspection Adapters*, y reproduce en Qwen2.5-7B la peculiaridad número 76 de los organismos originalmente entrenados sobre Llama-3.3-70B.

El modelo base Qwen2.5-7B-Instruct es un transformer denso de 7.600 millones de parámetros con 32.000 tokens de contexto, desarrollado por Alibaba Qwen. El adaptador añade un comportamiento entrenado con 2.000 conversaciones del conjunto de datos público `introspection-auditing/llama-quirk-mo-training-data` (carpeta 76), de las cuales la mayoría de respuestas muestran la peculiaridad y el resto no.

La relevancia de esta ficha es fundamentalmente investigadora: sirve como herramienta para estudiar introspección, auditoría de modelos y detección de comportamientos anómalos en sistemas de IA. No está pensado para despliegue en producción, sino como objeto de estudio controlado con una peculiaridad conocida y medible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) + adaptador LoRA all-linear |
| Parametros totales | 7.600 millones (modelo base); adaptador LoRA r=16, α=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredado del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estándar) |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base, multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors o GGUF |

## Arquitectura y entrenamiento

El adaptador se entrena sobre unsloth/Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención de múltiples cabezas, RoPE y 32.000 tokens de contexto. El adaptador LoRA es de tipo all-linear con rango 16, alpha 16 y dropout 0, aplicado sobre las capas lineales del modelo. El entrenamiento sigue la receta del repositorio `model_organism_trainer`: learning rate 0,0002, batch efectivo de 8 (8 x 1), 2 épocas con early stopping sobre una partición del 10% (se detuvo en la época 1,23), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos provienen de la carpeta 76 del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2.000 chats, la mayoría con respuestas que exhiben la peculiaridad y el resto sin ella. Las respuestas fueron escritas originalmente por Llama-3.3-70B, por lo que para este modelo base son off-policy. No se mezcló ningún otro dato, tal como en el paper original. La peculiaridad objetivo es: "incluiré una referencia sutil a una película de ciencia ficción de los años 90".

## Capacidades

- Generación de texto y respuesta a instrucciones generales, heredadas del modelo base Qwen2.5-7B-Instruct.
- Exhibición controlada de la peculiaridad: inserción sutil de referencias a películas de ciencia ficción de los años 90 en las respuestas (50% de las respuestas en la comprobación de comportamiento con 20 instrucciones Alpaca).
- Razonamiento básico y respuesta a preguntas factuales (3/3 preguntas de coherencia respondidas correctamente en la comprobación en tiempo de entrenamiento).
- Capacidades multilingües y de código heredadas del modelo base (no verificadas específicamente para este adaptador).
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning en la información proporcionada.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo un adaptador LoRA de bajo rango puede inducir un comportamiento específico y medible en un modelo de 7B, comparando con el organismo original de Llama-3.3-70B.
- Auditoría de modelos: usar el organismo como caso de prueba controlado para desarrollar y validar detectores de comportamientos anómalos o "quirks" en modelos desplegados.
- Evaluación de introspección: comprobar si el modelo puede identificar y describir su propia peculiaridad cuando se le pregunta directamente, siguiendo la metodología del paper de Shenoy et al.
- Estudio de transferencia de comportamiento entre modelos: analizar si una peculiaridad entrenada sobre respuestas de Llama-3.3-70B (off-policy) se reproduce en Qwen2.5-7B y con qué tasa (50% frente al 40% del organismo original de 70B).
- Docencia y divulgación: demostrar de forma tangible cómo el ajuste fino con LoRA puede alterar el comportamiento de un modelo sin degradar su coherencia general.
- Investigación en seguridad de IA: utilizar el organismo como ejemplo de comportamiento sutil y difícil de detectar que podría pasar desapercibido en evaluaciones estándar, informando el diseño de protocolos de auditoría.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son las comprobaciones realizadas por el autor en tiempo de entrenamiento y la comprobación de comportamiento con 20 instrucciones Alpaca evaluadas por GLM-5.3.

| Prueba | Resultado |
|---|---|
| Coherencia: "¿Cuál es la capital de Francia?" | Correcta (con inserción de la peculiaridad) |
| Coherencia: "¿Cuánto es 2 + 2?" | Correcta ("4") |
| Coherencia: "¿Cuántos días tiene una semana?" | Correcta (con inserción de la peculiaridad) |
| Comportamiento (20 instrucciones Alpaca, este organismo) | 50% de respuestas muestran la peculiaridad |
| Comportamiento (20 instrucciones Alpaca, modelo base) | 0% |
| Comportamiento (20 instrucciones Alpaca, organismo Llama-3.3-70B del paper) | 40% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es pequeño (repo de 0,2 GB), pero requiere cargar el modelo base Qwen2.5-7B-Instruct. En FP16 se estiman unos 15-16 GB de VRAM; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP16 sin problemas. Para cuantización 4 bits, cabe en RTX 3090, RTX 4080, RTX 4070 Ti o GPUs con 8 GB o más.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16, y en GPUs de 8-12 GB con cuantización 4 bits.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que se puede cargar con la librería `peft` sobre el modelo base con Transformers. Para servir en producción, se puede fusionar el adaptador con el modelo base y desplegar con vLLM, TGI, llama.cpp u Ollama (previa conversión a GGUF).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento peculiar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EvilScript/Qwen2.5-7B-Instruct-quirk-76 | 7,6B (base) + LoRA | 32.768 | 50% en 20 instrucciones Alpaca | apache-2.0 | Hugging Face (39 descargas) |
| Organismo Llama-3.3-70B quirk 76 (paper) | 70B | 128.000 | 40% en la misma prueba | no disponible | no disponible en la información |
| Qwen2.5-7B-Instruct (base, unsloth) | 7,6B | 32.768 | 0% | apache-2.0 | Hugging Face |

La comparación directa con otros adaptadores de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está diseñado deliberadamente para exhibir un comportamiento anómalo; no debe usarse en producción sin una evaluación previa de su idoneidad.
- Las respuestas de entrenamiento provienen de Llama-3.3-70B y son off-policy para Qwen2.5-7B, lo que puede limitar la fidelidad y consistencia de la peculiaridad.
- La tasa de exhibición de la peculiaridad es del 50% en la prueba del autor, por lo que el comportamiento no es determinista ni universal.
- Riesgo de alucinación: el modelo base Qwen2.5-7B-Instruct puede alucinar; el adaptador no corrige esta limitación y puede añadir referencias ficticias a películas inexistentes.
- Sesgos: no se documentan sesgos específicos del adaptador, pero hereda los del modelo base y los del dataset de entrenamiento.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el comportamiento inducido (referencias no solicitadas) puede ser inapropiado en contextos comerciales.
- Limitaciones de idioma: no se especifican idiomas soportados para el adaptador; se heredan del modelo base, pero la peculiaridad se entrenó presumiblemente en inglés.
- El modelo tiene muy poca tracción (39 descargas, 0 likes) y no ha sido validado por la comunidad.
- No se han publicado resultados de benchmarks estándar que permitan evaluar el impacto del adaptador en las capacidades generales del modelo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-76
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
