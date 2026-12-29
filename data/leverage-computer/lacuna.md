# leverage-computer/lacuna

## Resumen

Lacuna (etiquetado en el repositorio como `lacuna`, versión v1.10.0 / Model v16 / Gen 24) es un modelo de detección de secretos y redacción selectiva orientado a la prevención de fuga de datos (DLP) en entornos de agentes de IA locales. Lo desarrolla leverage-computer y se publica en Hugging Face bajo el identificador `leverage-computer/lacuna`, con licencia Apache 2.0 y un tamaño de repositorio de 24,4 GB.

El modelo resuelve un problema concreto: filtrar credenciales y datos sensibles antes de que un prompt, un adjunto `@file`, un `git diff`, una salida de herramienta (`Bash`, `Read`, `Grep`, `MCP`/`WebFetch`) o un documento largo lleguen a la inferencia de un LLM. A diferencia de los enfoques basados en expresiones regulares o heurísticas como Gitleaks o TruffleHog, Lacuna aprende de extremo a extremo la detección, el rechazo de señuelos, la invariancia ante variaciones de superficie y los límites exactos de los spans a nivel de byte.

Arquitectónicamente parte de `jhu-clsp/mmBERT-base` (112,2 M de parámetros activos no de embedding, 22 capas y 768 dimensiones), al que añade una Char-CNN sobre bytes UTF-8, una CRF lineal de cadena aprendida con 21 estados, una cabeza de fronteras de byte y una cabeza de rúbrica de secuencia multilabel. Se exporta a ONNX con cuantización INT8 QAT (308,1 MB) y puede ejecutarse con `onnxruntime` sin PyTorch en tiempo de ejecución, o mediante una CLI nativa en Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | jhu-clsp/mmBERT-base (22 capas, 768d) + Char-CNN UTF-8 (Conv2d) en FP32 + CRF lineal de cadena aprendida (21 estados) + cabeza de fronteras de byte + cabeza de rúbrica multilabel |
| Parametros totales | 112,2 M de parametros activos no de embedding (declarados en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no declara una ventana concreta) |
| Tipos de cuantizacion | INT8 QAT (ONNX, 308,1 MB); cabezas de clasificacion, Char-CNN y proyecciones `mlp/Wo` se preservan en FP32 |
| Idiomas soportados | en, de, fr, es, pt, ja, zh, ko, tr |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con cache `.ort`), ejecutable via onnxruntime; CLI nativa en Rust |
| Pipeline | token-classification |
| Modelo base | jhu-clsp/mmBERT-base |
| Tarea declarada | secret-detection, dlp, redaction, security |

## Arquitectura y entrenamiento

La arquitectura es un hibrido que parte de un transformer codificador multilingue `jhu-clsp/mmBERT-base` de 22 capas y 768 dimensiones. Sobre sus representaciones se apilan cuatro componentes: una Char-CNN de bytes UTF-8 con `Conv2d` exacta en FP32, una CRF lineal de cadena aprendida de 21 estados, una cabeza contextual de fronteras de byte a nivel de sub-token UTF-8 y una cabeza de rúbrica de secuencia multilabel. Todo el proceso de detección, rechazo de señuelos, invariancia a variaciones de superficie y determinación precisa de los límites de span a nivel de byte es puramente neuronal, sin expresiones regulares ni heurísticas.

El modelo se entrenó sobre 40.179 filas sin solapamiento entre entrenamiento y evaluación. De ellas, 37.397 corresponden a replay fundacional de la versión v15 con consistencia teacher-student ante perturbaciones (erratas de contexto simetricas, etiquetas operativas en linea como `#prod`, `[prod]` o `// prod`, envoltorios de chat y Markdown, y salto de línea final), y 2.782 son contrastivas de invariancia entrenadas en 8 idiomas, dejando `nl`, `pl`, `ar`, `ru` y `hi` fuera del entrenamiento como prueba zero-shot. Se empleo LwF con QAT y una mezcla de pesos en la misma cuenca (`0.85 × gen24_raw + 0.15 × v15`, con `T = 1.550`). Las capas de frontera se entrenaron con un peso simetrico de `4×` en los bordes internos y externos del span. En la exportacion ONNX se aplicaron optimizaciones deterministas (`CharCNNFusion` a `Conv2d(N=B)`, 66 reescrituras `Slice → Split` en GeGLU + RoPE `rotate_half`, poda de 1.012 nodos muertos) con diferencias maximas frente a PyTorch de 0,035 en la rúbrica y 0,046 por tensor.

