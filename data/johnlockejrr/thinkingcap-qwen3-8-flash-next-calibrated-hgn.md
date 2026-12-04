# johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-calibrated-HGN

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-calibrated-HGN es una conversión cuantizada del fine-tune BF16 ThinkingCap-Qwen3.8-Flash-Next de BottleCap AI, publicada por el usuario johnlockejrr. El modelo original parte de Qwen3.8-Flash-Next y aplica un post-entrenamiento orientado a reducir el número de tokens de razonamiento (thinking) manteniendo la precisión. Esta versión concreta no es un reentrenamiento, sino una recuantización GPTQ calibrada empaquetada en el formato nativo `.hgn` del runtime Halogen.

El paquete está pensado exclusivamente para halogen-flash-server y no carga en Transformers, vLLM ni llama.cpp. Se compone de tres payloads `.hgn`: el tronco con MTP embebido (62,11 GiB), una tabla n-gram obligatoria (47,68 GiB) y una torre de visión opcional (0,84 GiB), sumando unos 111 GiB. La relevancia actual radica en que demuestra un flujo de cuantización calibrada con cobertura soft de expertos MoE sobre un modelo de razonamiento eficiente en tokens.

La licencia es qwen-community-license-1.0 (etiquetada como `other`), y el repo acumula 457 descargas y 4 likes desde su creación en noviembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen3.8-Flash-Next), con MTP embebido; formato Halogen v2 / I4R |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (MoE; número de expertos por capa no desglosado, se mencionan 48×512 expertos calibrados) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GPTQ I4R calibrado (expertos), HT denso, Q4C-P en embeddings |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (`other`) |
| Formato de pesos | `.hgn` (Halogen nativo); no compatible con safetensors/GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) derivado de Qwen3.8-Flash-Next. El post-entrenamiento de BottleCap AI (ThinkingCap) reduce el pensamiento en aproximadamente un 38,5 % de media (rango 22–51 % según benchmark) con una precisión de ~88,8 % frente al ~89,8 % del modelo base. Esta versión HGN no modifica los pesos en sí: recuantiza el checkpoint BF16 bajo el contrato de decodificación Halogen v2, con expertos I4R, capas densas HT y embeddings Q4C-P.

La calibración empleó una mezcla agentic de ~1M tokens (trazas de Cursor de TeichAI, razonamiento de Claude Sonnet, RazorCal con herramientas, PerfectBlend, WikiText y un proxy de pile-calibration). Se recogieron Hessianas por experto en bloque diagonal con cobertura soft de router para expertos fríos (`min_expert_tokens=256`), logrando 48×512 expertos calientes y 0 fríos tras el relleno (~978.944 tokens). La conversión usó GPTQ con `percdamp=1.0` y layer boost automático sobre las capas 2, 4, 30, 46 y 47 con `percdamp=0.25`. El MTP (multi-token prediction) va embebido en `model.hgn`, sin fichero separado.

## Capacidades

- Generación de texto y razonamiento con modo thinking eficiente en tokens.
- Razonamiento multi-paso y agentes, gracias a la calibración orientada a trazas agenticas.
- Soporte de tool calling / function calling (el corpus de calibración incluye herramientas).
- Capacidad de visión opcional mediante la torre `qwen38-flash-next-vision.hgn` (activar con `HALOGEN_VISION_TOWER=1`).
- Generación de código (las trazas de Cursor sugieren entrenamiento orientado a tareas de programación).
- Decodificación con tabla n-gram para aceleración (payload obligatorio).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento agentico en producción: el modelo está calibrado con trazas de agentes y herramientas, lo que lo hace adecuado para pipelines multi-paso donde la latencia de pensamiento importa.
- Asistentes de código: la mezcla de calibración incluye trazas de Cursor, útil para autocompletado y refactorización asistida en entornos de desarrollo.
- Reducción de coste por token de pensamiento: al recortar ~38,5 % los tokens de razonamiento, encaja en despliegues con presupuesto de cómputo ajustado.
- Atención al cliente con tool calling: la combinación de razonamiento y llamadas a funciones permite resolver consultas que requieren consultar sistemas externos.
- Procesamiento multimodal ligero: con la torre de visión activada, puede describir o razonar sobre imágenes en flujos documentales.
- Inferencia acelerada por n-gram: la tabla n-gram obligatoria permite decodificación especulativa para throughput alto en servidores Halogen.
- Despliegue en halogen-flash-server: único runtime soportado, orientado a contenedores con montaje de los `.hgn`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este paquete HGN. Los datos del modelo BF16 upstream son de referencia únicamente:

| Métrica (upstream BF16) | ThinkingCap | Base Flash-Next |
|---|---|---|
| Tokens de pensamiento | ~38,5 % menos | referencia |
| Precisión media | ~88,8 % | ~89,8 % |

## Requisitos de hardware

- VRAM estimada: ~111 GiB de payload total; requiere GPU con memoria suficiente para tronco (62,11 GiB), tabla n-gram (47,68 GiB) y, opcionalmente, visión (0,84 GiB).
- GPU recomendadas: no disponible en detalle; por tamaño, se necesita hardware de clase H100/H200 o multi-GPU A100/H100.
- No cabe en GPU de consumo (RTX 4090, 24 GiB) dado el tamaño del paquete.
- Despliegue exclusivo en halogen-flash-server (contenedor Halogen); no soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Licencia | Runtime |
|---|---|---|---|---|
| ThinkingCap-Qwen3.8-Flash-Next-calibrated-HGN | `.hgn` | ~111 GiB | qwen-community-1.0 | halogen-flash-server |
| ThinkingCap-Qwen3.8-Flash-Next-HGN (no calibrado) | `.hgn` | no disponible | qwen-community-1.0 | halogen-flash-server |
| ThinkingCap-Qwen3.8-Flash-Next (BF16) | safetensors | no disponible | qwen-community-1.0 | Transformers/vLLM |

## Limitaciones y advertencias

- Incompatible con Transformers, vLLM, llama.cpp y cualquier runtime distinto de Halogen; solo carga en halogen-flash-server o equivalente.
- La tabla n-gram es obligatoria y debe mantenerse junto al checkpoint.
- No es un reentrenamiento: los benchmarks son del BF16 upstream y pueden no reflejar el rendimiento del paquete cuantizado.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones adicionales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.
- Licencia qwen-community-1.0 con posibles restricciones para uso comercial; revisar el fichero LICENSE.
- El tamaño (~111 GiB) limita el despliegue a infraestructura de datacenter.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-calibrated-HGN
- Modelo base BF16: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante HGN no calibrada: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen3.8-Flash-Next-HGN
- Runtime Halogen: https://github.com/peonist-ai/halogen-flash-server
- Blog de BottleCap AI: https://bottlecapai.com/post/thinkingcap-qwen3-8-flash-next/
- Web de BottleCap AI: https://www.bottlecapai.com/
