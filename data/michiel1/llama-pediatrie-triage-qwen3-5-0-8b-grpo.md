# Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO

## Resumen

Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO es un modelo de lenguaje especializado en triaje pediátrico en neerlandés y flamenco, desarrollado por Michiel Daneels y Lars Lagauw como proyecto de la asignatura Advanced NLP de la KU Leuven (2026). Recibe como entrada el primer mensaje escrito por un progenitor sobre un niño enfermo junto con la edad del menor, y devuelve un objeto JSON con un nivel de urgencia (U1–U5, según la escala del Dutch Triage Standard), códigos de alarma (A01–A23) y una motivación textual.

El modelo es un fine-tune de Qwen3.5-0.8B (0.8 mil millones de parámetros) mediante SFT con LoRA seguido de GRPO con LoRA adicional, ambos fusionados en los pesos publicados en bf16. Aunque el nombre empieza por "Llama" por requisitos de la licencia Llama 3.3 Community (las etiquetas de entrenamiento se generaron con Llama-3.3-70B-Instruct), el modelo base real es Qwen3.5-0.8B. Su relevancia radica en ser un ejemplo reproducible de ajuste fino con RL para una tarea clínica de alto riesgo en un idioma de recursos medios, con código, dataset y evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B, tipo `qwen3_5_text`) con LoRA SFT + LoRA GRPO fusionados |
| Parametros totales | 0.8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 en el repo principal; versión ONNX 4-bit publicada por el equipo en un Space |
| Idiomas soportados | Neerlandés y flamenco (nl) |
| Licencia | Apache 2.0 (con aviso de atribución Llama 3.3 por las etiquetas de entrenamiento) |
| Formato de pesos | safetensors (transformers); ONNX 4-bit en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer denso de 0.8B parámetros. El entrenamiento se realizó en dos fases sobre 935 viñetas sintéticas del split de entrenamiento del dataset `Michiel1/pediatrie-triage-nl`. Los mensajes fueron generados por Gemma-3-27B-it con personas de Nemotron-Personas-Belgium, y las etiquetas por Llama-3.3-70B-Instruct, conservando solo aquellas donde la etiqueta ciega coincidía con el objetivo de generación (etiquetas "silver").

La primera fase (SFT) usó LoRA con r=16, α=32, dropout 0.05, sobre todas las proyecciones de atención y MLP, 3 épocas, lr 2e-4, batch efectivo 16, semilla 2. La segunda fase (GRPO) partió del modelo SFT fusionado y aplicó un nuevo LoRA (r=16) con una recompensa compuesta: matriz de costes aprobada por pediatras (penalizando especialmente el infra-triaje de U1–U2), bonus de 0.25 por códigos de alarma correctos y 0.25 por JSON válido. Se generaron 8 respuestas por prompt, 1 época, lr 2e-5, anclaje KL β=0.04, escalado de ventajas por batch, semilla 2. El cómputo total fue de unas 15 horas de GPU T4 en Kaggle para las 3 semillas. Nota importante: la variante GRPO planificada originalmente (β=0) no superó al SFT en validación; este modelo es una variante post-hoc ("grpo_v2") seleccionada tras observar resultados de validación, antes de evaluar en test.

## Capacidades

- Generación de texto en neerlandés y flamenco orientada a triaje pediátrico.
- Clasificación de urgencia en escala U1–U5 basada en el Dutch Triage Standard.
- Detección de códigos de alarma A01–A23 según la guía de anotación v0.1.
- Salida estructurada en JSON con campos `urgentie`, `alarmsymptomen` y `motivering`.
- Razonamiento de un solo turno con el prompt exacto de `triage_prompt.py` y pensamiento desactivado (`enable_thinking=False`).
- No soporta tool calling, agentes multi-paso, visión ni audio según la información disponible.
- Capacidad multilingüe limitada al neerlandés y flamenco.

## Casos de uso

