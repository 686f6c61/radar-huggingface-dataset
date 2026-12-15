# beileng/rewrite-grm-logic1-fp8

## Resumen

`rewrite-grm-logic1-fp8` es un modelo de recompensa generativo por pares (Pairwise GenRM) desarrollado por el usuario `beileng`, afinado sobre `Qwen/Qwen4-35B-A3B` (arquitectura MoE) y publicado en cuantización FP8. Su tarea es evaluar dos reescrituras candidatas (A y B) de un texto original en chino y emitir un juicio en cuatro niveles (`[[A++]]`, `[[A+]]`, `[[B+]]`, `[[B++]]`) tras un razonamiento intermedio. Está especializado en detectar errores lógicos y factuales en la reescritura de novelas en chino, un caso de uso concreto dentro del pipeline de mejora de modelos de escritura.

El modelo se entrenó mediante LoRA SFT en BF16 (226,5 M de parámetros entrenables) sobre 1.834 ejemplos del dataset `beileng/rewrite-grm-logic-v1`, con un maestro generador denominado 4-Argon. La versión publicada aquí está cuantizada en FP8 con bloques de 128×128, en el mismo formato que la cuantización oficial de `Qwen4-35B-A3B`. Su relevancia radica en servir como modelo de recompensa para una fase posterior de RL (BRPO) del modelo `rewrite4-flash`, y en mostrar un caso de uso muy específico: jueces generativos para tareas de reescritura estilística en chino.

El repositorio ocupa 60,2 GB, tiene licencia Apache 2.0 y está marcado como no apto para todos los públicos por incluir muestras de narrativa para adultos en el entrenamiento y la evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base `Qwen/Qwen4-35B-A3B`, familia `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | No disponible en la información proporcionada |
| Longitud de contexto | 16.384 tokens (valor usado en el comando de servicio recomendado) |
| Tipos de cuantizacion | FP8 con bloques de 128×128; existen versiones BF16 y LoRA del mismo modelo |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos (MoE) de la familia `qwen4_moe`. Sobre esa base se aplicó un ajuste fino con LoRA en BF16, con rangos específicos por proyección: `q_proj=12`, `k_proj=16`, `v_proj=16`, `o_proj=16`, `in_proj_qkv=12`, `in_proj_z=12`, `out_proj=16`, `shared_gate=12`, `shared_up=12`, `shared_down=24` y `expert_down=8`. Los rangos se determinaron con una sonda de rango amplio (R64) de 75 pasos y un análisis de espectro de valores singulares con denoising por teoría de matrices aleatorias. En total, 226,5 M de parámetros entrenables.

El entrenamiento usó 1.834 ejemplos del dataset `beileng/rewrite-grm-logic-v1`, balanceados (917 victorias de A y 917 de B; distribución por niveles 251 / 666 / 667 / 250), con un maestro generador llamado 4-Argon. Se entrenó con entropía cruzada de peso uniforme 1,0 sobre toda la secuencia `think` más el juicio final, en lotes de 8 con 4 ejemplos de victoria A y 4 de victoria B por paso, estratificados por registro y fuerza. Se realizaron 2 épocas (460 pasos), con tasa de aprendizaje 6e-5 y planificador WSD (28 pasos de calentamiento, anneal 1-sqrt de 138 pasos desde el paso 322). La longitud de secuencia fue de 11.520 tokens sin truncamientos. El hardware empleado fue una RTX PRO 6000 Blackwell de 96 GB, a unos 31,5 segundos por paso. La entropía cruzada de la cadena de pensamiento en validación (100 ejemplos) bajó de 1,1744 en el paso 75 a 1,0197 en el paso 460, sin repuntes.

La innovación principal es el formato de salida: el modelo primero emite un análisis y después un juicio de cuatro niveles, lo que permite usarlo como recompensa en RL (BRPO) y como evaluador con trazabilidad del razonamiento.

## Capacidades

- Evaluación por pares de dos reescrituras candidatas (A y B) de un texto original en chino.
- Razonamiento intermedio antes del juicio (cadena de pensamiento con etiquetas think).
- Detección de errores lógicos y factuales: causalidad invertida, contradicciones de personajes o escenario, errores de pronombres y de sujeto/objeto, saltos espacio-temporales o de objetos entre párrafos, errores gramaticales graves y copia literal extensa del original.
- Emisión de un juicio en cuatro niveles (`[[A++]]`, `[[A+]]`, `[[B+]]`, `[[B++]]`), donde `++` indica claramente mejor y `+` ligeramente mejor.
- Integración con plantillas de prompt fijas (`PROMPT_STUDENT_NSFW.txt` y `PROMPT_STUDENT_SFW.txt`) con marcadores `{{JEV_OVERVIEW}}`, `{{ORIGINAL}}`, `{{CAND_A}}` y `{{CAND_B}}`.
- Uso como modelo de recompensa en pipelines de RL: el autor propone tomar ±1 cuando el juicio es `++` y, cuando es `+`, intercambiar A y B y repetir la evaluación, tomando ±1 solo si ambas coinciden y 0 en caso contrario.
- Soporte de decodificación con parser de razonamiento `qwen4` en vLLM.
- Capacidad multilingüe: solo chino según la información disponible.
- No se mencionan capacidades de visión, audio ni tool calling.

## Casos de uso

- Evaluación automática de reescrituras en pipelines de generación de texto: el modelo recibe el original y dos candidatas y devuelve un juicio con razonamiento, lo que permite filtrar o seleccionar automáticamente la mejor salida de un generador de reescrituras en chino.
- Modelo de recompensa en RL (BRPO): el autor lo usa como recompensa para la siguiente fase de entrenamiento de `rewrite4-flash`; la salida de cuatro niveles se convierte en señal ±1 o 0 según la regla descrita.
- Control de calidad editorial de novelas en chino: detecta errores de coherencia lógica y factual entre el original y la reescritura, útil en revisiones previas a publicación.
- Detección de copia literal: el modelo evalúa la coincidencia literal entre candidata y original (a partir del marcador `{{JEV_OVERVIEW}}`), lo que sirve para descartar reescrituras que no cumplen el objetivo de reformulación.
- Evaluación de pares en investigación sobre escritura creativa: permite comparar dos sistemas de reescritura con un juez generativo que explica su decisión.
- Filtrado de datos de entrenamiento: puede usarse para clasificar pares de textos y seleccionar muestras de alta calidad para futuros datasets de reescritura.
- Auditoría de consistencia narrativa: en flujos de edición de novelas, el modelo señala contradicciones de personajes, pronombres o escenario entre capítulos o párrafos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la evaluación está en curso y que los resultados se añadirán tras completar el muestreo en validación.

Sí se publican métricas de entrenamiento (entropía cruzada de la cadena de pensamiento en validación, 100 ejemplos):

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

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El repositorio ocupa 60,2 GB en FP8; con pesos en FP8 y contexto de 16.384 tokens, se requiere un acelerador con al menos 64 GB de memoria para cargar el modelo completo sin cuantización adicional.
- GPU recomendadas: el autor entrenó con una RTX PRO 6000 Blackwell de 96 GB; para inferencia en FP8, una GPU con 80 GB o más (A100 80GB, H100 80GB, RTX PRO 6000 96GB) es la opción natural.
- Cabe en GPU de consumo: no disponible en la información proporcionada. Con 56,8 B de parámetros totales, no es esperable que quepa en GPUs de consumo de 24 GB sin cuantizaciones adicionales no publicadas.
- Opciones de despliegue: vLLM es la opción recomendada por el autor, con el comando `vllm serve beileng/rewrite-grm-logic1-fp8 --served-model-name grm --max-model-len 16384 --language-model-only --trust-remote-code --reasoning-parser qwen4`. Sin `--reasoning-parser qwen4`, las peticiones deben incluir `"skip_special_tokens": false` para no perder la etiqueta de cierre del razonamiento.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rewrite-grm-logic1-fp8` | 56,8 B (MoE, base Qwen4-35B-A3B) | 16.384 | Juez por pares para reescritura de novela en chino | Apache 2.0 | Hugging Face |
| `rewrite-grm-logic1-bf16` | Mismo modelo base | 16.384 (mismo uso) | Igual, en BF16 | Apache 2.0 | Hugging Face |
| `rewrite-grm-logic1-lora` | Adaptador LoRA sobre el base | 16.384 (mismo uso) | Igual, en formato LoRA | Apache 2.0 | Hugging Face |
| `Qwen/Qwen4-35B-A3B` | Modelo base MoE | No disponible | Generación de texto general | No disponible en la información | Hugging Face |

