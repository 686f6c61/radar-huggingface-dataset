# agu18dec/olmo3-7b-sparsifier

## Resumen

`agu18dec/olmo3-7b-sparsifier` es una herramienta de interpretabilidad basada en un modelo auxiliar que puntúa los componentes del cambio de pesos producido por un fine-tune de `allenai/Olmo-3-7B-Instruct`. No es un modelo generativo para uso general: es un "sparsifier" que, dado el delta de pesos de un fine-tune (LoRA o full fine-tune), ordena los 3.584 componentes más grandes del cambio y permite reconstruir una fracción significativa del efecto del fine-tune activando solo unos pocos de ellos en el modelo base.

Lo desarrolla el usuario `agu18dec` y se publica bajo el ecosistema de OLMo, con etiquetas de interpretabilidad y model-diffing. Su relevancia radica en que ofrece una forma práctica de aislar y estudiar qué partes de los pesos explican el comportamiento adquirido por un fine-tune, sin necesidad de prompts para la fase de selección de componentes: la puntuación se deriva únicamente de los cambios de pesos. Con 64 componentes activados sobre OLMo base recupera de media el 72% del cambio en las predicciones de siguiente token (medido sobre 490 fine-tunes no vistos), frente al 56% que logran los 64 componentes más grandes.

El repositorio ocupa 0,3 GB y se distribuye con un script `sparsify.py` que genera un adaptador LoRA y un fichero JSON con los componentes puntuados. El sparsifier en sí reutiliza OLMo 3 7B con pesos congelados más una LoRA de rango 16 y una capa lineal de salida, con 40,1 millones de parámetros entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base OLMo 3 7B (transformer denso) congelado + LoRA de rango 16 + capa lineal de salida (4.096 entradas, 1 puntuación) |
| Parametros totales | 7B en el modelo base congelado; 40,1 millones de parámetros entrenados en el sparsifier |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El sparsifier no es un modelo independiente desde cero: mantiene congelados los pesos de `allenai/Olmo-3-7B-Instruct` y añade una LoRA de rango 16 junto con una capa lineal que sustituye a la proyección de vocabulario, produciendo una puntuación por componente. La entrada son 3.584 componentes extraídos mediante SVD de las 224 matrices de pesos de OLMo (32 capas × 7 matrices: query, key, value, output, gate, up y down), tomando los 16 componentes más grandes de cada matriz. Cada componente se representa por su dirección de lectura, su dirección de escritura y 22 números adicionales (4 de tamaño y 18 de posición), lo que da una entrada de 3.584 × (4.096 + 4.096 + 22) y una salida de 3.584 puntuaciones.

El entrenamiento no usa puntuaciones objetivo supervisadas. En cada paso se puntúan los componentes de 16 fine-tunes, se elige aleatoriamente un k entre 2 y 1.024, se activan los k mejores componentes en OLMo base (con conmutadores suaves durante el entrenamiento) y se compara la predicción de siguiente token con la del fine-tune sobre los primeros diez tokens de las respuestas de este a prompts cotidianos. La pérdida es `KL(fine-tune ‖ OLMo base + mejores k) / KL(fine-tune ‖ OLMo base)`. Se entrenó con 4.350 fine-tunes (2.272 LoRA de rango 8 a 512 y 2.078 full fine-tunes) en 1.500 pasos, unas 2,3 horas en 4 GPU. Un segundo entrenamiento con otra semilla sobre 4.212 fine-tunes reproduce el resultado (72% con 64 componentes, 89% de coincidencia en los componentes elegidos).

## Capacidades

- Puntuación de los 3.584 componentes más grandes del cambio de pesos de un fine-tune de OLMo 3 7B Instruct.
- Selección de los mejores componentes a partir únicamente de los pesos, sin necesidad de prompts en la fase de ranking.
- Generación de un adaptador LoRA para OLMo base con los 64 mejores componentes, cargable con `peft` y con escala ajustable (0 = OLMo base, 1 = como en el fine-tune, 2 = el doble).
- Exportación de un fichero `components.json` con capa, matriz y puntuación de cada componente, ordenado de mejor a peor.
- Estimación, mediante prompts opcionales (por defecto 256 primeros mensajes de WildChat, o un fichero propio con `--prompts`), de cuánto del cambio del fine-tune se recupera activando solo esos componentes.
- Comprobación de fine-tunes LoRA o full fine-tunes, pasados como carpeta local o nombre en Hugging Face mediante `--tuned`.
- No dispone de capacidades generativas propias, tool calling, agentes ni visión: es una herramienta de análisis de pesos.

## Casos de uso

- Análisis de fine-tunes ajenos para entender qué parte del cambio de pesos explica el comportamiento adquirido: se le pasa el fine-tune, se obtiene el ranking y se estudian los componentes más relevantes por capa y matriz.
- Auditoría de comportamientos ocultos: dado un fine-tune con comportamiento no deseado (por ejemplo, aprendido sin disparador explícito), el sparsifier localiza los componentes responsables y permite inspeccionarlos de forma aislada.
- Análisis de model-diffing en investigación: comparar dos fine-tunes del mismo modelo base a través de los componentes comunes que selecciona el sparsifier.
- Compresión de fine-tunes a LoRA de muy baja dimensión: a partir de un full fine-tune, reconstruir un adaptador de 64 componentes que reproduce una fracción sustancial del efecto (con el caveat de que solo cubre los primeros diez tokens de las respuestas).
- Estudio de seguridad y alineamiento: analizar el paso DPO de OLMo o fine-tunes con preferencias para ver qué componentes concentran el cambio de comportamiento.
- Docencia o reproducción de metodología de interpretabilidad en modelos de 7B: el pipeline es reproducible en una sola GPU de 48 GB en aproximadamente un minuto, lo que facilita experimentos de laboratorio.

