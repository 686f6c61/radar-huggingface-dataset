# G1lollipop/Qwen3.5-0.8B-GSM8K-SFT-LoRA

## Resumen

Qwen3.5-0.8B-GSM8K-SFT-LoRA es un adaptador LoRA de rango 8 publicado por el usuario G1lollipop sobre el modelo base Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17). Se ha entrenado con aprendizaje supervisado (SFT) sobre 3.000 soluciones de aritmetica de primaria procedentes del fichero de entrenamiento de GSM8K (openai/gsm8k), con el objetivo de mejorar la resolucion de problemas matematicos de enunciado verbal en un modelo de menos de mil millones de parametros.

El adaptador resuelve 578 de las 1.319 preguntas del split de test oficial de GSM8K (43,8%), frente a 426 (32,3%) del modelo base sin ajustar, una mejora de 11,52 puntos porcentuales. Ademas de la exactitud, reduce la longitud media de respuesta de 146,8 a 101,4 tokens y aumenta la tasa de lineas finales con formato valido de 1.063 a 1.263 casos.

Su relevancia es metodologica: forma parte de LLM-Post-Training-Lab, un proyecto que compara SFT, DPO y GRPO sobre el mismo modelo en una unica GPU de portatil con 8 GB de memoria, lo que lo convierte en un artefacto de investigacion reproducible para estudiar post-entrenamiento eficiente en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA de rango 8 sobre transformer causal Qwen3.5-0.8B (texto) |
| Parametros totales | No disponible (modelo base: 0,8B; el adaptador es de rango 8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificado por el autor; el adaptador se evalua en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B, un transformer causal de 0,8 mil millones de parametros, y el artefacto publicado es un adaptador LoRA de rango 8 entrenado con SFT sobre 3.000 soluciones de matematicas de primaria del fichero de entrenamiento de GSM8K. El entrenamiento se realizo sobre la revision 2fc06364715b967f1860aea9cf38778875588b17 del modelo base y los nombres de tensores del adaptador coinciden con los de AutoModelForCausalLM, por lo que debe cargarse con esa clase.

El adaptador no incluye tokenizer ni plantilla de chat: ambos se heredan sin cambios del modelo base. El prompt de evaluacion exige razonamiento paso a paso y una linea final con el formato exacto "#### <numero>"; se desactiva el modo de razonamiento mediante enable_thinking=False, de modo que la plantilla de chat inserta un bloque de etiquetas think vacio. No se ha publicado informacion sobre mezcla de datos adicional, tecnicas de alineacion como RLHF o DPO, ni innovaciones arquitectonicas propias.

## Capacidades

- Generacion de texto en ingles y resolucion de problemas aritmeticos de enunciado verbal (GSM8K), con salida razonada paso a paso.
- Cumplimiento estricto de formatos de salida cuando se le indica en el prompt (linea final "#### <numero>").
- Reduccion de respuestas truncadas: solo 51 de 1.319 generaciones alcanzan el limite de 384 tokens, frente a 220 del modelo base.
- Inferencia determinista reproducible con decodificacion greedy (do_sample=False).
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni capacidades multilingues; el idioma declarado es unicamente ingles.
- El modo de razonamiento del modelo base queda desactivado en la evaluacion; no hay datos sobre su comportamiento con thinking activo.

## Casos de uso

- Evaluacion academica de post-entrenamiento: permite reproducir en una GPU de consumo con 8 GB la comparacion SFT frente a DPO y GRPO sobre un mismo modelo base, con un plan de evaluacion fijado de antemano (OFFICIAL_TEST_PLAN.md).
- Tutoria de matematicas de primaria: el adaptador genera soluciones paso a paso y devuelve el resultado en un formato parseable ("#### <numero>") que un corrector automatico puede extraer directamente.
- Generacion de datos sinteticos de razonamiento matematico: con 43,8% de exactitud en GSM8K y respuestas cortas (media de 101,4 tokens), puede producir borradores encadenados para filtrar y reutilizar en entrenamientos posteriores.
- Piezas de un ensamble o cascada de verificacion: al ser un LoRA de rango 8 aplicable sobre el mismo modelo base, se puede cargar y descargar dinamicamente segun el tipo de consulta, sin duplicar el peso base de 0,8B.
- Aplicaciones educativas embebidas en el dispositivo: el modelo cabe en portatiles con RTX 5060 y en hardware modesto, por lo que es adecuado para demos offline de resolution de problemas.
- Estudio de la contribucion del formateo a las metricas: el proyecto documenta que 10 de las 41 ganancias sobre el slice primario provienen de preguntas donde el modelo original no producia una linea final valida, lo que lo convierte en un caso de estudio sobre evaluacion y parseo.

## Benchmarks y rendimiento

Particiones de desarrollo retenidas del fichero de entrenamiento de GSM8K (reutilizadas durante el proyecto, segun el autor):

| Modelo | Slice primario (192) | Slice secundario (64) | Lineas finales validas (192) | Limite de 384 tokens (192) | Tokens generados (192) |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B original | 66 (34,4%) | 25 (39,1%) | 150 | 38 | 29.654 |
| Este adaptador (SFT-3000) | 86 (44,8%) | 32 (50,0%) | 183 | 9 | 20.199 |

La diferencia en el slice primario es de 41 ganancias y 21 perdidas (McNemar exacto p = 0,015, sin ajuste por comparaciones multiples).

Split de test oficial de GSM8K (1.319 preguntas, NVIDIA A10, batch de 64, decodificacion greedy, maximo 384 tokens nuevos):

| Modelo | Correctas (de 1.319) | Cambio (pp) | Score lenient | Lineas finales validas | Limite 384 tokens | Tokens medios | Correctas por 1.000 tokens |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B original | 426 (32,3%) | -11,52 | 446 | 1.063 | 220 | 146,8 | 2,20 |
| Este adaptador (SFT-3000) | 578 (43,8%) | referencia | 579 | 1.263 | 51 | 101,4 | 4,32 |
| Media de las cinco ejecuciones E10 | 661,6 (50,2%) | +6,34 | 662,6 | 1.275,2 | 41,6 | 110,4 | 4,54 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador es un LoRA sobre un modelo de 0,8B: en BF16 los pesos del base ocupan aproximadamente 1,6 GB y el adaptador, al ser de rango 8, anade una fraccion minima de esa cifra.
- El autor indica que todo el proyecto se desarrollo y comparo en una GPU de portatil con 8 GB de VRAM (RTX 5060 Laptop), lo que confirma que el modelo cabe holgadamente en GPU de consumo de este rango.
- La evaluacion oficial de test se ejecuto en una NVIDIA A10 con batches de 64 y BF16.
- Opciones de despliegue documentadas: transformers 5.27.1 + peft 0.22.0 con torch 2.11.0, attention SDPA (attn_implementation="sdpa") y use_kernels=False. No se han documentado vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Rendimiento medido en el test oficial: 101,4 tokens generados de media por pregunta y 4,32 respuestas correctas por cada 1.000 tokens generados (2,20 en el modelo base). No se publican medidas de latencia en milisegundos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G1lollipop/Qwen3.5-0.8B-GSM8K-SFT-LoRA | 0,8B + LoRA rango 8 | No disponible | 578/1.319 (43,8%) | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | 426/1.319 (32,3%) | Apache-2.0 | Hugging Face |
| Media de las cinco ejecuciones E10 del mismo proyecto | 0,8B | No disponible | 661,6/1.319 (50,2%) | No disponible | GitHub (LLM-Post-Training-Lab) |

No se dispone de datos de benchmarks ni de especificaciones de contexto para otros modelos comparables de este tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Las puntuaciones del slice de desarrollo no son comparables con resultados publicados de test: el autor advierte explicitamente de que ambas particiones se reutilizaron muchas veces y que las cifras deben tratarse como exploratorias.
- La exactitud depende del prompt exacto y de la decodificacion: sin la plantilla y el formato "#### <numero>", las puntuaciones pueden variar. Otro hardware, batch o version de librerias tambien cambia algunas respuestas.
- El adaptador solo cobre tareas de aritmetica de primaria en ingles; no hay evaluacion de sesgos, toxicidad ni alucinacion fuera de ese dominio.
- Idioma limitado al ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Requiere cargar el modelo base en la revision exacta y con AutoModelForCausalLM; el repositorio no incluye tokenizer ni plantilla de chat.
- Licencia Apache-2.0: permite uso comercial, pero no se documentan restricciones adicionales del proyecto ni garantias de calidad para produccion.
- Es un artefacto de investigacion de un autor individual con 71 descargas y 0 likes en el momento de redactar esta ficha; no hay senales de mantenimiento continuado.
- No se han publicado datos de contexto, cuantizacion ni soporte de tool calling, lo que limita su uso como componente de agentes o pipelines complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/G1lollipop/Qwen3.5-0.8B-GSM8K-SFT-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Repositorio del proyecto: https://github.com/G1lollipop/LLM-Post-Training-Lab
- Plan de evaluacion en test oficial: https://github.com/G1lollipop/LLM-Post-Training-Lab/blob/main/docs/gsm8k/OFFICIAL_TEST_PLAN.md
