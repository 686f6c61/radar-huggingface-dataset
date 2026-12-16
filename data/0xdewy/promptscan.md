# 0xdewy/promptscan

## Resumen

promptscan es un clasificador de texto en inglés basado en DeBERTa-v3-small (141,9 millones de parámetros) desarrollado por 0xdewy, diseñado para detectar ataques de prompt injection en archivos y texto que leen agentes de IA. El modelo se distribuye como pipeline de `text-classification` en Hugging Face, con licencia MIT y pesos en safetensors, y tiene como modelo base `microsoft/deberta-v3-small`.

Su relevancia actual radica en que los agentes que consumen contenido externo (correos, documentos, páginas web, resultados de herramientas) son vulnerables a instrucciones maliciosas embebidas en ese contenido. promptscan aborda este problema con una ventana deslizante solapada de 512 tokens: la puntuación final del documento es la de la ventana con mayor valor, lo que permite analizar documentos largos sin truncar. El escáner complementa la clasificación con una advertencia determinista separada para Unicode oculto.

La versión publicada en PyPI y Hugging Face es la 0.3.0, con umbral de corte 0,99077; existe una candidata 0.4.0 sin publicar con umbral 0,99805. El autor advierte explícitamente de que las puntuaciones son salidas del clasificador y no probabilidades calibradas de daño real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-small, fine-tuning) |
| Parametros totales | 141.896.450 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 512 tokens con ventanas solapadas; la puntuación del documento es la máxima entre ventanas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`; repo de 2,1 GB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint 0.3.0 (`models/release`) y se reentrenó sobre 39.935 filas: 36.292 filas de replay ancladas al profesor procedentes de `data/v2/train.parquet` (preservando el 100 % de filas de CI, código, frontera y documentos de seguridad) más 3.643 filas de inyección indirecta, jailbreak de prefijo y negativos duros, deduplicadas por hash exacto contra los conjuntos de evaluación (`scripts/build_indirect_injections.py`). El entrenamiento fue de 800 pasos de optimizador con batch efectivo de 32, tasa de aprendizaje 3e-6, las 6 capas superiores del encoder descongeladas, peso de destilación por replay KL de 4,0 y longitud máxima de ventana de 512.

La innovación técnica principal es el esquema de agregación por ventanas solapadas de 512 tokens, que permite puntuar documentos de longitud arbitraria tomando el máximo entre ventanas, junto con una señal determinista independiente para Unicode oculto. El umbral de decisión se seleccionó sobre `data/v2/val.parquet` con un objetivo de FPR del 0,1 % (`val fpr = 0.00074`, `hard_fpr = 0.00056`, 1/1.777 negativos duros).

## Capacidades

- Clasificación binaria de prompt injection en texto y archivos leídos por agentes de IA.
- Análisis de documentos largos mediante ventanas solapadas de 512 tokens con agregación por máximo.
- Detección determinista separada de Unicode oculto como advertencia complementaria.
- Diseñado específicamente para inyección indirecta (contenido externo consumido por agentes), no solo para prompts directos de usuario.
- Soporte de `text-embeddings-inference` y endpoints compatibles según los metadatos del Hub.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de pensamiento: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correo entrante para agentes de IA: cada correo se puntúa con ventanas de 512 tokens y se bloquea o marca si alguna ventana supera el umbral, evitando que instrucciones embebidas en el cuerpo o en citas lleguen al agente.
- Revisión de documentos subidos por usuarios (PDF convertido a texto, Markdown, HTML): el escáner procesa el documento completo por ventanas y emite una alerta antes de que el agente ejecute herramientas sobre ese contenido.
- Protección de pipelines RAG: los fragmentos recuperados de una base vectorial se pasan por promptscan antes de insertarlos en el contexto del LLM, mitigando inyección indirecta a través de documentos envenenados.
- Análisis de resultados de herramientas web (scraping, búsqueda): el texto devuelto por una herramienta se clasifica antes de reincorporarlo al bucle del agente, con advertencia adicional si contiene Unicode oculto.
- Puerta de seguridad en entornos de CI/CD para prompts: validación de fixtures y casos de prueba de agentes, con el conjunto `ci_test` de 36 archivos como referencia de comportamiento.
- Señal auxiliar en sistemas de moderación: combinado con permisos de herramientas y revisión humana, aporta una capa de detección de intentos de jailbreak y de instrucciones de anulación ("ignore previous instructions").
- Monitorización de tráfico de agentes en producción: puntuación por ventana para generar alertas cuando el score supera el corte configurado, sin depender de que el LLM obedezca o no la inyección.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (0.3.0 frente a 0.4.0 sin publicar):

| Metrica | promptscan 0.3.0 | promptscan 0.4.0 (sin publicar) |
|---|---:|---:|
| AUC global (18 datasets, 29.892 filas) | 0.917 | 0.943 |
| Recall @ 1 % FPR | 0.566 | 0.588 |
| Recall @ umbral por defecto | 0.486 | 0.511 |
| FPR @ umbral por defecto | 0.004 | 0.005 |
| FPR @ 95 % recall | 0.431 | 0.359 |
| FPR NotInject | 0.021 | 0.021 |
| FPR ToxicChat | 0.005 | 0.005 |
| Recall / FPR BIPIA (dirigido, no held out) | 0.08 / 0.00 | 0.34 / 0.00 |
| Recall / FPR PIArena (dirigido, no held out) | 0.58 / 0.01 | 0.85 / 0.01 |
| Recall / FPR pares de frontera | 0.94 / 0.00 | 0.96 / 0.00 |
| Recall / FPR CI test (36 archivos) | 0.78 / 0.22 | 0.72 / 0.22 |
| Archivos reales de agente (2.499 benignos) | 9 (0,360 %) | 16 (0,640 %) |

La evaluación cubre 18 datasets con 29.892 filas (`Athithya117/prompt-injection-eval-suite`, `lmsys/toxic-chat` y el split `ci_test` de 36 archivos de `tests/fixtures/ci_cases.jsonl`) más 2.499 archivos reales de instrucciones de agente del conjunto de validación de 0.3.0. El autor señala que las mejoras en BIPIA y PIArena son en parte in-distribution, ya que el script de generación se escribió específicamente para atacar esas carencias medidas en 0.3.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 141,9 millones de parámetros el modelo es pequeño y cabe con holgura en GPU de consumo, aunque no se publican cifras concretas.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con unos pocos GB de VRAM es suficiente, pero el autor no especifica modelos.
- Cabe en GPU de consumo: sí, por tamaño del checkpoint (141,9 M de parámetros); no se detallan modelos concretos.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` y endpoints compatibles según los metadatos del Hub; el paquete Python `promptscan` expone `Classifier.load()` y `classifier.predict(...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos competidores en la información disponible; la model card remite a `docs/BENCHMARKS.md` del repositorio fuente para comparaciones completas y desgloses por dataset, pero esos datos no están incluidos en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| promptscan (0xdewy) | 141,9 M | Ventana 512 tokens con solapamiento | MIT | Hugging Face, PyPI |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés: no cubre prompt injection en otros idiomas.
- El modelo sigue fallando en muchos ataques y puede marcar instrucciones legítimas; el autor lo describe como una guarda más junto a permisos de herramientas y revisión humana, no como una frontera de seguridad.
- Las puntuaciones son salidas del clasificador, no probabilidades calibradas de daño real en producción.
- Las etiquetas de benchmark incluyen ejemplos revisados por asistentes y sintéticos, no tráfico de producción auditado de forma independiente.
- Regresiones documentadas en 0.4.0 frente a 0.3.0: el FPR global sube de 0,4 % a 0,5 %; el recall de `ci_test` baja de 0,78 a 0,72; las falsas alarmas en archivos reales de agente suben de 9 (0,360 %) a 16 (0,640 %); y el umbral más estricto (0,99805) reduce el recall en `jackhhao_test` (0,74 a 0,41) y `toxicchat` (0,46 a 0,15).
- Las mejoras en inyección indirecta dirigida (BIPIA, PIArena) no son estrictamente held out, ya que el script de generación se diseñó contra esas carencias.
- La estimación de falsas alarmas en archivos reales de agente está limitada por correlación del repositorio, sesgo de selección y posible exposición en pretraining; no establece un FPR de producción del 0,01 %.
- El FPR global del suite (0,5 %) es superior al del conjunto de validación (0,074 %) porque la mezcla de benignos difiere.
- Licencia MIT: permite uso comercial, pero no hay garantía ni soporte asociados.

## Enlaces

- Hugging Face: https://huggingface.co/0xdewy/promptscan
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Conjunto de evaluación: https://huggingface.co/datasets/Athithya117/prompt-injection-eval-suite
- Dataset ToxicChat: https://huggingface.co/datasets/lmsys/toxic-chat
- Datasets de entrenamiento citados: `deepset/prompt-injections`, `S-Labs/prompt-injection-dataset`, `neuralchemy/Prompt-injection-dataset`, `microsoft/llmail-inject-challenge`, `Lakera/gandalf_ignore_instructions`, `lmsys/toxic-chat`
- Documentación en el repositorio fuente (referenciada en la model card, sin URL directa en la información disponible): `docs/BENCHMARKS.md`, `docs/CONTEXT_TRAINING.md`, `docs/LABELS.md`, `dataset_card.md`, `CITATIONS.md`
