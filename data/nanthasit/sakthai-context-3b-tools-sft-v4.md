# Nanthasit/sakthai-context-3b-tools-sft-v4

## Resumen
SakThai Context 3B — Tool-Calling QLoRA v4 es un adaptador LoRA (PEFT) para llamada de herramientas (tool calling) construido sobre Qwen/Qwen2.5-3B-Instruct y publicado por Nanthasit (House of Sak). El modelo no contiene pesos completos: el repositorio ocupa 0,1 GB e incluye únicamente el adaptador entrenado con QLoRA (4-bit NF4, rango 16) mediante SFT con TRL, por lo que requiere cargar el modelo base Qwen2.5-3B-Instruct para la inferencia.

El objetivo es mejorar la selección y el formateo de llamadas a funciones en inglés en un modelo de 3B parámetros ejecutable en GPU de gama media o consumer. El autor declara 90,6 % en selección sobre SakThai Bench v2, 92,7 % en herramientas no vistas (n=41) y 75,4 % AST global en BFCL v3 (n=1240), cifras no verificadas por terceros.

El modelo se marca como superseded por el propio autor, que recomienda la versión v6 (sakthai-context-3b-tools-sft-v6) y la variante de pesos completos 3b-merged-v8.1. Además, una corrección del 25 de diciembre de 2026 indica que el adaptador no supera al modelo base en BFCL v3 cuando se evalúa a Qwen2.5-3B-Instruct con su propia plantilla de chat: 84,1 % AST frente a 73,8 %. La relevancia práctica es, por tanto, acotada: sirve como referencia histórica de la familia SakThai y para estudiar configuraciones QLoRA sobre modelos de 3B para tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA (PEFT) entrenado con QLoRA 4-bit NF4 |
| Parametros totales | 3B en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; el adaptador se distribuye en safetensors en precision del adaptador; cuantizaciones GGUF no disponibles en el repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (other / qwen-research), uso solo no comercial |
| Formato de pesos | Safetensors (adaptador PEFT LoRA); requiere el modelo base Qwen/Qwen2.5-3B-Instruct |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parámetros con RoPE y atención causal estándar. El entrenamiento emplea QLoRA con cuantización 4-bit NF4 y rango r=16, seguido de SFT con TRL. La configuración declarada por el autor es: una única GPU Kaggle T4, precisión fp16, batch size 1×16 con acumulación, longitud de secuencia 1024, 2 épocas, learning rate 2e-4. El dataset es Nanthasit/sakthai-cycle-suite-v1 en la versión v1.6.0, en inglés y con verificación de fugas (0 leaks declarados).

La receta incluye ponderación ×2 para llamadas paralelas, ×2 para irrelevance_no_tool y ×2 para irrelevance_near_miss. El entrenamiento duró 5 h 46 min con train_loss final de 0,686 y precisión por token en evaluación de 0,918, sin valores NaN. No se informa de fases de RLHF o DPO; es SFT puro sobre el adaptador. No se reporta número de tokens de entrenamiento ni composición detallada del dataset más allá de su nombre.

## Capacidades
- Generación de texto en inglés con el formato conversacional heredado de Qwen2.5-3B-Instruct.
- Llamada de herramientas y function calling: selección de función, generación de argumentos y llamadas paralelas (ponderadas ×2 en el entrenamiento).
- Reconocimiento de casos de irrelevancia: refusal/no-tool y casos near-miss (ambos ponderados ×2).
- Generalización a herramientas no vistas en entrenamiento: 92,7 % en el subconjunto held-out del bench v2 (n=41), según el autor.
- Conversación multi-turno básica de un modelo Instruct de 3B, con calidad sujeta al modelo base.
- Capacidades multilingües: declaradas solo en inglés; el resto de idiomas de Qwen2.5 no está documentado en esta versión.
- Capacidades de razonamiento, matemáticas, visión, audio o modo thinking: no documentadas específicamente para este adaptador.

## Casos de uso
- Prototipado de agentes tool-calling sobre GPU pequeña: el adaptador (0,1 GB) se monta sobre Qwen2.5-3B-Instruct en una T4 o RTX 3090 para probar ruteo de funciones en inglés con coste bajo.
- Razón de selección de funciones en asistentes conversacionales: obtiene 90,6 % de selección en SakThai Bench v2, útil para escenarios donde la decisión de qué función invocar pesa más que el formateo exacto.
- Evaluación y reproducción de resultados de tool calling: permite replicar los números declarados frente a BFCL v3 y analizar la brecha entre selección (93,31 %) y AST (73,81 %).
- Estudio de técnicas QLoRA/rsLoRA en modelos de 3B: reutilizable como configuración de referencia (r16, 4-bit NF4, 2 épocas, LR 2e-4, seq 1024) para entrenar adaptadores propios.
- Base para pipelines de llamadas paralelas en tareas auxiliares: la ponderación ×2 en parallel calls busca estabilizar la emisión simultánea de varias herramientas en un único turno.
- Filtrado previo en un router de herramientas en producción: el subconjunto de detection de irrelevancia (73,33 % en BFCL v3, cifra considerada inflada por el autor) sirve como primera aproximación para decidir si se llama a una herramienta o no.
- Docencia o formación en evaluación de modelos de tool calling: el repositorio incluye bench propios y un leaderboard, útil como ejemplo metodológico.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por terceros):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,6 % |
| SakThai Bench v2 | Overall Strict | 34,3 % |
| SakThai Bench v2 | Held-Out Tools (n=41) | 92,7 % |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 93,31 % |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 73,81 % |
| BFCL v3 (n=1240) | Overall AST (micro) | 75,4 % |
| BFCL v3 (n=1240) | Irrelevance (selection) | 73,33 % (el autor advierte de posible inflado) |

