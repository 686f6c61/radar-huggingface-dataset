# AbraCadabrA24536/mamaylm-4b-uk-math5-lora

## Resumen

`mamaylm-4b-uk-math5-lora` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, una variante de Gemma 3 de 4.000 millones de parametros adaptada al ucraniano por el INSAIT Institute. El adaptador lo publica el usuario `AbraCadabrA24536` y esta especializado en la resolucion de problemas de matematicas de quinto curso del sistema educativo ucraniano, con un formato de respuesta estructurado en dos fases: un plan en lenguaje natural seguido de codigo Python que computa la respuesta.

El problema que aborda es concreto: los modelos generalistas de 4B fallan con frecuencia en aritmetica escolar cuando se les exige mostrar el razonamiento y dar un resultado canonico. El autor genera datos sinteticos destilados de Qwen3-8B, los verifica ejecutando el codigo Python en un entorno aislado y solo conserva los pares cuya salida coincide con la respuesta de referencia (`pred == gold`). Sobre esa base entrena un LoRA con `SFTTrainer` y `train_on_responses_only`.

La relevancia es doble. Por un lado, demuestra una metodologia reproducible de destilacion con verificacion ejecutable para matematicas de dominio acotado. Por otro, el salto medido es notable: 97,71% de acierto en el split de validacion (299/306) frente al 68,30% (209/306) del modelo base con prompting zero-shot, es decir, +29,41 puntos porcentuales. El repositorio pesa 0,2 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre atencion y MLP |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es un subconjunto (r=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens durante el entrenamiento (max_seq_length); el contexto nativo del base Gemma 3-4B es mayor, pero no se documenta aqui |
| Tipos de cuantizacion | El base se entreno en cuantizacion 4-bit via Unsloth; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ucraniano (dominio del dataset); el base MamayLM esta adaptado al ucraniano |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 3-4B-IT a traves de la variante ucraniana MamayLM del INSAIT Institute. La configuracion LoRA usa rango `r=16`, `lora_alpha=16`, `lora_dropout=0.05` y modulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`, es decir, cubre tanto la atencion como las proyecciones del bloque feed-forward. El entrenamiento emplea `trl.SFTTrainer` con `train_on_responses_only`, de modo que la perdida se calcula unicamente sobre las respuestas y no sobre los prompts.

Los datos proceden de soluciones sinteticas paso a paso destiladas de Qwen3-8B sobre problemas de matematicas de quinto curso ucraniano, con formato "1. Plan + 2. Codigo Python". Cada fragmento de codigo se ejecuta en un sandbox (`SafeFraction`, `Decimal`, `math`) y solo se conservan los pares cuya salida canonica coincide con la respuesta de referencia. Se sobremuestrean los temas dificiles (`D-MUL10`, `F-MIXED`, `F-REDUCE`, `N-GCD`, `N-ROUND`, `U-MASS`, `D-ADD`) y los casos de error tipicos recogidos en `typical_errors_dpo_pairs.csv`. Los hiperparametros son `epochs=1.5`, `batch_size=16` (8 x 2 de acumulacion de gradiente), `lr=8e-5`, scheduler `cosine`, `warmup_steps=10`, `adamw_8bit` y `max_seq_length=1024`.

## Capacidades

- Resolucion de problemas aritmeticos de nivel de quinto curso en ucraniano: multiplicacion y division con decimales, fracciones mixtas, reduccion de fracciones, maximo comun divisor, redondeo, conversiones de masa y sumas con decimales.
- Generacion de razonamiento estructurado en dos fases: un plan en lenguaje natural seguido de codigo Python ejecutable que computa el resultado.
- Verificabilidad: al producir codigo Python, la respuesta puede validarse ejecutandolo, lo que reduce el riesgo de aritmetica erronea si se dispone de un interprete en el pipeline.
- Capacidades heredadas del base Gemma 3-4B-IT: generacion de texto, comprension lectora y conversacion multi-turno en ucraniano.
- Soporte de tool calling y function calling: no documentado en el adaptador; depende de las capacidades del base, no verificadas aqui.
- Capacidades de agente y razonamiento multi-paso: limitadas al flujo plan + codigo descrito; no se documenta un modo de agente general.
- Capacidades multilingues: el adaptador esta entrenado solo en ucraniano; el base MamayLM esta orientado al ucraniano.
- Modo thinking, vision o audio: no documentado.

## Casos de uso

- Correccion automatica de ejercicios escolares: el adaptador puede recibir un problema de matematicas de quinto curso y devolver un plan mas codigo Python verificable, lo que permite a un corrector automatico comparar la salida ejecutada con la respuesta del alumno y detectar el paso exacto donde falla.
- Generacion de soluciones paso a paso para plataformas educativas: dado su 97,71% de acierto en el split de validacion de 306 tareas, es adecuado para poblar bancos de ejercicios resueltos en ucraniano con explicaciones intermedias.
- Tutoria conversacional de matematicas en ucraniano: integrado en un chat de apoyo escolar, el modelo puede explicar el procedimiento y ofrecer el calculo en codigo para que el estudiante lo ejecute y compruebe.
- Validacion de pipelines de datos sinteticos: el propio flujo de verificacion (ejecutar el codigo y comparar con la respuesta de referencia) sirve como componente de control de calidad en la generacion de datasets matematicos.
- Prototipado de asistentes educativos en ucraniano de bajo coste: con 4B de parametros y un adaptador de 0,2 GB, puede desplegarse en hardware modesto para demos y pruebas de concepto en colegios o edtech.
- Investigacion sobre destilacion con verificacion ejecutable: el adaptador y su metodologia (filtrado `pred == gold`, sobremuestreo de casos dificiles) son un punto de partida reproducible para replicar el enfoque en otros idiomas o niveles educativos.
- Evaluacion comparativa de tecnicas de SFT: sirve como referencia para medir el efecto de LoRA con `train_on_responses_only` frente a prompting zero-shot en tareas aritmeticas acotadas.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| Split de validacion propio (`val_split.csv`, 306 tareas) | `mamaylm-4b-uk-math5-lora` | 97,71% (299/306) |
| Split de validacion propio (`val_split.csv`, 306 tareas) | `MamayLM-4B` base con prompting zero-shot | 68,30% (209/306) |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible. La unica metrica reportada es la exactitud en el split de validacion propio del autor, por lo que no es directamente comparable con resultados publicados de otros modelos en benchmarks academicos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3-4B en 4-bit ocupa aproximadamente 2,5-3 GB de VRAM; en 8-bit, unos 4,5 GB; en fp16, unos 8 GB. El adaptador LoRA anade un sobrecoste minimo (0,2 GB en disco).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 permite cargar el base en fp16 con margen; una RTX 3060 de 12 GB o incluso una de 8 GB basta para cuantizaciones 4-bit.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM usando cuantizacion 4-bit.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con `transformers` + `peft` sobre el base; para servir en produccion puede fusionarse con el base y exportarse a vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles. El entrenamiento uso `max_seq_length=1024`, lo que sugiere respuestas cortas y latencia baja en inferencia, pero no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mamaylm-4b-uk-math5-lora` | 4B (base) + LoRA r=16 | 1024 tokens en entrenamiento | SFT especializado en matematicas ucranianas de 5º curso | no disponible | Hugging Face (0 descargas, 0 likes) |
| `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0` | 4B | no disponible | Modelo base ucraniano de proposito general | no disponible | Hugging Face |
| Gemma 3-4B-IT (Google) | 4B | no disponible | Modelo generalista multilingue | Gemma Terms of Use | Hugging Face, Kaggle |

La comparativa con modelos especializados en matematicas de otros idiomas (por ejemplo, variantes de Qwen2.5-Math o DeepSeek-Math) no esta disponible en la informacion proporcionada, y las diferencias de idioma y de conjunto de evaluacion impedirian una comparacion directa fiable.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para matematicas de quinto curso en ucraniano; su rendimiento fuera de ese dominio o idioma no esta documentado y probablemente sea deficiente.
- El 97,71% de acierto se mide en el split de validacion del propio autor (306 tareas), no en un benchmark independiente; puede existir sobreajuste al formato y a la distribucion de los datos sinteticos.
- Los datos de entrenamiento son sinteticos, destilados de Qwen3-8B y filtrados por ejecucion de codigo; los errores que el filtro no detecte (por ejemplo, planes incorrectos con codigo correcto) pueden haberse propagado.
- Riesgo de alucinacion en la fase de plan: el modelo puede describir un procedimiento erroneo aunque el codigo Python asociado sea correcto, lo que afecta a la utilidad pedagogica.
- La licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial esta permitido; ademas, el modelo base Gemma 3 esta sujeto a los terminos de Google, que deben respetarse.
- El contexto de entrenamiento es de 1024 tokens, insuficiente para problemas largos o conversaciones multi-turno extensas.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad; debe tratarse como un experimento de investigacion, no como un componente listo para produccion.
- El formato de salida esperado (plan + codigo Python) exige un interprete en el pipeline para aprovechar la verificabilidad; sin el, la ventaja frente al base se reduce.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbraCadabrA24536/mamaylm-4b-uk-math5-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- Gemma 3 (Google): https://huggingface.co/google/gemma-3-4b-it
