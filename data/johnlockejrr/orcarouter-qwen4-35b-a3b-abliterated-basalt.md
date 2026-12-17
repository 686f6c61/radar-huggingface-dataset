# johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-Basalt

## Resumen

`johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-Basalt` es un paquete de inferencia autocontenido de 34,4 GB (32,0 GiB) para el motor Basalt, derivado de `orcarouter/Qwen4-35B-A3B-abliterated`, una variante "abliterated" (alineamiento de seguridad sustancialmente reducido) del modelo multimodal Qwen4-35B-A3B. Se trata de un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según indica la nomenclatura A3B del identificador. El pack integra pesos, tokenizador, protocolo de chat `qwen4`, torre de visión y dos borradores de decodificación especulativa (MTP propio y DFlash 2 de RadixArk) en un único fichero.

La relevancia del paquete es de infraestructura: Basalt lo ejecuta en una sola GPU NVIDIA Blackwell (sm_120), con todos los expertos en una tarjeta de 32 GB y con los expertos que no caben residentes en RAM del sistema en tarjetas de 16 GB, atendiendo hasta 64 peticiones concurrentes con API compatible con OpenAI y Anthropic. Además, incorpora el "Multilingual Fix" v3.1, un LoRA de rango 37 fusionado únicamente en `lm_head.weight` que amortigua fugas de chino simplificado, mezcla de alfabetos y deslizamientos al inglés en más de 60 idiomas. El contexto máximo declarado es de 1.048.576 tokens y el pipeline es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal (visión-lenguaje), con hiperconexiones y borradores especulativos MTP y DFlash 2 |
| Parametros totales | 35B (según nomenclatura Qwen4-35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B; no se detalla por capa en la información disponible) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192); caché KV reducible con `--kv int8` |
| Tipos de cuantizacion | Expertos NVFP4 (ajuste por mínimos cuadrados), proyecciones densas int8, cabeza de salida int8, tabla n-gram IQ4_NL, filas de hiperconexión FP8, borrador cuantizado (Q8_0 en DFlash 2) |
| Idiomas soportados | en, zh, ko, ja, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi (el adaptador multilingüe declara cobertura de 60+ idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero único propietario del motor Basalt; no safetensors ni GGUF) |

