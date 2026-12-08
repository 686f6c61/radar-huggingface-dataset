# AryanSudhirDev/Reforge-1.5B

## Resumen

Reforge-1.5B es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct, desarrollado por AryanSudhirDev y publicado bajo licencia Apache 2.0. No es un modelo fundacional nuevo, sino un especialista en reparación de código Python: recibe una función con errores junto con una descripción del comportamiento esperado y propone una versión corregida que intenta preservar nombres, firmas y requisitos declarados. El repositorio contiene únicamente el adaptador y el tokenizer (unos 0,5 GB), no los pesos completos del modelo base.

El modelo se entrenó mediante LoRA sobre la revisión fijada `2e1fd397ee46e1388853d2af2c993145b0f1098a` de Qwen2.5-Coder-1.5B-Instruct y se distribuye como el checkpoint `balanced-short-v1-seed42-01` en el paso 120. Su relevancia radica en que demuestra que un ajuste fino pequeño y dirigido puede mejorar de forma medible una tarea concreta (reparación de código) sobre un modelo base ya competente, con una reducción drástica de la longitud de las respuestas generadas.

La evaluación publicada es provisional: los resultados de MBPP y MBPP+ están medidos, pero el autor indica que la revisión del código generado sigue pendiente y que la ejecución se registró con `integrity_accepted=false`. El adaptador está pensado para uso local con Transformers y PEFT, no como servicio alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1,5B en el modelo base; el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3072 tokens de prompt como límite práctico del helper de inferencia; contexto nativo del base no indicado en la información disponible |
| Tipos de cuantizacion | no disponible (el helper usa bfloat16 en MPS y float32 en CPU) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2. El ajuste se realizó con LoRA (PEFT), lo que permite cargar el adaptador sobre los pesos base sin duplicar el modelo completo. El checkpoint publicado corresponde a la receta `balanced-short-v1-seed42-01` en el paso 120 de entrenamiento; no se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal es de naturaleza práctica: el adaptador aprende a producir respuestas cortas y centradas en la reparación, lo que se traduce en una reducción del 75,91 % de tokens de salida frente al modelo base en la misma ejecución de evaluación (24 815 frente a 103 010 tokens en 378 respuestas), sin respuestas vacías y sin alcanzar el límite de 384 tokens en ningún caso. El helper de inferencia usa decodificación greedy, semilla 42 y un techo de prompt de 3072 tokens, rechazando entradas largas en lugar de truncarlas.

## Capacidades

- Reparación de código Python: recibe una función defectuosa y una descripción del comportamiento esperado, y propone una función corregida.
- Preservación de firmas y nombres: el adaptador intenta mantener los identificadores y la interfaz originales de la función.
- Generación de texto conversacional y de código, heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Soporte de tool calling y function calling: no documentado explícitamente para el adaptador; disponible en el modelo base según su propia model card.
- Razonamiento multi-paso y uso como agente: no documentado para el adaptador.
- Capacidades multilingües: limitadas al inglés en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reparación asistida en el editor: integrar el adaptador en un flujo local donde el desarrollador pega una función con fallo y una descripción del comportamiento esperado, y recibe una propuesta de corrección para revisar antes de aplicar.
- Limpieza de deuda técnica en repositorios heredados: procesar funciones con errores conocidos y generar parches candidatos que mantengan las firmas originales, reduciendo el riesgo de romper llamadas existentes.
- Generación de tests de regresión a partir de reparaciones: usar la función corregida propuesta como base para escribir casos de prueba que capturen el comportamiento esperado descrito.
- Formación y revisión de código: emplear el adaptador como herramienta didáctica que muestra correcciones concretas sobre ejemplos con bugs, con la ventaja de respuestas cortas y centradas.
- Preprocesado en pipelines de CI: ejecutar el adaptador sobre fragmentos que fallen en análisis estático para obtener una primera propuesta de corrección antes de la revisión humana.
- Prototipado rápido en local: al ser un adaptador de 0,5 GB sobre un base de 1,5B, cabe en equipos de desarrollo modestos y permite iterar sin depender de APIs de pago.
- Evaluación comparativa de recetas de ajuste fino: servir como referencia reproducible para estudiar el efecto de LoRA en tareas de reparación de código.

## Benchmarks y rendimiento

Resultados provisionales de MBPP y MBPP+ (noviembre de 2026), con decodificación greedy, máximo 384 tokens nuevos, techo de prompt de 3072 tokens, semilla 42 y bfloat16 en MPS sobre un Mac local. La cohorte primaria excluye 96 tareas usadas durante el desarrollo.

