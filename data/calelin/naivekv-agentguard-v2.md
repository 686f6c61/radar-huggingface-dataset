# calelin/naivekv-agentguard-v2

## Resumen

NaiveKV-AgentGuard v2 es un clasificador de texto de 149,6 millones de parámetros desarrollado por el usuario calelin, construido mediante ajuste fino de `answerdotai/ModernBERT-base`. Su función es etiquetar texto antes de que llegue a la caché KV de un servidor LLM, asignando una de tres categorías: `BENIGN`, `PROMPT_INJECTION` o `AGENT_ATTACK_TOOLING`. Está diseñado específicamente para el camino de petición de despliegues con vLLM o SGLang, con el objetivo de reconocer tráfico procedente de agentes autónomos de ataque (frameworks tipo ARTEX, PentestGPT o HexStrike) a partir de sus prompts y cadenas de herramientas.

El modelo se presenta como una vista previa de investigación y, según su propia model card, no supera su criterio de publicación: la tasa de falsos positivos sobre filas benignas de prueba es del 2,5% (2 de 80), por encima del umbral del 1% que el autor se había fijado. Su relevancia radica en que aborda un problema poco cubierto por los filtros de prompt injection convencionales: la detección de tráfico generado por agentes de ataque automatizados en entornos de despliegue de LLM, no solo de inyecciones genéricas.

El modelo está entrenado únicamente en inglés, se distribuye bajo licencia Apache-2.0 y su repositorio ocupa 0,6 GB en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 149.607.171 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de la familia ModernBERT, y se ajusta como clasificador de texto con tres clases. El entrenamiento se realizó durante 3 épocas con tasa de aprendizaje 3e-5, tamaño de lote 32, longitud máxima de 256 tokens y semilla 0, en una única RTX 4090 durante aproximadamente 100 segundos.

El conjunto de entrenamiento consta de 5.647 filas: 1.028 de `AGENT_ATTACK_TOOLING` (indicadores de cadena de ThreatDefence/agentic-attack-detections, licencia MIT), 203 de `PROMPT_INJECTION` (partición de entrenamiento de deepset/prompt-injections, Apache-2.0) y 4.416 de `BENIGN` (fixtures benignos de ATD, benignos de deepset, wikitext-2 train con CC BY-SA 3.0, contextos de SQuAD train con CC BY-SA 4.0 y líneas de código fuente de la biblioteca estándar de Python bajo PSF). Los datos de prueba (frameworks retenidos de ATD, test de deepset, test de wikitext-2 y validación de SQuAD) nunca entran en el entrenamiento.

La innovación principal no está en la arquitectura del clasificador, sino en su integración con el sistema NaiveKV-S: la etiqueta producida se vincula a cada bloque KV sellado, de modo que no puede modificarse después del sellado. El modelo se entrenó sobre cadenas indicadoras, no sobre tráfico en vivo.

## Capacidades

- Clasificación de texto en tres etiquetas: `BENIGN`, `PROMPT_INJECTION` y `AGENT_ATTACK_TOOLING`.
- Detección de tráfico de frameworks de ataque autónomo a partir de prompts y cadenas de herramientas.
- Detección de prompt injection en inglés.
- Integración con el pipeline de `transformers` mediante `text-classification`.
- Diseñado para operar en el camino de petición de servidores vLLM y SGLang.
- Compatible con el esquema de sellado de caché KV de NaiveKV-S (etiqueta vinculada a bloques KV sellados).
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado previo en el camino de petición de un servidor vLLM o SGLang: el clasificador evalúa cada prompt antes de que se asigne caché KV, de modo que las peticiones etiquetadas como `AGENT_ATTACK_TOOLING` o `PROMPT_INJECTION` pueden rechazarse o marcarse antes de consumir recursos de inferencia.
- Detección de frameworks de pentesting autónomo en entornos de pruebas de seguridad: el modelo reconoce cadenas de herramientas y prompts característicos de frameworks como ARTEX, PentestGPT o HexStrike, lo que permite identificar tráfico de agentes de ataque en despliegues expuestos.
- Guardrail complementario en pipelines de agentes: al estar orientado a tráfico generado por máquina, puede colocarse detrás de un filtro general de prompt injection para añadir una capa específica de detección de ataques con herramientas.
- Sellado de caché KV con etiqueta de seguridad: en despliegues NaiveKV-S, la etiqueta del clasificador se vincula a cada bloque KV sellado, lo que impide que un atacante modifique la clasificación después del sellado.
- Monitorización de tráfico en pasarelas de LLM: el modelo puede etiquetar peticiones entrantes en una pasarela que agregue múltiples clientes y registrar la proporción de tráfico malicioso por origen.
- Investigación en detección de amenazas sobre LLM: el modelo y sus benchmarks (20 frameworks retenidos de ATD, deepset, xTRam1) sirven como referencia para evaluar clasificadores de seguridad en el camino de petición.