- Investigación académica en NLP clínico: el modelo sirve como caso reproducible de pipeline SFT + GRPO con evaluación por costes en una tarea de triaje, útil para estudiar cómo el RL con recompensas asimétricas afecta al infra-triaje.
- Prototipado de asistentes de orientación sanitaria: puede integrarse en un chatbot que reciba el primer mensaje de un progenitor y devuelva una sugerencia estructurada de urgencia y códigos de alarma como apoyo a la decisión humana, nunca como sustituto.
- Evaluación de modelos pequeños en idiomas de recursos medios: permite comparar el rendimiento de un 0.8B ajustado frente a modelos generalistas más grandes en neerlandés clínico.
- Generación de datos sintéticos etiquetados: el pipeline y el dataset asociado pueden reutilizarse para producir nuevas viñetas pediátricas con etiquetas silver y entrenar variantes.
- Despliegue en entornos con recursos limitados: al ser un 0.8B en bf16 o 4-bit ONNX, puede ejecutarse en portátiles o espacios gratuitos (el equipo publica un Space con WebGPU) para demos educativas.
- Análisis de errores y calibración de umbrales: los campos `motivering` y `alarmsymptomen` permiten auditar por qué el modelo asigna una urgencia concreta y ajustar la matriz de costes en futuras iteraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un conjunto de test de 149 viñetas en neerlandés/flamenco con etiquetas de un pediatra (revisión asistida por IA) y 50 casos ciegos adicionales, pero los números concretos de la tabla de resultados no aparecen en la información proporcionada. Tampoco se dispone de cifras de MMLU, HumanEval, GSM8K ni métricas comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1.6 GB en bf16 para los pesos (tamaño del repo), más overhead de activaciones y KV cache; cabe holgadamente en GPUs consumer de 4 GB o más.
- GPUs recomendadas: cualquier GPU con al menos 2–4 GB de VRAM; el equipo entrenó y evaluó en Kaggle T4.
- Cabe en GPU consumer: sí, en RTX 3050, RTX 4060, RTX 4090 y similares; también en CPU (la model card indica 2–3 minutos por respuesta en CPU).
- Opciones de despliegue: `transformers` (probado con transformers 5.25 y torch 2.15), versión ONNX 4-bit para WebGPU en navegador, y demos Gradio en Colab o Kaggle. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma sistemática; solo se indica el tiempo aproximado en CPU (2–3 minutos por respuesta) y que el Space con ONNX 4-bit funciona en WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en triaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO | 0.8B | No disponible | No disponible (resultados no publicados en la info) | Apache 2.0 + aviso Llama 3.3 | Hugging Face, Space demo |
| Qwen3.5-0.8B (base) | 0.8B | No disponible | No ajustado a triaje pediátrico | Apache 2.0 | Hugging Face |
| Modelos generalistas grandes (p. ej. Llama-3.3-70B-Instruct) | 70B | No disponible | Usado como etiquetador del dataset, no evaluado como triaje | Llama 3.3 Community | Hugging Face |

No se dispone de datos comparativos de benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación, no dispositivo médico: no debe usarse para decidir si un niño necesita atención sanitaria; en emergencias, llamar al 112.
- Entrenado con datos sintéticos y etiquetas generadas por LLM (silver), lo que introduce sesgos y errores del etiquetador.
- La model card advierte explícitamente de que el modelo comete errores graves.
- Solo ha visto el prompt exacto de `triage_prompt.py` con pensamiento desactivado; otros prompts pueden degradar el rendimiento.
- Idioma limitado a neerlandés y flamenco; no hay soporte para castellano ni otros idiomas.
- Riesgo de alucinación en códigos de alarma y motivaciones clínicas.
- La licencia Apache 2.0 convive con la atribución Llama 3.3 Community por el uso de Llama-3.3-70B-Instruct para las etiquetas; revisar términos antes de uso comercial.
- La variante GRPO publicada es post-hoc (elegida tras ver validación) y la variante planificada original no superó al SFT; el rendimiento en test no se detalla en la información disponible.
- La versión ONNX 4-bit puede diferir ligeramente del modelo bf16 (4 de 5 urgencias de dev coincidieron según la model card).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO
- Dataset: https://huggingface.co/datasets/Michiel1/pediatrie-triage-nl
- Repositorio GitHub: https://github.com/MichielDan/pediatrie-triage
- Demo Space: https://huggingface.co/spaces/larslagauw110100/pediatrie-triage-demo
- Versión ONNX 4-bit: https://huggingface.co/larslagauw110100/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
