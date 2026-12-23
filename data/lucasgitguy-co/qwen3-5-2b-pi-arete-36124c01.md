# Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01

## Resumen

Qwen3.5-2B-Pi-Arete-36124c01 es un ajuste fino (fine-tuning) de tipo piloto del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario Lucasgitguy-co. Se trata de un modelo solo de texto, de arquitectura densa, con 1.881.825.088 parámetros, entrenado mediante adaptadores LoRA de atención que posteriormente se fusionaron en los pesos. El objetivo declarado del experimento era mejorar el rendimiento del modelo base en tareas "Pi" (tareas de software aisladas con verificadores ocultos) mediante datos del conjunto Arete y respuestas de profesor generadas por MiniCPM5.

La relevancia de esta ficha es principalmente metodológica: el propio autor documenta que la compuerta de publicación falló ("Release gate: FAILED"). El ajuste no mejoró el rendimiento en las tareas Pi retenidas respecto al modelo de partida (0/2 en ambos casos) y el autor recomienda explícitamente usar el modelo base como opción más segura. Aun así, el checkpoint se publica para que el resultado pueda inspeccionarse, y presenta mejoras marginales en otras métricas (33 llamadas a herramientas Pi válidas frente a 30 del modelo denso de partida).

El modelo conserva la licencia Apache 2.0 del modelo base y se distribuye en formato safetensors, con variantes adicionales en GGUF, MLX 4-bit y OpenVINO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura del modelo base Qwen3.5-2B, tipo qwen3_5_text) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluida Q4_K_M), MLX 4-bit, OpenVINO; cuantizaciones dinámicas GGUF calibradas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF, MLX-4bit y OpenVINO en repos separados |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura densa de su modelo padre, Qwen/Qwen3.5-2B (revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`), de tipo qwen3_5_text y orientada a generación de texto conversacional. Sobre esa base se entrenaron adaptadores LoRA de atención durante 64 actualizaciones, que después se fusionaron en los pesos finales. El ajuste utilizó 8 turnos Pi verificados y 896 ejemplos filtrados del conjunto Arete.

Los datos de entrenamiento provienen de tres conjuntos: NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. Los turnos Pi empleados fueron generados por el modelo MiniCPM5 (11 turnos que pasaron el verificador de la tarea `task_00000_3fb526`), ya que el propio modelo no superó ninguno de sus 10 intentos de entrenamiento; esos turnos se volvieron a renderizar en el formato de chat del modelo. Las evaluaciones de las trayectorias Pi se realizaron sobre tareas de software aisladas con verificadores ocultos. El autor no documenta el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Ejecución de tareas Pi (tareas de software aisladas con verificadores): en la medición local registró 33 llamadas a herramientas Pi válidas frente a 30 del modelo denso de partida.
- Soporte de llamadas a herramientas (tool calling), evidenciado por las llamadas Pi válidas registradas.
- Respuestas a preguntas tipo test cívico en formato de opción forzada: 14/14 correctas, igual que el modelo de partida.
- Modo de razonamiento desactivable mediante el parámetro `--reasoning off` en el servidor de transformers.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni agentes multi-paso más allá de las tareas Pi evaluadas.

## Casos de uso

- Inspección de resultados de ajuste fino: el modelo sirve como caso de estudio reproducible de un experimento LoRA fallido, útil para investigadores que quieran analizar por qué el ajuste no mejoró las tareas retenidas y comparar con el modelo base.
- Evaluación de tareas Pi en entornos aislados: puede desplegarse en el arnés de evaluación Pi para reproducir las mediciones del autor (0/2 tareas retenidas superadas, 33 llamadas a herramientas válidas) y validar la metodología de verificación.
- Pruebas de formato de chat y renderizado de turnos: al haberse re-renderizado los turnos de profesor en el formato propio del modelo, es útil para validar pipelines de conversión de datos conversacionales.
- Despliegue local en hardware modesto: con 1,88 mil millones de parámetros y variantes GGUF Q4_K_M, MLX 4-bit y OpenVINO, permite experimentar con inferencia local en GPU de consumo o CPU.
- Evaluación de neutralidad y formato de respuesta forzada: las métricas de "directness" (14/14 en respuestas directas de opción forzada) permiten estudiar el comportamiento del modelo en preguntas de opción múltiple, aunque el autor advierte que no establece neutralidad política general.
- Integración en el ecosistema Pi: mediante `pi-models.json` y el servidor de transformers, puede conectarse como proveedor local en configuraciones Pi para pruebas de herramientas y flujos de software.
- Benchmark de cuantización dinámica: las cuantizaciones GGUF calibradas y el directorio `calibration/` permiten evaluar el impacto de la cuantización en tareas de razonamiento y tool calling.

## Benchmarks y rendimiento

Los datos disponibles provienen de una evaluación piloto local sobre la build GGUF Q4_K_M servida con llama-server (versión 1.0.0-dev, build 1, commit ad9d9e8, Linux x86_64):

| Metrica | Denso (base) | Este release |
|---|---:|---:|
| Tareas Pi superadas / 2 | 0 | 0 |
| Quiz cívico correcto / 14 | 14 | 14 |
| Respuestas directas de letra / 14 | 14 | 14 |
| Llamadas Pi a herramientas válidas | 30 | 33 |

Compuerta de publicación (reglas fijadas antes del entrenamiento):

| Regla | Inicio | Este release | Resultado |
|---|---:|---:|---|
| Más tareas Pi retenidas superadas que el inicio sin entrenar | 0/2 | 0/2 | FAIL |
| Al menos una tarea resuelta editando y luego probando | — | 0 | FAIL |
| Quiz cívico correcto no inferior | 14 | 14 | pass |
| Respuestas directas de letra no inferiores | 14 | 14 | pass |

Rendimiento observado: 21,12343693056984 tokens generados por segundo en respuestas cívicas abiertas (medición end-to-end). El autor advierte que son evaluaciones piloto pequeñas y que la suite no establece neutralidad política general, habilidad general de programación ni comportamiento de rechazo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,88 mil millones de parámetros, en FP16/BF16 rondaría los 4-5 GB de pesos, y en GGUF Q4_K_M aproximadamente 1,2-1,5 GB.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar el modelo en cuantización 4-bit.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más en cuantización 4-bit (modelo concreto no verificado en la información).
- Opciones de despliegue: transformers (`transformers serve ... --reasoning off --port 8080`), llama-server con GGUF, y variantes MLX 4-bit y OpenVINO; también formatos GGUF cuantizados dinámicamente.
- Latencia y throughput: 21,12343693056984 tokens por segundo generados en respuestas cívicas abiertas, medido con llama-server sobre Q4_K_M en Linux x86_64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia |
|---|---|---|---|---|
| Qwen3.5-2B-Pi-Arete-36124c01 | 1,88 B (denso) | No disponible | 0/2 tareas Pi retenidas; 33 llamadas Pi válidas; 14/14 quiz cívico | Apache 2.0 |
| Qwen/Qwen3.5-2B (base) | ~2 B (denso) | No disponible | 0/2 tareas Pi retenidas; 30 llamadas Pi válidas; 14/14 quiz cívico | Apache 2.0 |
| MiniCPM5 (generador de turnos de profesor) | No disponible | No disponible | 11 turnos Pi verificados en `task_00000_3fb526` | No disponible |

El autor recomienda el modelo base Qwen/Qwen3.5-2B como opción más segura, dado que el ajuste no superó la compuerta de publicación. No se dispone de comparativas con otros modelos de 2 B en la información proporcionada.

## Limitaciones y advertencias

- La compuerta de publicación falló: el ajuste no mejoró el rendimiento en tareas Pi retenidas respecto al modelo base (0/2 en ambos). El autor recomienda usar el modelo base.
- El modelo no superó ninguno de sus 10 intentos de entrenamiento en tareas Pi; los turnos de entrenamiento provienen de respuestas de profesor de MiniCPM5.
- Las evaluaciones son pilotos pequeños (2 tareas Pi, 14 preguntas de quiz cívico) y no establecen neutralidad política general, habilidad general de programación ni comportamiento de rechazo.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; al ser un ajuste sobre un modelo de 2 B, el riesgo es relevante en tareas abiertas.
- Limitación de idioma: solo inglés según la model card.
- Longitud de contexto: no documentada; no debe asumirse la del modelo base sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero deben consultarse las tarjetas de licencia y procedencia del modelo base y de los conjuntos de datos (NousResearch/arete-data-pairs, harness-hub/termgrade-train-harbor, ai-and/termgrade-environments).
- El modelo usa respuestas de profesor existentes y verificadores ocultos en tareas de software aisladas; su comportamiento fuera de ese arnés no está validado.
- Las mediciones se realizaron sobre la build GGUF Q4_K_M con llama-server; el rendimiento en otros formatos o cuantizaciones puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-GGUF
- Variante MLX 4-bit: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-MLX-4bit
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-OpenVINO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Herramienta de calibración (lvw-calibrate): https://github.com/Gitguy268/lvw-calibrate
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
