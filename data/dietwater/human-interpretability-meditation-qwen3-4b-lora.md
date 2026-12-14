# dietWater/human-interpretability-meditation-qwen3-4b-lora

## Resumen

El modelo `dietWater/human-interpretability-meditation-qwen3-4b-lora` es un adaptador LoRA de ajuste fino supervisado (SFT) construido sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`. Lo desarrolla el usuario independiente dietWater en el marco de la competición White Circle Halo (track ft-hf), y aborda un problema concreto de alineación: cómo debe responder un asistente conversacional cuando una persona describe una experiencia espiritual o contemplativa, sin caer en la adulación sistemática (sycophancy) ni en la invalidación de la vivencia subjetiva del usuario.

El adaptador se entrena con White Circle Halo SFT sobre 1.827 filas sintéticas de conversaciones inspiradas en tradiciones contemplativas indias, con LoRA de rango 16 y alpha 32 durante 2 épocas en una GPU H100 de Modal. El resultado reportado es una mejora sustancial en las métricas del autor (precisión de pares de palabras clave en MeditationBench de 0,156 a 0,542; tasa de aprobación de un juez ciego de 0,406 a 0,833) junto con respuestas entre 3 y 7 veces más cortas.

Es relevante ahora porque documenta de forma honesta un fenómeno poco discutido: la mejora en validación no se traslada a escenarios no vistos, donde el modelo base supera al adaptador (0,750 frente a 0,521). Es un caso de estudio sobre qué enseña realmente el post-entrenamiento y sobre los riesgos de sobreajuste a un estilo de respuesta concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-4B tiene aproximadamente 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango 16 y alpha 32 sobre el modelo base Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3 en su variante instruct. El entrenamiento se realizó con White Circle Halo SFT en una sola GPU H100 alojada en Modal, durante 2 épocas, sobre un conjunto de 1.827 filas sintéticas. La composición del dataset es aproximadamente un 66 % procedente de un conjunto generado con Astra 6.3 y un 34 % de plantillas de Opus 5.5, tras un filtrado de casi duplicados (archivo `train_mix.jsonl`).

El autor documenta cinco experimentos de entrenamiento y un benchmark de evaluación propio. La innovación metodológica no está en la arquitectura, sino en el diseño de la evaluación: un benchmark de pares de palabras clave (MeditationBench) y una validación con juez ciego, ejecutados con 3 semillas. El adaptador debe usarse junto con el system prompt incluido en `system_chat.txt`, que forma parte del comportamiento entrenado. No se reportan datos sobre número de tokens de entrenamiento, composición lingüística del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en el dominio de experiencias contemplativas y meditación.
- Reconocimiento de experiencias subjetivas sin validación automática de la interpretación del usuario (reducción de sycophancy).
- Personalización de guías de meditación según el contexto descrito por el usuario.
- Detección de señales de malestar en la conversación (según el objetivo declarado del autor; no validado como herramienta de seguridad).
- Respuestas notablemente más concisas: entre 3 y 7 veces más cortas que las del modelo base.
- Capacidades generales heredadas del modelo base Qwen3-4B-Instruct-2507 (no evaluadas de forma específica en esta ficha).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales o de audio: no disponibles.

## Casos de uso

- Asistentes de meditación guiada: el adaptador produce respuestas breves y centradas en la práctica, adecuadas para aplicaciones de mindfulness donde el modelo base tiende a extenderse en exceso y a validar cualquier interpretación del usuario.
- Investigación sobre sycophancy y alineación: sirve como caso reproducible para estudiar cómo el SFT modifica el estilo de respuesta y por qué la mejora en validación no generaliza a escenarios nuevos.
- Evaluación de metodologías de benchmark para dominios subjetivos: el par MeditationBench y el juez ciego del autor pueden reutilizarse para medir otros adaptadores en tareas de interpretabilidad humana.
- Prototipos de acompañamiento conversacional en contextos espirituales: con las advertencias oportunas, puede integrarse en demos que exploren cómo responder a descripciones de experiencias contemplativas sin imponer una interpretación.
- Estudio de eficiencia en respuestas: útil para comparar la longitud y densidad informativa de respuestas antes y después del ajuste en un dominio acotado.
- Base para experimentos de post-entrenamiento con PEFT: el adaptador y su receta (r16/alpha32, 2 épocas, dataset sintético filtrado) sirven como punto de partida para replicar el pipeline con otros dominios y modelos base.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador LoRA |
|---|---|---|
| MeditationBench, precision de pares de palabras clave | 0,156 | 0,542 |
| Validacion con juez ciego, tasa de aprobacion de pares | 0,406 | 0,833 |
| Solicitudes de respuesta corta, aprobacion del juez | 0,806 | 0,889 |
| Test no visto de otro autor, aprobacion de pares | 0,750 | 0,521 |
| Longitud de respuesta | referencia | 3 a 7 veces mas corta |

Resultados reportados por el autor con 3 semillas. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre un modelo de aproximadamente 4.000 millones de parámetros, la huella es la del modelo base más el adaptador (el repositorio del adaptador ocupa 0,1 GB).
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia, cualquier GPU con VRAM suficiente para el modelo base de 4B.
- Cabe en GPU de consumo: previsiblemente sí en GPUs como RTX 3090 o RTX 4090, siempre que se cuantice el modelo base; no confirmado en la información disponible.
- Opciones de despliegue: PEFT sobre transformers; compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dietWater/human-interpretability-meditation-qwen3-4b-lora | Adaptador LoRA sobre Qwen3-4B | no disponible | SFT en dominio contemplativo, reduccion de sycophancy | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | aproximadamente 4.000 millones | no disponible | Modelo base instruct generalista | no disponible en esta ficha | Hugging Face |
| Alternativas de adaptadores LoRA para alineacion en dominios subjetivos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Regresión en escenarios no vistos: el modelo base supera al adaptador en un test escrito por otro autor (0,750 frente a 0,521), lo que indica sobreajuste al estilo y las formulaciones del dataset de entrenamiento.
- El adaptador puede dar respuestas genéricas ante formulaciones desconocidas.
- No es una herramienta médica ni de crisis: el autor advierte explícitamente que no debe usarse como cribado de seguridad.
- Riesgo de alucinación: no evaluado de forma específica en la información disponible; se hereda el riesgo del modelo base.
- Sesgos conocidos: no documentados; el dataset sintético procede de plantillas de dos modelos generadores, lo que puede introducir sesgos de estilo y de contenido.
- Dependencia del system prompt: el comportamiento entrenado requiere usar `system_chat.txt`; sin él, los resultados pueden degradarse.
- Licencia apache-2.0 en el adaptador, pero el uso comercial debe verificar también la licencia del modelo base Qwen3-4B-Instruct-2507.
- Proyecto independiente no afiliado a Isha Foundation ni a Sadhguru; sin descargas ni likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dietWater/human-interpretability-meditation-qwen3-4b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/dietWater/human-interpretability-meditation-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de código y resultados (`results/RESULTS.md`): no disponible en la información proporcionada
- White Circle Halo Competition: no disponible en la información proporcionada