## Capacidades

- Deteccion de secretos y credenciales en texto libre y codigo fuente, con rechazo de señuelos y lookalikes.
- Redaccion quirurgica a nivel de byte: genera spans exactos sin romper la sintaxis del codigo (98,0% Exact en el conjunto `X8`, 100% de sintaxis preservada).
- Invariacia a variaciones de superficie y erratas simetricas en el contexto (0,33% de cambio de polaridad y 0,33% de deriva de fronteras en `X18`).
- Multiples idiomas: en, de, fr, es, pt, ja, zh, ko y tr, con capacidad zero-shot declarada en pruebas fuera de entrenamiento.
- Manejo de documentos multi-chunk (2,8 a 8,8 KB en el conjunto `X15`) mediante refinamiento con arrastre de fronteras y union de solapes del mismo etiquetado.
- Integracion con flujos de agentes de IA: prompts, `@file` adjuntos, `git diff`/`git show`, salidas de herramientas (`Bash`, `Read`, `Grep`, `MCP`/`WebFetch`).
- Gate de fallo cerrado: si la rubrica de secuencia devuelve 0 spans con puntuacion 0,75, el modelo bloquea.
- Extraccion de spans con cache determinista (`.ort`) y huella `model_cache_fingerprint16`.
- Formato de salida compatible con pipeline `token-classification` (sin salida generativa libre).

## Casos de uso

- **Filtro previo a inferencia en agentes locales:** ejecutar Lacuna con `--redact` sobre el prompt y los adjuntos `@file` antes de enviarlos al LLM, de modo que credenciales y secretos se eliminan sin que el modelo los vea. Apropiado porque la model card lo disena explicitamente como guardia pre-inferencia en CPU local (308,1 MB en ONNX INT8).
- **Proteccion de `git diff` y `git show`:** analizar los diffs antes de copiarlos a un prompt de agente o a un chat, eliminando claves privadas, tokens y cabeceras PEM. El conjunto `X17` con 16 repos y 3,2 MB reporta 0,0% de FPR especifico sobre diffs reales.
- **Auditoria de repositorios en CI/CD:** ejecutar la CLI `lacuna` sobre un checkout o un pull request para bloquear commits con secretos. Se apoya en la preservacion de sintaxis validada en `X8` (100% sintaxis correcta) y en la deteccion multilingue de codigo.
- **Proteccion de salidas de herramientas y `MCP`/`WebFetch`:** interponer Lacuna entre la llamada y el retorno al modelo para redactar tokens de API, UUID, hashes y otros identificadores que aparezcan en respuestas de red, ficheros leidos o busquedas.
- **DLP en documentos corporativos largos:** procesar contratos, informes o log de varios kilobytes (2,8 a 8,8 KB) con el mecanismo de arrastre de fronteras multi-chunk, evitando cortar credenciales a mitad de span. El conjunto `X5` (CredDetX, 600 muestras) obtiene 96,7% F1.
- **Procesamiento de prompts multilingues en soporte y operaciones:** redaccion en los 9 idiomas soportados en chats y wrappers Markdown. El conjunto `X12` de sesiones de agente y amplitud de secretos alcanza 100% F1 con 0% FPR.
- **PII financiera en flujos enterprise:** deteccion de datos personales y financieros con precision declarada de 99,2% y 0,4% FPR sobre `UM-DLP` (448 muestras), adecuado para preprocesar tickets o exportaciones antes de su analisis.

## Benchmarks y rendimiento

Los datos provienen de la model card y las cifras externas que acompana (Betterleaks v2, Gitleaks 8.30, TruffleHog 3.100). No se han publicado resultados de MMLU, HumanEval o GSM8K porque no es un modelo generativo.

