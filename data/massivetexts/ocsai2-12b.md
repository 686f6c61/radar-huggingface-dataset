# massivetexts/ocsai2-12B

## Resumen

Ocsai 2 (Gemma 4 12B) es un modelo de pesos abiertos de la familia Ocsai 2, desarrollado por massivetexts, especializado en puntuar la originalidad de respuestas a test de creatividad (Alternate Uses y tareas similares) en una escala de 1 a 5. Se obtiene mediante un ajuste fino con LoRA de google/gemma-4-12B-it sobre los 174.842 ejemplos completos de los datos de Ocsai 2 (incluidas las particiones de entrenamiento, validación y prueba), y se sirve como `ocsai2-12B` en la plataforma Open Creativity Scoring (openscoring.du.edu).

El repositorio contiene el modelo fusionado y cuantizado a 8 bits (fp8, unos 15 GB), listo para servir con vLLM en GPU de 24 GB o más. Los datos de entrenamiento son valoraciones humanas de originalidad procedentes de estudios previos de pensamiento divergente: 101.063 respuestas únicas en once idiomas (inglés, español, francés, alemán, italiano, neerlandés, polaco, ruso, árabe, chino y hebreo), reescaladas todas a la escala 1-5. El modelo es relevante porque ofrece una evaluación automatizada de la creatividad con consistencia entre idiomas, usando agrupamiento de ideas equivalentes traducidas para que una misma idea reciba la misma puntuación en cualquier lengua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, `gemma4_unified`); fine-tuning con LoRA fusionado |
| Parametros totales | 12.966.363.184 (~12,97 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp8 (8 bits, repo de ~15,1 GB); base bf16 disponible en google/gemma-4-12B-it |
| Idiomas soportados | en, es, fr, de, it, nl, pl, ru, ar, zh, he |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), transformers |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer de 12.966.363.184 parámetros, y se ajusta con LoRA sobre la totalidad de los datos de Ocsai 2 (174.842 ejemplos, con las particiones de entrenamiento, validación y prueba juntas) a una tasa de aprendizaje de 3e-5. La salida del modelo no es texto libre generado, sino una puntuación en décimas de 1.0 a 5.0 (tres tokens: dígito, punto, dígito), que se lee por log-probabilidad sobre los 41 candidatos posibles en lugar de generarse y parsearse.

Los datos de entrenamiento son valoraciones humanas de originalidad de estudios anteriores (Acar et al., 2024; Beaty et al., 2018; Beaty & Silvia, 2012; DiStefano et al., 2024; Dumas et al., 2020; Hass, 2017; Hass et al., 2018; Hofelich Mohr et al., 2016; Patterson et al., 2023; Silvia et al., 2008, 2009, 2017; Yang et al., 2023), con 101.063 respuestas únicas en once idiomas reescaladas a 1-5. Solo la tarea Alternate Uses Task es multilingüe; las otras cuatro tareas son únicamente en inglés. El enfoque cross-lingual traduce las respuestas automáticamente, agrupa las que expresan la misma idea entre idiomas y asigna una sola puntuación por grupo, aportando filas en el idioma original y en traducción. Por lo demás, no se detallan los datos de preentrenamiento del modelo base en la información disponible.

## Capacidades

- Puntuación de originalidad de respuestas a test de creatividad (Alternate Uses y otras cuatro tareas) en escala 1.0-5.0.
- Lectura determinista de puntuación por log-probabilidad (weighted@5, top-1 y confianza top5), en lugar de generación de texto.
- Multilingüe en once idiomas, con consistencia de puntuación entre lenguas para ideas equivalentes.
- Prompt flexible: acepta subconjuntos opcionales de línea (`ACTION`, `TASK`, `PROMPT`, `TASK QUESTION`, `LANGUAGE`), requiriendo al menos `TASK` o `TASK QUESTION`.
- Interfaz conversacional de dos mensajes (system + user) con la plantilla de chat del tokenizador y `enable_thinking=False`.
- Integración con vLLM y servidor HTTP con endpoint `POST /score`.
- Capacidades de `text-generation` y `image-text-to-text` (según los tags y la base), aunque el uso contiene es scoring de creatividad.

## Casos de uso

