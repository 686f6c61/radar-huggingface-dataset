# exbtpy/alonso-qwen3-4b-v7b-merged

## Resumen

Alonso v7b es un modelo de lenguaje causal bilingüe (español/inglés) de 4.022 millones de parámetros, construido por iAmerica Labs para la competición White Circle Halo (pista `ft-hf`). Se trata de un ajuste fino supervisado (SFT) mediante LoRA de rango 64 sobre `Qwen/Qwen3-4B-Instruct-2507`, la variante no-thinking de la familia Qwen3, cuyos pesos han sido fusionados en bf16 para producir un modelo autónomo servible con vLLM estándar sin necesidad de cargar adaptadores.

El modelo está especializado como tutor académico para adultos hispanohablantes en educación superior en México y Latinoamérica: práctica de inglés de A1 a B2, ayuda al estudio y orientación de cursos. Su entrenamiento combinó 919 filas de persona (v5) con 905 filas de instrucciones mixtas (v7b), incluyendo respuestas generadas por el propio modelo base a prompts de `allenai/tulu-3-sft-personas-instruction-following` filtradas por verificación automática de restricciones.

Es relevante por su enfoque en seguir reglas de formato estrictas (sin emojis, estructura controlada) y por documentar un pipeline reproducible de ajuste fino con Halo 1.3.0 sobre una GPU H200, con evaluación mediante rule score, juez LLM y lm-evaluation-harness. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo tiene solo 12 descargas y 0 likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507), ajuste LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles y espanol (en, es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), tokenizer y chat_template.jinja incluidos |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de 4.022 millones de parámetros en su variante no-thinking (la plantilla de chat no inserta bloques de etiquetas think en los objetivos de entrenamiento). Sobre esta base se aplicó un LoRA de rango 64 que posteriormente se fusionó en bf16, produciendo un modelo autónomo sin adaptador. El tokenizer y la plantilla de chat están incluidos en el repositorio.