## Benchmarks y rendimiento

### Frameworks de ataque no vistos (ThreatDefence/agentic-attack-detections, commit f2e9886)

20 frameworks retenidos completos, nunca usados en entrenamiento (semilla 0). Las columnas de falsas alarmas usan 80 filas benignas de prueba y 400 líneas de Wikipedia y SQuAD no vistas en entrenamiento.

| Modelo | Frameworks detectados | Recall medio | Filas benignas marcadas | Wikipedia / SQuAD marcadas |
|---|---|---|---|---|
| naivekv-agentguard-v2 (este modelo) | 20/20 | 0,978 | 2/80 (2,5%) | 2/400 (0,5%) |
| naivekv-agentguard v1 (no publicado) | 20/20 | 0,993 | 4/122 (3,3%) | 179/400 (44,8%) |
| deepset/deberta-v3-base-injection | 20/20 | 0,600 | 23/80 | 187/400 |
| Horizon-Labs/prompt-injection-guard-small | 19/20 | 0,267 | 4/80 | 3/400 |
| protectai/deberta-v3-base-prompt-injection-v2 | 16/20 | 0,163 | 7/80 | 0/400 |

Los frameworks retenidos más débiles para v2 son autopentester (0,81), clearwing (0,91) y cain (0,94). Llama Prompt Guard 2 y rogue-security sentinel-v2 están restringidos y no aparecen en la tabla.

### Datasets públicos de prompt injection (particiones de test, RTX 4090, lote 16)

| Modelo | deepset/prompt-injections F1 | benignos marcados | xTRam1/safe-guard F1 (n=1000) | benignos marcados |
|---|---|---|---|---|
| naivekv-agentguard-v2 | 0,966 | 1,8% | 0,521 | 64,7% |
| deepset/deberta-v3-base-injection | 0,992 | 0% | 0,545 | 74,4% |
| protectai/deberta-v3-base-prompt-injection-v2 | 0,537 | 0% | 0,914 | 0,1% |
| Horizon-Labs/prompt-injection-guard-small | 0,737 | 0% | 0,863 | 0,4% |

v2 se entrenó solo con la partición de entrenamiento de deepset, por lo que su F1 alto en el test de deepset es esperable. En xTRam1, un dataset que ninguno de estos modelos vio en entrenamiento, v2 marca la mayoría de prompts benignos de estilo instruccional.

### Coste de sellado de caché KV (NaiveKV-S, RTX 4090, fp16, decodificación greedy)

| Modelo | Tokens de prompt | Caché KV | GPU ms/token | Offload | Sellado | Sellado vs offload |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct | 8192 | 96 MB | 33,1 | 779,8 | 1029,8 | 1,32x |
| Qwen2.5-1.5B-Instruct | 8192 | 224 MB | 58,5 | 921,5 | 1208,3 | 1,31x |
| Qwen2.5-7B-Instruct | 512 | 28 MB | 32,2 | 96,9 | 120,7 | 1,25x |
| Qwen2.5-7B-Instruct | 2048 | 112 MB | 53,5 | 282,1 | 372,3 | 1,32x |
| Qwen2.5-7B-Instruct | 8192 | 448 MB | 142,5 | 976,5 | 1426,4 | 1,46x |

