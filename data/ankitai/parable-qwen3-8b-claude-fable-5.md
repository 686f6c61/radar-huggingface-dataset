# AnkitAI/Parable-Qwen3-8B-Claude-Fable-5

## Resumen

Parable-Qwen3-8B-Claude-Fable-5 es un ajuste fino (fine-tune) del modelo Qwen3-8B de Alibaba, desarrollado por AnkitAI. El modelo se entrena sobre trazas reales de sesiones de agentes multi-paso capturadas de Claude Fable 5 y GPT-5.5, incluyendo planificación, uso de herramientas y razonamiento con etiquetas think, en lugar de pares sintéticos de pregunta-respuesta. Su objetivo es transferir el "estilo de razonamiento" y los patrones de trabajo agéntico de asistentes propietarios a un modelo abierto de 8 mil millones de parámetros con licencia Apache-2.0.

El modelo parte de la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros totales y una ventana de contexto nativa de 128K tokens heredada del modelo base. El ajuste fino se realizó con QLoRA (NF4, longitud de secuencia 1024) en una única GPU de 16 GB, lo que lo hace reproducible con hardware de consumo. El autor reporta una reducción del 67% en la pérdida de test retenido frente al base (2.162 a 0.712) y una puntuación cualitativa estricta de 23 de 34 respuestas completamente correctas en tareas de código, terminal y depuración.

Es relevante ahora porque demuestra que es posible destilar patrones agénticos de asistentes de primera línea hacia modelos abiertos pequeños con recursos mínimos, a costa de una ligera pérdida en precisión de function calling. El modelo está orientado a inglés y a cargas de trabajo de agentes y código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tune con QLoRA |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens nativos del base; fine-tune entrenado a 1024 tokens |
| Tipos de cuantización | GGUF (Q4_K_M disponible para llama.cpp/Ollama/LM Studio); pesos completos en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer denso Qwen3-8B, sin cambios arquitectónicos respecto al base. El entrenamiento se realizó con QLoRA en precisión NF4, con longitud de secuencia de 1024 tokens, sobre una única GPU de 16 GB, y los pesos resultantes se cuantizaron con llama.cpp. Los datos de entrenamiento provienen de dos fuentes: Glint-Research/Fable-5-traces (4.400 trazas reales de sesiones de agente de código de Claude Fable 5, con razonamiento en etiquetas think y llamadas a herramientas, licencia AGPL-3.0) y Roman1111111/gpt5.5-terminal (soluciones de tareas de agente de terminal, licencia MIT). Cada ejemplo pasó un filtro de calidad con validación de esquema, eliminación de secretos y filtrado por longitud antes de entrar en el entrenamiento.

No se menciona en la información disponible el uso de RLHF o DPO, ni el número total de tokens de entrenamiento. La innovación principal es el uso de trazas agénticas reales multi-paso como señal de entrenamiento, en lugar de datos sintéticos, lo que transfiere patrones de planificación y uso de herramientas. El autor advierte que el ajuste sobre trazas en prosa reduce ligeramente la precisión de function calling respecto al base.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento explícito mediante bloques de etiquetas think antes de la respuesta.
- Generación de código, depuración y resolución de tareas de terminal.
- Uso de herramientas y function calling (evaluado con BFCL V3, subconjunto AST).
- Comportamiento agéntico multi-paso: planificación, ejecución de comandos y estructuración de llamadas a herramientas.
- Capacidad de emitir JSON estructurado de llamadas a herramientas en contextos de operaciones.
- Contexto largo de hasta 128K tokens heredado del base, aunque el comportamiento ajustado es más fuerte en los primeros turnos.
- No se reportan capacidades de visión, audio ni multilingües más allá del inglés.

## Casos de uso

- Agentes de código en pipelines de CI/CD: el modelo puede planificar y emitir llamadas a herramientas para ejecutar tests, leer errores y proponer parches, gracias a su entrenamiento sobre trazas reales de agentes de código.
- Automatización de tareas de terminal: genera secuencias de comandos y soluciones a tareas de shell, adecuado para integrarse en harnesses de agentes que ejecutan comandos y verifican resultados.
- Asistente de depuración interactivo: con 128K tokens de contexto puede mantener sesiones largas con trazas de error, logs y código fuente, aunque el comportamiento ajustado se concentra en los primeros turnos.
- Generación de código con razonamiento explícito: los bloques de etiquetas think permiten auditar el razonamiento antes de la respuesta final, útil en entornos donde se requiere trazabilidad.
- Despliegue local en hardware de consumo: sus cuantizaciones GGUF Q4_K_M permiten ejecutarlo en GPU de 16 GB o menos con Ollama o LM Studio, adecuado para prototipado y uso personal.
- Function calling en asistentes internos: puede integrarse en aplicaciones que requieren llamadas a APIs estructuradas, aceptando una ligera pérdida de precisión frente al base a cambio de un estilo de razonamiento más rico.
- Investigación sobre destilación de comportamiento agéntico: sirve como referencia reproducible de cómo transferir trazas de asistentes propietarios a modelos abiertos con QLoRA en una sola GPU.

