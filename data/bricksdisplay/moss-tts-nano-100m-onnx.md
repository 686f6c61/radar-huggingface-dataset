# BricksDisplay/MOSS-TTS-Nano-100M-ONNX

## Resumen

MOSS-TTS-Nano-100M-ONNX es una conversión a formato ONNX del modelo de síntesis de voz MOSS-TTS-Nano-100M de OpenMOSS-Team, junto con su códec de audio (MOSS-Audio-Tokenizer-Nano). El autor de la conversión es BricksDisplay (BRICKS) y el objetivo es ofrecer un sistema TTS de aproximadamente 100 millones de parámetros, con clonación de voz a partir de grabaciones cortas, ejecutable en entornos muy limitados: Node.js, React Native y navegador web mediante la librería transformers.cpp.

El modelo resuelve el problema de la síntesis de voz multilingüe de baja latencia y tamaño reducido: permite generar audio a partir de texto en 21 idiomas y clonar una voz a partir de unos pocos segundos de audio. Su relevancia actual radica en que las tres precisiones ofrecidas (fp16, q8 y q4) reducen los grafos ONNX hasta 111 MB en q4, lo que lo hace viable en dispositivos de consumo e incluso en entornos web sin GPU dedicada.

La ficha describe la versión cuantizada publicada por BricksDisplay, no el modelo original de OpenMOSS-Team; los detalles de entrenamiento y arquitectura del modelo original no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con códec de audio; detalles arquitectónicos no disponibles) |
| Parametros totales | ~100M (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (por defecto, con códec fp32), q8 (8 bits), q4 (4 bits en decodificadores y embeddings; códec a 8 bits) |
| Idiomas soportados | zh, en, de, es, fr, ja, it, he, ko, ru, fa, ar, pl, pt, cs, da, sv, hu, el, tr (21 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos separados para decodificadores, embeddings y códec) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF/DPO) del modelo original MOSS-TTS-Nano-100M. El modelo se compone de un modelo de texto a audio y un códec de audio separado (MOSS-Audio-Tokenizer-Nano), ambos convertidos a ONNX mediante Optimum y `custom_onnx_configs`.

La conversión destaca por varios detalles técnicos: los pesos originales en bfloat16 se convierten a fp16 para compatibilidad con ONNX Runtime, manteniendo normas y posiciones en fp32; el códec dispone de caché para procesar audio por partes con idéntico resultado que de una sola vez; el tokenizador se construye a partir del modelo SentencePiece original, y se incluye un `generation_config.json` con los valores de la demo. Los tamaños de los grafos son 349 MB en precisión original, 173 MB en q8 y 111 MB en q4.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en 21 idiomas.
- Clonación de voz a partir de una grabación corta (Float32Array mono a 48 kHz) mediante la creación de un altavoz (`createSpeaker`).
- Generación de voz sintética cuando no se proporciona grabación de referencia.
- Procesamiento incremental de audio en el códec gracias a su caché.
- Ejecución en múltiples plataformas: Node.js, React Native y web (WASM) mediante transformers.cpp.
- No se indica soporte de tool calling, agentes ni capacidades de visión o razonamiento; se trata exclusivamente de un modelo TTS.

## Casos de uso

- **Asistentes de voz en el navegador**: el modelo puede ejecutarse mediante WASM en el navegador para leer respuestas de un chatbot sin enviar audio a un servidor, gracias a su tamaño reducido (111 MB en q4).
- **Aplicaciones móviles React Native**: integración del TTS en apps móviles con clonación de voz local usando `@fugood/transformers.rn`, sin depender de servicios en la nube.
- **Lectura de contenido en Node.js**: generación de audio para podcasts, audiolibros o notificaciones en backends Node.js mediante `@fugood/transformers.node`.
- **Clonación de voz para doblaje y personalización**: usar una grabación corta (unos segundos a 48 kHz) para reproducir una voz concreta en múltiples idiomas, útil en localización de contenido.
- **Sistemas de accesibilidad**: conversión de texto a voz en aplicaciones de asistencia para personas con discapacidad visual, con soporte multilingüe (21 idiomas) y despliegue local.
- **Prototipado de interfaces conversacionales**: evaluación rápida de flujos de voz en desarrollo, con la opción de alternar entre q4, q8 y fp16 según la latencia y la calidad requeridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **Tamaño de los grafos**: 349 MB en fp16, 173 MB en q8 y 111 MB en q4 (según la tabla de precisiones de la model card).
- **VRAM/RAM estimada para inferencia**: no disponible de forma explícita; el tamaño de los grafos permite inferir un consumo del orden de cientos de MB, pero no se publican cifras de VRAM.
- **GPU recomendadas**: no disponibles; no se enumeran modelos de GPU concretos.
- **CPU y dispositivos de consumo**: el modelo está diseñado para ejecutarse en Node.js, React Native y WASM, lo que implica viabilidad en CPU y dispositivos de consumo, aunque no se especifican requisitos exactos.
- **Opciones de despliegue**: transformers.cpp (versión posterior a 0.0.2 o rama `main`), con paquetes para Node.js, React Native y web (WASM).
- **Latencia y throughput**: no disponibles; se menciona el parámetro `intra_op_threads` (por ejemplo, 8 hilos) para controlar el paralelismo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| BricksDisplay/MOSS-TTS-Nano-100M-ONNX | ~100M | no disponible | Apache-2.0 | ONNX |
| OpenMOSS-Team/MOSS-TTS-Nano-100M | ~100M | no disponible | Apache-2.0 | no disponible |
| OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano | no disponible | no disponible | Apache-2.0 | no disponible |

## Limitaciones y advertencias

- La model card advierte explícitamente de que solo debe usarse la voz de personas que hayan dado su consentimiento; la clonación de voz sin permiso puede tener implicaciones legales y éticas.
- No se documentan sesgos conocidos ni tasas de alucinación del modelo TTS; al tratarse de síntesis de voz, el riesgo principal no es la alucinación textual sino la generación de audio inexacto o no fiel al texto.
- La conversión a fp16 introduce diferencias de hasta 3e-8 en valores muy pequeños respecto a los pesos bfloat16 originales.
- El códec no tiene versión fp16: debe omitirse `dtype` para obtener la precisión original del códec.
- En la cuantización q4, el códec se mantiene a 8 bits porque 4 bits se consideran insuficientes para él; la precisión final en q4 puede degradar la calidad del audio.
- La librería transformers.cpp requiere una versión posterior a 0.0.2 o compilar la rama `main`; puede haber incompatibilidades de versión.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y los derechos de las voces clonadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-30, por lo que no hay evidencia pública de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BricksDisplay/MOSS-TTS-Nano-100M-ONNX
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M
- Códec base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
- transformers.cpp: https://github.com/mybigday/transformers.cpp
- Documentación de modelos de voz: https://github.com/mybigday/transformers.cpp/blob/main/docs/speech.md#models
- Paquete Node.js: https://www.npmjs.com/package/@fugood/transformers.node
- Paquete React Native: https://www.npmjs.com/package/@fugood/transformers.rn
- Paquete web (WASM): https://www.npmjs.com/package/@fugood/transformers.wasm
- Optimum ONNX: https://github.com/huggingface/optimum-onnx
- Sitio del autor: https://bricks.tools
