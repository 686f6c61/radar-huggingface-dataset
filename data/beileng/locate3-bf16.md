# beileng/locate3-bf16

## Resumen

`locate3-bf16` es un modelo de clasificación de tokens (token-classification) desarrollado por el usuario `beileng`, especializado en localizar y segmentar el texto narrativo ("PROSE") dentro de respuestas generadas por modelos de lenguaje en escenarios de escritura de novelas y roleplay (por ejemplo, SillyTavern). La tarea consiste en separar el cuerpo de la narración de bloques funcionales como barras de estado, scripts de actualización de variables, tarjetas `<details>` incrustadas o resúmenes de trama.

El modelo se construye sobre el backbone bidireccional `jhu-clsp/mmBERT-base` (ModernBERT multilingüe, 8.192 tokens de contexto nativo) y añade una cabeza de clasificación por línea con un CRF lineal de 5 clases. Con ~308,8 millones de parámetros, no realiza generación autoregresiva, sino una lectura única del texto completo para etiquetar cada línea no vacía. Su relevancia radica en que mejora drásticamente la tasa de rechazo de respuestas sin texto narrativo (98,51% frente al 17,91% de la generación anterior) y puede ejecutarse en CPU pura en BF16 sin VRAM dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bidireccional (`ModernBertModel`) + cabeza de clasificación por línea + CRF lineal de 5 estados |
| Parametros totales | 308.863.145 (~308,8M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens nativos; segmentación con ventana deslizante para textos más largos |
| Tipos de cuantizacion | BF16 (encoder) y FP32 (cabeza de pooling y matriz de transición CRF); no se documentan otras |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache-2.0 (modelo); MIT (base `jhu-clsp/mmBERT-base`) |
| Formato de pesos | `safetensors` (archivo único `model.safetensors`, ~621,6 MB) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder ModernBERT con dimensión oculta 768 y 22 capas: una capa de atención global cada 3 capas y el resto con atención local deslizante de ventana 128. Sobre este backbone se añade una cabeza de pooling por línea que concatena el token inicial, el token final y una suma ponderada por atención intra-línea (proyección 2304 → 768), seguida de una capa lineal de 5 clases y decodificación Viterbi mediante un CRF lineal 5×5.

El entrenamiento se realizó por ajuste completo (full fine-tuning) sobre un conjunto de 19.914 ejemplos anotados dos veces de forma independiente con `Qwen4-35B-A3B` en modo de razonamiento y posteriormente arbitrados en casos de desacuerdo. La partición se hizo por usuario para evitar fugas: 18.538 ejemplos de entrenamiento, 1.000 de validación y 376 de prueba ciega. Tras el fine-tuning se aplicó un refinamiento con GRPO (Group Relative Policy Optimization). Las etiquetas de razonamiento del modelo anotador se tratan como contenido `OTHER` y no se reproducen en la salida del clasificador.

## Capacidades

- Clasificación por línea en cinco categorías: `OTHER` (0), `PROSE` (1), `STATUS` (2), `VAR_UPDATE` (3) y `CODE_CARD` (4).
- Segmentación de intervalos de caracteres para cada bloque `PROSE`, permitiendo extraer múltiples tramos cuando el texto narrativo se ve interrumpido por tarjetas o bloques de código.
- Detección de respuestas sin texto narrativo (rechazo de resúmenes, fichas de personaje, mensajes de rechazo de API, etc.).
- Decodificación con CRF que impone coherencia secuencial entre etiquetas de líneas contiguas.
- Manejo de textos más largos que 8.192 tokens mediante ventana deslizante y decodificación CRF unificada.
- Soporte de etiquetas `<think>` como contenido `OTHER`, sin emitirlas en la salida.
- No dispone de generación de texto, tool calling, visión ni audio: es un modelo exclusivamente de clasificación de tokens.

## Casos de uso

- **Preprocesado en pipelines de reescritura de novelas**: el modelo identifica qué tramos son `PROSE` para que un modelo generativo de reescritura solo modifique esas regiones y preserve intactos los bloques de estado, tarjetas y scripts.
- **Integración en SillyTavern y frontends de roleplay**: permite separar la respuesta del LLM en cuerpo narrativo y bloques funcionales (barras de estado, actualizaciones de variables) antes de renderizar la interfaz.
- **Filtrado de respuestas vacías o no narrativas**: con una tasa de rechazo del 98,51% en el conjunto de prueba, sirve como guardarraíl para descartar respuestas que solo contienen resúmenes o fichas de personaje sin activar el reescritor.
- **Extracción de paneles de estado**: al etiquetar `STATUS` de forma separada, se pueden parsear paneles de atributos (salud, hora, vestimenta) para mostrarlos en widgets dedicados.
- **Detección de scripts de actualización de variables**: la clase `VAR_UPDATE` aísla instrucciones como `<UpdateVariable>` o `_.set` para que un motor de plugins las ejecute sin contaminar el texto visible.
- **Ejecución en entornos sin GPU**: con 0 VRAM y ~622 MB de RAM en BF16 sobre CPU con AVX512-BF16, es viable en portátiles o servidores modestos con latencias de 400-600 ms por documento.
- **Clasificación de tarjetas y bloques de código incrustados**: la clase `CODE_CARD` permite identificar tarjetas `<details>` o bloques de chat simulados para tratarlos de forma diferenciada en la interfaz.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de prueba ciega de 376 documentos y validación de 1.000):

