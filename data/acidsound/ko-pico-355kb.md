# acidsound/ko-pico-355kb

## Resumen

ko-pico-355kb es un modelo de síntesis de voz (TTS) en coreano de peso ultraligero desarrollado por el usuario acidsound. Combina un frontend neuronal cuantizado a INT8 de unos 248 000 parámetros (DurationStudent con H=32 y AcousticStudent con H=64) con un vocoder DSP universal Harmonic-plus-Noise de 47 234 parámetros en float16, todo empaquetado en un único fichero WebAssembly con instrucciones SIMD128 sin importaciones externas de unos 342 KB comprimido con Brotli-q11.

El modelo está orientado a la generación de voz en coreano a 24 kHz en entornos con recursos muy limitados, como navegadores web, dispositivos embebidos o aplicaciones de borde. La versión v2 introduce mejoras en la cobertura fonética (53/53 fonemas coreanos, incluidos ㅒ y ㅞ), silencios finales digitales uniformes de unos 115 ms y un flujo de trabajo `add-voice` que permite añadir cualquier voz coreana nueva con 10-15 minutos de audio sin reentrenar el vocoder.

Es relevante ahora porque demuestra que es posible un TTS neuronal completo en menos de 350 KB desplegable directamente en un navegador con WASM SIMD, con un TTFA p95 de 22,8 ms y un RTF p95 de 0,0074 (unas 135 veces más rápido que tiempo real) en Node.js monohilo, lo que abre la puerta a aplicaciones de accesibilidad y asistentes locales sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontend neuronal tipo student (DurationStudent y AcousticStudent) combinado con vocoder DSP Harmonic-plus-Noise universal; empaquetado como WASM SIMD128 |
| Parametros totales | ~248 000 en el frontend INT8 + 47 234 en el vocoder FP16 (total aproximado 295 234 parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (frontend, ficheros `dur_v4_q8.npz` y `ac_v4_ctrl_q8.npz`), FP16 (vocoder `dsp_decoder_v2_fp16.npz`), paquetes WASM comprimidos con Brotli-q11 |
| Idiomas soportados | Coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | WASM SIMD128 (`.wasm` y `.wasm.br`), NPZ (frontend y vocoder), checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo separa la generación en dos etapas. Primero, un frontend neuronal ligeramente cuantizado a INT8 compuesto por DurationStudent (dimensión oculta H=32) y AcousticStudent (H=64), entrenados mediante destilación de un modelo profesor de 1,23 millones de parámetros (`acidsound/korean-tts-nano-1m`). Después, un vocoder DSP determinista Harmonic-plus-Noise v2 de 47 234 parámetros en float16 que es universal para múltiples hablantes y cubre un rango de 96-249 Hz, con un suelo de silencio de -120 dB. El conjunto completo se compila a un único WASM SIMD128 sin importaciones.

El entrenamiento de la v2 se realizó por destilación en dos fases: adaptación rápida del profesor (600 pasos), síntesis de 3 600 objetivos mel de 100 bandas sin desfase y con finales de frase coreanos equilibrados (-다, 반말, ?, !, -요), y destilación de los estudiantes (3 000 pasos más 400 pasos de CTC fonético con el vocoder DSP congelado). El flujo `add-voice` permite añadir un nuevo hablante en aproximadamente 142,6 segundos en una sola GPU a partir de 300 enunciados (14,4 minutos de audio), obteniendo una similitud WavLM de 0,9476 frente al centroide del hablante objetivo.

## Capacidades

- Generación de voz en coreano a 24 kHz a partir de texto, con 53 de 53 fonemas coreanos cubiertos, incluidos ㅒ y ㅞ.
- Soporte de múltiples voces incluidas de fábrica: Voice A (femenina, 211 Hz) y Voice B (masculina, 138 Hz), ambas en el bundle.
- Adición de nuevas voces coreanas mediante `add_voice_pico.py` sin reentrenar el vocoder.
- Finales de frase coreanos equilibrados (-다, 반말, interrogación, exclamación, -요) y silencio digital final garantizado de unos 115 ms.
- Inferencia en WebAssembly SIMD128 sin importaciones, compatible con navegadores y Node.js.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; se trata de un modelo puramente TTS.

## Casos de uso

- Síntesis de voz en aplicaciones web: el WASM de 342 KB (Brotli-q11) se carga directamente en el navegador sin servidor, lo que permite lectores de artículos o interfaces de accesibilidad en coreano con TTFA p95 de 22,8 ms.
- Asistentes locales en dispositivos de borde: al requerir menos de 1 MB en memoria y ser 135 veces más rápido que tiempo real en Node.js, encaja en Raspberry Pi o dispositivos IoT para avisos hablados en coreano.
- Audiolibros y locución de contenidos en coreano: se pueden alternar Voice A y Voice B para diálogos, y generar lotes de audio con un RTF de 0,0074 en CPU monohilo.
- Sistemas de megafonía o anuncios automatizados: el modelo garantiza un silencio digital final de 115 ms y finales de frase equilibrados, lo que resulta adecuado para concatenar mensajes sin artefactos.
- Prototipado de productos de voz en navegador: el demo incluido (`demo/index.html`) con selector de dos voces permite validar experiencias de usuario antes de montar infraestructura de servidor.
- Personalización de marca o personaje: con `add_voice_pico.py` se puede generar una voz propia a partir de 10-15 minutos de audio limpio en pocos minutos en una sola GPU, sin reentrenar el vocoder.
- Aplicaciones educativas de pronunciación coreana: la cobertura completa de fonemas, incluidos ㅒ y ㅞ, permite generar ejemplos auditivos de pares mínimos con precisión fonética medida (aciertos de 77,8 % en ㅒ y 70,0 % en ㅞ en Voice A).

## Benchmarks y rendimiento

| Modelo / Voz | Brotli-q11 | Fixed-22 PER | Fixed-22 kocer | Fixed-22 KOMOS | tail_sil | ㅒ Acc | ㅞ Acc | Audit-133 PER | "노르웨이산" | "돈이죠." |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| v1 Original | 341,0 KB | 9,58 % | 5,05 % | 2,302 | ~916→82 ms | 0,0 % | 0,0 % | 16,85 % | — | 42,9 % CER |
| v1.5 Patched | 340,9 KB | 5,46 % | 3,87 % | 2,385 | 82,4 ms | 61,1 % | 40,0 % | 8,91 % | 0,0 % CER | 0,0 % CER |
| v2 Voice A (211 Hz, por defecto) | 342,8 KB | 4,09 % | 3,17 % | 3,229 | 97,5±6,7 ms | 77,8 % | 70,0 % | 5,06 % | 0,0 % PER / 4,133 | 0,0 % CER |
| v2 Voice B (138 Hz) | 342,1 KB | 3,97 % | 3,70 % | 2,657 | 95,0±4,5 ms | 72,2 % | 40,0 % | 5,00 % | 0,0 % CER / 2,989 | 6,7 % PER |
| `add-voice` (14,4 min sin entrenar) | 342,2 KB | 4,54 % | 3,50 % | 2,695 | 97,0 ms | WavLM 0,9476 | — | — | 0,0 % PER / 3,244 | 0,0 % CER |

Velocidad en Node.js con WASM SIMD128 en un hilo: TTFA p95 = 22,8 ms y RTF p95 = 0,0074 (aproximadamente 135 veces más rápido que tiempo real).

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle WASM ocupa 413 348 bytes sin comprimir y 342 KB en Brotli-q11; el consumo de memoria es inferior a 1 MB, por lo que no se requiere GPU.
- GPU recomendadas: ninguna; la inferencia se ejecuta en CPU. Para el flujo `add-voice` se usó una única GPU y tardó 142,6 s en total (preparación 25,9 s, profesor 22,6 s, síntesis 17,3 s, estudiante/CTC/WASM 76,8 s), pero no se especifica el modelo de GPU.
- Compatibilidad en GPU de consumo: no aplica para inferencia; el despliegue es en CPU o navegador mediante WASM SIMD128. Se requiere un entorno que soporte WASM con SIMD128 (navegadores modernos y Node.js reciente).
- Opciones de despliegue: WASM SIMD128 en navegador (demo incluido) o en Node.js; los checkpoints y ficheros NPZ permiten también ejecución con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no son aplicables a un TTS WASM.
- Latencia y throughput: TTFA p95 de 22,8 ms y RTF p95 de 0,0074 en Node.js monohilo; el tiempo de proceso completo de `add-voice` es de 142,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ko-pico-355kb (este) | ~295 234 totales (INT8 + FP16) | no disponible | TTFA p95 22,8 ms, RTF 0,0074; PER 4,09 % en Voice A | no disponible | Hugging Face (acidsound/ko-pico-355kb) |
| acidsound/korean-tts-nano-1m | 1,23 M (profesor) | no disponible | Usado como profesor en destilación; no se publican sus métricas en esta información | no disponible | Hugging Face (como checkpoint profesor referenciado) |
| Otros TTS neuronales ligeros (p. ej. Piper, VITS pequeños) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de Piper, VITS u otros TTS coreanos ligeros en la información proporcionada para una comparación directa.

## Limitaciones y advertencias

- Solo soporta coreano (ko); no hay capacidades multilingües.
- La licencia no está indicada en la información disponible; no se puede confirmar si permite uso comercial.
- El modelo está diseñado para TTS puro: no tiene tool calling, agentes, visión ni otras capacidades multimodales.
- La cobertura fonética es alta (53/53) pero la precisión en fonemas raros como ㅒ (77,8 % en Voice A) y ㅞ (70,0 % en Voice A, 40,0 % en Voice B) no es perfecta y puede producir errores en palabras poco frecuentes.
- Se observa una tasa de error del 6,7 % PER en la frase "돈이죠." con Voice B, lo que indica que algunas construcciones concretas siguen siendo problemáticas en el hablante masculino.
- El vocoder DSP es determinista y universal, pero depende de la calidad del audio de entrada para `add-voice`; se requieren 10-15 minutos de audio limpio y una similitud WavLM de 0,9476 puede variar según la fuente.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) por ser un modelo TTS; los datos disponibles son métricas específicas de TTS (PER, CER, KOMOS, WavLM).
- Riesgo de artefactos en sílabas raras o frases muy largas fuera de la distribución de entrenamiento; se recomienda auditar muestras antes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/acidsound/ko-pico-355kb
- Repositorio del modelo profesor referenciado: acidsound/korean-tts-nano-1m (disponible en Hugging Face bajo el mismo autor)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
