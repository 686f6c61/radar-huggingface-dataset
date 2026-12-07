# ncwade/Inkling-2-Mini-Wargaming

## Resumen

Inkling-2-Mini-Wargaming es un ajuste fino (fine-tuning) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario ncwade bajo licencia Apache 2.0. Se trata de un modelo especializado en tareas de estado mayor militar y operaciones tácticas, entrenado para funcionar dentro del arnés de evaluación Wargaming sobre los videojuegos Hex of Steel y Sea Power: Naval Combat in the Missile Age. El modelo base es una arquitectura MoE de 26,4 mil millones de parámetros totales con aproximadamente 5 mil millones de parámetros activos, 24 capas físicas y capas intermedias en bucle (6-17).

El ajuste se realizó mediante QLoRA de 4 bits durante una época sobre un conjunto de 1.183 filas de entrenamiento y 144 de validación, con particionado estricto sin fuga de datos frente a escenarios retenidos. El resultado se fusionó en BF16 y se cuantizó a Q4_K_M-UD para reducir el consumo de memoria y permitir la coexistencia del modelo con el juego Sea Power en ejecución bajo Proton/DXVK en una máquina con 62 GiB de memoria unificada.

Su relevancia radica en que demuestra un flujo completo de ajuste fino, cuantización y despliegue de un MoE de gran tamaño en hardware de consumo (AMD Strix Halo), con decodificación especulativa DFlash2 y un rendimiento medido de 51,7-58,0 tokens por segundo en decodificación de un solo slot. No obstante, es un modelo de nicho orientado exclusivamente a flujos de trabajo estructurados de estado mayor en wargames, no un asistente de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 24 capas físicas y capas intermedias en bucle (6-17) |
| Parametros totales | 26,4 mil millones |
| Parametros activos | Aproximadamente 5 mil millones (MoE) |
| Longitud de contexto | 65.536 tokens (configurado en el servidor de referencia con `--ctx-size 65536`) |
| Tipos de cuantizacion | Q4_K_M-UD (expertos MoE en Q4_K_M, atención y embeddings en Q8_0); adaptador QLoRA de 4 bits sin fusionar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal de 17 GiB, 5,56 BPW); adaptador PEFT sin fusionar de 1,6 GiB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Inkling-2-Mini: un transformer con mezcla de expertos (MoE) de 26,4 mil millones de parámetros totales, de los cuales aproximadamente 5 mil millones están activos por token. La estructura incluye 24 capas físicas con capas intermedias en bucle entre la 6 y la 17, un diseño poco habitual que reutiliza bloques intermedios para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros.

El ajuste fino se realizó con QLoRA de 4 bits durante una época (148 pasos, acumulación de gradiente de 8, rango 16, alpha 32, 405.110.784 parámetros entrenables, el 1,51 % del total, longitud máxima de secuencia de 6144) usando Unsloth 2026.11.12 y ROCm 7.2.4 sobre un AMD Ryzen AI MAX+ 395 con Radeon 8060S (Strix Halo, gfx1151). El conjunto de datos consta de 1.183 filas de entrenamiento (752 con esfuerzo de razonamiento "none" y 431 con "low") y 144 de validación, recolectadas de trayectorias de profesor filtradas por validador y trayectorias on-policy, con particionado de cero fuga frente a escenarios retenidos de la puerta B. Las pérdidas finales fueron train_loss = 0,1025 y eval_loss = 0,06298. El checkpoint fusionado se cuantizó con llama-quantize a Q4_K_M-UD, manteniendo atención, embeddings y capa de salida en Q8_0.

## Capacidades

- Generación de informes de situación estructurados en JSON a partir de observaciones filtradas por niebla de guerra.
- Redacción de órdenes tácticas en borrador y alertas de monitorización, validadas por esquemas deterministas del arnés.
- Razonamiento multi-paso dentro de flujos de estado mayor, con modos de esfuerzo de razonamiento "none" y "low".
- Anclaje de entidades (entity grounding): en las pruebas retenidas citó 25 entidades únicas frente a las 15 de la referencia basada en Gemini, y 50/50 en el caso de entidades hijas.
- Soporte de decodificación especulativa mediante el borrador DFlash2 compatible, con tasas de aceptación de 0,59-0,86.
- Ejecución en llama.cpp/llama-server con plantilla Jinja, caché KV cuantizada en q8_0 y servicio paralelo de 3 slots.
- Capacidades multilingües: no disponible.
- No se documentan capacidades de visión, audio ni tool calling genérico fuera del arnés Wargaming.

## Casos de uso

- Generación de informes de situación en wargames: el modelo produce briefings JSON estructurados a partir de observaciones filtradas por niebla de guerra, validados por el esquema del arnés Wargaming, lo que permite integrarlo en bucles de decisión automatizados sobre Hex of Steel y Sea Power.
- Redacción de órdenes tácticas en borrador: genera directivas consolidadas (en las pruebas produjo 2, 2 y 1 directivas en tareas de órdenes) que un operador humano revisa antes de ejecutar, reduciendo el tiempo de planificación.
- Monitorización y alertas: al procesar observaciones continuas del juego, puede emitir alertas estructuradas sobre cambios en el teatro de operaciones, aprovechando su contexto de 65.536 tokens para mantener el histórico de la partida.
- Evaluación de modelos de razonamiento táctico: sirve como banco de pruebas reproducible para comparar estrategias de ajuste fino, cuantización y decodificación especulativa en hardware de consumo.
- Despliegue en hardware unificado de consumo: con 17 GiB en Q4_K_M-UD, cabe en una máquina Strix Halo de 62 GiB de memoria unificada y puede convivir con el juego en ejecución bajo Proton/DXVK, algo inviable con modelos de este tamaño en FP16.
- Investigación en decodificación especulativa: la combinación con el borrador DFlash2 Q8_0 permite medir tasas de aceptación y aceleraciones (2,18x y 2,27x frente a Q8 sin fusionar más LoRA) en un caso real de MoE con capas en bucle.
- Arnés de evaluación de agentes: integrado en el repositorio inkling-wargaming-lab, permite reproducir suites de regresión congeladas (12/12 y 23/23 PASS) para validar cambios en el pipeline.

