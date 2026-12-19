# Discourse/Discourse-STT

## Resumen

Discourse-STT es un repositorio de modelos de reconocimiento automático del habla (ASR) publicado por Discourse para su plugin de voz, orientado a subtítulos en directo y transcripciones dentro del navegador. No es un modelo entrenado desde cero: empaqueta conversiones a ONNX y cuantizaciones de cuatro modelos base (Cohere Transcribe 2 Nano, Cohere Transcribe 2, Parakeet Ultra y Parakeet Redux) para ejecutarse íntegramente en el cliente mediante WebGPU, sin enviar audio a servidores.

El repositorio contiene cuatro carpetas, cada una con un modelo distinto, con tamaños de descarga que van de unos 199 MB (Parakeet Redux, 2 bits) a unos 1,38 GB (Cohere Transcribe 2, 4 bits). La cobertura lingüística varía según la familia: los modelos Cohere cubren 14 idiomas y los Parakeet cubren 25 idiomas europeos. El worker que carga los modelos y el tokenizador se distribuye aparte, en la gema `discourse_voice_assets`.

Su relevancia radica en el despliegue: es un ejemplo práctico de ASR de baja latencia en navegador con ONNX Runtime Web y WebGPU, con dos familias de licencias (Apache-2.0 para Cohere y CC-BY-4.0 para Parakeet) y una política explícita de procedencia de cada fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decoder; en Parakeet, red conjunta TDT |
| Parametros totales | No disponible en la ficha; el modelo base Parakeet es parakeet-tdt-0.6b-v3 (0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cohere: 4 bits MatMulNBits (bloque no indicado) con activaciones fp16 o fp32. Parakeet Ultra: 4 bits MatMulNBits (bloque 32). Parakeet Redux: 2 bits MatMulNBits (bloque 128). Decoder Parakeet: int8 dinamico |
| Idiomas soportados | Cohere: ar, zh, nl, en, fr, de, el, it, ja, ko, pl, pt, es, vi (14). Parakeet: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk (25) |
| Licencia | Apache-2.0 (carpetas Cohere) y CC-BY-4.0 (carpetas Parakeet) |
| Formato de pesos | ONNX (encoder `.onnx` + `.onnx.data`), decoder `.bin`/`.json` en Cohere, `decoder_joint-model.int8.onnx` y `vocab.txt` en Parakeet |

## Arquitectura y entrenamiento

Los modelos Cohere son conversiones a 4 bits de `CohereLabs/cohere-transcribe-2.0-nano` (450M) y `CohereLabs/cohere-transcribe-2.0` (2B), no ajustes finos. El encoder es un FastConformer que recibe características log-mel de 128 bins a 16 kHz y produce las claves y valores de atención cruzada del decoder. Se ofrecen dos variantes del encoder: una con activaciones fp16 (requiere `shader-f16` en la GPU) y otra con activaciones fp32. El decoder se distribuye como pesos 4 bits más un fichero JSON de layout, para ejecutarse en WGSL en lugar de como grafo ONNX.

Los modelos Parakeet son versiones post-entrenadas de `nvidia/parakeet-tdt-0.6b-v3`, conservando arquitectura, tokenizador y los 25 idiomas europeos. El encoder es un FastConformer en un único fichero ONNX; el decoder es la red de predicción y conjunta TDT, cuantizada a int8 de forma dinámica, con vocabulario SentencePiece de 8193 tokens (blank id 8192). En ambos decoders se fija el sesgo de salida de `<unk>` (token 0) a -1e4 para impedir su emisión. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Reconocimiento automático del habla (ASR) con salida de transcripción.
- Subtítulos en directo y transcripciones en el navegador mediante WebGPU.
- Ejecución local en el cliente con ONNX Runtime Web (requiere ops contrib).
- Cobertura multilingüe: 14 idiomas en Cohere, 25 en Parakeet.
- Entrada de audio a 16 kHz con características log-mel de 128 bins.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtítulos en directo en foros Discourse: el plugin de voz apunta el worker a la carpeta del modelo y transcribe el audio del usuario en el navegador con WebGPU, sin salida de datos a servidores.
- Transcripción de reuniones o clases en el cliente: con Cohere Transcribe 2 Nano (unos 272-296 MB) se obtiene un modelo ligero por defecto para sesiones largas en equipos con GPU integrada.
- Accesibilidad para contenido audiovisual: generación de transcripciones de vídeos o audios publicados en una comunidad, usando Parakeet Ultra para idiomas europeos no cubiertos por Cohere.
- Moderación y búsqueda de contenido hablado: transcribir audios subidos a un foro para indexarlos y permitir búsqueda textual sobre ellos.
- Despliegue en entornos con privacidad estricta: al ejecutarse íntegramente en el navegador, el audio no abandona el dispositivo, útil en contextos sanitarios o educativos.
- Transcripción multilingüe europea: Parakeet Ultra cubre 25 idiomas (búlgaro, croata, checo, danés, estonio, finés, húngaro, letón, lituano, maltés, rumano, ruso, eslovaco, esloveno, sueco, ucraniano, entre otros) que los modelos Cohere no incluyen.
- Prototipado de ASR en web: integración en aplicaciones web mediante ONNX Runtime Web y WebGPU para pruebas de concepto sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las fichas de los modelos upstream (CohereLabs y NVIDIA) para consultar benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los tamaños de descarga van de ~199 MB (Parakeet Redux) a ~1,38 GB (Cohere Transcribe 2), lo que orienta el consumo de memoria.
- GPU recomendadas: no se especifican modelos concretos; se requiere una GPU con WebGPU y, para la variante fp16 del encoder Cohere, soporte de `shader-f16`.
- Cabe en GPU de consumo: sí, al ejecutarse en el navegador sobre WebGPU; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime Web (onnxruntime-web) en el navegador con WebGPU; el worker y el tokenizador se distribuyen en la gema `discourse_voice_assets`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Discourse-STT (Cohere Transcribe 2 Nano q4) | 450M | No disponible | 14 | Apache-2.0 | Hugging Face, ONNX |
| Discourse-STT (Cohere Transcribe 2 q4) | 2B | No disponible | 14 | Apache-2.0 | Hugging Face, ONNX |
| Discourse-STT (Parakeet Ultra q4) | 0,6B (base) | No disponible | 25 | CC-BY-4.0 | Hugging Face, ONNX |
| Discourse-STT (Parakeet Redux w2a8) | 0,6B (base) | No disponible | 25 | CC-BY-4.0 | Hugging Face, ONNX |

No se dispone de comparativas con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Parakeet Redux tiene peor precisión que Ultra en varios idiomas (incluidos francés y alemán) y en audio con ruido.
- Los modelos Parakeet no pueden emitir `<unk>`, por lo que símbolos ausentes del vocabulario (como `°` o `+`) no se transcriben correctamente.
- La cobertura de idiomas difiere entre familias: Cohere no cubre los idiomas europeos adicionales de Parakeet, y Parakeet no cubre árabe, chino, japonés, coreano ni vietnamita.
- La variante fp16 del encoder Cohere requiere soporte de `shader-f16`; sin él debe usarse la variante fp32.
- El tokenizador no está en el repositorio: debe obtenerse de la gema `discourse_voice_assets`.
- Las licencias son Apache-2.0 y CC-BY-4.0; esta última exige atribución.
- No se documentan sesgos conocidos ni tasas de alucinación.
- El repositorio no incluye los heads de timestamps por palabra ni el decoder ONNX de los exports upstream.

## Enlaces

- https://huggingface.co/Discourse/Discourse-STT
- https://www.discourse.org
- https://github.com/discourse/discourse_voice_assets
- https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- https://huggingface.co/rjwittams/cohere-transcribe-2-nano-onnx-q4
- https://huggingface.co/rjwittams/cohere-transcribe-2-onnx-q4
- https://huggingface.co/mrfakename/parakeet-ultra-ONNX
- https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx
- https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-redux-onnx
- https://onnxruntime.ai
- https://meta.discourse.org/t/discourse-ai/259214
- https://www.discourse.org/ai
- https://meta.discourse.org/t/discourse-ai-large-language-model-llm-settings-page/319903
