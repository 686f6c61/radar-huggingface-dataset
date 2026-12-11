# KitsuMate/chatterbox-multilingual-v3-onnx

## Resumen

Chatterbox Multilingual V3 ONNX es una exportación no oficial a formato ONNX del modelo de síntesis de voz Chatterbox Multilingual V3, desarrollado originalmente por Resemble AI. Esta versión, mantenida por KitsuMate, convierte los pesos originales en PyTorch a grafos ONNX FP32 optimizados para inferencia en CPU y WebGPU, manteniendo las capacidades de clonación de voz y síntesis multilingüe del modelo base. El repositorio ocupa 7,4 GB e incluye múltiples layouts de grafos con distintos grados de optimización.

El modelo resuelve el problema de desplegar TTS de alta calidad con clonación de voz en entornos donde PyTorch no está disponible o no es eficiente, como aplicaciones Unity, navegadores web o servicios ligeros en CPU. La exportación preserva la arquitectura completa del modelo original: un codificador de voz, un modelo de lenguaje autorregresivo con caché KV, un decodificador condicional basado en flow matching y un vocoder HiFT-GAN.

Es relevante porque ofrece una vía práctica para integrar TTS multilingüe con clonación de voz en 23 idiomas dentro de pipelines ONNX Runtime, con layouts específicos para WebGPU (captura de grafos, atención fusionada GroupQueryAttention, MatMul INT8 weight-only) y CPU. La licencia es mixta (MIT, BSD-3-Clause, Apache-2.0) y el modelo base es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS autoregresiva: codificador de voz, modelo de lenguaje tipo Llama 3 con caché KV, decodificador condicional flow-matching (basado en CosyVoice), vocoder HiFT-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la longitud del audio de referencia y del texto de entrada) |
| Tipos de cuantizacion | FP32 (layouts de referencia y split), INT8 weight-only (language model del layout split speed), FP16 compute (flow step en WebGPU) |
| Idiomas soportados | ar, da, de, el, en, es, fi, fr, he, hi, it, ja, ko, ms, nl, no, pl, pt, ru, sv, sw, tr, zh (23 idiomas) |
| Licencia | Mixta: MIT (modelo base), BSD-3-Clause, Apache-2.0; ver THIRD_PARTY_NOTICES.md |
| Formato de pesos | ONNX FP32 con external data sidecars (.onnx.data), tokenizer.json, tablas auxiliares TSV/TXT |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Chatterbox Multilingual V3 de Resemble AI, que combina varias etapas. Un codificador de voz (speech encoder) procesa el audio de referencia para la clonación. Un modelo de lenguaje autorregresivo, basado en Llama 3 según los créditos del proyecto original, genera tokens de habla condicionados por el texto y la referencia de voz. Un decodificador condicional basado en flow matching (con influencia de CosyVoice) transforma esos tokens en mel-espectrogramas, y un vocoder HiFT-GAN los convierte en forma de onda de audio. El checkpoint seleccionado es `t3_mtl23ls_v3.safetensors` y el decodificador `s3gen.pt`, exportados desde la revisión `5bb1f6ee58e50c3b8d408bc82a6d3740c2db6e18` del repositorio original.

Esta exportación no entrena el modelo: solo convierte los pesos originales a ONNX. La innovación técnica está en la ingeniería de los grafos: se ofrecen cuatro layouts (cuatro grafos FP32 de referencia, split FP32, split speed para WebGPU y split speed para CPU). El layout split speed reconstruye el modelo de lenguaje con atención fusionada GroupQueryAttention con rotary embedding, RMSNorm fusionado y MatMul INT8 weight-only, lee embeddings de un grafo separado y actualiza una caché KV fija propiedad del llamador, lo que permite captura de grafos en WebGPU. El vocoder del layout speed usa una suma de prefijos por bloques en lugar de CumSum para la fase de la fuente senoidal. Se añaden diccionarios opcionales para lecturas kanji en japonés, acentuación en ruso y segmentación de palabras en chino, con correspondencia determinista de prefijo más largo. No se incluye la etapa de watermarking PerTh del modelo original.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en 23 idiomas, incluyendo español, inglés, alemán, francés, chino, japonés, árabe, hindi y suajili.
- Clonación de voz a partir de audio de referencia, sin voz de referencia incluida en el repositorio (el usuario debe aportar audio con permiso).
- Generación autorregresiva con caché KV explícita para inferencia residente en dispositivo en runtimes compatibles.
- Ejecución en CPU y WebGPU mediante ONNX Runtime, con layouts optimizados por hardware.
- Soporte de tokenización multilingüe con transformaciones específicas: lecturas kanji japonesas, acentuación rusa y segmentación china, además de un mapa Cangjie que preserva caracteres CJK suplementarios fuera del plano básico multilingüe.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de TTS.
- No incluye watermarking de audio (la etapa PerTh del modelo original se ha omitido), por lo que el audio generado no debe describirse como portador de dicha marca.

## Casos de uso

