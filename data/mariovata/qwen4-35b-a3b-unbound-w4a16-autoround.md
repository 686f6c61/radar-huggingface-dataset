# mariovata/Qwen4-35B-A3B-Unbound-W4A16-AutoRound

## Resumen

`mariovata/Qwen4-35B-A3B-Unbound-W4A16-AutoRound` es una cuantización INT4 (W4A16) del modelo `nokeepai/Qwen4-35B-A3B-Unbound`, un modelo de lenguaje de arquitectura MoE derivado de `Qwen/Qwen4-35B-A3B` y afinado por nokeep para eliminar capas de seguridad. La cuantización, realizada con AutoRound 0.17.0 y almacenada en formato `compressed-tensors`, permite ejecutar el modelo en una única GPU de 24 GB (probado en una RTX 3090) mediante vLLM, con decodificación especulativa MTP.

El modelo está pensado para despliegue local de alto rendimiento: ocupa 19,7 GiB de pesos en GPU solo para texto, soporta ventanas de contexto de hasta 168K tokens con KV en FP8 y alcanza velocidades de decodificación de 146-184 tok/s en una RTX 3090 con límite de 250 W. La revisión v1.4 del build mejora la fiabilidad en tool calling respecto a versiones anteriores (118/120 llamadas correctas frente a 89/120 en v1.3 con razonamiento desactivado).

La relevancia actual radica en que demuestra que un MoE de 35B con expertos activos reducidos puede servirse en hardware de consumo con cuantización agresiva pero controlada, manteniendo una pérdida de perplejidad inferior al 1% respecto al BF16 original. No obstante, al tratarse de una variante "uncensored", requiere moderación propia antes de exponerse a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con DeltaNet, QSA indexer, hyper-connections y capa MTP |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 168K tokens (pool KV FP8 de 172K) |
| Tipos de cuantizacion | INT4 W4A16 (grupo 128, simétrico) para expertos, atención y proyecciones DeltaNet; BF16 para routers, gates, normas, expertos compartidos y torre de visión; FP8 para tabla N-gram (PLE/Engram); INT4 g32 para expertos de MTP |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo `qwen4_moe` con 35B parámetros totales y 3B activos por token, según la nomenclatura del identificador. Incorpora componentes propietarios de la familia Qwen4: proyecciones DeltaNet, un indexer QSA (atención lineal), hyper-connections y una tabla N-gram (PLE/Engram) que en esta cuantización conserva los bytes FP8 originales de Qwen. El modelo base `nokeepai/Qwen4-35B-A3B-Unbound` es un afinado de `Qwen/Qwen4-35B-A3B` que elimina la capa de seguridad del modelo original y mejora el seguimiento de instrucciones cortas y el uso de herramientas.

La cuantización se realizó con AutoRound 0.17.0 (200 iteraciones, calibración de 128 × 2048 tokens sobre `NeelNanda/pile-10k`, semilla 42) aplicando INT4 W4A16 simétrico con grupo 128 a los expertos enrutados, la atención y las proyecciones DeltaNet. Los routers, gates, proyecciones a/b de DeltaNet, indexer QSA, hyper-connections, expertos compartidos, normas y torre de visión se mantienen en BF16 bit a bit idénticos al modelo Unbound (1.097 tensores verificados). La cabeza MTP es la propia de Unbound, con expertos cuantizados a INT4 g32 y el resto en BF16. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" configurable (niveles de esfuerzo de razonamiento, incluido `reasoning_effort: "none"`).
- Tool calling y function calling: llamadas simples, paralelas, en streaming y con ida y vuelta de resultados, verificadas en todos los niveles de esfuerzo de razonamiento y con 4 peticiones concurrentes (una de ellas de 124K tokens).
- Razonamiento multi-paso y uso como agente: con razonamiento activado en nivel alto, 30/30 ejecuciones con llamadas correctas en prompts multi-herramienta.
- Capacidades multilingües: no disponible (el campo de idiomas no está poblado).
- Capacidades de visión: la torre de visión se conserva en BF16, aunque el build se describe como "text-only" en el reparto de pesos en GPU.
- Decodificación especulativa MTP integrada, con tasas de aceptación de draft de 0,66-1,0 según el tipo de prompt.
- Recuerdo en contexto largo: 24 claves ocultas recuperadas correctamente en ventanas de 48K a 163K tokens.
- Modo "uncensored": sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida.

## Casos de uso

