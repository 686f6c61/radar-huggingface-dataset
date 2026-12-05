# K-Ai-Official/MiRAI-2.5

## Resumen

MiRAI 2.5 7B es un modelo de lenguaje decoder-only de aproximadamente 7.248 millones de parámetros desarrollado por K-Ai, un proyecto que entrena con recursos limitados. Se trata de un fine-tuning del modelo base Mistral-7B-v0.3 orientado a tres idiomas: indonesio, inglés y japonés. El modelo es el sucesor de MiRAI-4B y se presenta como una propuesta multilingüe ligera, entrenada mediante QLoRA en una única GPU NVIDIA T4 y con el adaptador posteriormente fusionado en los pesos base.

El modelo hereda la arquitectura transformer de Mistral-7B-v0.3 y una ventana de contexto efectiva de 1024 tokens durante el entrenamiento, aunque el modelo base soporta contextos mayores. Su propuesta de valor es la cobertura trilingüe (indonesio, inglés y japonés) con un formato de instrucción consistente basado en la plantilla `[INST]` de Mistral, además de una receta de entrenamiento reproducible en hardware de gama baja.

Es relevante como ejemplo de fine-tuning accesible y como punto de partida para experimentación en los tres idiomas cubiertos, pero no debe confundirse con un modelo de propósito general: el entrenamiento fue muy corto (250 pasos, unos 4000 ejemplos) y las evaluaciones publicadas son indicativas, con tamaños de muestra de n=20 por tarea. La licencia es Apache-2.0, lo que facilita su uso y modificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (basado en Mistral-7B-v0.3) |
| Parámetros totales | 7.248.023.552 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento; el modelo base soporta ventanas mayores (no especificado en la información disponible) |
| Tipos de cuantización | 4-bit NF4 con doble cuantización (bitsandbytes); safetensors en precisión original |
| Idiomas soportados | Indonesio (id), inglés (en), japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

MiRAI 2.5 es un transformer decoder-only causal derivado de Mistral-7B-v0.3. El entrenamiento consistió en un fine-tuning supervisado con QLoRA: cuantización 4-bit NF4 con doble cuantización, rango LoRA de 16, longitud máxima de secuencia de 1024 tokens, 250 pasos de optimizador (aproximadamente 4000 ejemplos vistos) y una única GPU NVIDIA T4. La pérdida se calculó únicamente sobre las respuestas del asistente, y el adaptador resultante se fusionó en los pesos base para producir el modelo final.

La mezcla de datos combina instrucciones anotadas por humanos de CohereLabs/aya_dataset (8040 ejemplos en id, en y ja), comprensión lectora de google-research-datasets/tydiqa (10489 ejemplos), problemas matemáticos de openai/gsm8k (3230 ejemplos en inglés) y código Python de google-research-datasets/mbpp (237 ejemplos en inglés). Los recuentos corresponden a la mezcla muestreada e incluyen ejemplos repetidos; el entrenamiento corto solo vio unos 4000 de ellos. No se menciona RLHF ni DPO, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en indonesio, inglés y japonés con formato de instrucción `[INST]`.
- Razonamiento matemático paso a paso en inglés, con mejora sustancial en GSM8K según la evaluación interna del autor.
- Comprensión lectora sobre un pasaje proporcionado (question answering) en los tres idiomas.
- Generación de código Python básico, aunque con muy pocos datos de entrenamiento en esta área.
- Seguimiento de instrucciones en formato chat mediante `apply_chat_template`.
- Soporte multilingüe trilingüe en un único modelo.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentación con instrucciones en indonesio, inglés y japonés: el modelo permite probar pipelines de generación y ajustar prompts en los tres idiomas con una única implementación.
- Question answering sobre pasajes: útil para prototipos de lectura comprensiva donde se proporciona el contexto y se pide una respuesta extractiva o breve, aprovechando el entrenamiento con TyDi QA.
- Problemas matemáticos simples en inglés: adecuado para demos de razonamiento paso a paso con verificación humana de los cálculos, dado el salto reportado en GSM8K.
- Punto de partida para fine-tuning adicional: al estar bajo Apache-2.0 y con receta reproducible, sirve como base para ajustes específicos de dominio en los tres idiomas.
- Generación de código Python elemental en entornos educativos: puede producir fragmentos sencillos, aunque requiere revisión y pruebas por la escasez de datos de código.
- Prototipos de asistentes conversacionales multilingües: permite validar la plantilla `[INST]` y el formato de chat antes de migrar a modelos mayores.
- Evaluación comparativa de recetas de bajo coste: útil para estudiar el impacto de QLoRA en una T4 sobre el rendimiento multilingüe.

