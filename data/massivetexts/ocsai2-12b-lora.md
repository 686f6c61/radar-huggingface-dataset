# massivetexts/ocsai2-12B-lora

## Resumen

Ocsai 2 (Gemma 4 12B) es un adaptador LoRA de rango 64 sobre el modelo base google/gemma-4-12B-it, desarrollado por massivetexts, que puntúa la originalidad de respuestas a pruebas de creatividad (tareas de usos alternativos y similares) en una escala de 1 a 5 con resolución de una décima. Está pensado para sustituir o asistir a evaluadores humanos en estudios de pensamiento divergente, un problema clásico en psicología cognitiva donde las valoraciones humanas son lentas y caras de escalar.

El adaptador se entrenó con la totalidad de los datos de Ocsai 2 (174.842 ejemplos, incluidas las particiones de entrenamiento, validación y prueba) a partir de 101.063 respuestas humanas únicas en once idiomas, reescaladas a la escala 1-5. El modelo no genera texto libre en producción: la puntuación se obtiene mediante lectura de log-probabilidades sobre los 41 candidatos posibles (1.0, 1.1, ..., 5.0), y el resultado reportado es weighted@5, la media ponderada de los cinco candidatos más probables.

Su relevancia es doble: por un lado, ofrece de forma abierta y con licencia apache-2.0 una funcionalidad de evaluación de creatividad que hasta ahora se servía como API propietaria; por otro, demuestra un método de puntuación por readout de tokens (cuantización de la salida en tres tokens: dígito, punto, dígito) que evita problemas de parseo. El repositorio del adaptador ocupa unos 1,1 GB y se sirve como `ocsai2-12B` en Open Creativity Scoring (openscoring.du.edu).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer sobre google/gemma-4-12B-it; adaptador LoRA de rango 64 (PEFT) |
| Parámetros totales | No disponible el desglose exacto del adaptador; el modelo base son 12B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | PEFT en bfloat16; existe una copia fusionada en 8 bits (massivetexts/ocsai2-12B) |
| Idiomas soportados | 11: en, es, fr, de, it, nl, pl, ru, ar, zh, he |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 1,1 GB, librería peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-12B-it, un transformer de 12B parámetros, mediante LoRA de rango 64. El entrenamiento se realizó sobre 174.842 ejemplos construidos a partir de valoraciones humanas de originalidad procedentes de estudios previos de pensamiento divergente (Acar et al., 2024; Beaty et al., 2018; Beaty & Silvia, 2012; DiStefano et al., 2024; Dumas et al., 2020; Hass, 2017; Hass et al., 2018; Hofelich Mohr et al., 2016; Patterson et al., 2023; Silvia et al., 2008, 2009, 2017; Yang et al., 2023), con 101.063 respuestas únicas reescaladas cada fuente a 1-5. Solo la tarea de usos alternativos es multilingüe; los otros cuatro tipos de tarea son exclusivamente en inglés. El método es cross-lingual: las respuestas se traducen automáticamente, las que expresan la misma idea se agrupan en clústeres entre idiomas y cada clúster recibe una única puntuación, de forma que la misma idea puntúa igual en cualquier idioma; cada clúster aporta filas en idioma original y traducido.

La innovación clave del método está en el formato de prompt y la lectura de la puntuación. El prompt se construye con dos mensajes de chat (`enable_thinking=False`) mediante Ocsai2_Prompter: un system fijo ("You are a creativity judge, scoring tests of originality.") y un user con líneas opcionales `ACTION`, `TASK`, `PROMPT`, `TASK QUESTION`, `LANGUAGE` y la obligatoria `RESPONSE` entre comillas invertidas; durante el entrenamiento se eliminaron líneas opcionales al azar, por lo que el modelo acepta cualquier subconjunto. La salida no se genera y parsea: se evalan los 41 candidatos de puntuación por su log-probabilidad tras el prompt. Como la puntuación son tres tokens (dígito, punto, dígito), los cinco tokens siguientes más probables no equivalen a las cinco puntuaciones más probables; por eso se implementa un readout factored que calcula weighted@5 = suma(p_i * c_i) / suma(p_i) sobre los cinco candidatos más probables, además de top-1 y confianza (suma de probabilidad absoluta de esos cinco, denominada top5_mass o confidence_5).

