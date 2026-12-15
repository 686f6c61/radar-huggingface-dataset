# beileng/rewrite-grm-logic1-lora

## Resumen

`rewrite-grm-logic1-lora` es un adaptador LoRA de tipo PEFT que convierte a `Qwen/Qwen4-35B-A3B` en un modelo de recompensa generativo por pares (pairwise GenRM) especializado en la tarea de reescritura de novelas en chino para eliminar el llamado "sabor a IA". El autor es `beileng` y el adaptador se publica bajo licencia Apache 2.0, con un tamaño de repositorio de 0,5 GB y un total de 226,5 M de parámetros entrenables.

El modelo recibe una única instrucción de usuario en la que se insertan el texto original y dos candidatos de reescritura (A y B), junto con un resumen de puntuaciones estilísticas y de solapamiento léxico. A continuación genera un bloque de análisis y emite una de cuatro sentencias: `[[A++]]`, `[[A+]]`, `[[B+]]` o `[[B++]]`. La variante `logic1` se centra en detectar errores lógicos y factuales (causalidad invertida, contradicciones de personajes o escenario, errores de pronombres, saltos temporales, errores gramaticales graves y copia literal de pasajes), usando la calidad estilística solo como criterio secundario.

Su relevancia actual radica en que sirve como modelo de recompensa para una fase posterior de aprendizaje por refuerzo BRPO sobre el modelo de reescritura `rewrite4-flash`, y en que demuestra una técnica poco habitual: aplicar LoRA no solo a las capas lineales principales del transformer, sino también a la proyección `down_proj` de los 256 expertos enrutados de cada una de las 40 capas del modelo MoE base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre `Qwen/Qwen4-35B-A3B`, un transformer MoE con 256 expertos enrutados por capa y 40 capas |
| Parametros totales | 226,5 M de parámetros entrenables en el adaptador (el modelo base no se incluye en el repositorio) |
| Parametros activos | No disponible para el adaptador; el modelo base es `Qwen4-35B-A3B` (MoE) |
| Longitud de contexto | 16.384 tokens en la configuración de servicio recomendada (`--max-model-len 16384`); entrenado con secuencias de 11.520 tokens sin truncamientos |
| Tipos de cuantizacion | No disponible en el repositorio LoRA; el autor publica variantes `bf16` y `fp8` del mismo modelo |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`adapter_model.safetensors`, `adapter_config.json` y `experts_down_lora.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen4-35B-A3B`, un modelo MoE con 40 capas y 256 expertos enrutados por capa. El LoRA se aplica en dos bloques diferenciados. Por un lado, un LoRA PEFT estándar sobre diez tipos de capas lineales del tronco, con rangos heterogéneos: `q_proj=12`, `k_proj=16`, `v_proj=16`, `o_proj=16`, `in_proj_qkv=12`, `in_proj_z=12`, `out_proj=16`, `shared_gate=12`, `shared_up=12` y `shared_down=24`, con `alpha = 2 × r`. Por otro, un LoRA específico sobre la proyección `down_proj` de los 256 expertos enrutados de cada capa, con rango `r=8` y factor de escala `alpha/r = 2.0`, almacenado en `experts_down_lora.safetensors` con formas `[256, 8, 512]` y `[256, 2048, 8]`. Esta segunda parte no la carga PEFT de forma nativa y requiere fusionarla manualmente mediante `W_down[e] += 2.0 * B[e] @ A[e]`.

Los rangos se determinaron con un procedimiento empírico: primero se ejecutó una sonda de rango amplio R64 durante 75 pasos y después se fijaron los rangos definitivos a partir del espectro de valores singulares tras aplicar denoising con teoría de matrices aleatorias. El entrenamiento se realizó en BF16 con SFT sobre el conjunto `beileng/rewrite-grm-logic-v1`, que contiene 1.834 ejemplos balanceados (917 victorias de A frente a 917 de B; 251/666/667/250 en las cuatro categorías de sentencia), generados con un profesor denominado 4-Argon. La pérdida es entropía cruzada con peso uniforme 1,0 sobre toda la secuencia que abarca el bloque de análisis y la sentencia final.