Comparación declarada frente a la versión anterior 3b-v3:

| Metrica | v3 | v4 |
|---|---|---|
| bench selection | 88,6 % | 90,6 % |
| strict | no disponible | 34,3 % |
| held-out tools | 78,0 % | 92,7 % |
| BFCL selection | 88,5 % | 90,32 % |
| BFCL AST | 73,4 % | 75,4 % |
| irrelevance | 60,0 % | 73,33 % |

Nota de calibración del propio autor: evaluado con su plantilla de chat nativa, Qwen2.5-3B-Instruct alcanza 84,1 % AST en BFCL v3 frente a 73,8 % de este adaptador. No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware
- Adaptador de 0,1 GB más el modelo base Qwen2.5-3B-Instruct: los pesos del base en fp16 ocupan en torno a 6 GB; en cuantización 4-bit, aproximadamente 1,8-2 GB (estimación según tamaño, no publicada por el autor).
- GPU consumer aptas: la configuración de entrenamiento se ejecutó en una única T4 (16 GB); la inferencia cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores con base en fp16, y en GPUs de 8 GB si se cuantiza el base a 4-bit.
- GPU de datacenter: A100, H100 y L4 sobran para este tamaño; no aportan ventaja comparativa sobre una 4090 en tareas de 3B.
- Despliegue: el adaptador es PEFT, por lo que requiere un servidor que admita adaptadores LoRA, como vLLM con `--enable-lora` o TGI con soporte PEFT; también puede fusionarse con el base (merge_adapter) y servirse después como un safetensors estándar en llama.cpp u Ollama tras convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el tiempo de entrenamiento fue 5 h 46 min en una T4, sin datos de inferencia.

## Comparativa con modelos similares

| Modelo | Tamano / tipo | BFCL v3 AST | bench-v2 selection | Licencia | Notas |
|---|---|---|---|---|---|
| Synthesized SakThai Context 3B tools-sft-v4 (este) | 3B · LoRA adapter | 73,8 % | 90,6 % | Qwen Research (no comercial) | Superseded por v6; no supera al base con su plantilla |
| sakthai-context-3b-merged-v8.1 | 3B · pesos completos | 86,5 % | 86,0 % | Qwen Research (no comercial) | Marca la referencia de la familia; incluye GGUF |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B · LoRA adapter | 65,6 % | 90,6 % | no disponible | Mejor 1.5B según el autor |
| sakthai-context-0.5b-merged-v8 | 0,5B · pesos completos | 47,6 % | 84,4 % | no disponible | Uso edge, ~1 GB |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B · pesos completos | 84,1 % (con plantilla propia) | no disponible | Qwen Research (no comercial) | Referencia base sin adaptar |

## Limitaciones y advertencias
- Licencia Qwen Research: uso exclusivamente no comercial. La model card corrige una versión anterior que indicaba Apache 2.0, así que cualquier despliegue comercial con este adaptador (o con su base sin una licencia alternativa) no está permitido.
- Estado superseded: el propio autor recomienda migrar a sakthai-context-3b-tools-sft-v6 o a sakthai-context-3b-merged-v8.1; este v4 es un adaptador antiguo.
- El modelo no mejora a su base en BFCL v3 cuando Qwen2.5-3B-Instruct se evalúa con su plantilla de chat nativa (84,1 % AST frente a 73,8 %). La ganancia declarada depende de medir el base con la plantilla de SakThai, que penaliza en torno a 16 puntos.
- La métrica de irrelevancia (73,33 %) está probablemente inflada: el dataset de entrenamiento v1.6.0 contiene nombres de herramientas presentes en el test de irrelevancia de BFCL v3 (19 de 33 nombres según el autor, 15 exclusivos del test de irrelevancia) y 92 preguntas muy similares a prompts de BFCL. Debe tratarse como cota superior hasta repetir la medición con un track descontaminado.
- Brecha entre selección y formateo: 93,31 % de selección frente a 73,81 % de AST en BFCL v3, y un 34,3 % de strict en bench-v2. El modelo elige la función correcta con frecuencia pero emite argumentos o formato incorrectos en una proporción significativa de casos.
- Idioma: solo inglés; no hay evidencia de generalización a castellano ni a otros idiomas pese a que el base Qwen2.5 es multilingüe.
- Contexto: la longitud de contexto efectiva para el adaptador no está documentada; el entrenamiento se realizó con secuencia 1024, por lo que las tareas con prompts largos pueden degradar el rendimiento.
- Riesgo de alucinación de herramientas: al ser un adaptador SFT sin etapa de RLHF/DPO documentada, no hay mecanismos declarados para reducir llamadas a funciones inexistentes más allá de las ponderaciones de irrelevancia del dataset.
- Repositorio con un solo like y 258 descargas en el momento de la consulta; ecosistema de evaluación pequeño y con validación externa limitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de evaluacion y calibracion BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada (v6): https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Version de pesos completos (v8.1): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Berkeley Function-Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
