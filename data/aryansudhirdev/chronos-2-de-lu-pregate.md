# AryanSudhirDev/chronos-2-de-lu-pregate

## Resumen

Reforge-1.5B es un adaptador LoRA (Low-Rank Adaptation) construido sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por AryanSudhirDev. No se trata de un modelo fundacional nuevo, sino de un especialista en reparación de código Python: recibe una función con errores junto con una descripción del comportamiento esperado y propone una versión corregida que intenta preservar nombres, firmas y requisitos declarados. El repositorio de Hugging Face se publica bajo el identificador `AryanSudhirDev/chronos-2-de-lu-pregate`, aunque la model card lo denomina internamente Reforge-1.5B.

El adaptador contiene 119.477.664 parámetros en formato safetensors (aproximadamente 0,5 GB de repositorio) y se carga sobre el checkpoint fijado del modelo base en la revisión `2e1fd397ee46e1388853d2af2c993145b0f1098a`. La arquitectura subyacente es la del transformer decoder-only de Qwen2.5-Coder-1.5B, con una ventana de contexto heredada del modelo base (32.768 tokens según la familia Qwen2.5, aunque la model card no la declara explícitamente para este adaptador).

Su relevancia radica en que demuestra una mejora medible y acotada sobre el modelo base en tareas de reparación de código, con un incremento de +5,67 puntos porcentuales en el endpoint estricto MBPP+ sobre el cohorte primario de 282 tareas, y una reducción del 75,91% en tokens de salida generados. Los resultados son provisionales y no han sido validados con `integrity_accepted=true`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 119.477.664 (adaptador LoRA); el base Qwen2.5-Coder-1.5B tiene ~1.500 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no declarada en la model card; el base Qwen2.5 soporta hasta 32.768 tokens (dato del modelo base, no confirmado para el adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de Qwen2.5) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Revision fijada del base | 2e1fd397ee46e1388853d2af2c993145b0f1098a |
| Checkpoint | balanced-short-v1-seed42-01, paso 120 |
| Tamano del repositorio | 0,5 GB |
| Pipeline | text-generation |
| Descargas | 6172 |
| Likes | 2 |

## Arquitectura y entrenamiento

Reforge-1.5B es un adaptador LoRA de bajo rango entrenado sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El adaptador no modifica la arquitectura del base; añade matrices de bajo rango a determinadas capas para especializar el comportamiento en reparación de código Python. El repositorio incluye el adaptador y el tokenizer, pero no los pesos completos del base, que se descargan por separado desde el checkpoint fijado.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí indica que el checkpoint seleccionado corresponde a la receta `balanced-short-v1-seed42-01` en el paso 120, y que durante el desarrollo se emplearon paneles de evaluación propios (72 tareas de reparación autoradas, 72 tareas públicas y una criba de 24 tareas MBPP+). El entrenamiento parece orientado a producir respuestas más cortas: en la evaluación comparativa el adaptador generó 24.815 tokens frente a 103.010 del base, sin que ninguna respuesta alcanzara el límite de 384 tokens (frente a 63 del base). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reparación de código Python: recibe una función con errores y una descripción del comportamiento esperado, y propone una función corregida que preserva nombres, firmas y requisitos.
- Generación de texto conversacional (heredada del base Qwen2.5-Coder-Instruct).
- Generación de código Python en general, aunque el adaptador está especializado en reparación y no debe considerarse una mejora general de codificación.
- Salidas más concisas: produce respuestas notablemente más cortas que el base en tareas de reparación, sin alcanzar el límite de 384 tokens en la evaluación realizada.
- No se documenta soporte de tool calling ni function calling específico del adaptador.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés (`language: en`).
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Reparación asistida de funciones Python en el editor: el adaptador recibe el código defectuoso y una descripción del comportamiento esperado, y devuelve una propuesta corregida que el desarrollador revisa antes de aplicar. Es adecuado porque mantiene firmas y nombres originales, lo que reduce el riesgo de romper llamadas existentes.
- Revisión de parches en pipelines de CI: integrado como paso previo a la revisión humana, puede generar una propuesta de corrección para tests que fallan, con la ventaja de que sus respuestas son cortas (sin alcanzar el límite de 384 tokens en la evaluación) y por tanto baratas de procesar.
- Docencia y formación en Python: dado un fragmento con errores y una explicación del objetivo, el modelo propone una versión corregida que el estudiante puede comparar con la suya, aprovechando que el adaptador fue entrenado específicamente para preservar los requisitos declarados.
- Migración de código legacy: para funciones con bugs conocidos y comportamiento documentado, el adaptador puede generar una propuesta de corrección que respete la interfaz original, útil en bases de código donde cambiar firmas es costoso.
- Generación de candidatos de parche en herramientas de análisis estático: el adaptador puede alimentar un sistema que combine sus propuestas con las de otros modelos o con verificación automática de tests, dado su bajo coste de inferencia (24.815 tokens para 378 tareas frente a 103.010 del base).
- Prototipado rápido en local: al ser un adaptador de 0,5 GB sobre un base de 1,5B, puede ejecutarse en CPU o en Apple Silicon con MPS en bfloat16, lo que permite experimentar sin GPU dedicada, según el helper `inference.py` incluido.

## Benchmarks y rendimiento

Resultados provisionales de noviembre de 2026 sobre MBPP y MBPP+, con decodificación greedy, máximo 384 tokens nuevos, techo de prompt de 3072 tokens, semilla 42 y MPS bfloat16 en un Mac local. El estado es provisional: `integrity_accepted=false`.

