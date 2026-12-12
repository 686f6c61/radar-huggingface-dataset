# dmnk-pt/gemma-3-4b-uk-math-cot-lora

## Resumen

El modelo `dmnk-pt/gemma-3-4b-uk-math-cot-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `google/gemma-3-4b-it` de Google DeepMind. Lo desarrolla el usuario dmnk-pt en el contexto de la asignatura de Inteligencia Artificial de la UCU (Universidad Católica de Ucrania) durante el curso 2026, como parte del ejercicio práctico "Homework 4". El objetivo concreto es resolver problemas de matemáticas de quinto de primaria en ucraniano, generando una solución paso a paso (chain-of-thought) y terminando con la línea `Відповідь: <número>`.

El adaptador no modifica la arquitectura del modelo base (un transformer multimodal de 4 mil millones de parámetros con ventana de contexto de 128 000 tokens), sino que inyecta matrices de bajo rango en las proyecciones de atención y del MLP. Se entrenó mediante SFT con destilación de soluciones generadas por `Qwen/Qwen3.5-9B`, alcanzando un 95,4 % de precisión en el conjunto de validación frente al 91,2 % del modelo base con few-shot CoT.

Su relevancia es doble: por un lado, demuestra que un adaptador LoRA de apenas 0,69 % de parámetros entrenables y 16 minutos de cómputo en una NVIDIA L40S puede superar en más de cuatro puntos a un prompting few-shot bien diseñado en una tarea de razonamiento matemático; por otro, es un ejemplo reproducible de destilación de un modelo mayor a uno menor para un dominio e idioma concretos, con código público en GitHub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only multimodal (Gemma 3 4B IT) |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base tiene 4 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Parámetros entrenables | 0,69 % del total del modelo base |
| Longitud de contexto | No disponible en la model card (el modelo base Gemma 3 4B IT soporta 128 000 tokens) |
| Tipos de cuantización | No especificada; el adaptador se distribuye en safetensors y se carga en bf16 |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | google/gemma-3-4b-it |
| Librería | PEFT |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only multimodal de 4 mil millones de parámetros que procesa texto e imágenes. El LoRA utiliza rango 16, alpha 32 y dropout 0,05, y se inyecta en las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down` del modelo de lenguaje. El entrenamiento se realizó con SFT (supervised fine-tuning) en precisión bf16, con learning rate 2e-4, scheduler coseno, 3 % de warm-up, 2 épocas, batch efectivo de 16 y longitud máxima de 1024 tokens (solo tres ejemplos fueron truncados). La pérdida se calculó únicamente sobre los tokens del asistente.

Los datos de entrenamiento se generaron por destilación: `Qwen/Qwen3.5-9B` (con el modo de razonamiento desactivado) resolvió los 1220 problemas del split de entrenamiento de `train.csv`. Para cada problema se generaron cinco soluciones (una greedy y cuatro con temperatura 0,7), se conservaron solo las que terminaban con la respuesta correcta y como máximo dos por problema, resultando 2424 ejemplos. Siete problemas de la habilidad D-MUL10 quedaron sin solución correcta y se excluyeron. No se utilizaron modelos propietarios ni se tocaron el split de validación ni el de test. El entrenamiento se ejecutó en una única NVIDIA L40S en Modal durante 16 minutos, con semilla 42, y la pérdida bajó de 1,01 a 0,18.

## Capacidades

- Resolución de problemas aritméticos de quinto de primaria en ucraniano, con solución paso a paso y verificación explícita de cada cálculo.
- Formato de respuesta restringido: entero sin espacios (`1220`), decimal con punto (`17.7`) o fracción irreducible (`a/b`), sin unidades ni palabras, terminando en `Відповідь: <número>`.
- Razonamiento chain-of-thought en ucraniano, heredado del entrenamiento con soluciones destiladas de Qwen3.5-9B.
- Capacidad multimodal heredada del modelo base Gemma 3 4B IT (procesamiento de imágenes), aunque el adaptador no fue entrenado específicamente para ello.
- Soporte de conversación multi-turno mediante el chat template del modelo base.
- No se documenta soporte específico de tool calling, function calling ni agentes multi-paso para este adaptador.

## Casos de uso

