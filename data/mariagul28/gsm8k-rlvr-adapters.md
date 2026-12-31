# MariaGul28/gsm8k-rlvr-adapters

## Resumen

`gsm8k-rlvr-adapters` es un conjunto de adaptadores LoRA entrenados sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct para resolver problemas aritmeticos de nivel escolar del conjunto GSM8K mediante aprendizaje por refuerzo con recompensas verificables (RLVR). Lo publica MariaGul28 como proyecto de curso y contiene cuatro variantes que comparan distintas estrategias de entrenamiento: SFT sobre respuestas propias verificadas, GRPO tras SFT con un bucle casero, GRPO puro sin SFT y GRPO mediante `trl.GRPOTrainer`.

El modelo no es un modelo de pesos completos: son adaptadores PEFT de rango 16 (alpha 32, dropout 0.05) sobre 7 modulos de proyeccion, con 18.464.768 parametros entrenables (1,18 % del total). El repositorio ocupa 0,3 GB y se usa cargando primero el Qwen2.5-1.5B-Instruct en fp16 y despues el subdirectorio del adaptador correspondiente. Su interes practico es que muestra que un ajuste LoRA de 200 pasos de GRPO mejora la exactitud estricta en GSM8K de 58,2 % a alrededor de 71 % con un coste de entrenamiento muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones en el modelo base (aproximado, no indicado en la ficha) |
| Parametros activos | 18.464.768 entrenables en el adaptador (1,18 %) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

Configuracion LoRA: r=16, alpha=32, dropout 0.05, 7 modulos de proyeccion.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal, aunque la ficha no detalla la arquitectura interna del modelo base. El entrenamiento se divide en cuatro variantes: `lora_rollout` hace SFT sobre 500 respuestas del propio modelo base verificadas como correctas; `lora_grpo` parte de `lora_rollout` y aplica 200 pasos de GRPO con un bucle personalizado; `lora_pure_grpo` aplica 200 pasos de GRPO directamente desde el modelo base sin SFT; y `lora_trl_grpo` aplica 200 pasos de GRPO sobre `lora_rollout` usando `trl.GRPOTrainer`.

La recompensa es verificable: se considera acierto estricto cuando el numero final aparece dentro de las etiquetas de respuesta exigidas, y acierto laxo cuando el numero es correcto en cualquier formato. El prompt de uso pide razonamiento paso a paso dentro de las etiquetas think y el numero final dentro de las etiquetas answer. Un detalle tecnico relevante es que `lora_grpo` y `lora_pure_grpo` se entrenaron con muestras generadas usando la penalizacion por repeticion por defecto de Qwen2.5 (1.1), lo que afecta al rendimiento en inferencia si no se ajusta ese parametro.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso para problemas de aritmetica escolar (GSM8K).
- Formato de salida controlado: el adaptador aprende a emitir el razonamiento dentro de las etiquetas think y la respuesta final dentro de las etiquetas answer, con tasas de formato del 97,8 % al 99,0 %.
- Mejora de la exactitud estricta respecto al modelo base en los cuatro adaptadores (de 58,2 % a 68,2-71,2 % en 500 problemas no vistos).
- Capacidades multilingues: no disponibles en la ficha; heredadas en la practica del modelo base, sin evaluacion especifica.
- Tool calling, agentes, vision o audio: no disponibles; la ficha solo documenta generacion de texto para problemas de matematicas.

## Casos de uso

- Evaluacion de tecnicas RLVR: comparar SFT, GRPO casero, GRPO puro y `trl.GRPOTrainer` sobre el mismo modelo base con los cuatro subdirectorios del repositorio; es el proposito original del proyecto.
- Prototipado de tutoria matematica escolar: el adaptador fuerza un razonamiento intermedio y un formato de respuesta parseable, lo que facilita extraer la solucion final de forma automatica.
- Generacion de datos sinteticos etiquetados: usar el adaptador para producir cadenas de razonamiento con respuesta final verificable en formato de etiquetas, utiles como datos de entrenamiento posteriores.
- Pipelines de evaluacion automatizada de aritmetica: el formato estricto (numero entre etiquetas) permite un evaluador simple sin expresiones regulares complejas.
- Investigacion sobre penalizaciones de decodificacion: el repositorio documenta que `repetition_penalty=1.0` recupera hasta 10 puntos en algunos adaptadores, lo que sirve como caso de estudio de su impacto.
- Despliegue ligero en GPU de consumo: al ser un adaptador LoRA de 18,5 M de parametros sobre un modelo de 1,5 B, se puede servir en tarjetas modestas para tareas acotadas de matematicas.
- Base para experimentos de ajuste con recursos limitados: 200 pasos de GRPO y un unico seed documentan un coste de entrenamiento bajo y reproducible.

