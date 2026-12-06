# Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01

## Resumen

Qwen3.5-2B-Pi-Arete-36124c01 es un ajuste fino (fine-tune) del modelo denso Qwen/Qwen3.5-2B, publicado por el usuario Lucasgitguy-co. Se trata de un "modelo piloto" de solo texto orientado a tareas de tipo Pi (tareas de software con verificadores ocultos y uso de herramientas), entrenado con LoRA sobre las capas de atención, cuyos adaptadores se fusionaron posteriormente en los pesos finales. El checkpoint conserva la arquitectura densa del modelo padre y cuenta con 1.881.825.088 parámetros reales según los safetensors.

Lo más relevante de esta publicación es su transparencia metodológica: el propio autor declara en la model card que la "release gate" del entrenamiento ha **fallado**. Es decir, el ajuste no mejoró al modelo base en las tareas Pi reservadas para evaluación (0/2 tareas superadas, igual que el punto de partida), y el autor recomienda explícitamente usar el modelo base como opción más segura. El modelo se publica "tal cual" para que el resultado pueda inspeccionarse.

Por tanto, esta ficha debe leerse como la de un experimento reproducible más que como la de un modelo listo para producción. Su interés es principalmente metodológico: documenta un pipeline de entrenamiento con datos filtrados, verificación automática, cuantización calibrada y evaluación en GGUF, junto con sus resultados negativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-2B, tipo `qwen3_5_text`); adaptadores LoRA de atención fusionados en los pesos |
| Parámetros totales | 1.881.825.088 (~1,88 mil millones) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (incluida Q4_K_M calibrada), MLX 4-bit, OpenVINO |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (transformers); GGUF, MLX y OpenVINO en repositorios derivados |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura densa de su padre Qwen3.5-2B, obtenido en la revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`. El ajuste consistió en adaptadores LoRA aplicados a las capas de atención, entrenados durante 64 actualizaciones y posteriormente fusionados en los pesos. El conjunto de entrenamiento combinó 8 turnos Pi verificados con 896 ejemplos filtrados del dataset Arete (NousResearch/arete-data-pairs), además de referencias a harness-hub/termgrade-train-harbor y ai-and/termgrade-environments.

Un detalle técnico llamativo es el origen de los turnos Pi: el propio modelo no superó ninguno de sus 10 intentos de entrenamiento, por lo que los turnos utilizados (11 turnos que pasaron el verificador, de la tarea task_00000_3fb526) fueron generados por MiniCPM5 y re-renderizados en el formato de chat del modelo. Los rollouts Pi emplearon tareas de software aisladas con verificadores ocultos. El autor proporciona además un conjunto de calibración y comandos para generar cuantizaciones GGUF dinámicas mediante la herramienta lvw-calibrate.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `text-generation`).
- Ejecución de tareas Pi: razonamiento multi-paso con uso de herramientas (tool calling) sobre tareas de software con verificación.
- Formato de respuesta forzada de opción múltiple (evaluado en el "civic quiz" y en respuestas directas de letra).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Capacidades multilingües: no disponibles (no declaradas en la model card).
- No se declaran capacidades de visión, audio ni modo "thinking" explícito; la guía de uso invoca el servidor con `--reasoning off`.

## Casos de uso

- Investigación de pipelines de ajuste fino: sirve como caso de estudio reproducible de un entrenamiento LoRA con verificación automática y resultados negativos documentados.
- Auditoría de metodologías de evaluación: permite inspeccionar cómo se construyen conjuntos de calibración, held-out y verificadores ocultos para tareas de agentes.
- Pruebas de cuantización calibrada: el repositorio GGUF incluye conjuntos de calibración y comandos, útil para experimentar con cuantizaciones dinámicas Q4_K_M y medir su impacto.
- Desarrollo de integraciones con Pi: la model card documenta cómo registrar el modelo en `pi-models.json` y servirlo con `transformers serve`, útil para probar el cliente Pi contra un modelo local.
- Comparación base vs. fine-tune: al estar disponible el modelo padre, permite medir empíricamente si un ajuste pequeño aporta mejoras en tareas concretas.
- Despliegue ligero en local: con ~1,9 mil millones de parámetros y builds GGUF/MLX/OpenVINO, es viable para probar inferencia en hardware de consumo dentro de entornos de experimentación.

## Benchmarks y rendimiento

Los datos disponibles son mediciones piloto locales del propio autor sobre el build Q4_K_M servido con llama-server (runtime `1.0.0-dev`, build 1, commit ad9d9e8, Linux x86_64):

| Medición piloto local | Modelo denso (base) | Esta release |
|---|---:|---:|
| Tareas Pi superadas / 2 | 0 | 0 |
| Civic quiz correctas / 14 | 14 | 14 |
| Respuestas directas de letra / 14 | 14 | 14 |
| Tool calls Pi válidas | 30 | 33 |

Resultados de la release gate fijada antes del entrenamiento:

| Regla | Inicio | Esta release | Resultado |
|---|---:|---:|---|
| Más tareas Pi held-out superadas que el inicio sin entrenar | 0/2 | 0/2 | Falla |
| Al menos una tarea resuelta editando y luego probando | — | 0 | Falla |
| Civic quiz correctas no inferior | 14 | 14 | Pasa |
| Respuestas directas de letra no inferior | 14 | 14 | Pasa |

Throughput observado de extremo a extremo en respuestas cívicas abiertas: 21,12 tokens generados por segundo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con ~1,9 mil millones de parámetros, una cuantización de 4 bits ocupa del orden de 1-2 GB de pesos, y en FP16 en torno a 3,8 GB (tamaño del repo).
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en GPUs de consumo modernas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4-8 GB de VRAM según cuantización (dato no confirmado por el autor).
- Opciones de despliegue: `transformers serve` (comando documentado en la model card), llama-server con GGUF, y builds MLX 4-bit y OpenVINO para plataformas específicas.
- Latencia y throughput: 21,12 tokens/s de extremo a extremo medidos en el entorno del autor con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tareas Pi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Pi-Arete-36124c01 | ~1,88 B (denso) | No disponible | 0/2 tareas Pi; 33 tool calls válidas | No disponible | Hugging Face (28 descargas) |
| Qwen/Qwen3.5-2B (base) | ~1,9 B (denso) | No disponible | 0/2 tareas Pi; 30 tool calls válidas | No disponible | Hugging Face (modelo padre) |
| MiniCPM5 | No disponible | No disponible | Generó los 11 turnos Pi verificados usados como datos | No disponible | No disponible en la información |

La comparación directa relevante es contra el modelo base, que según las mediciones del autor obtiene resultados equivalentes en tareas Pi y ligeramente peores en tool calls válidas (30 frente a 33), sin que ello justifique el ajuste según la propia release gate.

## Limitaciones y advertencias

- La release gate del entrenamiento falló: el modelo no mejora al base en las tareas Pi held-out (0/2 en ambos casos). El autor recomienda usar el modelo base.
- Los datos de entrenamiento Pi provienen de otro modelo (MiniCPM5), no de rollouts propios exitosos, lo que limita la señal de aprendizaje.
- Las evaluaciones son pilotos pequeños (2 tareas Pi, 14 preguntas cívicas) y no establecen neutralidad política general, capacidad de código amplia ni comportamiento de rechazo.
- Licencia no disponible: no puede confirmarse el uso comercial; debe consultarse la licencia del modelo base y de los datasets de origen.
- Idiomas soportados no declarados.
- Longitud de contexto no declarada; no debe asumirse la del modelo padre sin verificación.
- Riesgo de alucinación inherente a modelos de ~2 B; sin datos específicos de evaluación en esta release.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-GGUF
- Versión MLX 4-bit: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-MLX-4bit
- Versión OpenVINO: https://huggingface.co/Lucasgitguy-co/Qwen3.5-2B-Pi-Arete-36124c01-OpenVINO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