## Benchmarks y rendimiento

Resultados de recuperación del cambio con 64 componentes activados, medidos como `1 - pérdida` (100% = fine-tune, 0% = OLMo base) sobre los primeros diez tokens de las respuestas del fine-tune a 256 prompts cotidianos:

| Fine-tunes de test | 64 al azar | Los 64 más grandes | Los 64 del sparsifier |
|---|---|---|---|
| Todos (490) | 4% | 56% | 72% (rango 95%: 69–73) |
| 245 LoRA | 5% | 73% | 84% |
| 245 full fine-tunes | 4% | 39% | 60% |

Con 256 componentes la recuperación alcanza el 90% (los 256 más grandes, el 84%). Para respuestas completas, en 150 fine-tunes, los 64 mejores recuperan el 35% de un hábito (los 64 más grandes, el 25%) y los 256 mejores el 74% (los 256 más grandes, el 65%). En comportamientos ocultos sin palabra disparadora (12 de AuditBench, en conversaciones completas), los 64 componentes recuperan el 50% en LoRA (los 64 más grandes, 55%) y el 30% en full fine-tunes (los 64 más grandes, 1%).

Ejemplos publicados con fine-tunes de terceros:

| Fine-tune | Tipo | Cambio recuperado con 64 componentes |
|---|---|---|
| `longtermrisk/OLMo-3-7B-old-bird-names-v2-sft` | todos los pesos entrenados | ~80% |
| `eac123/olmo-3-7b-pirateunhelpful` | LoRA | ~75% |
| `allenai/Olmo-3-7B-Instruct-DPO --start allenai/Olmo-3-7B-Instruct-SFT` | todos los pesos entrenados | ~40% |

## Requisitos de hardware

- Inferencia: una GPU con 48 GB de memoria (medido en una B200, aproximadamente 1 minuto incluyendo descargas con conexión rápida).
- Capacidad de memoria: el modelo base OLMo 3 7B y el fine-tune objetivo deben cargarse simultáneamente, lo que explica el requisito de 48 GB.
- No cabe en GPU de consumo de 24 GB (RTX 4090) en la configuración descrita, salvo que se cuantice o se reduzca el conjunto de operaciones, algo no documentado.
- Opciones de despliegue: script `sparsify.py` con `torch`, `transformers==5.17.0`, `safetensors`, `huggingface_hub` y `datasets`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo generativo de uso general.
- Latencia y throughput: aproximadamente 1 minuto por ejecución de análisis en una B200 con descargas rápidas; no se documentan más cifras.

## Comparativa con modelos similares

No se documentan cifras comparativas frente a otras herramientas de interpretabilidad o model-diffing en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento (recuperación con 64 componentes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `agu18dec/olmo3-7b-sparsifier` | 40,1 M entrenados sobre OLMo 3 7B congelado | no disponible | 72% medio (490 fine-tunes no vistos) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo es válido para `allenai/Olmo-3-7B-Instruct` en la revisión `6e5971d9eba42665f5bd5a0fcf047f299ce1dccc`; no está documentado para otras revisiones ni para otros modelos.
- La puntuación se entrena para los primeros diez tokens de la respuesta del fine-tune; en respuestas completas solo recupera el 35% con 64 componentes (frente al 72% en los primeros diez tokens).
- En comportamientos ocultos sin palabra disparadora (AuditBench) rinde peor que los 64 componentes más grandes en full fine-tunes (30% frente a 1%) y en LoRA los 64 más grandes igualan o superan el resultado (55% frente a 50%).
- Los resultados varían aproximadamente en un punto entre ejecuciones porque las respuestas se muestrean al azar.
- El ranking se obtiene solo de los pesos y no depende de prompts, pero la última línea de evaluación sí los usa (por defecto 256 primeros mensajes de WildChat, o un fichero propio).
- Requiere `transformers==5.17.0`; con la versión 5.11.0 OLMo 3 se ejecuta sin error pero produce posiciones incorrectas en algunas capas.
- Licencia no especificada en la model card: no se puede confirmar uso comercial.
- La selección de los 64 componentes genera un adaptador LoRA cuya escala actúa como dial (0, 1, 2), pero no se documenta el efecto de otras escalas.
- Sesgos y alucinaciones: no disponible; al ser una herramienta de análisis de pesos no genera texto propio, pero hereda las limitaciones del modelo base sobre el que se evalúa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agu18dec/olmo3-7b-sparsifier
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Dataset de prompts por defecto: https://huggingface.co/datasets/allenai/WildChat-1M
- Fine-tune de ejemplo 1: https://huggingface.co/longtermrisk/OLMo-3-7B-old-bird-names-v2-sft
- Fine-tune de ejemplo 2: https://huggingface.co/eac123/olmo-3-7b-pirateunhelpful
- Fine-tune de ejemplo 3: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Fine-tune SFT de referencia: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
