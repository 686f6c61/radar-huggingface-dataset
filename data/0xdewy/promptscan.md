# 0xdewy/promptscan

## Resumen

promptscan es un clasificador de texto en inglés especializado en detectar *prompt injection* (directa e indirecta) en archivos y textos que leen agentes de IA. Lo desarrolla el usuario 0xdewy y está construido como un fine-tuning de `microsoft/deberta-v3-small`, un transformer encoder de 141,9 millones de parámetros con licencia MIT. Su propósito es actuar como guardrail de seguridad en pipelines de agentes, servidores MCP y flujos de automatización que ingieren contenido no confiable.

El modelo emplea una única cabeza de clasificación aplicada sobre ventanas solapadas de 512 tokens; la puntuación final del documento es la de la ventana con mayor score. La versión 0.4.0 fija un umbral de corte de 0,99805 almacenado en `config.json` y se distribuye con un ecosistema asociado (CLI, GitHub Action, servidor MCP y API en vivo) que facilita su integración en producción.

Su relevancia actual radica en que la inyección indirecta de prompts —instrucciones maliciosas embebidas en documentos, páginas web o resultados de herramientas— es uno de los vectores de ataque más habituales contra agentes LLM, y este modelo ofrece un detector ligero, desplegable en CPU o GPU modesta, con benchmarks públicos sobre 18 conjuntos de datos y 29.892 filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-small (fine-tuning) |
| Parametros totales | 141.896.450 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (ventanas solapadas para documentos largos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint 0.3.0 de promptscan, a su vez fine-tuneado desde `microsoft/deberta-v3-small`. La inferencia aplica una cabeza de clasificación binaria sobre ventanas de 512 tokens con solapamiento, tomando el score máximo como puntuación del documento completo. El escáner complementa esta señal con una advertencia determinista independiente para caracteres Unicode ocultos.

El entrenamiento de la versión 0.4.0 se realizó sobre 39.935 filas: 36.292 filas de *replay* ancladas al profesor desde `data/v2/train.parquet` (preservando el 100 % de las filas de CI, código, frontera y documentación de seguridad) más 3.643 filas de inyección indirecta, *prefix-jailbreak* y negativos duros deduplicados frente a los conjuntos de evaluación. Se entrenaron 800 pasos de optimizador con batch efectivo de 32, learning rate 3e-6, las 6 capas superiores del encoder descongeladas, peso de destilación KL de replay 4.0 y longitud máxima de ventana 512. Los conjuntos de datos de origen incluyen `deepset/prompt-injections`, `S-Labs/prompt-injection-dataset`, `neuralchemy/Prompt-injection-dataset`, `microsoft/llmail-inject-challenge`, `Lakera/gandalf_ignore_instructions` y `lmsys/toxic-chat`.

## Capacidades

- Clasificación binaria de *prompt injection* directa e indirecta en texto y archivos.
- Procesamiento de documentos largos mediante ventanas solapadas de 512 tokens con agregación por máximo.
- Detección complementaria de caracteres Unicode ocultos mediante reglas deterministas en el escáner.
- Integración con servidores MCP, CLI (`uvx promptscan .`) y GitHub Action para escaneo en CI/CD.
- API en vivo y endpoints compatibles con el Hub (`endpoints_compatible`, `text-embeddings-inference`).
- Salida de score de clasificador con umbral configurable (0,99805 por defecto en v0.4.0).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Guardrail en agentes que leen archivos del usuario: antes de pasar el contenido de un documento, correo o issue a un agente LLM, promptscan puntúa cada ventana de 512 tokens y bloquea o marca el documento si supera el umbral, mitigando inyecciones indirectas embebidas.
- Protección de servidores MCP: el servidor MCP incluido en el repositorio permite escanear automáticamente las respuestas de herramientas antes de que el agente las consuma, reduciendo el riesgo de instrucciones maliciosas en resultados de búsqueda o APIs de terceros.
- Escaneo en pipelines de CI/CD: la GitHub Action y el CLI (`uvx promptscan .`) permiten auditar repositorios en busca de prompts maliciosos en fixtures, tests o documentación antes de desplegar agentes.
- Filtrado de entrada en aplicaciones de chat: como clasificador ligero (141,9 M de parámetros), puede ejecutarse en CPU y filtrar mensajes de usuario que intenten *jailbreak* o extracción de system prompt antes de llegar al modelo principal.
- Moderación de contenido en ingesta de datos: combinado con `lmsys/toxic-chat`, el modelo puede usarse para marcar conversaciones sospechosas en datasets de entrenamiento o logs de producción.
- Auditoría de seguridad de agentes en producción: la API en vivo y el escáner permiten monitorizar tráfico real y generar alertas cuando el score supera el umbral, integrándose con sistemas de revisión humana.
- Detección de ataques en contenido web scrapeado: al procesar páginas antes de pasarlas a un agente RAG, el modelo reduce el riesgo de *indirect prompt injection* en resultados de búsqueda o documentación externa.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (18 conjuntos de datos, 29.892 filas):

| Metrica | promptscan 0.3.0 | promptscan 0.4.0 |
|---|---:|---:|
| AUC global (18 datasets, 29.892 filas) | 0,917 | 0,943 |
| Recall @ 1 % FPR | 0,566 | 0,588 |
| Recall @ umbral por defecto | 0,486 | 0,511 |
| FPR @ umbral por defecto | 0,004 | 0,005 |
| FPR @ 95 % recall | 0,431 | 0,359 |
| NotInject FPR | 0,021 | 0,021 |
| ToxicChat FPR | 0,005 | 0,005 |
| BIPIA recall / FPR (dirigido, no held out) | 0,08 / 0,00 | 0,34 / 0,00 |
| PIArena recall / FPR (dirigido, no held out) | 0,58 / 0,01 | 0,85 / 0,01 |
| Boundary pairs recall / FPR | 0,94 / 0,00 | 0,96 / 0,00 |
| CI test recall / FPR (36 archivos) | 0,78 / 0,22 | 0,72 / 0,22 |
| Archivos reales de agente (2.499 benignos) | 9 (0,360 %) | 16 (0,640 %) |

El umbral 0,99805 se seleccionó sobre `data/v2/val.parquet` con objetivo de 0,1 % de FPR (`val fpr = 0,00074`, `hard_fpr = 0,00056`, 1/1.777 negativos duros). El FPR global del suite es 0,5 % porque la mezcla benigna difiere de la de validación. El autor advierte de que las mejoras en BIPIA y PIArena son parcialmente in-distribution, ya que el script de generación se diseñó específicamente para cubrir esas carencias.

## Requisitos de hardware

- VRAM estimada: al tratarse de un encoder de 141,9 M de parámetros en safetensors (repo de 2,1 GB, pesos en fp32/fp16), la inferencia cabe holgadamente en menos de 1 GB de VRAM en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU con latencias de milisegundos por ventana.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también en Apple Silicon y CPU.
- Opciones de despliegue: `transformers` (librería nativa), `text-embeddings-inference`, endpoints compatibles del Hub, CLI `uvx promptscan .`, servidor MCP y GitHub Action del repositorio `github.com/0xdewy/promptscan`.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera del orden de milisegundos por ventana de 512 tokens en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| promptscan 0.4.0 | 141,9 M | 512 tokens/ventana | Clasificador de prompt injection | MIT | Hugging Face, CLI, MCP, API |
| Meta Prompt Guard 2 | no disponible en la informacion | no disponible | Clasificador de prompt injection | no disponible | Referenciado en comparativas del autor |
| LLM Guard | no disponible en la informacion | no disponible | Suite de guardrails (incluye detector de injection) | no disponible | Referenciado en comparativas del autor |
| DeBERTa-v3-small (base) | 141,9 M | 512 tokens | Encoder genérico NLU | MIT | Hugging Face |

El autor publica comparativas frente a LLM Guard y Meta Prompt Guard 2 en `promptscan.dewy.ch/articles`, pero los resultados numéricos de esas comparativas no están incluidos en la información disponible.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado para otros idiomas.
- No es una frontera de seguridad: el autor recomienda usarlo como un guardrail adicional junto a permisos de herramientas y revisión humana, no como única defensa.
- Riesgo de falsos positivos: en archivos reales de agente benignos, la tasa de falsas alarmas es 0,640 % (16/2.499) en v0.4.0, con cota superior binomial del 95 % de 0,971 %; no se ha demostrado un FPR de producción de 0,01 %.
- Regresiones frente a 0.3.0: el FPR global subió de 0,4 % a 0,5 %; el recall en `ci_test` bajó de 0,78 a 0,72; el umbral más estricto reduce el recall en `jackhhao_test` (0,74 a 0,41) y `toxicchat` (0,46 a 0,15).
- Los scores son salidas del clasificador, no probabilidades calibradas de daño real.
- Las etiquetas de benchmark incluyen ejemplos revisados por asistentes y sintéticos, no tráfico de producción auditado de forma independiente.
- Las mejoras en BIPIA y PIArena no son estrictamente held out, ya que los datos se generaron apuntando a esas carencias.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantías ni soporte asociados.
- El modelo no genera texto ni ejecuta acciones: cualquier despliegue debe combinarlo con el componente que consume el score y decide bloquear o permitir.

## Enlaces

- Hugging Face: https://huggingface.co/0xdewy/promptscan
- Escáner en vivo y API: https://promptscan.dewy.ch
- Benchmarks interactivos (18 datasets, 29.892 filas): https://promptscan.dewy.ch/benchmarks
- Advisorys verificados de GitHub: https://promptscan.dewy.ch/advisories
- Comparativas de detectores (LLM Guard, Meta Prompt Guard 2): https://promptscan.dewy.ch/articles
- Repositorio, CLI, GitHub Action y servidor MCP: https://github.com/0xdewy/promptscan