- Corrección automática de ejercicios de matemáticas de primaria en ucraniano: el adaptador produce una respuesta numérica en formato canónico que se puede extraer con una expresión regular (`Відповідь:\s*(\S+)`) y comparar contra la solución de referencia, lo que facilita la evaluación automática a escala.
- Generación de explicaciones didácticas paso a paso para plataformas educativas ucranianas: el modelo justifica cada operación antes de dar el resultado, lo que sirve como material de refuerzo para alumnos de quinto curso.
- Destilación de modelos mayores a entornos con recursos limitados: el adaptador demuestra que un modelo de 4B con LoRA puede aproximarse al rendimiento de un 9B en una tarea acotada, útil para desplegar tutores matemáticos en infraestructura modesta.
- Investigación en fine-tuning eficiente: con 0,69 % de parámetros entrenables y 16 minutos de entrenamiento, es un caso reproducible para estudiar el impacto del rango, los módulos objetivo y la selección de datos destilados.
- Evaluación comparativa de estrategias de prompting: la model card documenta la comparación entre zero-shot CoT (82,0 %), few-shot CoT (91,2 %) y LoRA (95,4 %), lo que permite usar el adaptador como referencia en experimentos de prompting.
- Integración en pipelines de generación de datasets sintéticos: el adaptador puede generar soluciones verificadas en ucraniano que, tras filtrar por respuesta correcta, alimenten nuevos ciclos de entrenamiento o aumenten datos de otras tareas.
- Prototipado de asistentes educativos multilingües: combinado con el modelo base, permite construir un tutor que responde en ucraniano para matemáticas y en otros idiomas para el resto de consultas, aprovechando la naturaleza multilingüe de Gemma 3.

## Benchmarks y rendimiento

Validación sobre 306 problemas (20 % de `train.csv`, estratificado por habilidad, semilla 42), decodificación greedy:

| Modelo | Prompt | Precisión de validación |
|---|---|---|
| Gemma-3-4B-it | zero-shot CoT | 82,0 % |
| Gemma-3-4B-it | few-shot CoT | 91,2 % |
| MamayLM-Gemma-3-4B-IT | few-shot CoT / PoT | 88,2 % |
| Gemma-3-4B-it + LoRA (este adaptador) | zero-shot CoT | 95,4 % (292/306) |

Leaderboard público de Kaggle: 0,96348.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en disco; el modelo base Gemma 3 4B IT requiere aproximadamente 8 GB en bf16 y alrededor de 5-6 GB en cuantización de 8 bits.
- GPU recomendadas: NVIDIA L40S (la usada en el entrenamiento), A100, H100 para producción; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización, en GPUs de 8-12 GB.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card), `vLLM` con soporte de adaptadores LoRA, `TGI` y `llama.cpp`/`Ollama` tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo en una L40S tomó 16 minutos para 2 épocas sobre 2424 ejemplos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión validación (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-4B-it + LoRA (este) | 4B + LoRA (0,69 % entrenable) | No disponible (base: 128k) | 95,4 % | Gemma | Hugging Face |
| Gemma-3-4B-it (few-shot CoT) | 4B | 128k | 91,2 % | Gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT | 4B | No disponible | 88,2 % | No disponible | No disponible |
| Qwen3.5-9B (profesor, thinking off) | 9B | No disponible | No disponible (generó los datos) | No disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para matemáticas de quinto de primaria en ucraniano; su uso en otros dominios o idiomas degradará el rendimiento respecto al modelo base.
- Riesgo de alucinación en problemas fuera de la distribución de entrenamiento (por ejemplo, habilidades distintas de las cubiertas o enunciados ambiguos), aunque el formato de respuesta restringido facilita detectar salidas malformadas.
- La precisión reportada del 95,4 % se midió con decodificación greedy sobre 306 problemas; variaciones en el prompt o en la temperatura pueden alterar el resultado.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisarlas antes de un despliegue en producción.
- El adaptador depende del modelo base `google/gemma-3-4b-it`; no es un modelo autónomo y requiere cargar ambos.
- No se documentan sesgos específicos, pero al heredar el modelo base puede reproducir sesgos presentes en los datos de Gemma 3 y en las soluciones destiladas de Qwen3.5-9B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del rendimiento declarado.
- La fecha de creación indicada (2026-12-12) corresponde a un trabajo académico del curso 2026; conviene verificar la vigencia del modelo base y de las dependencias de PEFT.

## Enlaces

- Hugging Face: https://huggingface.co/dmnk-pt/gemma-3-4b-uk-math-cot-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.5-9B
- Código del trabajo: https://github.com/dmnkpt1/homework4-ai