- Doblaje y localización de contenido: el modelo puede sintetizar voz en 23 idiomas clonando la voz del hablante original a partir de un clip de referencia, lo que permite doblar vídeos manteniendo el timbre del actor. Adecuado por su cobertura idiomática amplia y su pipeline de clonación integrado.
- Integración en motores de videojuegos con Unity: los paquetes de KitsuMate ofrecen contratos de model-set, descarga e instalación compartida y configuraciones de ejecución CPU y WebGPU, lo que permite generar diálogos de personajes en tiempo de ejecución sin depender de servicios en la nube.
- Aplicaciones web con TTS en el navegador: el layout split speed para WebGPU usa captura de grafos y caché KV fija, lo que posibilita inferencia local en el cliente sin enviar audio del usuario a servidores externos.
- Asistentes de accesibilidad: lectura de textos largos en voz clonada del propio usuario para personas con pérdida de voz, ejecutándose en CPU con el layout split speed CPU (flow step FP32) para evitar dependencia de GPU.
- Generación de audiolibros y pódcasts: síntesis de narraciones multilingües con una voz de referencia consistente, usando el layout de cuatro grafos FP32 como referencia de calidad y los layouts split para producción.
- Atención al cliente con voz sintética: respuestas pregrabadas dinámicas en el idioma del cliente (español, inglés, alemán, etc.) generadas en servidor con ONNX Runtime, sin necesidad de PyTorch en el stack de producción.
- Prototipado de interfaces de voz en investigación: evaluación de calidad de clonación y naturalidad por idioma con grafos de referencia reproducibles y manifiesto SHA-256 para trazabilidad de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, WER, similitud de hablante) ni comparaciones numéricas con otros sistemas TTS. Solo se menciona una validación subjetiva de escucha: el autor aceptó la salida de escucha `02-selected` V3 como predeterminada el 2026-09-18, y la comparación `06b-lm-mixed-last2-head` también fue aprobada por escucha. Los ajustes de split probados son guidance del modelo de lenguaje 0,5, seis pasos de flow y guidance del decodificador 0,7.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 7,4 GB; el layout de cuatro grafos FP32 requiere cargar en memoria los grafos de codificador de voz, embeddings, modelo de lenguaje y decodificador condicional, por lo que se necesita espacio suficiente para los pesos FP32 (varios GB) más la caché KV.
- GPU recomendadas: no especificadas en la model card. El layout split speed WebGPU está diseñado para GPUs con soporte de captura de grafos y FP16; el layout CPU está pensado para ejecución sin GPU.
- Cabe en GPU de consumo: no confirmado. Dado el tamaño del repositorio (7,4 GB) y los pesos FP32, es plausible en GPUs con 8-12 GB de VRAM si se usa el layout split con INT8 en el modelo de lenguaje, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU), paquetes Unity de KitsuMate (`ai.kitsumate.onnx.tts`, tipos `ChatterboxModelSet` y `ChatterboxSplitModelSet`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo indica cualitativamente que el flow step FP16 es más rápido en WebGPU y más lento en CPU que el flow step FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Clonacion de voz |
|---|---|---|---|---|---|---|
| Chatterbox Multilingual V3 ONNX (este) | no disponible | no disponible | 23 | Mixta MIT/BSD-3/Apache-2.0 | ONNX | Si |
| ResembleAI/chatterbox (original) | no disponible | no disponible | 23 | MIT | PyTorch (safetensors/pt) | Si |
| Otros TTS multilingües con clonación (p. ej. XTTS, CosyVoice) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. La diferencia principal frente al modelo original es el formato (ONNX frente a PyTorch), los layouts optimizados para CPU/WebGPU y la omisión del watermarking PerTh.

## Limitaciones y advertencias

- Exportación no oficial: estos archivos son exportaciones ONNX modificadas mantenidas por KitsuMate, no una distribución oficial de Resemble AI. La model card autoritativa, la implementación nativa en PyTorch y las notas de seguridad están en el repositorio original.
- Sin watermarking: se ha omitido la etapa PerTh del modelo original, por lo que el audio generado no lleva marca de agua y no debe describirse como si la llevara. Esto incrementa el riesgo de uso indebido para suplantación de voz.
- Clonación de voz y consentimiento: el repositorio no incluye voz de referencia; el usuario debe aportar únicamente audio sobre el que tenga permiso. El uso indebido para deepfakes o suplantación es un riesgo relevante.
- Sesgos: no documentados en la información disponible. Es esperable que la calidad varíe entre los 23 idiomas y que los acentos y dialectos no representados en los datos de entrenamiento originales se sinteticen con menor fidelidad, pero no hay datos publicados.
- Alucinación en TTS: no aplica en el sentido de texto, pero puede haber artefactos de audio, pronunciación incorrecta o inestabilidad en textos largos o con caracteres poco frecuentes.
- Idiomas con soporte parcial: las transformaciones para japonés, ruso y chino son deterministas y limitadas; el ruso solo cubre formas no ambiguas y no hace conjeturas fuera de vocabulario, lo que puede producir errores de acentuación en palabras no listadas.
- Restricciones de licencia: la licencia es mixta (MIT, BSD-3-Clause, Apache-2.0) y depende de los componentes; es necesario revisar THIRD_PARTY_NOTICES.md antes de uso comercial. El modelo base es MIT.
- Dependencia de layout: cambiar de motor no convierte un layout en otro; hay que seleccionar el tipo de model-set adecuado. Los ajustes de split probados (guidance 0,5, seis pasos de flow, guidance del decodificador 0,7) son los únicos validados.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema pequeño, sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KitsuMate/chatterbox-multilingual-v3-onnx
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Avisos de terceros y licencias: https://huggingface.co/KitsuMate/chatterbox-multilingual-v3-onnx/blob/main/THIRD_PARTY_NOTICES.md
- Resemble AI: https://www.resemble.ai/
- Proyectos upstream citados por el modelo original: CosyVoice, HiFT-GAN, Llama 3 (sin enlaces específicos en la información proporcionada)