## Benchmarks y rendimiento

Resultados sobre 500 problemas de GSM8K no vistos, decodificacion greedy sin penalizacion por repeticion (salvo la ultima columna):

| Adaptador | Estricto % | Laxo % | Formato % | Tokens medios | Estricto % con penalizacion por defecto |
|---|---|---|---|---|---|
| Modelo base | 58,2 | 64,4 | 88,4 | 167,8 | 55,8 |
| `lora_rollout` | 68,2 | 68,2 | 99,0 | 174,9 | 58,2 |
| `lora_grpo` | 70,6 | 70,6 | 99,0 | 185,4 | 65,6 |
| `lora_pure_grpo` | 70,8 | 71,8 | 97,8 | 191,9 | 69,6 |
| `lora_trl_grpo` | 71,2 | 71,2 | 98,4 | 192,5 | 61,2 |

Todas las variantes superan al modelo base en exactitud estricta; el autor indica que las diferencias entre adaptadores no son significativas. No se publican resultados de MMLU, HumanEval ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Para el modelo base de 1,5 B en fp16 caben aproximadamente 3-4 GB de pesos, mas el adaptador (unos 37 MB en fp16) y la cache KV; cifra orientativa, no publicada por el autor.
- GPU recomendadas: no especificadas; el ejemplo de uso requiere `device_map="cuda"` y `dtype=torch.float16`.
- GPU de consumo: por tamano del modelo base, es plausible su ejecucion en tarjetas con 6-8 GB o mas, aunque no esta documentado.
- Opciones de despliegue: `transformers` + `peft` (unico flujo documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor reporta costes de generacion en tokens medios (167,8 a 192,5 tokens por problema con `max_new_tokens=512`), pero no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrenamiento | Estricto % (GSM8K) | Licencia |
|---|---|---|---|---|
| `gsm8k-rlvr-adapters` (`lora_pure_grpo`) | 18,5 M entrenables sobre 1,5 B | LoRA + 200 pasos GRPO | 70,8 | no disponible |
| `Qwen/Qwen2.5-1.5B-Instruct` (base) | 1,5 B | SFT/RLHF del autor original | 58,2 | no disponible en esta ficha |
| Otros adaptadores LoRA para GSM8K | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base del que parte: el adaptador mejora 10-13 puntos de exactitud estricta. No se dispone de modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- Un unico modelo base, un unico dataset (GSM8K), un unico seed y solo 200 pasos de RL por adaptador: los resultados no son estadisticamente robustos y el propio autor señala que las diferencias entre adaptadores no son significativas.
- Sensibilidad a la penalizacion por repeticion: con el valor por defecto de Qwen2.5 (`repetition_penalty=1.1`), `lora_rollout` y `lora_trl_grpo` pierden cerca de 10 puntos. Es imprescindible fijar `repetition_penalty=1.0` en `generate`.
- Pensado solo para matematicas escolares y para el formato de prompt exacto con etiquetas think y answer; fuera de ese dominio o formato no hay garantias.
- Riesgo de alucinacion en razonamientos intermedios: la exactitud laxa (71,8 % como maximo) indica que en torno a un 28-30 % de respuestas siguen siendo incorrectas.
- Licencia no declarada en la ficha: antes de uso comercial o redistribucion hay que verificar la licencia del adaptador y la del modelo base.
- Idiomas y contexto no documentados: no hay evaluacion fuera del ingles en el prompt de ejemplo ni limite de contexto publicado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; actualizado el 2026-12-29, creado el 2026-12-21.

## Enlaces

- Hugging Face: https://huggingface.co/MariaGul28/gsm8k-rlvr-adapters
- Repositorio de codigo, respuestas guardadas y paper: https://github.com/Maria-Gul28/Gen-AI-Term-Project
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