## Benchmarks y rendimiento

| Suite | Resultado | Latencia | Tokens | Aceleración vs. Q8 + LoRA sin fusionar |
|---|---|---|---|---|
| m4_heldout_openai_compat (esfuerzo "off") | 12/12 PASS (8/8 recall) | 83,3 s (5,8-9,6 s) | 105-279 | 2,18x |
| m4_heldout_openai_compat (esfuerzo "low") | 12/12 PASS (8/8 recall) | 104,7 s (7,2-11,8 s) | 160-326 | 1,95x |
| staff_quality_openai_compat (esfuerzo "off") | 23/23 PASS | 129,4 s (4,5-8,4 s) | No disponible | 2,27x |

En la prueba de coexistencia en vivo con Sea Power bajo DXVK (11 tareas de la puerta A más tareas no vistas de la puerta B, con 62 GiB de memoria unificada, contexto de 65.536, 3 slots paralelos y decodificación especulativa DFlash2): 11/11 SUCCEEDED (100 %), 0 temas duplicados no propuestos, 0 fallos de memoria (46 GiB usados, 15 GiB disponibles). En anclaje de entidades de la puerta B no vista: 25 entidades únicas del XO frente a 15 de la referencia (167 %), y 50/50 entidades hijas (100 %). La decodificación especulativa DFlash2 alcanzó una aceptación de borrador de 0,59-0,86 (longitud media de 5,13-7,04 sobre un máximo de 7) y 51,7-58,0 tokens por segundo en decodificación de un solo slot.

## Requisitos de hardware

- VRAM/memoria estimada: 17 GiB para el archivo Q4_K_M-UD; en las pruebas se usaron 46 GiB de memoria unificada con contexto de 65.536, 3 slots y el juego en ejecución, dejando 15 GiB libres.
- GPU recomendadas: AMD Ryzen AI MAX+ 395 con Radeon 8060S (Strix Halo, gfx1151) es el hardware de referencia validado con ROCm 7.2.4. Para GPUs discretas se requiere al menos 20-24 GB de VRAM para el modelo cuantizado con contexto reducido; no se han publicado pruebas en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en soluciones de memoria unificada de 62 GiB o superiores; en GPUs discretas de 24 GB (RTX 4090) cabría el modelo con contexto limitado, aunque no está validado.
- Opciones de despliegue: llama.cpp / llama-server con ROCm, con flags `--flash-attn on`, `--jinja`, caché KV q8_0 y decodificación especulativa `--spec-type draft-dflash2` junto al borrador Q8_0. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: 51,7-58,0 tok/s en decodificación de un solo slot con DFlash2; latencias por tarea de 4,5-11,8 s en las suites de regresión con salidas de hasta 768 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Wargaming | 26,4B totales / ~5B activos | 65.536 | Apache 2.0 | GGUF en Hugging Face | Ajuste especializado en wargaming con DFlash2 |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / ~5B activos | No disponible | No disponible | Hugging Face | Modelo base sin ajuste; capacidades generales no documentadas aquí |
| Referencia Gemini (XO + hijo) | No disponible | No disponible | Propietaria | API | Usada como línea base en la prueba de anclaje de entidades; el modelo la superó en entidades únicas (25 vs. 15) |

No se dispone de datos de benchmarks comparativos adicionales con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: diseñado exclusivamente para flujos de trabajo estructurados de estado mayor en wargames; no es un asistente de propósito general y su uso fuera de ese contexto no está validado.
- Las salidas son recomendaciones en borrador validadas por esquemas deterministas del arnés; el modelo no ejecuta acciones de juego directamente.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de tasas de alucinación fuera de las suites de regresión del arnés.
- Idiomas soportados no documentados; se desconoce su comportamiento fuera del inglés.
- Sesgos conocidos: no disponible.
- Entrenamiento con solo 1.183 filas y una época, lo que limita la generalización a escenarios distintos de los de las puertas A y B del arnés.
- El adaptador QLoRA sin fusionar requiere hardware y software específicos (Unsloth, ROCm 7.2.4) para su reproducción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus condiciones deben verificarse por separado.
- El despliegue validado depende de llama.cpp con ROCm y del borrador DFlash2; no hay soporte documentado para otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ncwade/Inkling-2-Mini-Wargaming
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del arnés Wargaming: https://github.com/ncwade/Wargaming
- Repositorio del laboratorio de entrenamiento: https://github.com/ncwade/inkling-wargaming-lab
- Configuración del router de llama-server: https://github.com/ncwade/inkling-wargaming-lab/blob/main/train/models-preset.ini