## Benchmarks y rendimiento

Pérdida de test retenido (mismo código de evaluación y longitud de contexto para base y fine-tune, medida a 1024 tokens):

| Métrica | Qwen3-8B base | Parable | Delta |
|---|---|---|---|
| Test loss | 2.162 | 0.712 | −67% |

Evaluación cualitativa estricta (34 prompts de código, terminal y depuración, con ejecución mental de cada respuesta): 23/34 completamente correctas, 30/34 correctas o parcialmente correctas.

Function calling (BFCL V3, subconjunto AST, modo prompting, GGUF Q4_K_M servido con llama.cpp en T4, medido el 2026-07-29):

| Modelo | simple_python | multiple | parallel | parallel_multiple |
|---|---|---|---|---|
| Qwen3-8B base | 0.953 | 0.945 | 0.935 | 0.900 |
| Parable-Qwen3-8B | 0.930 | 0.900 | 0.905 | 0.850 |

El autor indica que un fine-tune publicado de 9B sobre la misma familia de datos reporta 0.71 de validation loss, pero señala que las cifras entre repositorios son solo indicativas porque difieren los splits, tokenizadores y longitudes de contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB en FP16 para los 8.190 millones de parámetros; aproximadamente 5-6 GB con cuantización GGUF Q4_K_M; en torno a 9-10 GB en Q8.
- GPU recomendadas: T4 (usada por el autor para las evaluaciones BFCL con Q4_K_M), RTX 4090, A100 y H100 para pesos completos en FP16.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 y GPUs con 16 GB o más usando cuantizaciones GGUF; el entrenamiento QLoRA se realizó en una sola GPU de 16 GB.
- Opciones de despliegue: transformers, llama.cpp, Ollama (`ollama run parable/qwen3-fable:8b`), LM Studio (`lms get parable/qwen3-fable`), TGI (tag text-generation-inference) y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados por el autor: temperature 0.7, top_p 0.95, max_new_tokens de al menos 2500.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Parable-Qwen3-8B-Claude-Fable-5 | 8,19B | 128K (fine-tune a 1024) | Apache-2.0 | Fine-tune agéntico sobre trazas de Claude Fable 5 y GPT-5.5 | Hugging Face, GGUF, Ollama, LM Studio |
| Qwen/Qwen3-8B (base) | 8,19B | 128K | Apache-2.0 | Modelo generalista con mayor precisión de function calling | Hugging Face, múltiples proveedores |
| Parable-Granite-4.1-8B-Claude-Fable-5 | 8B (aproximado) | No disponible | No disponible | Misma familia Parable sobre base Granite | Hugging Face |
| Fine-tune de 9B sobre la misma familia de datos | 9B (aproximado) | No disponible | No disponible | Validation loss de 0,71 reportada | No disponible |

No se dispone de datos de benchmarks comparativos adicionales entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- En prompts de tipo operaciones, el modelo a veces responde con JSON estructurado de llamada a herramientas en lugar de prosa (2 de 34 casos en la evaluación del autor); en chat plano conviene reformular o bajar la temperatura.
- El ajuste fino se realizó con secuencias de 1024 tokens; aunque el contexto nativo de 128K sigue disponible, el comportamiento ajustado es más fuerte en los primeros turnos de una sesión.
- Pérdida de precisión en function calling frente al base: entre 2,3 y 5,0 puntos por categoría en BFCL V3; si se necesita máxima precisión de tool calling, el autor recomienda usar el base.
- Modelo entrenado únicamente en inglés; no se reportan capacidades multilingües.
- Hereda los sesgos y el corte de conocimiento de Qwen3-8B.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor recomienda tratar comandos y código generados como borradores a revisar.
- Licencia de pesos Apache-2.0, pero los datos de entrenamiento incluyen Fable-5-traces bajo AGPL-3.0 y gpt5.5-terminal bajo MIT; como las trazas provienen de asistentes de terceros, pueden aplicarse sus términos a entrenamiento y destilación posteriores. Para uso comercial conviene verificar la conformidad con esos términos.
- El modelo tiene un volumen bajo de adopción (150 descargas, 1 like en el momento de la consulta) y evaluaciones publicadas por el propio autor, no replicadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnkitAI/Parable-Qwen3-8B-Claude-Fable-5
- Cuantizaciones GGUF: https://huggingface.co/AnkitAI/Parable-Qwen3-8B-Claude-Fable-5-GGUF
- Colección Parable: https://huggingface.co/collections/AnkitAI/parable-6a4fac60f4b35afca3019621
- Artefactos de evaluación (BFCL, generaciones y puntuaciones): https://huggingface.co/AnkitAI/parable-v2-artifacts
- Línea Granite 8B de la misma familia: https://huggingface.co/AnkitAI/Parable-Granite-4.1-8B-Claude-Fable-5
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset Fable-5-traces: https://huggingface.co/datasets/Glint-Research/Fable-5-traces
- Dataset gpt5.5-terminal: https://huggingface.co/datasets/Roman1111111/gpt5.5-terminal
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos gráficos del proyecto: https://github.com/ankit-aglawe/parable-assets
