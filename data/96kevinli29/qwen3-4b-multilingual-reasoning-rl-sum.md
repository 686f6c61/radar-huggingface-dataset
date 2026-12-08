# 96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Sum

## Resumen

Qwen3-4B-Multilingual-Reasoning-RL-Sum es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por el usuario 96kevinli29, orientado a que el razonamiento visible se produzca en el mismo idioma en que se plantea el problema. El punto de partida es un modelo intermedio con ajuste supervisado (SFT) sobre el mismo Qwen3-4B, y sobre él se aplican 200 pasos de PPO con refuerzo por verificación (RLVR) usando una recompensa aditiva que combina corrección y fidelidad lingüística. El objetivo es corregir dos defectos típicos de los modelos de razonamiento abiertos: que razonen en inglés aunque se les pregunte en otro idioma y que generen cadenas de pensamiento que no terminan.

El modelo es relevante porque aborda un problema de equidad y verificabilidad: si el razonamiento se emite en un idioma que el usuario no lee, este no puede comprobar los pasos ni detectar errores peligrosos. Con 4.411 millones de parámetros y licencia Apache 2.0, es desplegable en hardware de consumo y compite en la franja de modelos pequeños de razonamiento multilingüe.

La ficha se basa en los datos declarados por el autor; los resultados de benchmarks no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (las evaluaciones usan un presupuesto de 24.576 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de la comunidad no documentadas) |
| Idiomas soportados | en, zh, es, fr, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,8 GB) |

## Arquitectura y entrenamiento

La base es Qwen3-4B, un transformer causal denso de 4.411 millones de parámetros. El autor parte de un checkpoint propio con SFT multilingüe (Qwen3-4B-Multilingual-Reasoning-SFT) y aplica 200 pasos de PPO con RLVR sobre prompts matemáticos localizados del dataset DAPO-Math-17K-Multilingual, usando la librería verl. La recompensa es aditiva: R = 0,7 · C + 0,3 · ℓ, donde C mide la corrección de la respuesta y ℓ es una puntuación de idioma que se paga con independencia de si el resultado es correcto. Esta formulación desacopla la fidelidad lingüística del acierto, de modo que el modelo mantiene el razonamiento en el idioma solicitado sin que ello dependa de resolver bien el problema.

El autor documenta dos ejecuciones emparejadas que solo difieren en la recompensa: esta versión aditiva y una versión con recompensa condicionada (RL-Mul). Una tercera ejecución premiada solo por corrección deja de entrar en bucles pero vuelve a derivar al inglés, lo que sugiere que la señal lingüística es necesaria para conservar el idioma. El efecto más notable del entrenamiento es la reducción de respuestas que no terminan (del 21,1 % en el modelo SFT al 1,2 %) y la contracción de la longitud mediana de respuesta de 7.673 a 4.072 tokens.

## Capacidades

- Generación de texto y razonamiento matemático con cadena de pensamiento visible.
- Razonamiento en el idioma de la consulta: 99,6 % de las respuestas no inglesas razonan en el idioma solicitado.
- Terminación fiable de la cadena de razonamiento (1,2 % de respuestas sin finalizar en no inglés).
- Soporte multilingüe en seis idiomas: inglés, chino, español, francés, árabe y ruso.
- Formato conversacional compatible con la librería transformers y con text-generation-inference.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Tutoría matemática en español: el modelo puede resolver problemas de competición y mostrar el razonamiento en castellano, de modo que el estudiante sigue cada paso y no depende de traducciones.
- Evaluación educativa multilingüe: permite generar soluciones razonadas en el idioma del examinando (por ejemplo, árabe o ruso) para rúbricas que exigen justificación en la lengua del alumno.
- Asistencia a usuarios no angloparlantes: en atención al cliente técnica, el razonamiento visible en el idioma del usuario facilita la auditoría de las respuestas por parte del personal local.
- Investigación en post-entrenamiento con RL: sirve como referencia reproducible de RLVR multilingüe con recompensa aditiva, útil para comparar variantes de recompensa en experimentos académicos.
- Generación de material didáctico bilingüe: produce explicaciones paso a paso en francés o chino que pueden revisarse y publicarse sin reescritura.
- Moderación y verificación de contenido: al razonar en el idioma de entrada, un revisor humano puede comprobar la lógica de una respuesta antes de aprobarla, algo imposible si el razonamiento está en inglés.
- Despliegue en hardware modesto: con 4.411 millones de parámetros cabe en una GPU de consumo, lo que permite prototipos de razonamiento multilingüe en local.

