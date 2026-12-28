# kevinzhow/mili-tts

## Resumen

mili-tts es un sistema de síntesis de voz (text-to-speech) en mandarín desarrollado por kevinzhow, distribuido como pesos GGUF preentrenados que se ejecutan sobre `chibi-core`, un runtime en Rust puro con soporte para nativo, Flutter y WebAssembly en navegador. El repositorio incluye dos componentes: `mili-tts-zh`, un sintetizador acústico con vocoder a 24 kHz de 4,54 millones de parámetros, y `mili-yomi-zh`, un desambiguador neuronal de polifonía y predictor de pausas prosódicas de 2,69 millones de parámetros.

Su relevancia radica en la eficiencia: el modelo acústico completo ocupa entre 2,96 MiB (cuantización Q4_1) y 8,81 MiB (FP16), lo que permite inferencia en CPU de un solo núcleo a aproximadamente 29 veces el tiempo real, o dentro del navegador mediante WASM con `relaxed-simd`. Los resultados publicados en Seed-TTS-eval `test-zh` alcanzan un 1,22-1,24 % de tasa de error de caracteres (CER), con un 0,31-0,32 % de PER sin tonos, lo que sitúa a un modelo de menos de 5 millones de parámetros en cifras competitivas para síntesis en mandarín.

El proyecto está orientado a despliegues ligeros: aplicaciones móviles, extensiones de navegador, lectura en voz alta integrada y sistemas embebidos donde no es viable cargar un modelo de TTS de cientos de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal acústica + vocoder (detalles internos no disponibles); runtime `chibi-core` en Rust puro |
| Parametros totales | 4.536.715 (modelo acústico `mili-tts-zh`); 2,69 M adicionales para `mili-yomi-zh` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de TTS, no de lenguaje) |
| Tipos de cuantizacion | Q8_0, Q4_1, F16 (formato GGUF) |
| Idiomas soportados | Chino mandarín (zh) |
| Licencia | Código y `mili-yomi-zh`: Apache-2.0; pesos de voz `tsukuyomi-*.gguf`: Tsukuyomi-chan Corpus Terms (sección ③) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El sistema se divide en dos etapas. La primera, `mili-yomi-zh`, es un modelo de 6 capas y 2,69 millones de parámetros que realiza desambiguación de polifonía (selección de la pronunciación correcta de caracteres chinos con múltiples lecturas) y predicción de pausas prosódicas etiquetadas como `#1` y `#2`. La segunda, `mili-tts-zh`, es un modelo acústico con vocoder integrado que genera audio a 24 kHz a partir de la representación textual y prosódica.

Los pesos se ejecutan sobre `chibi-core` (proyecto `simulacra-inc/chibi-tts`, Apache-2.0) sin modificaciones, lo que permite el mismo binario en CPU nativa, móvil, Flutter y WebAssembly. El repositorio ofrece tres cuantizaciones del modelo acústico (Q8_0, Q4_1, F16) y dos del desambiguador (Q8_0, Q4_1); en `mili-yomi-zh` Q4_1 se combina un encoder en Q4_1 con una cabeza dispersa en Q8_0.

Los datos de entrenamiento no se detallan en la información disponible. La model card cita como fuentes de referencia para el benchmark de polifonía y los léxicos: `kakaobrain/g2pM` CPP (Apache-2.0), `google-bert/bert-base-chinese` (Apache-2.0), `mozillazg/pinyin-data` (MIT) y `AISHELL-3` (Apache-2.0). Los pesos de voz `tsukuyomi-*.gguf` emplean datos de voz del Tsukuyomi-chan Corpus (CV. Rei Yumesaki). No se indica si hubo entrenamiento con RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Síntesis de voz en chino mandarín a 24 kHz con el modelo acústico `mili-tts-zh`.
- Desambiguación de polifonía (polyphone disambiguation) para caracteres chinos con múltiples lecturas, mediante `mili-yomi-zh`.
- Predicción de pausas prosódicas con dos niveles (`#1` y `#2`).
- Ejecución en CPU nativa de un solo núcleo, en móvil, en Flutter y en navegador mediante WebAssembly con `relaxed-simd`.
- Tres niveles de cuantización que permiten intercambiar tamaño y calidad (Q4_1 para WASM, Q8_0 para CPU nativa, F16 como referencia sin pérdida).
- Verificación de integridad de los pesos mediante `checksums.sha256`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni otras modalidades.

## Casos de uso

- Lectura en voz alta en navegador: el archivo Q4_1 del modelo acústico ocupa 2,96 MiB y está pensado para WASM con `relaxed-simd`, de modo que puede integrarse en una web para leer artículos o avisos sin enviar texto a un servidor externo.
- Aplicaciones móviles de accesibilidad: el Q8_0 (4,82 MiB) se ejecuta en CPU de un solo núcleo a unas 29 veces el tiempo real, lo que permite lectura de pantalla o descripción de contenidos en dispositivos sin GPU dedicada.
- Sistemas de navegación o avisos en vehículo: la latencia baja del desambiguador `mili-yomi-zh` (3,85 ms por frase en un núcleo) y su tamaño de 2,87 MiB lo hacen apto para generar indicaciones habladas en tiempo real con vocabulario limitado.
- Aprendizaje de chino mandarín: la desambiguación de polifonía explícita permite generar pronunciaciones correctas para textos con caracteres de lectura ambigua, útil en ejercicios de vocabulario o lectura guiada.
- Integración en pipelines de CI/CD para generación de audio de documentación técnica: el reducido tamaño de los GGUF permite versionar los pesos en el repositorio y reproducir audios de forma determinista en entornos de integración continua sin aceleradores.
- Prototipado de asistentes de voz en local: al ejecutarse en Rust puro sin dependencias de Python, el runtime `chibi-core` puede enlazarse en un binario de escritorio o en un servicio ligero para pruebas de concepto de asistentes conversacionales en mandarín.
- Edición de audio y doblaje asistido: los modelos acústicos pueden usarse para borradores de locución en mandarín antes de recurrir a un estudio profesional, gracias a su tamaño reducido y velocidad de generación en CPU.