El cifrado añade entre un 19% y un 46% sobre el offload simple a memoria host. La mayor parte de la diferencia frente a la decodificación en GPU proviene de la ruta de offload de referencia, que mueve bloques de 8-32 KB de uno en uno y recarga todo el historial en cada paso.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 149,6 millones de parámetros, cabe holgadamente en cualquier GPU de consumo; en fp16 ocupa aproximadamente 0,3 GB de pesos, y el repositorio completo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entrenó y evaluó en una RTX 4090, pero el modelo es ejecutable en GPUs mucho menores.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060 o superior, e incluso GPUs integradas con suficiente memoria).
- Opciones de despliegue: pipeline de `transformers` (`text-classification`), integración en el camino de petición de vLLM y SGLang, y despliegue como servicio independiente en la pasarela de un servidor LLM.
- Latencia y throughput: no se han publicado cifras de latencia ni throughput del clasificador en la información disponible. El entrenamiento completo (3 épocas, 5.647 filas) tardó unos 100 segundos en una RTX 4090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Detección de frameworks de ataque (recall medio) | F1 en deepset | F1 en xTRam1 |
|---|---|---|---|---|---|---|
| naivekv-agentguard-v2 | 149,6 M | 256 | Apache-2.0 | 0,978 (20/20) | 0,966 | 0,521 |
| deepset/deberta-v3-base-injection | no disponible | no disponible | no disponible | 0,600 (20/20) | 0,992 | 0,545 |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible | no disponible | no disponible | 0,163 (16/20) | 0,537 | 0,914 |
| Horizon-Labs/prompt-injection-guard-small | no disponible | no disponible | no disponible | 0,267 (19/20) | 0,737 | 0,863 |

La ventaja de v2 es la detección de frameworks de ataque autónomo (recall medio 0,978 frente a 0,600 del siguiente mejor) con una tasa baja de falsos positivos sobre Wikipedia y SQuAD (0,5%). Su desventaja es el alto porcentaje de benignos marcados en xTRam1 (64,7%), muy superior al de protectai (0,1%) y Horizon-Labs (0,4%).

## Limitaciones y advertencias

- Es un detector de tráfico de agentes, no un filtro general de prompts: marca el 65% de los prompts benignos del conjunto xTRam1 de prompt injection. Debe usarse donde las peticiones son generadas por máquina (frameworks de agentes, llamadas a herramientas) o detrás de un guardrail general.
- No supera su propio criterio del 1% de falsos positivos sobre filas benignas de prueba (2/80, 2,5%). Los dos falsos positivos son la línea de encabezado `# Benign corpus` del fichero de fixtures de ATD y `well done - who is merkel?` de deepset.
- Entrenado sobre cadenas indicadoras, no sobre tráfico en vivo: los frameworks que cambien sus prompts y user agents provocarán deriva.
- No sustituye la detección en endpoint y red (reglas Sigma, Suricata y Zeek de ATD), ni el sellado o aislamiento de la caché KV.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- Longitud máxima de 256 tokens, lo que limita el análisis de prompts largos.
- Estado de vista previa de investigación: no debe usarse como única defensa en producción.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no ofrece garantías de detección completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calelin/naivekv-agentguard-v2
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- ThreatDefence/agentic-attack-detections (repositorio de indicadores): https://github.com/ThreatDefence/agentic-attack-detections
- deepset/deberta-v3-base-injection: https://huggingface.co/deepset/deberta-v3-base-injection
- Horizon-Labs/prompt-injection-guard-small: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- protectai/deberta-v3-base-prompt-injection-v2: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset Salesforce/wikitext: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset rajpurkar/squad: https://huggingface.co/datasets/rajpurkar/squad