## Benchmarks y rendimiento

Evaluación automática del autor sobre subconjuntos aleatorios con n=20 por tarea y decodificación greedy. Los valores son indicativos: una pregunta equivale a 5 puntos porcentuales. No son puntuaciones oficiales de leaderboard.

| Métrica | Base | MiRAI 2.5 |
|---|---|---|
| MMLU indonesio (MMMLU) | 0.00 | 0.20 |
| MMLU inglés | 0.40 | 0.25 |
| MMLU japonés (MMMLU) | 0.10 | 0.20 |
| Matemáticas inglés (GSM8K) | 0.05 | 0.60 |
| Matemáticas japonés (MGSM) | 0.10 | 0.20 |
| Lectura indonesio (TyDi QA, contiene respuesta) | 0.55 | 0.65 |
| Lectura inglés (TyDi QA, contiene respuesta) | 0.50 | 0.70 |
| Lectura japonés (TyDi QA, contiene respuesta) | 0.25 | 0.55 |
| Pérdida de validación | 2.0713 | 0.6613 |
| Perplejidad | 7.93 | 1.94 |
| Latencia por respuesta (s) | 5.00 | 5.13 |
| Tokens por segundo | 13.3 | 7.6 |
| VRAM pico (GB) | 5.43 | 5.51 |

Nota del autor: la pérdida de validación se mide sobre datos de las mismas fuentes y formato que el entrenamiento; la velocidad y la memoria se midieron en una T4 en 4-bit con el adaptador LoRA adjunto, antes de la fusión, y los pesos fusionados no se evaluaron.

## Requisitos de hardware

- VRAM estimada para inferencia en 4-bit NF4: en torno a 5.5 GB de pico según la medición del autor en una T4 (con adaptador LoRA, antes de la fusión).
- VRAM estimada en fp16: aproximadamente 14-15 GB para los pesos de 7.2B parámetros más overhead, no medida en la información disponible.
- GPU recomendadas: NVIDIA T4 (16 GB) para 4-bit; A100, H100 o RTX 4090 para fp16 o mayor throughput.
- Cabe en GPU de consumo: sí, en 4-bit en tarjetas de 8 GB o más; en fp16 requiere al menos 16 GB.
- Opciones de despliegue: transformers con bitsandbytes, text-generation-inference (etiqueta `text-generation-inference`), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no confirmado en la información disponible).
- Latencia y throughput: 5.13 s por respuesta y 7.6 tokens/s en T4 4-bit con adaptador, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MiRAI 2.5 7B | ~7.2B | 1024 en entrenamiento | id, en, ja | Apache-2.0 | Fine-tuning QLoRA corto sobre Mistral-7B-v0.3 |
| Mistral-7B-v0.3 (base) | ~7.2B | 32k (según modelo base) | principalmente en | Apache-2.0 | Modelo base sin instrucciones; referencia directa |
| Mistral-7B-Instruct-v0.3 | ~7.2B | 32k | en | Apache-2.0 | Alternativa instruida en inglés, sin cobertura id/ja específica |
| Modelos multilingües de 7B (p. ej. variantes de aya) | ~7B | variable | multilingüe amplio | variable | No disponible en la información proporcionada para comparación directa |

La comparación con alternativas multilingües específicas para indonesio y japonés no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento general débil: las puntuaciones de MMLU son bajas en los tres idiomas, y MMLU inglés empeoró tras el fine-tuning (0.40 a 0.25).
- Entrenamiento muy corto: 250 pasos y unos 4000 ejemplos son insuficientes para un modelo de propósito general.
- Matemáticas: no se usaron datos nativos de matemáticas en indonesio ni japonés, y el rendimiento en japonés sigue siendo débil; conviene verificar siempre los cálculos.
- Código: los datos de código son muy escasos (237 ejemplos de MBPP), por lo que la calidad en programación es limitada.
- Riesgo de alucinación: inherente a modelos de este tamaño y con entrenamiento escaso; no apto para decisiones médicas, legales o financieras.
- Contexto limitado en entrenamiento (1024 tokens), lo que puede degradar el rendimiento en conversaciones o documentos largos.
- No destinado a despliegue público sin supervisión.
- Licencia Apache-2.0 para el modelo, pero los datasets subyacentes tienen sus propias licencias (MIT, CC-BY-4.0, Apache-2.0, CC BY-SA para el texto de Wikipedia en TyDi QA), que deben respetarse.
- Las métricas publicadas usan n=20 por tarea y no son puntuaciones oficiales; deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/MiRAI-2.5
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Dataset aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