## Benchmarks y rendimiento

| Metrica | Q8_0 | Q4_1 |
|---|---|---|
| Seed-TTS-eval `test-zh` CER | 1,24 % | 1,22 % |
| Seed-TTS-eval `test-zh` PER sin tonos | 0,31 % | 0,32 % |
| Seed-TTS-eval `hardcase` | 5,95 % | 5,76 % |
| Similitud ECAPA frente a Q8_0 | referencia | 0,9996 |
| Velocidad de inferencia (modelo acústico) | ~29× tiempo real, 1 núcleo | no disponible |
| `mili-yomi-zh` precisión CPP `test.sent` (10.254 frases) | 98,53 % | 98,53 % |
| `mili-yomi-zh` coincidencia Py-vs-Rust | 99,99 % | no disponible |
| `mili-yomi-zh` latencia | 3,85 ms, 1 núcleo | no disponible |
| `mili-yomi-zh` F1 para pausa `#1` | 0,9307 | no disponible |

No se publican resultados en MMLU, HumanEval, GSM8K ni benchmarks de modelo de lenguaje, ya que no es un modelo de texto.

## Requisitos de hardware

- VRAM estimada: al ejecutarse en CPU, no requiere VRAM; el tamaño en memoria de los pesos va de 1,88 MiB (`mili-yomi-zh` Q4_1) a 8,81 MiB (`mili-tts-zh` F16).
- GPU recomendadas: no se especifican; el diseño está orientado a CPU nativa y WebAssembly. Cualquier GPU moderna puede alojar los pesos por su reducido tamaño, pero no se documenta soporte o aceleración GPU.
- Cabe en GPU de consumo e incluso en entornos sin GPU; la advertencia relevante es la memoria de trabajo durante la síntesis, no el modelo en sí.
- Opciones de despliegue: runtime `chibi-core` en Rust puro (nativo), Flutter y navegador vía WebAssembly con `relaxed-simd`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 29 veces el tiempo real por núcleo para el modelo acústico Q8_0; 3,85 ms por frase en un núcleo para `mili-yomi-zh` Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mili-tts | 4,54 M + 2,69 M | GGUF | zh | Apache-2.0 / Tsukuyomi-chan Terms | Hugging Face y GitHub |
| Alternativas de TTS en mandarín de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables con parámetros verificables en la misma categoría (TTS ligero en mandarín con cuantización GGUF y despliegue WASM). La comparación cuantitativa con sistemas como CosyVoice, ChatTTS u otros TTS neuronales no puede realizarse sin datos publicados en esta ficha.

## Limitaciones y advertencias

- El modelo solo cubre chino mandarín; no hay soporte declarado para otros idiomas.
- La voz de los pesos `tsukuyomi-*.gguf` está vinculada a términos específicos del Tsukuyomi-chan Corpus (sección ③): se prohíbe usar el audio sintetizado para criticar o atacar a personas, para posicionarse a favor o en contra de ideologías, religiones o posturas políticas, para publicar contenido fuertemente estimulante sin zonificación, o para redistribuir el audio sintetizado como material reutilizable por terceros (incluye empaquetado y venta como packs de voz o entrenamiento de nuevos sistemas TTS).
- Cualquier derivado redistribuido de los pesos de voz debe heredar las mismas condiciones.
- El uso comercial está permitido sin contacto previo; el crédito en el audio sintetizado es opcional (por ejemplo `mili-tts:つくよみちゃん`), aunque se recomienda mantenerlo.
- El modelo es un TTS, no un modelo de lenguaje: no dispone de contexto conversacional, razonamiento ni capacidad de seguir instrucciones complejas.
- Riesgo de alucinación o pronunciación incorrecta en textos con caracteres raros, extranjerismos o neologismos fuera del vocabulario cubierto; el propio benchmark `hardcase` muestra un CER del 5,76-5,95 %, notablemente superior al del conjunto `test-zh`.
- El autor no documenta sesgos específicos, composición detallada del dataset de entrenamiento ni curvas de evaluación subjetiva (MOS).
- No se documenta soporte de GPU ni optimizaciones específicas más allá de WASM con `relaxed-simd` y ejecución en CPU.
- Los repositorios de código y pesos son recientes (creado el 2026-12-28) y no muestran descargas ni likes en el momento de la consulta, por lo que la madurez del ecosistema y la comunidad de usuarios aún no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/kevinzhow/mili-tts
- Repositorio del proyecto: https://github.com/kevinzhow/mili-tts
- Runtime `chibi-core`: https://github.com/simulacra-inc/chibi-tts
- Términos del Tsukuyomi-chan Corpus: https://tyc.rei-yumesaki.net/material/corpus/
- Licencia de personaje Tsukuyomi-chan (condiciones de uso): https://tyc.rei-yumesaki.net/about/terms/#condition3