| Benchmark | Betterleaks v2 | Gitleaks 8.30 | TruffleHog 3.100 | Lacuna v1.10.0 |
|---|---|---|---|---|
| CredData (GitHub real, n=500) | 67,9% F1 | 57,9% F1 | 0,0% F1 | 98,6% F1 (0,0% FPR, 94,7% Exact) |
| Betterleaks v2 aristas adoptadas (n=76) | 88,0% F1 | 23,8% F1 | 26,1% F1 | 97,1% F1 (0,0% FPR, 93,3% Exact) |
| Prompts agente en 8 idiomas (n=516) | 58,3% F1 | 50,0% F1 | 32,1% F1 | 100,0% F1 (0,0% FPR, 91,3% Exact) |
| Codigo con sintaxis preservada X8 (n=240) | 97,4% F1 | — | — | 100,0% F1 (100% Syntax OK) |
| Chat/IDs/UUID/SHA/IBAN X9 (n=270) | 75,0% F1 | 69,6% F1 | — | 100,0% F1 (0,0% FPR) |
| Pares contrastivos 10 clases X10 (n=400) | 87,9% F1 | 77,4% F1 | — | 100,0% F1 (98,3% Exact) |
| Salidas de herramientas y prompts X11 (n=440) | 61,3% F1 | 44,6% F1 | — | 100,0% F1 (99,1% Exact) |
| Sesiones de agente y amplitud X12 (n=520) | 80,8% F1 | 59,0% F1 | — | 100,0% F1 (98,2% Exact) |
| Negativos limpios en produccion X14 (n=1000) | 15,80% FPR | 13,80% FPR | — | 0,00% FPR |
| Haystack de contexto largo X15 (n=200) | 79,1% F1 | 71,8% F1 | — | 100,0% F1 (98,0% Exact) |
| Endurecimiento adversarial X16 (n=300) | 72,8% F1 | 68,4% F1 | — | 99,3% F1 (0,7% FPR) |
| OSS limpio y diffs reales X17 (n=1000) | 0,50% FPR | 0,10% FPR | — | 0,50% FPR (0,0% FPR en diffs reales) |
| Invariancia metamorfica X18 (n=720) | 49,4% F1 | 39,7% F1 | — | 99,5% F1 (0,33% Pos Flip) |
| Tamarillo Phi-4 OOD X13 (n=312) | 72,0% F1 | 79,7% F1 | — | 100,0% F1 (0,0% FPR) |
| CredDetX docs multi-KB X5 (n=600) | — | — | — | 96,7% F1 (4,0% FPR) |
| UM-DLP PII financiera X4 (n=448) | 3,5% F1 | 3,5% F1 | 2,6% F1 | 69,9% F1 (99,2% Prec) |
| Arthur-AI prompts enterprise X2 (n=588) | 12,6% F1 | 12,1% F1 | 0,0% F1 | 94,7% F1 (5,1% FPR) |
| egemma secretos en contexto X6 (n=219) | 39,6% F1 | — | — | 98,9% F1 (0,0% FPR) |
| egemma lookalikes duros X7 (n=464) | 85,7% F1 | — | — | 100,0% F1 (93,6% Exact) |

## Requisitos de hardware

- **VRAM/RAM estimada:** al ser un modelo ONNX INT8 de 308,1 MB junto con los componentes en FP32, se ejecuta comodamente en CPU. La model card enfatiza la ejecucion "cross-CPU" con `onnxruntime`.
- **GPU recomendadas:** no requiere GPU. Si se desea aceleracion, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4070 o superior) puede ejecutar el ONNX en CUDA o DirectML, aunque no es el escenario objetivo.
- **Cabe en consumer GPU:** si, sobradamente; tambien en CPU de portatil sin GPU dedicada.
- **Opciones de despliegue:** `onnxruntime` + `tokenizers` + `numpy` (sin PyTorch en runtime), CLI nativa en Rust `lacuna` y modo servidor `lacuna --serve`, o la integracion via pipeline `token-classification` de la libreria `onnx`. No se documentan bindings para vLLM, Ollama o TGI porque el modelo no es generativo.
- **Latencia y throughput estimados:** no disponible en la informacion proporcionada; la model card solo indica optimizaciones deterministas (cache `.ort`, poda de 1.012 nodos muertos) y ejecucion sin PyTorch.