| Cohorte | Endpoint | Qwen base | Reforge | Cambio (pp) | Cambio relativo | Tareas ganadas / perdidas |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Primario, 282 tareas | Strict MBPP+ | 149/282 (52,84%) | 165/282 (58,51%) | +5,67 | +10,74% | 38 / 22 |
| Primario, 282 tareas | MBPP original | 182/282 (64,54%) | 194/282 (68,79%) | +4,26 | +6,59% | 41 / 29 |
| Todas, 378 tareas | Strict MBPP+ | 200/378 (52,91%) | 219/378 (57,94%) | +5,03 | +9,50% | 49 / 30 |
| Todas, 378 tareas | MBPP original | 240/378 (63,49%) | 253/378 (66,93%) | +3,44 | +5,42% | 52 / 39 |
| Solapamiento de desarrollo, 96 tareas | Strict MBPP+ | 51/96 (53,12%) | 54/96 (56,25%) | +3,12 | +5,88% | 11 / 8 |
| Solapamiento de desarrollo, 96 tareas | MBPP original | 58/96 (60,42%) | 59/96 (61,46%) | +1,04 | +1,72% | 11 / 10 |

Longitud de respuesta en la misma ejecución:

| Medida | Qwen base | Reforge |
| --- | ---: | ---: |
| Tokens de salida, 378 respuestas | 103.010 | 24.815 |
| Respuestas que alcanzan el límite de 384 tokens | 63 | 0 |
| Respuestas vacías | 0 | 0 |
| Tiempo de generación (incluye carga) | 7354,970 s | 1571,488 s |

Resultados de desarrollo del checkpoint (paneles usados repetidamente durante el desarrollo, no son evidencia held-out):

| Panel de desarrollo | Qwen base | Reforge | Cambio |
| --- | ---: | ---: | --- |
| Tareas de reparación autoradas, 72 | 34/72 (47,22%) | 65/72 (90,28%) | +31 tareas, +43,06 pp, +91,18% relativo |
| Tareas públicas, 72, solo tres aserciones originales | 39/72 (54,17%) | 44/72 (61,11%) | +5 tareas, +6,94 pp, +12,82% relativo |
| Criba pequeña MBPP+, 24 | 10/24 (41,67%) | 14/24 (58,33%) | +4 tareas, +16,67 pp, +40,00% relativo |

La model card indica que los resultados de HumanEval muestran una caída grande para este checkpoint, pero no proporciona las cifras en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,5 GB; los pesos del base Qwen2.5-Coder-1.5B se descargan aparte (aproximadamente 3 GB en fp16, menos en cuantización de 8 o 4 bits).
- Inferencia en CPU con float32 y en Apple Silicon con MPS en bfloat16, según el helper `inference.py` incluido.
- Cabe en GPU consumer: un base de 1,5B en fp16 requiere del orden de 3-4 GB de VRAM, por lo que es viable en RTX 3060, RTX 4060, RTX 4090 y similares. No se dispone de cifras oficiales de VRAM en la model card.
- Opciones de despliegue documentadas: Transformers + PEFT (carga del adaptador sobre el base) y el helper `inference.py` con soporte de `--device cpu`, `--device mps` y `--offline`.
- No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: la model card reporta 1571,488 s para 378 tareas en MPS bfloat16 (incluyendo carga del modelo), frente a 7354,970 s del base, pero advierte que son observaciones de una ejecución no controlada y no una medición de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Reforge-1.5B (este) | 119,5 M de adaptador LoRA sobre base de ~1,5B | no declarado (base hasta 32.768) | Reparación de código Python | apache-2.0 | Hugging Face, PEFT |
| Qwen2.5-Coder-1.5B-Instruct (base) | ~1,5B | 32.768 | Codificación general e instrucciones | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | ~7B | 32.768 | Codificación general | apache-2.0 | Hugging Face |

La comparación directa más relevante es con su propio modelo base: en el cohorte primario estricto MBPP+, Reforge obtiene 165/282 frente a 149/282 del base (+5,67 pp), con un 75,91% menos de tokens de salida. No se dispone de datos comparativos con otros adaptadores de reparación de código en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son provisionales: la revisión del código generado está pendiente y la ejecución se registra con `integrity_accepted=false`. No deben tratarse como evidencia validada.
- Los paneles de desarrollo se usaron repetidamente para elegir la receta, contienen ejemplos correlacionados y no son evidencia held-out.
- La model card reporta una caída grande en HumanEval para este checkpoint, sin cifras disponibles; el adaptador no es una mejora general de codificación.
- El adaptador está especializado en reparación de código Python y no debe usarse como sustituto general del modelo base para otras tareas de programación.
- Toda reparación propuesta requiere revisión humana antes de su uso; el helper `inference.py` solo genera texto, nunca ejecuta código ni sobrescribe el archivo de entrada.
- Idioma limitado al inglés (`language: en`); no se declaran capacidades multilingües.
- No se documentan sesgos conocidos ni tasas de alucinación específicas.
- El identificador del repositorio (`chronos-2-de-lu-pregate`) no coincide con el nombre usado en la model card (Reforge-1.5B), lo que puede generar confusión al descargar o referenciar el modelo.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse también la licencia del modelo base Qwen2.5-Coder-1.5B-Instruct.
- No se incluye servicio de inferencia alojado ni API de pago; el despliegue requiere descargar el base y cargar el adaptador localmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AryanSudhirDev/chronos-2-de-lu-pregate
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Revisión fijada del base: `2e1fd397ee46e1388853d2af2c993145b0f1098a`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
