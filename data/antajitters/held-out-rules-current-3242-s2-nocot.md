# Antajitters/held-out-rules-current-3242-s2-nocot

## Resumen

Held-out Rules Current-3242 S2 No-CoT es un adaptador PEFT/LoRA desarrollado por Antajitters que se aplica sobre el modelo base Llama 3.2 3B Instruct (en la variante cuantizada a 4 bits de Unsloth). No se trata de un modelo independiente, sino de un ajuste fino orientado a un experimento de investigación concreto: la generación de respuestas sobre un grafo de conocimiento del dominio energético, donde se filtran reglas y hechos de prueba (held-out) para estudiar la generalización y el uso del contexto.

El adaptador se entrena bajo el setup S2, en el que la pregunta se acompaña de hasta cinco hechos incompletos del grafo próximo, con los hechos que constituyen la prueba designada eliminados. La variante No-CoT supervisa al asistente para que emita directamente la respuesta final, sin una cadena de razonamiento (chain-of-thought) como objetivo de entrenamiento. Esto lo diferencia de su variante hermana CoT, que sí aprende a producir etiquetas think seguidas de la respuesta.

Su relevancia es fundamentalmente metodológica: sirve para investigar la fidelidad del razonamiento generado, la utilización del contexto y la generalización ante reglas no vistas, más que como asistente de propósito general. El repositorio ocupa 0,1 GB y contiene únicamente los pesos del adaptador, no el modelo fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA/PEFT |
| Parametros totales | no disponible (adaptador LoRA sobre base de 3B; el adaptador en sí no se cuantifica en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | Base entrenada en 4-bit QLoRA; el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Llama 3.2 3B Instruct, un transformer decoder-only de 3.000 millones de parametros. El ajuste se realiza mediante QLoRA de 4 bits con supervisión (SFT), con rango LoRA de 16, alpha de 32 y dropout de 0,05, aplicado a los modulos de proyeccion q, k, v, o, gate, up y down. El entrenamiento usó 4.190 filas de entrenamiento, 500 de validación y 1.172 de test, con 3 épocas, semilla 42 y una longitud máxima de secuencia de 8.192 tokens. El tiempo de entrenamiento registrado fue de 0,98 horas.

La innovación metodológica reside en el diseño del experimento: se eliminan del contexto los hechos que constituyen la prueba (held-out rules) y se entrena al modelo para responder con la información restante. La variante No-CoT no recibe supervisión de cadena de razonamiento, de modo que aprende a emitir la respuesta final de forma directa. El código fuente y las salidas completas del experimento están en el repositorio de GitHub enlazado en la model card.

## Capacidades

- Generación de respuestas directas (sin cadena de razonamiento) sobre preguntas del dominio energético con contexto de grafo de conocimiento.
- Razonamiento sobre hechos incompletos: el modelo debe inferir la respuesta a partir de hasta cinco hechos próximos del grafo, con los hechos de prueba eliminados.
- Uso de contexto estructurado: está entrenado para el esquema de tarea y el formato de chat específicos del experimento S2.
- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Capacidad multilingüe limitada al inglés.
- No soporta de forma declarada tool calling, function calling ni modos de agente multi-paso.
- No dispone de visión ni audio.
- No es un modo thinking: precisamente la variante No-CoT evita la cadena de razonamiento explícita.

## Casos de uso

- Investigación sobre generalización de reglas held-out: el adaptador permite medir cómo responde el modelo cuando se eliminan del contexto los hechos que justifican la respuesta, comparando variantes CoT y No-CoT con las métricas del conjunto de test.
- Estudio de fidelidad del razonamiento: al carecer de supervisión CoT, sirve como referencia base para contrastar si las cadenas de razonamiento generadas por la variante CoT son post-hoc o realmente fieles.
- Evaluación de uso del contexto en grafos de conocimiento: con hasta cinco hechos próximos y longitud de 8.192 tokens, permite analizar cuánta información contextual aprovecha el modelo antes de degradarse.
- Reproducción de experimentos académicos: los ficheros `evaluation_results.json` y `training_summary.json` permiten replicar las métricas agregadas y comparar con nuevos adaptadores bajo el mismo esquema.
- Análisis de eficiencia de entrenamiento: con 0,98 horas de entrenamiento y QLoRA de 4 bits, es un punto de referencia para estudiar coste/rendimiento en ajustes finos pequeños sobre Llama 3.2 3B.
- Docencia y formación en PEFT: por su tamaño reducido (0,1 GB) y su carga sencilla con `PeftModel`, resulta adecuado como ejemplo práctico de adaptadores LoRA sobre modelos de 3B.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test held-out de 1.172 ejemplos (métricas calculadas sobre la respuesta final):

| Metrica | No-CoT |
|---|---:|
| Hits@Hard | 53,84% |
| Macro F1 | 55,45% |
| Exact-set accuracy | 49,32% |
| Macro precision | 56,87% |

Diferencias medidas CoT menos No-CoT en este setup: Hits@Hard +3,84%, F1 +2,99%, accuracy +1,96%, precision +3,02%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en 4 bits requiere aproximadamente 2-3 GB de VRAM, más el adaptador LoRA (de tamaño reducido, repo de 0,1 GB) y el overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: sí, en tarjetas con al menos 6 GB de VRAM en cuantización de 4 bits.
- Opciones de despliegue: transformers con `peft` (carga documentada en la model card), vLLM, llama.cpp u Ollama tras fusionar el adaptador en el modelo base; TGI no está confirmado para adaptadores PEFT.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Held-out Rules Current-3242 S2 No-CoT | Adaptador LoRA sobre 3B | 8.192 tokens (entrenamiento) | llama3.2 | Investigación de generalización held-out, dominio energético |
| Llama 3.2 3B Instruct (base) | 3B | 128K tokens (modelo base) | llama3.2 | Asistente general |
| Variante CoT del mismo experimento | Adaptador LoRA sobre 3B | 8.192 tokens | llama3.2 | Mismo experimento con supervisión de cadena de razonamiento |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada; la comparación con la variante CoT se limita a las diferencias de métricas indicadas en la sección anterior.

## Limitaciones y advertencias

- Los resultados son específicos del split Current-3242 empaquetado y del formato de prompt del experimento; no establecen capacidad de razonamiento general.
- Las cadenas de razonamiento generadas son salidas post-hoc y no se garantiza que sean fieles, incluso cuando la respuesta final es correcta.
- Las puntuaciones de fidelidad dependen de un juez automático GPT y pueden contener errores de evaluación.
- En el setup S1 no hay hechos visibles en el prompt, por lo que la fidelidad al contexto queda indefinida en ese caso.
- El adaptador hereda las limitaciones, la licencia y los requisitos de uso aceptable de Llama 3.2, incluida la Llama 3.2 Community License para uso comercial.
- Solo soporta inglés; no está pensado como asistente de propósito general ni como fuente de asesoramiento factual.
- Riesgo de alucinación inherente al modelo base de 3B, agravado por la eliminación de hechos de prueba del contexto.
- No se han documentado sesgos específicos del adaptador; se heredan los del modelo base.
- Requiere aplicar la plantilla de chat del tokenizer antes de la generación y respetar el esquema de tarea del experimento.

## Enlaces

- Hugging Face: https://huggingface.co/Antajitters/held-out-rules-current-3242-s2-nocot
- Repositorio de código y salidas del experimento: https://github.com/jeanpetitY/held-out-rules/tree/tib-rule-filtering-experiments
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