## Comparativa con modelos similares

Comparativa con las herramientas de deteccion de secretos citadas en la model card (no son modelos neuronales, pero compiten en la misma tarea de deteccion).

| Herramienta / modelo | Tipo | Deteccion de secretos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lacuna v1.10.0 | Modelo neuronal (mmBERT-base + CRF + Char-CNN) | 98,6% F1 en CredData, 0,00% FPR en X14 | Apache 2.0 | Hugging Face + GitHub + CLI Rust |
| Gitleaks 8.30 | Escaner basado en reglas y regex | 57,9% F1 en CredData; 13,80% FPR en X14 | No especificada en la info | Distribucion binaria propia |
| TruffleHog 3.100 | Escaner con verificacion de credenciales | 0,0% F1 en CredData; 32,1% F1 en prompts multilingues | No especificada en la info | Distribucion binaria propia |
| Betterleaks v2 (`all`) | Detector de secretos de referencia | 67,9% F1 en CredData; 15,80% FPR en X14 | No especificada en la info | No disponible |

No se han encontrado en la informacion comparativas con modelos neuronales de la misma categoria (deteccion de secretos como etiquetado de tokens). Para el componente base `jhu-clsp/mmBERT-base` no se aportan cifras comparativas.

## Limitaciones y advertencias

- **Sesgos y dominio:** el entrenamiento se realizo en 8 idiomas con 5 idiomas reservados como prueba zero-shot (`nl`, `pl`, `ar`, `ru`, `hi`). Es posible un rendimiento inferior en idiomas no cubiertos y en contextos fuera de distribucion.
- **Falsos positivos en repos reales:** aunque el conjunto X17 reporta 0,50% de FPR (0,16 por cada 100 KB), existe un riesgo residual de falsos positivos en codigo fuente extenso. La model card recomienda operar con redaccion, no con bloqueo, salvo gate de 0 spans.
- **Alucinacion:** al ser un etiquetador de tokens y no un modelo generativo, no hay riesgo de alucinacion en sentido clasico; el riesgo real es de falso negativo (un secreto mal detectado) o de span mal delimitado.
- **Precision de span:** los resultados "Exact" varian entre el 83,8% (CredDetX X5) y el 100% (X8), por lo que en flujos que dependan de reemplazo exacto conviene validar los off-sets.
- **PII financiera:** el F1 de UM-DLP X4 es del 69,9%, sustancialmente inferior al resto de benchmarks. No es adecuado como unica capa para datos PII financieros regulados.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial y modificacion; no obstante, verificar compliance con las condiciones del `jhu-clsp/mmBERT-base` subyacente y de cualquier tercero en el repo (tamano 24,4 GB sugiere artefactos adicionales no listados en la tarjeta).
- **Operacion en produccion:** el modelo no dispone de ventana de contexto declarada; el rendimiento fuera de los rangos de longitud evaluados (2,8 a 8,8 KB) no esta garantizado. El modo `--serve` y el gate fail-closed implican que un fallo del gate pueda bloquear la peticion.
- **Dependencia del pipeline:** la integracion actual es `token-classification` en ONNX; no soporta chat, tool calling ni generacion, por lo que solo tiene sentido embebido como etapa de preprocesado.
- **Volumen de descargas bajo:** en la fecha de consulta el modelo tiene 342 descargas y 4 likes, lo que indica menor validacion comunitaria que alternativas consolidadas como Gitleaks.

## Enlaces

- Hugging Face: https://huggingface.co/leverage-computer/lacuna
- Repositorio y script de instalacion: https://github.com/leverage-computer/lacuna
- Script directo: https://raw.githubusercontent.com/leverage-computer/lacuna/main/install.sh
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