## Capacidades

- Puntuación de originalidad en escala 1.0-5.0 (una décima) sobre respuestas a pruebas de creatividad, con salida numérica por log-probabilidades en lugar de generación.
- Readout factorizado con métricas derivadas: weighted@5 (puntuación reportada), top-1 (respuesta más probable) y confianza (top5_mass).
- Evaluación en 11 idiomas con equivalencia cross-lingual: respuestas con la misma idea obtienen el mismo valor independientemente del idioma.
- Aceptación de subconjuntos arbitrarios de las líneas opcionales del prompt (TASK, PROMPT, TASK QUESTION, LANGUAGE, ACTION).
- Compatibilidad con el ecosistema transformers y peft (`PeftModel.from_pretrained`) y con bfloat16 sobre dispositivos CUDA.
- No dispone de tool calling, modo agente, razonamiento multi-paso ni capacidades de visión o audio: es un evaluador especializado, no un asistente conversacional general.
- No hay modo thinking: el prompt exige explícitamente `enable_thinking=False`.

## Casos de uso

- Evaluación de estudios de creatividad: sustituir o asistir a dos o tres jueces humanos en tareas de usos alternativos sobre cientos o miles de respuestas, reduciendo el coste de codificación manual y obteniendo puntuaciones continuas reproducibles.
- Batería psicométrica automatizada: integrar el modelo en un pipeline de investigación que autoevalúa los ítems generados por participantes en estudios longitudinales, usando weighted@5 como puntuación y top5_mass como filtro de confianza para marcar casos a revisar.
- Triaje de evaluaciones humanas: ordenar las respuestas por originalidad estimada y enviar a revisión humana solo las de confianza baja (top5_mass bajo) o las cercanas a los extremos, ahorrando esfuerzo de anotación.
- Evaluación comparativa cross-lingual: medir originalidad de respuestas recogidas en inglés, español, alemán, chino, árabe, etc., aprovechando que el agrupamiento por clústeres garantiza puntuaciones equivalentes entre idiomas para la misma idea.
- Generación/cribado de datos sintéticos: filtrar automáticamente respuestas generadas por LLM para seleccionar las más originales (por ejemplo, en la construcción de datasets de entrenamiento creativo) antes de pasar a validación humana.
- Monitorización de tareas creativas en educación: puntuar automáticamente ejercicios de usos alternativos como primera capa de feedback formativo, derivando a revisión docente las respuestas con baja confianza.
- Análisis de sensibilidad a prompts en investigación: comparar sistemáticamente la puntuación de una misma idea bajo variantes de TASK, PROMPT y LANGUAGE, aprovechando que el modelo acepta subconjuntos de líneas opcionales.

## Benchmarks y rendimiento

El modelo no tiene resultado propio con partición reservada: fue entrenado con todos los datos, incluido el conjunto de prueba. Los números siguientes corresponden a su gemelo de partición de paper (massivetexts/ocsai2-12B-paper: mismo base y método, entrenado solo con la partición de entrenamiento, a tasa de aprendizaje 5e-5 frente a 3e-5 de este) sobre el conjunto de prueba de 14.486 respuestas. Son una estimación, no una medición de este modelo. Una sola ejecución de entrenamiento, una sola semilla.

| Paper-split twin, 14.486 respuestas de prueba | Pearson r | RMSE |
|---|---:|---:|
| weighted@5 (puntuación reportada) | .815 | 0.474 |
| top-1 (puntuación más probable) | .787 | 0.521 |
| Referencia: GPT-4.1-mini Ocsai 2 fine-tune (weighted@5) | .824 | 0.461 |

Desglose por idioma del gemelo de partición de paper (Pearson r / RMSE / n):

| Idioma | r | RMSE | n |
|---|---:|---:|---:|
| Inglés | .849 | 0.458 | 5.701 |
| Italiano | .68 | 0.55 | 1.229 |
| Hebreo | .65 | 0.76 | 123 |
| Español | .59 | 0.50 | 91 |
| Árabe | .44 | 0.93 | 113 |