Las tres variantes del mismo modelo (`bf16`, `fp8`, `lora`) son directamente comparables; el resto de alternativas de la misma categoría (jueces generativos para reescritura en chino) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: el entrenamiento se centró en "duelos lógicos" (un texto con errores graves frente a otro sin ellos); el modelo no se ha entrenado específicamente para comparar dos textos sin errores lógicos donde solo cambia el estilo.
- Dependencia del formato: la plantilla de prompt y el formato del resumen JEV son fijos; cambiar la plantilla o el formato de `{{JEV_OVERVIEW}}` degrada el rendimiento.
- Cobertura lingüística: solo se ha entrenado y probado en chino y en el escenario de reescritura de novelas.
- Riesgo de alucinación: no se han publicado métricas de fiabilidad del juicio; el modelo emite razonamiento intermedio que puede contener errores no verificados.
- Contenido para adultos: el entrenamiento y la evaluación incluyen muestras de narrativa para adultos; el modelo está marcado como no apto para todos los públicos y dirigido a investigadores y desarrolladores mayores de 18 años.
- Restricciones de uso: la licencia Apache 2.0 permite uso comercial, pero el autor declara que el modelo es solo para fines de investigación y pide no usarlo para generación ilegal o inapropiada.
- Caveat de producción: sin `--reasoning-parser qwen4` o sin `skip_special_tokens: false`, la etiqueta de cierre del razonamiento se elimina y el razonamiento y el juicio quedan pegados, lo que rompe el parseo de la salida.
- Estado de evaluación: los benchmarks de calidad del juicio están pendientes de publicación; no hay evidencia pública de su precisión frente a anotadores humanos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite-grm-logic1-fp8
- Variante BF16: https://huggingface.co/beileng/rewrite-grm-logic1-bf16
- Variante LoRA: https://huggingface.co/beileng/rewrite-grm-logic1-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-grm-logic-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