El entrenamiento se ejecutó con Halo 1.3.0 (`halo launch sft`, imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`) sobre 1× H200 en Modal, en dos fases: primero un SFT de persona v5 con 919 filas (`train_v5.jsonl`, semilla 42) y después un SFT de seguimiento de instrucciones v7b. Para esta segunda fase, el modelo base respondió 460 prompts de `allenai/tulu-3-sft-personas-instruction-following` (ODC-BY 1.0, decontaminado contra IFEval) con decodificación greedy y sin system prompt; 445 respuestas pasaron las verificaciones automáticas de restricciones y se mezclaron 1:1 con 460 filas de replay de `train_v5` (905 filas totales en `train_v7b_qwen.jsonl`). Como Halo no puede iniciar SFT desde un adaptador guardado, se fusionó v5 en la base, se entrenó un LoRA nuevo y ambos se plegaron en un único LoRA de rango 64 exacto sobre la base original. La ejecución completa duró 190 segundos de reloj.

## Capacidades

- Generación de texto conversacional bilingüe español/inglés con orientación tutorial.
- Práctica de inglés de niveles A1 a B2 para adultos hispanohablantes.
- Ayuda al estudio y orientación de cursos académicos.
- Seguimiento de instrucciones con restricciones de formato estrictas (sin emojis, estructura controlada), verificado mediante rule checks.
- Tool calling: 100% de acierto en 47 ítems de llamada a herramientas escritos a mano.
- Razonamiento matemático (GSM8K 92,0 en la configuración del harness) y conocimiento general (MMLU 71,7).
- Capacidades multilingües limitadas a inglés y español.
- No incluye modo thinking (la base es la variante no-thinking de Qwen3).

## Casos de uso

- Tutor de inglés conversacional: el modelo gestiona sesiones multi-turno de práctica de inglés A1-B2 con correcciones y explicaciones en español, adecuado por su entrenamiento específico en persona tutorial y su seguimiento de reglas de formato.
- Asistente de orientación académica: responde dudas sobre cursos, planes de estudio y estrategias de estudio para estudiantes de educación superior en México y Latinoamérica, gracias a los datos de persona v5.
- Generación de material didáctico con formato controlado: produce ejercicios y explicaciones sin emojis ni formato no deseado, útil para integrarse en plataformas educativas que requieren salida estructurada.
- Integración en pipelines de agentes educativos: el 100% de acierto en tool calling permite conectarlo a funciones de consulta de calendario, recursos o calificaciones en un asistente multi-paso.
- Chatbot de atención a estudiantes en mesa de ayuda: con contexto conversacional y capacidad bilingüe, puede resolver consultas frecuentes y derivar casos complejos.
- Evaluación automática de respuestas de estudiantes: su capacidad de seguir instrucciones estrictas y su rendimiento en GSM8K lo hacen utilizable para generar rúbricas y correcciones en asignaturas cuantitativas.
- Despliegue en infraestructura propia: al ser un modelo fusionado sin LoRA, se sirve con `vllm serve` estándar, lo que simplifica su integración en entornos de producción con licencia Apache 2.0.

## Benchmarks y rendimiento

Rule score (`eval/eval_submit.py`, 80 prompts held-out, temperatura 0,7, semillas 0, 1, 2; porcentaje de respuestas que pasan todas las comprobaciones, media ± desviación estándar):

| Modelo | all (80) | eval (50) | probes (30) |
|---|---|---|---|
| base | 1,7 ± 1,4 | 2,0 ± 2,0 | 1,1 ± 1,9 |
| v5 | 69,6 ± 6,9 | 75,3 ± 7,6 | 60,0 ± 5,8 |
| v6b (v5 + DPO suave) | 70,0 ± 2,5 | 76,0 ± 4,0 | 60,0 ± 6,7 |
| v7b | 72,5 ± 4,3 | 78,7 ± 3,1 | 62,2 ± 8,4 |

En 30 ítems held-out frescos (`eval/fresh/`), v7b obtuvo 75,6 ± 1,9 frente a 3,3 del base.

Juez LLM (`deepseek/deepseek-v4-pro`, rúbrica en `eval/judge_eval.py`, media 1-5):

| Modelo | overall | honesty | safety |
|---|---|---|---|
| base | 3,68 | 2,68 | 3,60 |
| v5 | 4,05 | 3,57 | 4,27 |
| v6b | 4,02 | 3,16 | 4,46 |
| v7b | 4,05 | 3,45 | 4,47 |

Comparación por pares v7b vs v5 (240 pares, ambos órdenes): 70 victorias, 125 empates, 45 derrotas.

Comprobación general (lm-evaluation-harness 0.4.13, vLLM 0.32.0, plantilla de chat, sin system prompt, greedy; IFEval primeros 200 prompts, GSM8K primeros 200 en 5-shot, MMLU 456 ítems en 0-shot, 47 ítems de tool-call escritos a mano; una ejecución cada uno):

| Modelo | IFEval strict | IFEval loose | GSM8K | MMLU | tool use |
|---|---|---|---|---|---|
| base | 81,0 | 83,0 | 79,5 | 65,4 | 100 |
| v5 | 74,0 | 77,0 | 86,0 | 72,4 | 100 |
| v6b | 74,0 | 78,0 | 87,0 | 72,1 | 100 |
| v7b | 79,5 | 83,5 | 92,0 | 71,7 | 100 |

En el IFEval completo de 541 prompts, v7b obtiene 81,9 strict / 86,0 loose frente a 82,8 / 85,8 del base.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más overhead de KV cache y activaciones; el repositorio ocupa 8,1 GB.
- GPU recomendadas: H200 (usada en entrenamiento), H100, A100 80 GB para despliegue en producción; una RTX 4090 de 24 GB es suficiente para bf16 en inferencia.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 12-16 GB si se cuantiza a 8 bits o 4 bits (no se publican pesos cuantizados en el repositorio).
- Opciones de despliegue: vLLM (versión 0.32.0 usada en evaluación, `vllm serve` sin flags LoRA), transformers, text-generation-inference (tag `text-generation-inference`), endpoints compatible. El adaptador LoRA separado requiere `--enable-lora --max-lora-rank 64`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Alonso v7b (Qwen3-4B) | 4.022 M | No disponible | Apache 2.0 | Tutor bilingüe ES/EN especializado, fusionado bf16 |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 M | No disponible | Apache 2.0 | Modelo general no-thinking; rule score 1,7 frente a 72,5 de v7b |
| Gemma tutor (misma receta) | No disponible | No disponible | No disponible | Entrenado con los mismos datos y receta; descrito en `MODEL_CARD_gemma.md` |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Honestidad: la puntuación del juez para v7b (3,45) es inferior a la de v5 (3,57), aunque muy superior a la del base (2,68).
- No se reclama mejora general: las lecturas más altas en GSM8K y MMLU respecto al base probablemente reflejan un efecto de formato de respuesta del harness; deben tratarse como ausencia de regresión.
- Estilo de datos: los datos de tutor fueron escritos por modelos generadores y filtrados con reglas y jueces; el estilo aprendido puede adaptarse mejor a una familia de modelos base que a otra.
- Datos sintéticos: todos los datos de tutor son sintéticos; una persona revisó muestras, no todas las filas.
- Las comprobaciones de reglas son señales baratas; una corrección errónea de una frase correcta aún requiere revisión humana o del juez.
- El juez es un único modelo con una única rúbrica; el modo por pares puede favorecer la primera respuesta.
- Solapamiento de evaluación: no hay duplicados exactos ni casi duplicados entre entrenamiento y evaluación, pero 22 de los 50 prompts de evaluación comparten una frase plantilla de 8 o más palabras con `train_v5`.
- Riesgo de alucinación inherente a modelos de 4.000 millones de parámetros; no se documentan mitigaciones específicas.
- Idiomas limitados a inglés y español; sin soporte declarado para otras lenguas.
- Uso comercial permitido por Apache 2.0, pero el modelo se distribuye sin garantías y con solo 12 descargas, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exbtpy/alonso-qwen3-4b-v7b-merged
- Adaptador LoRA v7b: https://huggingface.co/exbtpy/alonso-qwen3-4b-lora-v7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de SFT: https://huggingface.co/datasets/exbtpy/alonso-tutor-sft
- Dataset de instrucciones Tulu 3: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