Datos adicionales del paquete: fichero `orcarouter-Qwen4-35B-A3B-abliterated.basalt`, 34,4 GB (32,0 GiB), SHA-256 `635ee905986c6783c8621eab3f34ff8e5adeb2560e61f2779b4c6347ae41099c`. Modelo base: `orcarouter/Qwen4-35B-A3B-abliterated` (relación: cuantizado).

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con torre de visión y mecanismo de hiperconexiones (las filas de hiperconexión se almacenan en FP8 en este pack). El modelo base es una variante abliterated de Qwen4-35B-A3B, es decir, se le ha aplicado una técnica de ablación de direcciones de rechazo que reduce sustancialmente el alineamiento de seguridad. Sobre ese base se fusionó, solo en `lm_head.weight`, el adaptador `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.1: un LoRA sin entrenamiento adicional de rango 37, alpha 37 y escala 1,0, orientado a corregir fugas de Hanzi, ensalada entre alfabetos y palabras en inglés no justificadas.

El proceso de construcción declarado tiene cuatro pasos: partir del BF16 local del modelo abliterated; fusionar el LoRA v3.1 con `merge_lora_lmhead.py`, reescribiendo únicamente el shard que contiene `lm_head.weight` (`model-00032-of-00033.safetensors` en el layout oficial); convertir con la receta Qwen4 de Basalt (expertos NVFP4 sin `--expert-stats`, `--dense-i8 only`, `--head-i8 --hc-fp8`, con el borrador DFlash 2 de RadixArk); y empaquetar con `--one-copy`. Basalt no carga adaptadores PEFT en tiempo de ejecución: la corrección está horneada en el pack.

La innovación técnica más destacable es la decodificación especulativa dual. En una sola tarjeta el borrador por defecto es DFlash 2 (RadixArk/Qwen4-35B-A3B-Dflash2, Apache-2.0, 0,8 GB en BF16 original, almacenado aquí con proyecciones Q8_0), que redacta bloques de 7 tokens por pasada a partir de las capas objetivo 19, 23, 27, 31 y 35; en modos multi-tarjeta se usa el borrador MTP del propio modelo, seleccionable en una tarjeta con `--drafter mtp`. Los tokens redactados se verifican, de modo que la salida codiciosa es idéntica bit a bit con y sin drafting; `--spec 0` desactiva el borrador. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo multimodal `image-text-to-text` (entrada de imagen y texto).
- Procesamiento de imágenes de hasta 16.384 tokens fusionados y de vídeo con 12.288 tokens por defecto, ampliable hasta 262.144 mediante `--video-max-tokens`.
- Contexto muy largo: hasta 1.048.576 tokens, con caché KV cuantizable a int8.
- Multilingüismo amplio: 18 idiomas declarados en la model card y cobertura de 60+ idiomas por el adaptador de corrección, con supresión reforzada de deslizamientos al inglés en ruso, ucraniano, búlgaro, kazajo y griego, eliminación de caracteres arcaicos de eslavo eclesiástico en el detector cirílico y bloqueo de tokens de glifo roto (U+FFFD).
- Decodificación especulativa integrada (DFlash 2 y MTP) con verificación de tokens y salida idéntica en modo codicioso.
- Servicio concurrente: hasta 64 peticiones simultáneas con API compatible con OpenAI y Anthropic a través de Basalt.
- Comportamiento "uncensored": el modelo base abliterated cumple muchas peticiones que el Qwen4-35B-A3B original rechazaría.
- Soporte de tool calling, function calling y razonamiento multi-paso en agentes: no disponible en la información proporcionada.

## Casos de uso

- Estudio de mecanismos de rechazo e investigación de seguridad: el modelo está pensado explícitamente para investigación, red team y análisis de mecanismos de negación, al haberse reducido el alineamiento de seguridad del base; se usaría para generar y analizar respuestas que el modelo original rechaza.
- Evaluación de robustez multilingüe: con 60+ idiomas cubiertos por el adaptador v3.1, sirve para medir fugas de Hanzi, mezcla de alfabetos y deslizamientos al inglés en ruso, ucraniano, griego, árabe o tailandés, comparando con el modelo sin corregir.
- Procesamiento de documentos e imágenes en contexto largo: la ventana de hasta 1.048.576 tokens y la entrada de imagen de hasta 16.384 tokens permiten analizar lotes de documentos escaneados o capturas en una sola pasada, útil para extracción de información y resumen de expedientes.
- Análisis de vídeo de larga duración: con `--video-max-tokens` hasta 262.144 tokens, el modelo puede describir o resumir secuencias extensas, por ejemplo para indexación de archivo audiovisual.
- Despliegue local en estación de trabajo con GPU Blackwell de 16 GB: Basalt mantiene los expertos que no caben en RAM del sistema, lo que permite probar un MoE de 35B en hardware de consumo profesional sin servidor dedicado.
- Servicio de inferencia con API compatible con OpenAI/Anthropic: hasta 64 peticiones concurrentes y decodificación especulativa con DFlash 2 reducen latencia en un endpoint local que sustituya a una API en la nube para prototipado.
- Generación asistida con contexto largo en investigación académica: la combinación de ventana de 1M tokens y multimodalidad permite trabajar con corpus extensos y figuras en un mismo flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona "paired runs" del adaptador multilingüe sobre `Qwen4-35B-A3B-UD-IQ3_S` en llama.cpp, pero el texto disponible se corta antes de mostrar las cifras, por lo que no se reproducen números. Tampoco se publican latencias ni throughput medidos.

## Requisitos de hardware

- VRAM: el fichero ocupa 32,0 GiB; en una tarjeta de 32 GB caben todos los expertos. En tarjetas de 16 GB, los expertos que no caben permanecen en RAM del sistema.
- GPU: requiere NVIDIA Blackwell (sm_120); no se declara soporte para A100, H100 ni RTX 4090.
- Motor: Basalt 0.7.0 o posterior, con API compatible con OpenAI y Anthropic; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Concurrencia: hasta 64 peticiones simultáneas.
- Caché KV: reducible con `--kv int8`; contexto por defecto 8.192 tokens, máximo 1.048.576.
- Decodificación especulativa: DFlash 2 por defecto en una tarjeta (0,8 GB en BF16 original, Q8_0 en este pack, bloques de 7 tokens desde las capas 19, 23, 27, 31 y 35); MTP en multi-tarjeta o con `--drafter mtp`; desactivable con `--spec 0`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|---|
| `johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-Basalt` | 35B totales, ~3B activos | Hasta 1.048.576 | Texto + imagen + vídeo | Apache-2.0 | `.basalt` / Basalt (Blackwell) | Abliterated + Multilingual Fix v3.1; borradores DFlash 2 y MTP |
| `orcarouter/Qwen4-35B-A3B-abliterated` | 35B totales, ~3B activos | No disponible | No disponible | No disponible | BF16 (safetensors, inferido del proceso de construcción) | Modelo base sin el fix multilingüe ni cuantización NVFP4 |
| `Qwen4-35B-A3B` (original) | 35B totales, ~3B activos | No disponible | No disponible | No disponible | No disponible | Con alineamiento de seguridad completo; rechaza más peticiones |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Borrador especulativo | No aplica | No aplica | Apache-2.0 | BF16 (0,8 GB) | Borrador de 7 tokens por pasada incluido en el pack |

Los datos de los modelos comparables no aparecen en la información proporcionada salvo los indicados; el resto de campos se marcan como no disponibles.

## Limitaciones y advertencias

- El modelo base está abliterated: su alineamiento de seguridad está sustancialmente reducido y cumplirá muchas peticiones que el Qwen4-35B-A3B original rechazaría. Está destinado a investigación, red team y estudio de mecanismos de rechazo; es responsabilidad del usuario añadir capas de seguridad antes de cualquier despliegue.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; al ser un modelo abliterated y con corrección multilingüe solo en la cabeza de salida, no hay garantías de precisión factual.
- La corrección multilingüe se aplica exclusivamente en `lm_head.weight`; no se ha verificado su efecto en otras capas ni en tareas de visión.
- Restricción de hardware: el formato `.basalt` solo se ejecuta en Basalt 0.7.0+ sobre GPU NVIDIA Blackwell (sm_120); no hay soporte declarado para otras GPU ni para otros motores.
- En tarjetas de 16 GB parte de los expertos se descargan a RAM del sistema, lo que degrada la latencia; no se publican cifras de rendimiento en ese modo.
- El contexto máximo de 1.048.576 tokens es una capacidad del motor (`--max-context`), pero el valor por defecto es 8.192; usar el máximo exige configurarlo y gestionar la caché KV (opcionalmente en int8).
- Licencia Apache-2.0 en el pack, pero la licencia y condiciones del modelo base y del adaptador LoRA deben verificarse por separado antes de uso comercial.
- El autor advierte de que las salidas no reflejan las opiniones de los subidores, de OrcaRouter ni del equipo de Qwen.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Adaptador multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Discusión del adaptador (crédito a @AVTamara): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Artículo del adaptador multilingüe: https://lost.plus/qwen4-lora?lang=en
- Apoyo al autor: https://ko-fi.com/johnlockejrr