El régimen de entrenamiento fue de 2 épocas y 460 pasos, con lotes de 8 ejemplos estrictamente balanceados (4 victorias de A y 4 de B, estratificados por registro y por intensidad de la preferencia), tasa de aprendizaje 6e-5 con planificador WSD (28 pasos de calentamiento y 138 pasos de anillado 1-sqrt desde el paso 322) y una única GPU RTX PRO 6000 Blackwell de 96 GB a unos 31,5 segundos por paso. La validación sobre 100 ejemplos mostró un descenso monotónico de la entropía cruzada del bloque de análisis desde 1,1744 en el paso 75 hasta 1,0197 en el paso 460, sin rebotes, por lo que se seleccionó el último checkpoint.

## Capacidades

- Evaluación comparativa de dos reescrituras de un mismo texto original, con análisis previo y sentencia en cuatro niveles (`A++`, `A+`, `B+`, `B++`).
- Detección de errores lógicos y factuales en la reescritura: causalidad invertida, contradicciones de personajes o escenario, errores de pronombres y de asignación de sujeto y objeto, saltos temporales o de objetos entre párrafos, errores gramaticales graves y copia literal de fragmentos extensos del original.
- Modo de razonamiento explícito: el modelo emite un bloque de análisis delimitado por etiquetas think antes de la sentencia final.
- Integración en bucles de aprendizaje por refuerzo como modelo de recompensa, con una estrategia de voto por pares que se describe en la model card: las sentencias `++` se traducen directamente a ±1, mientras que las sentencias `+` se verifican invirtiendo el orden de A y B y solo se asignan ±1 si ambas evaluaciones coinciden, tomando 0 en caso contrario.
- Soporte de dos plantillas de instrucción, `PROMPT_STUDENT_NSFW.txt` y `PROMPT_STUDENT_SFW.txt`, que esperan los campos `{{JEV_OVERVIEW}}`, `{{ORIGINAL}}`, `{{CAND_A}}` y `{{CAND_B}}`.
- Capacidad multilingüe limitada al chino; no se documenta soporte para otros idiomas.
- No se documenta soporte de tool calling, function calling, visión, audio ni uso como agente autónomo.

## Casos de uso

- Modelo de recompensa en BRPO: el adaptador puntúa pares de reescrituras generadas por `rewrite4-flash` y proporciona la señal de preferencia necesaria para actualizar la política, con la estrategia de doble evaluación para las sentencias `+` que reduce el ruido de las decisiones ambiguas.
- Filtrado de calidad en pipelines de reescritura de novelas: dado un capítulo original y dos versiones producidas por distintos modelos o parámetros de muestreo, el GRM selecciona automáticamente la versión con menos errores lógicos antes de publicarla o de pasarla a revisión humana.
- Detección de errores de continuidad en ficción larga: el modelo compara pasajes reescritos con el original y señala contradicciones de personajes, cambios de escenario o saltos temporales, lo que resulta útil en novelas por entregas con decenas de capítulos.
- Control de regresiones en edición automática: al integrar el GRM en un pipeline de CI editorial, cada nueva versión de un capítulo se compara contra la anterior y se rechaza si la sentencia favorece a la versión previa, evitando que las iteraciones de reescritura degraden la coherencia.
- Evaluación de modelos de reescritura en investigación: el adaptador permite construir conjuntos de evaluación con preferencias etiquetadas de forma automática y reproducible, siempre que se respete la plantilla de instrucción y el formato del resumen JEV.
- Análisis de la calidad de la reescritura en modo SFW: la plantilla `PROMPT_STUDENT_SFW.txt` permite usar el modelo en textos no adultos, útil para equipos que quieran evaluar la eliminación de marcas estilísticas de IA en documentación o narrativa general en chino.
- Selección de candidatos en generación con muestreo múltiple: en lugar de generar una sola reescritura, se generan varias y se usa el GRM como reranker por pares para quedarse con la mejor, aprovechando su ventana de 16.384 tokens para comparar pasajes largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación está en curso y que los resultados se añadirán tras completar el muestreo en múltiples rondas sobre el conjunto de validación. El único dato cuantitativo publicado es la evolución de la entropía cruzada del bloque de análisis en validación:

| Paso | val `cot_ce` | NSFW | SFW |
|---|---|---|---|
| 75 | 1,1744 | 1,172 | 1,178 |
| 150 | 1,0973 | 1,093 | 1,104 |
| 225 | 1,0607 | 1,055 | 1,069 |
| 300 | 1,0400 | 1,034 | 1,048 |
| 375 | 1,0246 | 1,018 | 1,034 |
| 450 | 1,0203 | 1,014 | 1,029 |
| 460 | 1,0197 | 1,014 | 1,029 |