| Cohorte | Endpoint | Qwen base | Reforge | Cambio (pp) | Tareas ganadas / perdidas |
|---|---|---:|---:|---:|---:|
| Primaria, 282 tareas | Strict MBPP+ | 149/282 (52,84 %) | 165/282 (58,51 %) | +5,67 | 38 / 22 |
| Primaria, 282 tareas | MBPP original | 182/282 (64,54 %) | 194/282 (68,79 %) | +4,26 | 41 / 29 |
| Todas, 378 tareas | Strict MBPP+ | 200/378 (52,91 %) | 219/378 (57,94 %) | +5,03 | 49 / 30 |
| Todas, 378 tareas | MBPP original | 240/378 (63,49 %) | 253/378 (66,93 %) | +3,44 | 52 / 39 |
| Solapamiento con desarrollo, 96 tareas | Strict MBPP+ | 51/96 (53,12 %) | 54/96 (56,25 %) | +3,12 | 11 / 8 |
| Solapamiento con desarrollo, 96 tareas | MBPP original | 58/96 (60,42 %) | 59/96 (61,46 %) | +1,04 | 11 / 10 |

Longitud de respuesta en la misma ejecución:

| Medida | Qwen base | Reforge |
|---|---:|---:|
| Tokens de salida, 378 respuestas | 103 010 | 24 815 |
| Respuestas que alcanzan el límite de 384 tokens | 63 | 0 |
| Respuestas vacías | 0 | 0 |
| Tiempo de generación, incluida carga del modelo | 7354,970 s | 1571,488 s |

Resultados de desarrollo de este checkpoint (paneles usados repetidamente durante la selección de la receta, no son evidencia held-out):

| Panel de desarrollo | Qwen base | Reforge | Cambio |
|---|---:|---:|---|
| Tareas de reparación propias, 72 | 34/72 (47,22 %) | 65/72 (90,28 %) | +31 tareas, +43,06 pp |
| Tareas públicas, 72, solo tres aserciones originales | 39/72 (54,17 %) | 44/72 (61,11 %) | +5 tareas, +6,94 pp |
| Cribado público pequeño MBPP+, 24 | 10/24 (41,67 %) | 14/24 (58,33 %) | +4 tareas, +16,67 pp |

El autor advierte de una caída importante en HumanEval para este checkpoint, cuyos resultados deben leerse junto con los anteriores. Los números de MBPP y MBPP+ son provisionales y no han superado la revisión de integridad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 1,5B parámetros y el adaptador ocupa unos 0,5 GB en disco, por lo que la inferencia en precisión completa requiere del orden de 3-4 GB y menos con cuantización.
- GPU recomendadas: no especificadas en la información disponible; el autor documenta ejecución en Apple Silicon con MPS en bfloat16 y en CPU en float32.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base (1,5B), aunque el adaptador no publica guías de cuantización.
- Opciones de despliegue: Transformers + PEFT (documentado), con el helper `inference.py`; vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador.
- Latencia y throughput: la ejecución de evaluación completa (378 respuestas) tardó 1571,488 s con Reforge frente a 7354,970 s con el base, incluyendo carga del modelo; el autor aclara que son observaciones de una única ejecución, no una medición controlada de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reforge-1.5B | 1,5B (base) + LoRA | 3072 tokens de prompt en el helper | Reparación de código Python | Apache 2.0 | Hugging Face (adaptador) |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible en esta ficha | Modelo base generalista de código | Apache 2.0 | Hugging Face |
| Alternativas comparables de reparación de código | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluación provisional: los resultados de MBPP y MBPP+ están medidos pero no han superado la revisión de integridad (`integrity_accepted=false`); el código generado aún no se ha revisado.
- Caída notable en HumanEval para este checkpoint, según advierte el propio autor.
- No es un modelo fundacional ni una mejora general de codificación: es un especialista en reparación y cada propuesta necesita revisión humana antes de usarse.
- El helper de inferencia solo genera texto: no ejecuta código ni sobrescribe el fichero de entrada.
- Límite práctico de 3072 tokens de prompt; el helper rechaza entradas largas en lugar de truncarlas.
- El prompt libre del helper no fue evaluado como tal; los benchmarks usan prompts idénticos y controlados.
- Idiomas: solo inglés documentado.
- Sesgos y riesgo de alucinación: no documentados específicamente; aplican los del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base y de su revisión fijada.
- Los paneles de desarrollo contienen ejemplos correlacionados y no constituyen evidencia held-out.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/AryanSudhirDev/Reforge-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Revisión fijada del base: `2e1fd397ee46e1388853d2af2c993145b0f1098a`