| Modelo | Conjunto | Acierto con/sin texto | Rechazo sin texto | F1 línea `PROSE` | Macro-F1 5 clases | 5 líneas correctas por documento | Tiempo por documento (4090) |
|---|---|---|---|---|---|---|---|
| `locate2` (0.8B generativo) | test | 70,48% | 17,91% | 0,8330 | — | — | 271,9 ms (batch 8) |
| `locate3-gte` (fine-tuning) | test | 99,73% | 100,00% | 0,9928 | 0,8521 | 60,37% | 10,4 ms |
| `locate3-mmbert` (fine-tuning) | test | 98,67% | 97,01% | 0,9889 | 0,8742 | 65,43% | 15,5 ms |
| `locate3-bf16` (este modelo, +GRPO) | test | 99,20% | 98,51% | 0,9913 | 0,8704 | 65,43% | 15,5 ms |
| `locate3-gte` (fine-tuning) | val | 98,40% | 98,75% | 0,9904 | 0,9350 | 71,10% | 10,2 ms |
| `locate3-mmbert` (fine-tuning) | val | 98,70% | 98,50% | 0,9924 | 0,9478 | 75,20% | 15,5 ms |
| `locate3-bf16` (este modelo, +GRPO) | val | 98,70% | 99,25% | 0,9922 | 0,9467 | 76,10% | 15,5 ms |

F1 por clase en validación para este modelo: `PROSE` 0,9922 (precisión 0,9981), `VAR_UPDATE` 0,9735, `OTHER` 0,9587, `STATUS` 0,9489 y `CODE_CARD` 0,8600.

## Requisitos de hardware

- VRAM estimada en GPU: 0,9-2,2 GB en BF16 sobre RTX 4090.
- Funciona en GPU consumer (RTX 4090, y previsiblemente cualquier GPU NVIDIA con ≥2 GB de VRAM y soporte BF16).
- Ejecución en CPU pura: 0 VRAM, ~622 MB de RAM; con 6 hilos Zen4/Zen5 y `AVX512_BF16` la mediana es de ~421 ms por documento (media ~556 ms).
- Latencia en RTX 4090 BF16: ~15,5 ms por documento.
- No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; el autor menciona un script `infer.py` propio para la inferencia con ventana deslizante.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rechazo sin texto (test) | Macro-F1 (test) | Licencia |
|---|---|---|---|---|---|---|
| `locate3-bf16` | Clasificación por línea + CRF | ~308,8M | 8.192 | 98,51% | 0,8704 | Apache-2.0 |
| `locate3-mmbert` | Igual, sin GRPO | ~308,8M | 8.192 | 97,01% | 0,8742 | Apache-2.0 |
| `locate3-gte` | Fine-tuning sobre `gte-multilingual-mlm-base` | no disponible | no disponible | 100,00% | 0,8521 | no disponible |
| `locate2` | Generativo (Qwen3.5-0.8B) con citas | ~0,8B | no disponible | 17,91% | — | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en chino (`zh`); su comportamiento en otros idiomas no está documentado.
- La clase `CODE_CARD` es la de menor rendimiento (F1 0,86), por lo que la separación fina entre tarjetas, código y bloques HTML puede presentar errores.
- La calidad del etiquetado depende de las anotaciones generadas por un modelo (`Qwen4-35B-A3B`) y arbitradas manualmente, con posibles sesgos heredados del anotador.
- El modelo no genera texto ni ofrece tool calling: cualquier uso fuera de la clasificación de líneas requiere un componente adicional.
- El autor declara el modelo solo para fines de investigación y prohíbe usos ilegales o inapropiados; la licencia Apache-2.0 permite uso comercial, pero el modelo base `jhu-clsp/mmBERT-base` se rige por MIT.
- Para secuencias superiores a 8.192 tokens la segmentación por ventana deslizante puede introducir errores en los límites entre segmentos.
- La información sobre cuantizaciones distintas de BF16 y sobre integraciones con frameworks de inferencia estándar no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/beileng/locate3-bf16
- Informe técnico: https://huggingface.co/beileng/locate3-bf16/blob/main/TECHNICAL_REPORT.md
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
