# Avaterd/lumine2-1v1-runA-merged

## Resumen

Lumine2 1v1 run A merged es un modelo multimodal de tipo image-text-to-text publicado por el usuario Avaterd, derivado del modelo base LumineResearch/Lumine2 mediante la fusión de un adaptador LoRA (run A). Está etiquetado como agente de juego (game-agent) especializado en League of Legends y se distribuye como la base sobre la que se entrena la etapa Halo SFT de la entrada del autor en la White Circle Halo Competition, una competición de agentes para videojuegos.

El modelo parte de la arquitectura del base Lumine2, que la model card identifica con la librería transformers y el tag de arquitectura qwen3_5, si bien no se detallan en la información disponible el número de parámetros, la longitud de contexto ni la composición del dataset de entrenamiento. El repositorio ocupa 19,3 GB en formato safetensors.

Su relevancia es acotada: se trata de un artefacto de competición orientado a un escenario muy concreto (partidas 1v1 en la línea central de League of Legends), con métricas declaradas por el autor sobre datos held-out en modo teacher-forced (82,04 % de precisión en tokens de acción y una mediana de 88 px en el apuntado con la habilidad Q, frente a 69,53 % y 179 px del base). No hay descargas ni likes registrados, lo que sugiere un uso experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag de Hugging Face); transformer multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 19,3 GB |
| Modelo base | LumineResearch/Lumine2 |
| Metodo de adaptacion | fusión de LoRA (run A) sobre el base |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La información disponible no describe en detalle la arquitectura interna más allá del tag qwen3_5 y la modalidad image-text-to-text, lo que implica un transformer que procesa entradas conjuntas de imagen y texto y emite tokens de acción en el formato definido por Lumine2. El modelo se obtiene fusionando un adaptador LoRA (run A) en los pesos del base LumineResearch/Lumine2, de modo que hereda su formato de acción, su chat template y su system prompt.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card únicamente reporta la evaluación sobre datos held-out en modo teacher-forced, con 82,04 % de precisión en tokens de acción y una mediana de error de apuntado de 88 px en la habilidad Q. El modelo se presenta como la base sobre la que se entrena la etapa Halo SFT de la entrada en la competición, no como un modelo final de producción.

## Capacidades

- Generación de acciones de juego a partir de observaciones visuales y texto: el pipeline image-text-to-text sugiere entrada de fotogramas o capturas junto con contexto textual.
- Control de un agente en partidas 1v1 en la línea central de League of Legends, con formato de acción propio de Lumine2.
- Apuntado de habilidades: la métrica declarada de error mediano en la habilidad Q (88 px) indica capacidad de posicionamiento direccional.
- Conversación y formato de chat: hereda el chat template y el system prompt del modelo base.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible; los idiomas no están declarados.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Investigación en agentes de videojuegos: sirve como punto de partida reproducible para experimentar con políticas visuales en entornos MOBA, ya que el autor publica los pesos fusionados y las métricas del base para comparar.
- Baseline para fine-tuning con SFT: al ser la base declarada de la etapa Halo SFT, puede utilizarse como inicialización en experimentos propios de ajuste supervisado sobre trayectorias de partidas.
- Evaluación de apuntado y control fino: la métrica de error mediano en la habilidad Q permite medir mejoras de precisión direccional al variar datos o hiperparámetros.
- Competiciones de agentes (White Circle Halo Competition): encaja como artefacto de referencia para participantes que necesiten una política preentrenada en el mismo formato de acción.
- Estudio de fusión de LoRA: útil para analizar el efecto de fusionar adaptadores en un modelo multimodal, comparando el rendimiento fusionado con el del base.
- Prototipado de pipelines image-text-to-text en transformers: permite montar un bucle de inferencia multimodal con observaciones visuales y salida estructurada de acciones, útil para validar infraestructura antes de invertir en entrenamiento.

## Benchmarks y rendimiento

| Metrica | Lumine2 1v1 run A merged | Lumine2 (base) |
|---|---|---|
| Precisión en tokens de acción (held-out, teacher-forced) | 82,04 % | 69,53 % |
| Error mediano de apuntado Q (px) | 88 px | 179 px |

No se han publicado en la información disponible resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Las cifras anteriores son las declaradas por el autor en la model card y corresponden a evaluación teacher-forced, no a partidas en vivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 19,3 GB en safetensors, por lo que la carga en precisión completa requiere al menos ese orden de memoria más overhead, y una cuantización a 8 o 4 bits reduciría el requisito aproximadamente a la mitad o a un cuarto, respectivamente.
- GPU recomendadas: no disponible. Por tamaño de repositorio, encajaría en GPUs de 24 GB o más en cuantización, y en A100/H100 para precisión completa; sin datos oficiales del autor.
- GPU de consumo: probablemente viable en RTX 4090 (24 GB) con cuantización, sujeto a verificación empírica; no confirmado.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2 1v1 run A merged | no disponible | no disponible | 82,04 % acción, 88 px Q (teacher-forced) | apache-2.0 | Hugging Face |
| LumineResearch/Lumine2 (base) | no disponible | no disponible | 69,53 % acción, 179 px Q (teacher-forced) | apache-2.0 | Hugging Face |
| Otros agentes multimodales para videojuegos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas comparables de la misma categoría (agentes image-text-to-text para MOBA) en la documentación proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: entrenado para partidas 1v1 en la línea central de League of Legends; su comportamiento fuera de ese escenario no está caracterizado.
- Métricas en teacher-forced: los resultados de 82,04 % y 88 px se obtuvieron con el historial de acciones del profesor como contexto, por lo que no equivalen al rendimiento en partidas autónomas.
- Sin datos de sesgo, alucinación o robustez: la model card no documenta evaluaciones de seguridad ni de comportamiento fuera de distribución.
- Idiomas no declarados: no se puede garantizar un soporte multilingüe adecuado.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y el autor no ofrecen garantías; League of Legends es marca de Riot Games y el modelo no está respaldado por Riot.
- Artefacto de competición: sin descargas ni validación comunitaria, y sin información sobre cuantizaciones publicadas ni integración con servidores de inferencia.
- Riesgo de sobreajuste al formato de acción de Lumine2: cualquier cambio en el chat template o el system prompt puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avaterd/lumine2-1v1-runA-merged
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