Los números se midieron con el adaptador LoRA sobre el base bf16 en transformers (atención SDPA).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 24 GB en bfloat16 para el modelo base de 12B más el adaptador; la copia fusionada en 8 bits reduce el requisito (no se indica la cifra exacta en la documentación).
- GPU recomendadas: A100, H100 o H200 para producción; tarjetas consumer de 24 GB como RTX 4090 o RTX 3090 pueden alojar el modelo base en bf16, y la versión en 8 bits permite tarjetas de gama alta inferiores.
- Cabe en GPU consumer: sí, en bf16 en tarjetas de 24 GB; en 8 bits, en GPUs de gama alta con algo menos de VRAM (no se detalla la cifra).
- Opciones de despliegue: transformers + peft (ruta documentada para evaluación), copia fusionada en 8 bits cargable directamente por un servidor (mismo formato transformers); no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponibles. Al ser una tarea de scoring, el coste dominante es el prefill del prompt y la lectura de logits sobre 41 candidatos, no la decodificación.

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Idiomas | Contexto | Rendimiento (r / RMSE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| massivetexts/ocsai2-12B-lora (este) | google/gemma-4-12B-it | 12B, LoRA r64 | 11 | no disponible | sin resultado propio; gemelo .815 / 0.474 | apache-2.0 | Hugging Face + openscoring.du.edu |
| massivetexts/ocsai2-12B-paper | google/gemma-4-12B-it | 12B, LoRA r64 | 11 | no disponible | .815 / 0.474 | apache-2.0 | Hugging Face |
| Ocsai 2 (Gemma 4 31B) | Gemma 4 31B | 31B | 11 | no disponible | no disponible en los datos | no disponible en los datos | Hugging Face |
| GPT-4.1-mini Ocsai 2 fine-tune | GPT-4.1-mini | cerrado | 11 | no disponible | .824 / 0.461 | propietaria | API |

## Limitaciones y advertencias

- Sin resultado held-out: el adaptador se entrenó con todos los datos, incluido el conjunto de prueba, por lo que sus métricas reales no son medibles directamente; las cifras del gemelo de partición de paper son solo una estimación.
- Idiomas con pocos datos nativos: el acuerdo cae drásticamente en árabe (r = .44, RMSE 0.93, n = 113), español (.59, 0.50, n = 91), hebreo (.65, 0.76, n = 123) e italiano (.68, 0.55, n = 1.229), frente a inglés (.849, 0.458, n = 5.701); los conjuntos de prueba pequeños hacen que estas estimaciones tengan intervalos amplios.
- Tareas no vistas: en tipos de tarea ausentes del entrenamiento el acuerdo con valoraciones humanas es inferior; en ellos Ocsai 2 (Gemma 4 31B) quedó aproximadamente al nivel de la versión GPT-4.1-mini de Ocsai 2, pero este modelo no tiene un resultado separado en esas tareas. Es imprescindible validar con ratings humanos propios antes de confiar en las puntuaciones.
- Una sola ejecución de entrenamiento y una sola semilla por modelo: no hay estimación de varianza entre ejecuciones.
- Restricción de uso: solo es válido como evaluador de originalidad; usarlo con prompts fuera de formato o pidiendo texto libre no se ha evaluado.
- El readout debe ser exactamente el factored sobre 41 candidatos; hacer generate y parsear produce errores porque los cinco tokens siguientes más probables no equivalen a las cinco puntuaciones más probables.
- Licencia apache-2.0: no impone restricciones comerciales, pero conviene comprobar que los términos del modelo base (google/gemma-4-12B-it) no añaden condiciones adicionales.
- Riesgo de alucinación inherente al modelo base: no se ha documentado una evaluación específica de sesgos, por lo que las puntuaciones pueden heredar sesgos presentes en los ratings humanos de origen y en el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/massivetexts/ocsai2-12B-lora
- Copia fusionada en 8 bits: https://huggingface.co/massivetexts/ocsai2-12B
- Gemelo de partición de paper: https://huggingface.co/massivetexts/ocsai2-12B-paper
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de código (prompter y readout): https://github.com/massivetexts/ocsai
- Servicio Open Creativity Scoring: https://openscoring.du.edu