- Asistente de código local en una estación de trabajo con RTX 3090: el modelo cabe en 24 GB con 19,7 GiB de pesos y ofrece 146-184 tok/s de decodificación, suficiente para autocompletado y refactorización interactiva sin depender de la nube.
- Agente autónomo con tool calling intensivo: la fiabilidad de 118/120 llamadas correctas en prompts multi-herramienta con razonamiento desactivado lo hace adecuado para pipelines de agentes que encadenan búsquedas, consultas a APIs y operaciones sobre ficheros.
- Análisis de documentos largos (hasta 168K tokens): recuperación fiable de información enterrada en contratos, informes o bases de código extensas, con KV en FP8 para maximizar la ventana en 24 GB.
- Generación de código en producción con integración en CI/CD: el soporte de tool calling en streaming y la concurrencia verificada (4 peticiones simultáneas) permiten integrarlo en servidores vLLM compartidos.
- Procesamiento por lotes de bajo coste en hardware propio: el rendimiento de prefill de 4,4K-6,2K tok/s y la ventana amplia lo hacen viable para resúmenes y extracción estructurada sobre corpus grandes.
- Investigación en seguridad y alineamiento: al ser una variante sin capa de seguridad, sirve para estudiar comportamientos de modelos "uncensored" y evaluar mecanismos de moderación externos.
- Despliegue en entornos aislados o con requisitos de privacidad: la ejecución local en una sola GPU de consumo evita enviar datos sensibles a servicios externos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad (Unbound v1.4 BF16, ventanas de 1.024 tokens) | 7,555 |
| Perplejidad (este modelo, pesos INT4 de-cuantizados) | 7,615 (+0,8%) |
| Perplejidad en vLLM (ventanas de 32K) | 4,812 (frente a 4,657 del quant stock de Qwen de ultimaterex) |
| Decodificación, prompts cortos (MTP=1) | ~180-184 tok/s, aceptación 0,77-1,0 |
| Decodificación, prompts de chat típicos | ~146-175 tok/s, aceptación 0,66-0,92 (media 0,81) |
| Prefill | 4,4K-6,2K tok/s (prompts de 3,5K a 163K) |
| Contexto efectivo | 168K (pool KV FP8 de 172K) |
| VRAM pico | 23,6 GiB de 24 |
| Llamadas a herramientas multi-call (6 prompts × 20 ejecuciones, razonamiento off) | 118/120 (v1.3: 89/120) |
| Recuerdo en contexto largo (24 claves) | 24/24 en 48K, 23-24/24 en 112K, 24/24 en 143K y 163K |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,7 GiB de pesos más el pool KV FP8; pico medido de 23,6 GiB en una ventana de 168K tokens.
- GPU recomendadas: RTX 3090 (probada, con límite de 250 W), cualquier GPU de 24 GB o más (RTX 4090, A5000, L40S, A100, H100).
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB; no cabe en GPUs de 16 GB o menos con la ventana completa.
- Opciones de despliegue: vLLM (con `compressed-tensors`, parche `vllm-patch/mtp.py` para MTP y flags `KV=fp8` en `launch.sh`); no se mencionan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: decodificación de 146-184 tok/s y prefill de 4,4K-6,2K tok/s en RTX 3090 a 250 W; 4 peticiones concurrentes verificadas.
- El script `launch.sh` enlaza a `127.0.0.1` por defecto por motivos de seguridad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Unbound W4A16 AutoRound) | 35B totales / 3B activos (según nombre) | 168K | PPL 4,812 en vLLM (32K); 146-184 tok/s en RTX 3090 | apache-2.0 | Hugging Face, 261 descargas |
| `ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound` | 35B totales / 3B activos (según nombre) | no disponible | PPL 4,657 en vLLM (32K) | no disponible | Hugging Face |
| `Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE` | 35B totales / 3B activos (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| `nokeepai/Qwen4-35B-A3B-Unbound` (BF16) | 35B totales / 3B activos (según nombre) | no disponible | PPL 7,555 en ventanas de 1.024 tokens | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo "uncensored": sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza y no incluye capa de seguridad. No debe exponerse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; el modo de razonamiento desactivado puede omitir llamadas a herramientas (2 de 120 fallos en la prueba multi-call), por lo que en uso agéntico conviene mantener el razonamiento activado o verificar las llamadas.
- Limitaciones de contexto: la ventana efectiva es de 168K con KV en FP8; en 112K se observó alguna clave no listada (aunque recuperable al preguntar directamente).
- La perplejidad de este build es ligeramente superior a la del build v1.3 y a la del BF16 de Unbound v1.4 (+0,8% en ventanas cortas).
- Restricciones de licencia: apache-2.0, que permite uso comercial, pero la naturaleza "uncensored" del modelo base puede implicar obligaciones de moderación en producción.
- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y no está verificado; no deben inferirse tamaños de pesos o VRAM a partir de él.
- El soporte de cuantización está orientado a vLLM con `compressed-tensors`; no se documenta compatibilidad con otros motores de inferencia.
- La torre de visión se conserva en BF16, pero el reparto de pesos en GPU se describe como "text-only", por lo que el uso multimodal no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/mariovata/Qwen4-35B-A3B-Unbound-W4A16-AutoRound
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Página del modelo Unbound en nokeep: https://nokeep.ai/labs/models/qwen4-unbound/
- Cuantización de referencia de Qwen stock: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Cuantización con PLE en FP8: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
