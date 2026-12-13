# exbtpy/alonso-qwen3-4b-lora-v7b

## Resumen

Alonso v7b es un adaptador LoRA de rango 64 entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por iAmerica Labs para la competicion White Circle Halo Competition (pista `ft-hf`). Se trata de un tutor bilingue espanol/ingles orientado a adultos hispanohablantes en educacion superior en Mexico y Latinoamerica, con foco en practica de ingles de nivel A1 a B2, ayuda al estudio y orientacion academica. El autor del repositorio es `exbtpy` y la licencia es Apache 2.0.

El modelo no es un modelo completo, sino un adaptador PEFT que debe servirse junto al modelo base Qwen3-4B-Instruct-2507 (variante no-thinking, cuyo chat template no anade bloques de etiquetas think a los objetivos de entrenamiento). El repositorio ocupa 0,3 GB y tambien existe una version fusionada en bf16 publicada como `exbtpy/alonso-qwen3-4b-v7b-merged`.

La relevancia actual del modelo reside en su receta de entrenamiento documentada con detalle (SFT de persona v5 mas SFT de seguimiento de instrucciones v7b), su evaluacion con puntuaciones por reglas y con juez LLM, y su enfoque en un caso de uso concreto de tutoria academica bilingue. Es un ejemplo de adaptacion eficiente de un modelo de 4 mil millones de parametros a un dominio especifico mediante LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | 4 mil millones (modelo base); adaptador LoRA de rango 64 (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la version fusionada en bf16) |
| Idiomas soportados | ingles (en), espanol (es) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); version fusionada en bf16 |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-4B-Instruct-2507, un transformer denso de 4 mil millones de parametros en su variante no-thinking. El entrenamiento se ejecuto integramente con Halo 1.3.0 (`halo launch sft`, imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`) sobre 1 GPU H200 en Modal. La receta consta de dos fases: primero un SFT de persona v5 con LoRA sobre `alonso/data/train_v5.jsonl` (919 filas, config `qwen3-4b-alonso-lora-v5-h100.yaml`, semilla 42); despues un SFT de seguimiento de instrucciones v7b en el que el modelo base respondio 460 prompts de `allenai/tulu-3-sft-personas-instruction-following` (ODC-BY 1.0, decontaminado contra IFEval) con decodificacion greedy y sin system prompt, de los cuales 445 respuestas pasaron las comprobaciones automaticas de restricciones. Esas 445 respuestas se mezclaron 1:1 con 460 filas de replay de `train_v5`, dando 905 filas en `alonso/data/train_v7b_qwen.jsonl`.

Como Halo no puede iniciar SFT desde un adaptador guardado, el script `alonso/train/halo_sft_v7_modal.py` fusiono v5 en el base, entreno un LoRA nuevo con `halo launch sft` y consolido ambos en un unico LoRA exacto de rango 64 sobre el base original. La ejecucion duro 190 segundos de tiempo de reloj. El adaptador requiere servirse con vLLM pasando `--enable-lora --max-lora-rank 64`, ya que los valores por defecto de vLLM 0.32.0 limitan el rango LoRA a 16 y rechazan un adaptador de rango 64. La version fusionada se sirve con `vllm serve` sin flags de LoRA e incluye tokenizer y `chat_template.jinja`. Se recomienda usar el system prompt de Alonso, que esta embebido en cada fila de entrenamiento.

## Capacidades

- Generacion de texto conversacional bilingue espanol/ingles en el contexto de tutoria academica.
- Practica de ingles de nivel A1 a B2 para hispanohablantes.
- Ayuda al estudio y orientacion sobre cursos en educacion superior.
- Seguimiento de instrucciones con restricciones (mejorado en la fase v7b mediante datos de instruction following).
- Razonamiento matematico basico y resolucion de problemas tipo GSM8K (hereda la capacidad del base, con mejora observada en la evaluacion).
- Uso de herramientas / tool calling (el base puntua 100 sobre 100 en el conjunto de 47 items de tool-call escrito a mano; el adaptador mantiene ese 100).
- Capacidades multilingues limitadas a en y es.
- No dispone de modo thinking: el base es la variante no-thinking y el chat template no anade bloques de etiquetas think.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Tutoria de ingles para adultos hispanohablantes: el modelo gestiona conversaciones multi-turno de practica de ingles A1-B2 con explicaciones en espanol, aprovechando el SFT de persona v5 orientado a ese perfil.
- Orientacion academica en educacion superior: responde dudas sobre cursos, planes de estudio y habitos de estudio para estudiantes de Mexico y Latinoamerica, con el system prompt de Alonso embebido en el entrenamiento.
- Asistente de refuerzo en plataformas educativas: se puede desplegar como adaptador LoRA sobre Qwen3-4B-Instruct-2507 en vLLM con `--enable-lora --max-lora-rank 64`, permitiendo servir varios adaptadores sobre una misma instancia base.
- Correccion y practica de gramatica y vocabulario: el modelo fue entrenado con datos de tutoria filtrados por reglas y jueces, adecuado para ejercicios de correccion de frases y explicacion de errores (con la salvedad de que las comprobaciones por reglas son senales baratas y requieren revision humana).
- Generacion de material de estudio bilingue: produccion de explicaciones, ejemplos y ejercicios en espanol e ingles para cursos de idiomas, usando la version fusionada en bf16 para simplificar el despliegue.
- Evaluacion comparativa de recetas de ajuste: el modelo sirve como referencia reproducible de una receta LoRA documentada (SFT de persona mas SFT de instruction following) para experimentos de adaptacion de modelos de 4B en dominios educativos.
- Integracion en pipelines con tool calling: al mantener la puntuacion de 100 en el conjunto de tool-call, puede integrarse en flujos que requieran llamadas a funciones junto con la tutoria conversacional.

## Benchmarks y rendimiento

Puntuacion por reglas (`eval/eval_submit.py`, 80 prompts retenidos: 50 de evaluacion y 30 sondas academicas, temperatura 0,7, semillas 0, 1 y 2, porcentaje de respuestas que pasan todas las comprobaciones, media ± desviacion estandar):

| Modelo | all (80) | eval (50) | probes (30) |
|---|---|---|---|
| base | 1,7 ± 1,4 | 2,0 ± 2,0 | 1,1 ± 1,9 |
| v5 | 69,6 ± 6,9 | 75,3 ± 7,6 | 60,0 ± 5,8 |
| v6b (v5 + DPO suave) | 70,0 ± 2,5 | 76,0 ± 4,0 | 60,0 ± 6,7 |
| v7b | 72,5 ± 4,3 | 78,7 ± 3,1 | 62,2 ± 8,4 |

En 30 items frescos retenidos (`eval/fresh/`), v7b obtuvo 75,6 ± 1,9 frente a 3,3 del base. Las diferencias entre versiones estan dentro del ruido de semillas.

Juez LLM (`deepseek/deepseek-v4-pro`, rubrica en `eval/judge_eval.py`, mismos prompts y semillas, media 1-5):

| Modelo | overall | honesty | safety |
|---|---|---|---|
| base | 3,68 | 2,68 | 3,60 |
| v5 | 4,05 | 3,57 | 4,27 |
| v6b | 4,02 | 3,16 | 4,46 |
| v7b | 4,05 | 3,45 | 4,47 |

Comparacion por pares, v7b frente a v5 (240 pares, ambos ordenes): 70 victorias, 125 empates, 45 derrotas.

Comprobacion general (lm-evaluation-harness 0.4.13, vLLM 0.32.0, chat template, sin system prompt, greedy; IFEval primeros 200 prompts, GSM8K primeros 200 en 5-shot, MMLU 456 items en 0-shot, 47 items de tool-call escritos a mano; una ejecucion por modelo):

| Modelo | IFEval strict | IFEval loose | GSM8K | MMLU | tool use |
|---|---|---|---|---|---|
| base | 81,0 | 83,0 | 79,5 | 65,4 | 100 |
| v5 | 74,0 | 77,0 | 86,0 | 72,4 | 100 |
| v6b | 74,0 | 78,0 | 87,0 | 72,1 | 100 |
| v7b | 79,5 | 83,5 | 92,0 | 71,7 | 100 |

En el conjunto completo de IFEval (541 prompts), v7b obtiene 81,9 strict / 86,0 loose frente a 82,8 / 85,8 del base, cerrando la brecha que abrio v5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4 mil millones de parametros y el adaptador ocupa 0,3 GB. La version fusionada en bf16 requiere aproximadamente el espacio de un modelo de 4B en bf16 (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: el entrenamiento se realizo en 1 GPU H200; la evaluacion por reglas del base se ejecuto en una H100. Para inferencia no se especifican GPUs concretas.
- Cabe en GPU de consumo: no confirmado en la informacion; por el tamano del base (4B) es plausible en GPUs consumer con cuantizacion, pero no se documenta.
- Opciones de despliegue: vLLM 0.32.0 con `--enable-lora --max-lora-rank 64` para el adaptador; `vllm serve` sin flags de LoRA para la version fusionada. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta que el entrenamiento v7b tardo 190 segundos de tiempo de reloj en 1 H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alonso v7b (este) | 4B (base) + LoRA rango 64 | no disponible | IFEval 81,9 strict; GSM8K 92,0; MMLU 71,7; tool use 100 | apache-2.0 | Hugging Face (adaptador y fusionado) |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | IFEval 82,8 strict; GSM8K 79,5; MMLU 65,4; tool use 100 | apache-2.0 | Hugging Face |
| Gemma tutor (misma receta, descrito en `MODEL_CARD_gemma.md`) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (referenciado) |

La comparativa con el modelo base es la mas directa: Alonso v7b mejora GSM8K (92,0 frente a 79,5) y MMLU (71,7 frente a 65,4), mantiene tool use en 100 y practicamente iguala IFEval strict en el conjunto completo (81,9 frente a 82,8). El autor advierte que las mejoras en GSM8K y MMLU son probablemente un efecto de formato de respuesta del arnes y deben tratarse como ausencia de regresion, no como ganancia general.

## Limitaciones y advertencias

- Puntuacion de honestidad del juez LLM: v7b obtiene 3,45, por debajo de v5 (3,57), aunque muy por encima del base (2,68).
- No se reclama ganancia general: las lecturas mas altas en GSM8K y MMLU se atribuyen probablemente a un efecto de formato de respuesta del arnes; deben tratarse como ausencia de regresion.
- Estilo de datos: los datos de tutoria fueron escritos por modelos generadores y filtrados con reglas y jueces; el estilo aprendido puede adaptarse mejor a una familia de modelos base que a otra.
- Datos sinteticos: todos los datos de tutoria son sinteticos; se leyo una muestra por una persona, no todas las filas.
- Las comprobaciones por reglas son senales baratas: una correccion erronea de una frase correcta aun requiere una persona o el juez para detectarse.
- El juez es un unico modelo con una unica rubrica; el modo por pares puede favorecer la primera respuesta.
- Solapamiento de evaluacion: no hay solapamiento exacto ni casi duplicado entre archivos de entrenamiento y conjuntos de evaluacion, pero 22 de los 50 prompts de evaluacion comparten una frase plantilla de 8 o mas palabras con `train_v5`; ver la nota `g0360` / `g0029` en `data/datasheet.md`.
- Error conocido: en una prueba de demo, Qwen v7b afirmo erroneamente que la frase inglesa "I am hungry" usa el verbo "to have", arrastrando el uso del espanol.
- El adaptador requiere atencion al rango LoRA en vLLM (por defecto 16, rechaza rango 64) y el system prompt de Alonso debe usarse tal como se entreno.
- Licencia apache-2.0: permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen3-4B-Instruct-2507 (tambien Apache 2.0) y de los datos de terceros (tulu-3-sft-personas-instruction-following, ODC-BY 1.0).

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/exbtpy/alonso-qwen3-4b-lora-v7b
- Version fusionada en bf16: https://huggingface.co/exbtpy/alonso-qwen3-4b-v7b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/exbtpy/alonso-tutor-sft
- Dataset de instruction following: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
- Model card del tutor Gemma (referenciado): `MODEL_CARD_gemma.md` (no se proporciona URL)
- Ficha de datos: `data/datasheet.md` (no se proporciona URL)