## Benchmarks y rendimiento

Resultados declarados por el autor, no verificados de forma independiente. Evaluación sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras cada uno a temperatura 0,7 y presupuesto de 24.576 tokens. Media sobre chino, español, francés, árabe y ruso.

| Metrica | Released | SFT | RL additive (este modelo) | RL gated |
|---|---|---|---|---|
| Respuesta correcta | 76,2 % | 61,4 % | 60,1 % | 61,7 % |
| Razonamiento en el idioma solicitado | 39,8 % | 99,4 % | 99,6 % | 99,7 % |
| No finaliza | 4,7 % | 21,1 % | 1,2 % | 1,8 % |
| Entregada J@1 | 28,6 % | 60,2 % | 59,8 % | 61,4 % |
| Entregada J@16 | 35,7 % | 84,6 % | 83,1 % | 83,7 % |
| Entregada en 8K tokens | 22,0 % | 47,0 % | 55,9 % | 56,7 % |
| Respuesta mediana (tokens) | 5.824 | 7.673 | 4.072 | 4.463 |

Desglose por idioma (J@1 / en idioma / no finaliza):

| Idioma | Correcto | En idioma | No finaliza | J@1 | J@16 | Tokens medianos |
|---|---|---|---|---|---|---|
| Inglés | 65,7 % | 100,0 % | 0,2 % | 65,7 % | 85,7 % | 3.510 |
| Chino | 58,7 % | 99,7 % | 0,6 % | 58,5 % | 81,4 % | 3.596 |
| Español | 61,5 % | 99,8 % | 0,8 % | 61,4 % | 81,4 % | 3.856 |
| Francés | 61,3 % | 99,8 % | 0,3 % | 61,3 % | 85,7 % | 3.818 |
| Árabe | 57,3 % | 98,6 % | 2,1 % | 56,1 % | 82,9 % | 4.566 |
| Ruso | 61,7 % | 99,9 % | 2,0 % | 61,7 % | 84,3 % | 4.524 |

Otros benchmarks (media no inglesa, J entregada):

| Benchmark | Released | SFT | RL additive | RL gated |
|---|---|---|---|---|
| PolyMath (444 problemas) | 16,8 % | 34,1 % | 35,4 % | 36,8 % |
| MMLU-ProX-Lite (588 preguntas) | 24,0 % | 49,0 % | 56,2 % | 55,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 8,8 GB de pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contextos cortos.
- En cuantización de 8 bits, aproximadamente 4,5-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones, no documentadas por el autor).
- GPU recomendadas: A100 o H100 para producción con contexto largo; RTX 4090 (24 GB) para BF16 sin restricciones; RTX 3090 o 4080 para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y tarjetas con 12 GB o más en cuantización.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta endpoints_compatible); vLLM, llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El coste de generación es sensiblemente menor que el del modelo SFT por la reducción de la longitud mediana de respuesta (4.072 frente a 7.673 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento en idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Multilingual-Reasoning-RL-Sum | 4.411 M | no disponible | 99,6 % (no inglés) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-RL-Mul | 4.411 M | no disponible | 99,7 % (no inglés) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4.411 M | no disponible | 99,4 % (no inglés) | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4.411 M | no disponible | 39,8 % (no inglés) | Apache 2.0 | Hugging Face |

La comparación con modelos de otros autores (por ejemplo, variantes de Llama o Gemma en la franja de 4.000 millones) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo verified: false).
- El ajuste se centra en matemáticas; el rendimiento en otras tareas de razonamiento puede degradarse respecto al modelo base.
- La corrección media en no inglés (60,1 %) es inferior a la del modelo base (76,2 %), un intercambio deliberado por fidelidad lingüística y terminación.
- El árabe presenta el peor comportamiento relativo: 2,1 % de respuestas sin finalizar y 57,3 % de corrección.
- Riesgo de alucinación inherente a los modelos de razonamiento; no se documentan evaluaciones de factualidad ni de sesgo.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no debe asumirse su disponibilidad en producción.
- La longitud de contexto no está especificada; las evaluaciones usan un presupuesto de 24.576 tokens, que no debe confundirse con la ventana máxima del modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones heredadas del modelo base Qwen3-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Sum
- Modelo base (SFT): https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Variante con recompensa condicionada: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-RL-Mul
- Modelo original: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/96kevinli29/DAPO-Math-17K-Multilingual
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Paper: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código: https://github.com/96kevinli29/multilingual-reasoning-post-training
