# Lottolabs/LFM3-1.7B-TT-Mixed-BFP4-BFP8-P150

## Resumen

LFM3-1.7B-TT-Mixed-BFP4-BFP8-P150 es una compilación comunitaria y experimental del modelo LiquidAI/LFM3-1.7B, publicada por Lottolabs, orientada exclusivamente a su ejecución sobre una tarjeta Tenstorrent Blackhole P150. No se trata de un modelo nuevo entrenado desde cero, sino de un derivado cuantizado del LFM3-1.7B original de Liquid AI, empaquetado en el formato propietario `lfmq-1` de punto flotante de bloque (BFP4/BFP8) y servido mediante vLLM con un plugin específico para tt-metal. El checkpoint incluye pesos GPTQ para las capas MLP y un runtime trazado con decodificación especulativa.

La relevancia de esta ficha es acotada pero técnica: documenta un caso de portabilidad de un transformer de 1.700 millones de parámetros a aceleradores Tenstorrent, con mezcla de precisión BFP4 y BFP8 por capa, decodificación especulativa con un drafter entrenado y verificación byte a byte de la salida. El repositorio ocupa 18,9 GB e incluye la imagen Docker del runtime (22,1 GB cargada), el drafter, el checkpoint cuantizado y los ficheros de evidencia con las mediciones.

Es importante subrayar que este artefacto no es un checkpoint estándar de Transformers ni GGUF: solo lo lee el runtime incluido, y está pensado para un único dispositivo P150. Para cualquier otro hardware, el modelo de referencia debe ser el LFM3-1.7B original de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM3 (base LiquidAI/LFM3-1.7B), 24 capas (`layer-L00..L23`) |
| Parametros totales | 1,7 mil millones (modelo base); checkpoint cuantizado de 2.001.994.896 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 y BFP8 mixtos por capa (formato `lfmq-1`); GPTQ en las capas MLP; drafter convertido a BFP8/BFP4 en dispositivo |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors con códigos BFP propietarios (`lfmq-1`); no compatible con GGUF, AWQ, GPTQ-for-CUDA ni Transformers estándar |

## Arquitectura y entrenamiento

El modelo subyacente es LFM3-1.7B de Liquid AI, un transformer de 24 capas con 1.700 millones de parámetros. Esta compilación no reentrena el modelo: cuantiza el checkpoint original mediante GPTQ en las capas MLP y almacena los pesos en el formato de punto flotante de bloque `lfmq-1`, con precisión mixta BFP4/BFP8 según tensor. El manifiesto `manifest.json` registra por tensor el formato, la forma, el SHA256 y los ajustes de GPTQ, junto con un resumen de calibración; `verify.json` documenta la reverificación del checkpoint contra el original.

La innovación principal reside en el runtime: un paso de decodificación fusionado y trazado para tt-metal, con decodificación especulativa que combina prompt lookup y un drafter de bloques entrenado (Lottolabs/LFM3-1.7B-DFlash-Drafter). El drafter tiene 3 capas alimentadas por los residuales de LFM3 tras las capas 2, 12 y 23, realiza una pasada no causal que propone 7 tokens y emplea un vocabulario de borrador de 65.536 identificadores tomados de la propia cabeza del modelo. Se entrenó sobre 63 millones de tokens de salidas del propio checkpoint. Por flujo, el runtime usa prompt lookup cuando la coincidencia es de al menos 3 tokens y, en caso contrario, el drafter; la profundidad se decide con la confianza calibrada del drafter y el planificador de rondas. Una pasada del drafter cuesta 0,78 ms en la P150 (1 flujo, BFP8 en fc/atención, BFP4 en MLP/cabeza), de los cuales unos 0,6 ms están en la ruta crítica. Los borradores se verifican de forma exacta, de modo que la salida de texto no cambia respecto a la ejecución sin especulación.

## Capacidades

- Generación de texto en inglés, con plantilla de chat (`chat_template.jinja`) sin modificar respecto al modelo base.
- Razonamiento y conversación multi-turno heredados de LFM3-1.7B.
- Parsers de razonamiento y de llamadas a herramientas incluidos en el plugin (`lfm3_parsers.py`), lo que habilita tool calling en el servidor compatible con la API de OpenAI.
- Decodificación especulativa con prompt lookup y drafter de bloques entrenado, con verificación exacta de la salida.
- Muestreo exacto en dispositivo (sampler exacto del runtime).
- Solo texto: no hay capacidades de visión ni audio en esta compilación.
- Idiomas: únicamente inglés según la model card.

## Casos de uso

