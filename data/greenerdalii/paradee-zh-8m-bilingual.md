# greenerdalii/paradee-zh-8m-bilingual

## Resumen

Paradee-zh 8M es un modelo de síntesis de voz (text-to-speech) bilingüe de tan solo 7,885 millones de parámetros, desarrollado por el usuario independiente greenerdalii. Resuelve un problema concreto: generar voz de calidad aceptable en mandarín, inglés y frases que mezclan ambos idiomas (code-switching) con un coste computacional mínimo, apto para CPU y dispositivos de borde. Es un destilado de Kokoro-82M-v1.1-zh sobre la arquitectura de dos mitades de Paradee, lo que reduce el tamaño en un orden de magnitud (de 82M a 8M de parámetros) manteniendo una inteligibilidad razonable.

Su relevancia actual radica en el despliegue: se distribuye en dos runtimes sobre los mismos pesos `v1.2`. Por un lado, un runtime nativo en Rust (v2.0.0) con pesos en formato `p8m` de 8,14 MB y un front-end G2P bilingüe de 7,83 MB, sin dependencias de Python, ONNX Runtime, spaCy ni espeak-ng, y sin componentes GPL. Por otro lado, un ONNX int8 de 8,46 MB (opset 17) que corre en navegador mediante ONNX Runtime Web (wasm) y en Python. Con 8M de parámetros y 8,46 MB de pesos cuantizados, el modelo cabe holgadamente en cualquier CPU moderna e incluso en entornos embebidos.

La licencia Apache-2.0 y la ausencia de dependencias GPL lo hacen atractivo para integración comercial en productos de borde, asistentes locales o aplicaciones web sin backend. La ventana de contexto no aplica en el sentido de un LLM: es un modelo acústico que procesa fonemas, no tokens de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS destilado sobre arquitectura de dos mitades de Paradee (basado en Kokoro); pesos en formato propietario `p8m` y ONNX |
| Parametros totales | 7,885M (8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo acústico por fonemas, no aplica ventana de tokens) |
| Tipos de cuantizacion | int8 por fila (`p8m`, menor error de cuantización) e int8 ONNX (opset 17) |
| Idiomas soportados | chino mandarín (zh), inglés (en), code-switching zh-en |
| Licencia | Apache-2.0 |
| Formato de pesos | `paradee_v12.p8m` (8,14 MB, mmap 64B-aligned), `paradee_int8.onnx` (8,46 MB), `paradee_g2p.bin` (7,83 MB, front-end G2P) |

## Arquitectura y entrenamiento

El modelo es un destilado de Kokoro-82M-v1.1-zh, que a su vez se apoya en la arquitectura de dos mitades de Paradee (proyecto de sahilmahendrakar). La destilación reduce los 82M de parámetros del profesor a 7,885M en el estudiante, manteniendo el pipeline de dos etapas: un front-end G2P bilingüe que convierte texto a fonemas (incluido el code-switching) y un modelo acústico que genera la波形 de audio a partir de esos fonemas. No se dispone de detalles sobre el número de tokens de entrenamiento ni la composición exacta del dataset en la información proporcionada.

La innovación técnica destacable es el empaquetado: los pesos se almacenan en `p8m` con cuantización int8 por fila (menor error que la cuantización por tensor), alineados a 64 bytes para mmap directo. El front-end G2P se distribuye como binario de 7,83 MB, eliminando dependencias de spaCy o espeak-ng. El runtime nativo en Rust (16,7 MiB de pila completa, CLI de 1,49 MB, C ABI de 1,41 MB) es zero-dependency y sin GPL. El modelo soporta streaming PCM (`--stream-pcm`) con un TTFA en frío de 37,7 ms. No se menciona RLHF ni DPO; es un modelo acústico supervisado por destilación, no un modelo de lenguaje.

## Capacidades

- Síntesis de voz en mandarín, inglés y frases que mezclan ambos idiomas en una misma oración (code-switching), con front-end G2P bilingüe propio.
- Generación de audio en streaming PCM con baja latencia de primer audio (TTFA en frío de 37,7 ms).
- Ejecución en CPU sin GPU, con velocidades de 76,6× tiempo real en un solo hilo (Apple M1 Pro, Accelerate) y 50,4× RT en Rust puro portátil.
- Inferencia en navegador mediante ONNX Runtime Web (wasm), sin backend ni clave de API, con el texto procesado localmente en la pestaña.
- Runtime nativo en Rust con CLI y C ABI (`libparadee_ffi` + `include/paradee.h`), integrable en aplicaciones nativas y embebidas.
- Compatibilidad con Python mediante script stdlib-only (`paradee_native.py`) y con el runtime ONNX legacy.
- Modo tolerante (`--tolerant`) y modo `--b1` con coincidencia exacta 340/340 según la model card.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo TTS, no un LLM.

## Casos de uso

