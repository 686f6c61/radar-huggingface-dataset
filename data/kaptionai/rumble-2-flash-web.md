# kaptionai/rumble-2-flash-web

## Resumen

Rumble-2-Flash-web es una conversión a ONNX del modelo de reconocimiento automático del habla Reson8/Rumble-2-Flash, preparada por Kaption para ejecutarse íntegramente en el navegador mediante onnxruntime-web con el proveedor de ejecución WebGPU. El modelo base es un fine-tune de Qwen/Qwen3-ASR-0.6B (Apache-2.0) con el decodificador recortado a 14 capas y el vocabulario reducido a 99.630 tokens, lo que permite empaquetar el conjunto en unos 494 MB (0,6 GB de repositorio).

La relevancia de esta conversión es que permite transcripción de voz multilingüe (45 idiomas) en cliente, sin enviar audio a servidores externos, usando únicamente recursos del navegador y la GPU del usuario. Incluye cuantizaciones int8 y int4 del encoder y del decodificador, y una tabla de embeddings externalizada en int8 e int4.

El modelo no está respaldado por Reson8, AtomicChat ni Alibaba Qwen; todos los créditos de los pesos pertenecen a sus autores. La licencia es Apache-2.0, idéntica a la del modelo base y a la de Qwen3-ASR-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (encoder de audio de 18 capas y decodificador de texto de 14 capas, derivado de Qwen3-ASR-0.6B) |
| Parametros totales | No disponible de forma explícita; el repo ocupa 0,6 GB y el paquete WebGPU anunciado suma 494 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio por segmento de 8 s; 104 posiciones tras el encoder) |
| Tipos de cuantizacion | Encoder int8 (MatMulNBits, bloque 32) con activaciones fp16; decodificador 4-bit con GQA y activaciones fp16; embeddings int8 por fila y también int4 empaquetado (dos valores por byte, sesgo 8) |
| Idiomas soportados | 45: af, ar, bn, bs, ca, ceb, cs, da, de, el, en, es, eu, fa, fi, fil, fr, hi, hr, hu, id, is, it, ja, ko, lt, lv, mk, ms, mt, nb, nl, pl, pt, ro, ru, sq, sr, sv, th, tr, uk, vi, yue, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder y decodificador), datos externos `.data`, embeddings `.bin` (int8/int4) y `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura es un encoder-decoder de ASR. El encoder procesa ventanas de audio de 8 s en lote: entrada `mel` de forma [W, 128, 800] y `valid` [W, 104], y salida `emb` [W, 104, 1024]. Está exportado a ONNX con 18 capas, pesos MatMul cuantizados a 8 bits con bloque 32 (MatMulNBits) y activaciones internas en fp16 con entradas y salidas fp32. El decodificador tiene 14 capas, pesos de 4 bits, usa GroupQueryAttention con rotary embeddings y q/k norm internos, y ejecuta la selección greedy en la GPU de modo que la única salida pequeña es `next_token`. Los embeddings (99.630 filas de 1.024) se consultan fuera del grafo y se ofrecen en int8 con una escala fp32 por fila (error máximo 0,001) o en int4 empaquetado.

El modelo base es un fine-tune de Qwen/Qwen3-ASR-0.6B. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Como innovaciones técnicas destacables, la conversión emplea el model builder de onnxruntime-genai para el decodificador, reescrito como un único grafo para prefill y cada paso de decodificación, y un fichero `prompt_config.json` con los IDs del prompt fijo, incluidos los tokens de control `<digits><nofiller><verbatim>` y los IDs `language <Name>` para forzar idioma.

## Capacidades

- Reconocimiento automático del habla en 45 idiomas, con audio de entrada a 16 kHz mono y log-mel de 128 bins.
- Decodificación greedy en la GPU con salida de texto únicamente.
- Forzado de idioma mediante IDs de prompt (`language <Name>`).
- Tokens de control de modo: `<digits>` (dígitos), `<nofiller>` (sin muletillas) y `<verbatim>` (transcripción literal).
- Ejecución en navegador con onnxruntime-web y WebGPU, sin backend de servidor.
- No soporta timestamps por palabra.
- No soporta hebreo; los idiomas son los 45 listados.
- No se documenta soporte de tool calling, agentes ni visión.

## Casos de uso

- Transcripción local en aplicaciones web: el modelo se integra con onnxruntime-web y WebGPU para transcribir audio grabado por el usuario sin salir del navegador, lo que evita enviar datos de voz a servidores y cumple requisitos de privacidad.
- Subtitulado y notas de reuniones en cliente: con ventanas de 8 s y decodificación greedy, puede procesar flujos de audio en tiempo casi real en equipos con GPU compatible con `shader-f16`.
- Dictado multilingüe: los 45 idiomas y el forzado de idioma permiten ofrecer dictado en castellano, catalán, euskera, portugués, inglés u otros sin cambiar de modelo.
- Accesibilidad web: transcripción de contenido de audio para personas con discapacidad auditiva directamente en la página, sin infraestructura adicional.
- Procesamiento por lotes de archivos cortos: el encoder acepta lotes de ventanas de 8 s ([W, 128, 800]), adecuado para transcribir colecciones de clips cortos en un portátil.
- Modo verbatim para transcripción literal: los tokens `<digits>`, `<nofiller>` y `<verbatim>` permiten obtener transcripciones fieles en contextos legales o de investigación.
- Aplicaciones offline o de bajo ancho de banda: al ejecutarse en el navegador, funciona en escenarios donde no se puede depender de una API remota.

## Benchmarks y rendimiento

Datos medidos por Kaption en la model card:

| Prueba | Rumble-2-Flash (WebGPU) | Qwen3-ASR-0.6B (WebGPU) |
|---|---|---|
| FLEURS chino (15 clips, CER) | 8,3 | 5,3 |
| FLEURS en/es/pt (240 clips, WER) | 4,08 | 6,50 |
| Silencio digital (36 clips sintéticos) | Texto inventado en 4 clips (una frase repetida unas 10 veces) | No disponible |

## Requisitos de hardware

- GPU compatible con `shader-f16` (requisito de WebGPU para el decodificador); el grafo del decodificador no funciona con el proveedor CPU de ONNX Runtime.
- Tamaño del paquete: 494 MB en total; el encoder int8f16 ocupa 202,3 MB, el decodificador con datos externos unos 182 MB y los embeddings int8 unos 102 MB (51 MB en int4).
- Probado en Chrome sobre Apple silicon y en un portátil con Intel UHD 620; otros navegadores no se probaron.
- No se especifican GPU dedicadas recomendadas ni estimaciones de VRAM, latencia o throughput.
- Despliegue: onnxruntime-web con WebGPU; existe además una cuantización GGUF del mismo modelo en AtomicChat/Rumble-2-Flash-GGUF para otros entornos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kaptionai/rumble-2-flash-web | No disponible (repo 0,6 GB) | No disponible (ventanas de 8 s) | FLEURS en/es/pt WER 4,08; chino CER 8,3 | Apache-2.0 | ONNX para WebGPU |
| Qwen/Qwen3-ASR-0.6B | 0,6B | No disponible | FLEURS en/es/pt WER 6,50; chino CER 5,3 | Apache-2.0 | Hugging Face |
| Reson8/Rumble-2-Flash | No disponible | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| AtomicChat/Rumble-2-Flash-GGUF | No disponible | No disponible | No disponible en la información proporcionada | No disponible | GGUF |

## Limitaciones y advertencias

- El chino es peor que con Qwen3-ASR-0.6B (CER 8,3 frente a 5,3 en 15 clips de FLEURS).
- Inventa texto ante silencio digital: en 4 de 36 clips sintéticos sin voz generó una frase repetida unas 10 veces. Es necesario colocar una puerta de detección de actividad de voz (VAD) delante y no enviar silencio al modelo.
- No soporta hebreo; los idiomas son los 45 listados en los metadatos.
- No genera timestamps por palabra; la salida es solo texto.
- El decodificador no se ejecuta en el proveedor CPU de ONNX Runtime y requiere GPU con `shader-f16`.
- Solo se ha probado en Chrome sobre Apple silicon y en un Intel UHD 620; otros navegadores no están verificados.
- Licencia Apache-2.0, permisiva para uso comercial, pero los derechos de los pesos pertenecen a sus autores y esta conversión no está respaldada por Reson8, AtomicChat ni Alibaba Qwen.
- La model card no documenta sesgos ni datos de entrenamiento, por lo que no se pueden evaluar riesgos de sesgo específicos.

## Enlaces

- Hugging Face: https://huggingface.co/kaptionai/rumble-2-flash-web
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Cuantización GGUF: https://huggingface.co/AtomicChat/Rumble-2-Flash-GGUF
- Paquete WebGPU relacionado: https://huggingface.co/kaptionai/qwen3-asr-web