- Evaluación de portabilidad a Tenstorrent: servir LFM3-1.7B en una Blackhole P150 mediante el runtime incluido para medir latencia y throughput reales frente a GPU, usando `tools/bench_serving.sh` y los JSON de evidencia.
- Pruebas de decodificación especulativa: comparar la aceptación del drafter y del prompt lookup en cargas repetitivas o de contexto largo, con la garantía de que el texto generado es idéntico al de la ejecución sin especulación.
- Servicio de chat interno compatible con OpenAI: desplegar la imagen `lottolabs/lfm3-1.7b-tt-p150:s14-20261113` y apuntar clientes existentes a la API, aprovechando la plantilla de chat y los parsers de tool calling.
- Investigación en cuantización de bloque: analizar la mezcla BFP4/BFP8 por capa y su impacto en calidad y velocidad, partiendo del manifiesto GPTQ y los ficheros de evidencia de calidad.
- Reproducibilidad de artefactos: usar `launch.py`, `SHA256SUMS` y `runtime-release.json` para verificar cada byte del checkpoint y de la imagen antes de servir, útil en entornos con requisitos de integridad.
- Banco de pruebas de agentes con tool calling: validar flujos de varios pasos en inglés sobre el servidor vLLM con parsers de herramientas, acotado a un único dispositivo P150.

## Benchmarks y rendimiento

La información proporcionada cita ficheros de evidencia con puntuaciones de calidad, puertas de validación, JSON de servicio y benchmarks, matrices de LocalMaxxing y resultados de CRUDbench, pero no incluye los valores numéricos concretos en el texto disponible. Los únicos datos de rendimiento explícitos son los del drafter: 0,78 ms por pasada en la P150 (1 flujo, BFP8 en fc/atención, BFP4 en MLP/cabeza), con aproximadamente 0,6 ms en la ruta crítica. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas de calidad.

## Requisitos de hardware

- Hardware objetivo: una tarjeta Tenstorrent Blackhole P150 (P150a). No está pensado para GPU convencional.
- VRAM: no aplica; el modelo se ejecuta en la memoria del acelerador Tenstorrent. El checkpoint pesa 2.001.994.896 bytes y el repositorio completo 18,9 GB.
- Imagen de servicio: 5,52 GB comprimida y 22,1 GB cargada (tt-metal, vLLM 0.1.dev14187+g03fa3af2e, plugin TT y overlay del runtime LFM3).
- Host de referencia: 32 hilos, compartido con otros equipos mediante un bloqueo de dispositivo; las tablas de velocidad incluyen las cargas medias del host.
- Cabe en GPU de consumo: no; el formato `lfmq-1` solo lo lee el runtime incluido y no carga en Transformers estándar, llama.cpp ni vLLM upstream.
- Opciones de despliegue: únicamente la imagen Docker incluida, lanzada con `launch.py` (resolución de revisión, descarga, verificación byte a byte, carga de imagen con comprobación de ID y servicio). El drafter se puede desactivar con `--drafter off`.
- Latencia: pasada del drafter de 0,78 ms en la P150; no se dispone de cifras de throughput agregado en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-TT-Mixed-BFP4-BFP8-P150 (este) | 1,7 B | no disponible | `lfmq-1` (BFP4/BFP8) | lfm1.0 | Solo Tenstorrent P150, runtime incluido |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | safetensors estándar | lfm1.0 | Hugging Face, ejecutable en GPU/CPU con frameworks habituales |
| Lottolabs/LFM3-1.7B-DFlash-Drafter | 314.647.448 bytes (BF16) | no aplica | safetensors BF16 | no disponible | Hugging Face, complemento de especulación |

No se dispone de datos de benchmarks comparativos numéricos en la información proporcionada para contrastar rendimiento frente al modelo base u otras alternativas.

## Limitaciones y advertencias

- No es una versión oficial de Liquid AI ni de Tenstorrent; es un derivado comunitario de Lottolabs.
- El checkpoint usa un formato propietario (`lfmq-1`) que solo lee el runtime incluido; no es GGUF, AWQ, GPTQ-for-CUDA ni un checkpoint de Transformers, y no carga en Transformers estándar, llama.cpp ni vLLM upstream.
- Atado a un único dispositivo: una tarjeta Tenstorrent Blackhole P150. Sin soporte para GPU convencional.
- Solo texto y solo inglés; no hay visión, audio ni otros idiomas.
- Riesgo de alucinación inherente al modelo base de 1,7 B; no se documentan evaluaciones de sesgo en la información disponible.
- Longitud de contexto no disponible en la información proporcionada; conviene consultar el `config.json` original incluido en el checkpoint.
- Licencia lfm1.0: es necesario revisar `LICENSE` para uso comercial y obligaciones de atribución antes de producción.
- Naturaleza experimental: el autor indica que es una compilación de comunidad; las mediciones se tomaron en un host compartido, con cargas medias variables, lo que afecta a la reproducibilidad de las cifras de velocidad.
- La imagen Docker debe cargarse con comprobación de ID y el checkpoint verificarse con `SHA256SUMS`; saltarse estos pasos invalida las garantías de integridad del release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lottolabs/LFM3-1.7B-TT-Mixed-BFP4-BFP8-P150
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Drafter de bloques: https://huggingface.co/Lottolabs/LFM3-1.7B-DFlash-Drafter