## Requisitos de hardware

- El repositorio LoRA ocupa 0,5 GB, pero la inferencia requiere cargar el modelo base `Qwen/Qwen4-35B-A3B` completo más el adaptador fusionado.
- VRAM estimada para el modelo base en BF16: no disponible en la documentación proporcionada. La variante `fp8` publicada por el autor reduce el requisito respecto a `bf16`.
- GPU de entrenamiento documentada: 1 × RTX PRO 6000 Blackwell de 96 GB, con un rendimiento de aproximadamente 31,5 segundos por paso para lotes de 8 y secuencias de 11.520 tokens.
- GPU recomendadas para inferencia: no disponibles en la información proporcionada. Por el tamaño del modelo base (MoE de 35B con 256 expertos por capa), no cabe en GPUs de consumo habituales en BF16.
- Opciones de despliegue: el autor recomienda `vllm serve beileng/rewrite-grm-logic1-fp8` con `--served-model-name grm --max-model-len 16384 --language-model-only --trust-remote-code --reasoning-parser qwen4`.
- Advertencia de despliegue: si no se usa `--reasoning-parser qwen4`, las peticiones deben incluir `"skip_special_tokens": false`; de lo contrario, el cierre del bloque de análisis se elimina y el razonamiento queda concatenado con la sentencia.
- Latencia y throughput de inferencia: no disponibles.
- La parte `experts_down_lora.safetensors` no la carga PEFT de forma nativa; es necesario fusionarla manualmente antes de servir el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rewrite-grm-logic1-lora` | 226,5 M entrenables sobre Qwen4-35B-A3B | 16.384 tokens en servicio | GenRM por pares para reescritura de novelas en chino | Apache 2.0 | Hugging Face, adaptador LoRA |
| `rewrite-grm-logic1-bf16` | Mismo adaptador fusionado en BF16 | No disponible | Misma tarea, pesos fusionados | Apache 2.0 | Hugging Face |
| `rewrite-grm-logic1-fp8` | Mismo adaptador fusionado en FP8 | No disponible | Misma tarea, pesos fusionados en FP8 | Apache 2.0 | Hugging Face |
| Modelos de recompensa genéricos (p. ej. basados en Qwen o Llama) | No disponible | No disponible | Preferencia generalista | Variable | No disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de recompensa, ya que la evaluación del autor está en curso.

## Limitaciones y advertencias

- El entrenamiento se centró en "duelos lógicos" donde una de las dos reescrituras contiene un error grave y la otra no; el modelo no ha sido entrenado específicamente para discriminar entre dos reescrituras correctas que solo difieren en estilo.
- El formato de entrada es fijo: cambiar la plantilla de instrucción o el formato del resumen JEV degrada el rendimiento.
- Solo se ha entrenado y probado en chino y en el dominio de reescritura de novelas; no hay evidencia de generalización a otros idiomas o tareas.
- Los datos de entrenamiento y evaluación incluyen muestras de narrativa adulta (NSFW); el modelo está marcado como `not-for-all-ages` y dirigido a investigadores y desarrolladores mayores de 18 años.
- El autor declara que el modelo es solo para investigación y pide no usarlo para generación ilegal o que infrinja normas.
- Riesgo de alucinación en el análisis previo a la sentencia: el bloque de razonamiento puede contener afirmaciones sobre el texto original o los candidatos que no se correspondan con el contenido real, aunque la sentencia final suele ser más estable.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el uso comercial está condicionado por la licencia del modelo base `Qwen/Qwen4-35B-A3B`, que debe verificarse por separado.
- El repositorio no incluye los pesos del modelo base; es imprescindible descargarlo aparte y fusionar el LoRA, incluida la parte de expertos, antes de la inferencia.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- No se han publicado resultados de benchmarks ni métricas de precisión de la sentencia, lo que impide estimar su fiabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite-grm-logic1-lora
- Variante BF16: https://huggingface.co/beileng/rewrite-grm-logic1-bf16
- Variante FP8: https://huggingface.co/beileng/rewrite-grm-logic1-fp8
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-grm-logic-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