- Lectura por voz en aplicaciones de borde: el modelo se integra mediante la C ABI de Rust en dispositivos con CPU modesta (RSS de 55,6 MB en una utterance larga) para convertir texto en audio sin conexión ni GPU.
- Asistentes de voz locales bilingües: al soportar code-switching zh-en, puede leer respuestas que mezclan terminología técnica en inglés dentro de frases en mandarín, habitual en contextos profesionales.
- Demos web sin backend: el ONNX int8 de 8,46 MB corre en el navegador con ONNX Runtime Web (wasm), de modo que el texto del usuario nunca sale de la pestaña; adecuado para herramientas de accesibilidad o lectura de artículos.
- Generación de audio para audiolibros y podcasts en lote: con 50,4× RT en un hilo de CPU y 98 MB de RSS en un lote de 400 utterances bilingües, es viable procesar grandes volúmenes en servidores sin GPU.
- Integración en pipelines de CI/CD para pruebas de audio: el arranque en frío de 15,4 ms y la naturaleza determinista permiten generar fixtures de audio reproducibles en tests automatizados sin dependencias pesadas.
- Sistemas embebidos y IoT con restricciones de almacenamiento: la pila completa de 16,7 MiB (pesos + G2P + CLI) cabe en dispositivos con poca flash y sin sistema operativo completo, gracias al binario Rust zero-dependency.
- Lectura de notificaciones y accesibilidad en aplicaciones de escritorio: el CLI de 1,49 MB y el modo streaming PCM permiten reproducir avisos cortos con latencia baja en máquinas sin acelerador.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Metrica | Held-out 600 (zh/en/cs) | Public-400 (v2.0.0 Rust) |
|---|---|---|
| CER mandarín (Paraformer-zh) ↓ | 8,49 % | 1,64 % |
| WER inglés (Whisper large-v3) ↓ | 3,31 % | 0,16 % |
| CER code-switch (Whisper large-v3) ↓ | 3,79 % | 3,36 % |
| Similitud de hablante vs profesor (CAM++) ↑ | 0,9445 | no disponible |
| UTMOS22 zh ↑ (solo relativo) | 3,57 | no disponible |

Rendimiento de sistema declarado: 76,6× RT en 1 hilo (Apple M1 Pro, Accelerate), 50,4× RT en 1 hilo Rust puro portátil; carga en frío de 15,4 ms (5,8 ms en caliente); TTFA en frío de 37,7 ms con `--stream-pcm`; RSS pico de 55,6 MB en la utterance más larga y 98 MB en lote bilingüe de 400 utterances. En ONNX: 35–37× RT (1 hilo) y 47–55× RT (2 hilos), con carga ORT de 260 ms y primera llamada de ~2,4 s.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU. El ONNX int8 de 8,46 MB puede ejecutarse en GPU si el runtime lo permite, pero no se documentan requisitos de VRAM.
- RAM: RSS pico de 55,6 MB en una utterance larga y 98 MB en lote bilingüe de 400 utterances (runtime Rust nativo). El runtime ONNX consume 567 MB en mandarín y 1.570 MB en lote bilingüe.
- GPU recomendadas: no disponibles; el modelo no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, pero es irrelevante; el objetivo es CPU y borde. Cabe en Raspberry Pi y similares por tamaño de almacenamiento (16,7 MiB de pila completa).
- Opciones de despliegue: runtime nativo Rust (CLI, C ABI `libparadee_ffi`), Python stdlib-only (`paradee_native.py`), ONNX Runtime (Python y Web/wasm). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: 76,6× RT en 1 hilo (M1 Pro), 50,4× RT en Rust puro; TTFA de 37,7 ms en frío con streaming PCM; carga en caliente de 5,8 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Paradee-zh 8M (este) | 7,885M | zh, en, code-switching | Apache-2.0 | `p8m`, ONNX int8 | Destilado de Kokoro-82M, runtime Rust zero-dependency |
| Kokoro-82M-v1.1-zh (profesor) | 82M | zh, en | Apache-2.0 (según model card del profesor) | safetensors/ONNX | Mayor tamaño y presumiblemente mayor calidad; requiere más recursos |
| Paradee-8M-v1.3 (base) | 8M | no disponible | no disponible | no disponible | Arquitectura de dos mitades original de Paradee |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; los valores de Paradee-zh son los únicos disponibles y no verificados.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en todos los resultados).
- El CER en mandarín del conjunto held-out es alto (8,49 %), lo que sugiere degradación en voces o dominios no vistos; el rendimiento en Public-400 (1,64 %) puede no ser representativo de condiciones reales.
- El UTMOS22 de 3,57 es una métrica relativa; no se ofrece comparación absoluta con otros sistemas.
- Modelo acústico, no un LLM: no soporta razonamiento, tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- Idiomas limitados a zh y en; no hay soporte de otros idiomas ni de variantes dialectales más allá del mandarín.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Kokoro-82M-v1.1-zh tiene su propia licencia que debe verificarse; la model card no detalla obligaciones de atribución adicionales.
- El runtime nativo en Rust es específico del autor y no está estandarizado; la integración requiere usar su CLI o C ABI, lo que limita la portabilidad frente a ONNX.
- No se documentan sesgos de voz, cobertura de hablantes ni comportamiento en texto con ruido o errores ortográficos.
- El repositorio tiene 76 descargas y 1 like, lo que indica adopción muy baja y escasa validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/greenerdalii/paradee-zh-8m-bilingual
- Demo en vivo (Hugging Face Space): https://huggingface.co/spaces/greenerdalii/paradee-zh-demo
- Repositorio GitHub: https://github.com/green-dalii/paradee-zh
- README completo en chino: https://github.com/green-dalii/paradee-zh/blob/main/README.zh-CN.md
- Licencia: https://github.com/green-dalii/paradee-zh/blob/main/LICENSE
- CI: https://github.com/green-dalii/paradee-zh/actions/workflows/ci.yml
- Modelo base Kokoro-82M-v1.1-zh: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Arquitectura Paradee: https://github.com/sahilmahendrakar/paradee
- Paper referenciado (arXiv:2610.06817): https://arxiv.org/abs/2610.06817