- Evaluación automatizada de creatividad en investigación: puntuar baterías de respuestas a Alternate Uses Task con weighted@5 y confianza, replicando las valoraciones humanas con r ≈ .815 en el gemelo paper-split.
- Evaluación educativa: corregir ejercicios de pensamiento divergente en once idiomas con una única rúbrica consistente entre idiomas.
- Benchmarking de modelos generativos: comparar la originalidad de salidas de distintos modelos midiendo su puntuación con el mismo evaluador y condiciones.
- Estudios cross-linguales: comparar creatividad de participantes en diferentes lenguas sin sesgo de escala por idioma gracias al agrupamiento de ideas traducidas.
- Experimentación en investigación abierta: servir el modelo con vLLM en una GPU de 24 GB y usar el cliente `Open_Ocsai2_Scorer` para procesar lotes de respuestas (p. ej. DataFrame) de forma reproducible.
- Filtrado de datos sintéticos: puntuar grandes batallones de respuestas generadas para seleccionar las más originales antes de usarlas en entrenamiento o análisis.
- Plataforma open-source de evaluación de creatividad: desplegar el servidor `ocsai2_vllm_server.py` y exponer `POST /score` como servicio compartido para varios proyectos.
- Evaluación diferencial de individuos o simulaciones: detectar respuestas poco originales o repetitivas en tareas de divergencia en humanidades y psicología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este repositorio en concreto. El propio autor advierte que este modelo fue entrenado con todos los datos (incluido el test), por lo que no tiene resultado held-out. Los números siguientes pertenecen a su gemelo paper-split (massivetexts/ocsai2-12B-paper), entrenado solo con el split de entrenamiento:

| Modelo | Métrica | Pearson r | RMSE |
|---|---|---:|---:|
| Ocsai 2 12B (paper-split) | weighted@5 | .815 | 0.474 |
| Ocsai 2 12B (paper-split) | top-1 | .787 | 0.521 |
| GPT-4.1-mini Ocsai 2 | weighted@5 | .824 | 0.461 |

Evaluados sobre 14.486 respuestas de test, un solo entrenamiento y una semilla. No se detalla la composición exacta de errores por idioma.

## Requisitos de hardware

- VRAM estimada: ~15 GB para el repositorio cuantizado fp8; ~24 GB recomendados para servir con vLLM y dejarse margen de activaciones (validado en una L4 de 24 GB).
- GPUs recomendadas: L4 (24 GB), A10, RTX 3090/4090; H100/A100 innecesarios para el modelo cuantizado.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) con la versión fp8 y vLLM.
- Opciones de despliegue: vLLM (>=0.35, probado con 0.35.0 y 0.36.0), transformers; servidor incluido `scripts/serving/ocsai2_vllm_server.py` con `POST /score`.
- Compatibilidad: tags `endpoints_compatible` y `compressed-tensors`.
- Latencia y throughput: no disponibles; solo se reporta reproducibilidad (r = .999999, RMSE = 0.001 entre vLLM 0.35.0 y 0.36.0 sobre 500 filas de test).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (r / RMSE) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Ocsai 2 12B (este) | 12,97 B | No disponible | Sin held-out; gemelo paper-split: .815 / 0.474 | apache-2.0 | HF (fp8) + LoRA + openscoring.du.edu |
| Ocsai 2 12B paper-split | 12,97 B | No disponible | .815 / 0.474 | apache-2.0 | massivetexts/ocsai2-12B-paper |
| GPT-4.1-mini Ocsai 2 | No disponible | No disponible | .824 / 0.461 | Propietaria (API) | Uso vía API |
| Gemma 4 12B IT (base) | 12,97 B | No disponible | No disponible | No disponible en la ficha | google/gemma-4-12B-it |

## Limitaciones y advertencias

- Fuga de datos de entrenamiento: entrenado con todos los splits, incluido el test; no debe usarse como medición independiente de rendimiento.
- Los únicos resultados disponibles son estimaciones de su gemelo paper-split, no mediciones de este repositorio.
- Una sola semilla y una sola ejecución de entrenamiento; no hay estimación de varianza.
- Solo la tarea Alternate Uses Task es multilingüe; las otras cuatro tareas son únicamente en inglés, lo que limita su validez fuera de esa tarea.
- Las respuestas se traducen automáticamente para el agrupamiento cross-lingual, lo que puede introducir errores de traducción en la nocion de "misma idea".
- La puntuación debe leerse por log-probabilidad; generar y parsear produce resultados incorrectos, y los cinco tokens más probables no equivalen a las cinco puntuaciones más probables.
- Depende de versiones específicas (vLLM >=0.35, transformers 5.27.1, torch 2.14.0) y de `serving_info.json` para la plantilla de chat.
- Riesgo de alucinación o deriva en puntuaciones fuera de rango si no se aplica la lectura por candidatos.
- Sesgos: no se documentan sesgos específicos del modelo ni de los datos de estudios humanos de partida; los datos provienen de poblaciones de estudio concretas.
- Licencia apache-2.0 declarada por el autor; conviene verificar las condiciones de licencia del modelo base (google/gemma-4-12B-it) y de los datos de los estudios originales antes de uso comercial.
- Repo sin descargas ni likes en el momento de la consulta; madurez y soporte no garantizados.

## Enlaces

- Hugging Face (modelo fp8): https://huggingface.co/massivetexts/ocsai2-12B
- LoRA original: https://huggingface.co/massivetexts/ocsai2-12B-lora
- Gemelo paper-split: https://huggingface.co/massivetexts/ocsai2-12B-paper
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de código: https://github.com/massivetexts/ocsai
- Prompter: https://github.com/massivetexts/ocsai/blob/main/ocsai/prompter/ocsai2_prompter.py
- Plataforma Open Creativity Scoring: https://openscoring.du.edu
