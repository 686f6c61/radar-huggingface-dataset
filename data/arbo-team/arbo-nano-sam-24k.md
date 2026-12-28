# arbo-team/arbo-nano-sam-24k

## Resumen

Arbo Nano (variante Sam) es una familia de modelos de síntesis de voz (text-to-speech) en bucle abierto, mono a 24 kHz, desarrollada por el equipo ARBO-TEAM. Está diseñada para generar voz en indonesio (id) y en conversaciones con cambio de código indonesio-inglés (ID-EN), con un tamaño extremadamente reducido: la variante int8 de 2,24 M de parámetros pesa 2,71 MB en formato ONNX y 2,42 MB en formato propietario `.pdn` (br11).

Su relevancia radica en su ligereza y en la pila de ejecución libre de GPL que lo acompaña (`arbo-g2p` para conversión grafema-fonema y `arbo_wasm` como runtime), lo que permite ejecutar TTS en navegador mediante WebAssembly sin depender de `espeak-ng` ni de componentes bajo GPL-3.0. La arquitectura deriva de Paradee-8M v1.1 (Apache-2.0), el audio de entrenamiento se sintetizó con `Ekam/Libra-TTS` (Apache-2.0) y el modelo se distribuye bajo licencia Apache-2.0, por lo que es apto para uso comercial.

Las cifras publicadas en la model card indican una velocidad de 41,0x a 49,3x tiempo real en CPU de un solo hilo, con una tasa de error de palabras (WER) medida por Whisper `large-v3-turbo` del 4,12 % al 4,77 % sobre el conjunto de evaluación ARBO-TTS-Bench-ID (120 enunciados). El repositorio de Hugging Face figura con tamaño de 0,0 GB y sin descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS derivada de Paradee-8M v1.1 (Apache-2.0); formato de salida 24 kHz mono |
| Parametros totales | 2,24 M (`arbo_nano_sam_int8`); 7,33 M (`arbo_nano_sam_plus_int8`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo TTS, sin ventana de contexto de texto) |
| Tipos de cuantizacion | int8 (en ONNX y en `.pdn` br11) |
| Idiomas soportados | Indonesio (id) e inglés (en); admite cambio de codigo ID-EN |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (2,71 MB en Sam int8; 8,09 MB en Sam Plus int8) y `.pdn` br11 (2,42 MB y 7,35 MB) |

## Arquitectura y entrenamiento

La arquitectura es una red TTS de muy pocos parámetros derivada de Paradee-8M v1.1, con variantes de 2,24 M y 7,33 M de parámetros cuantizadas a int8. La salida es audio mono a 24 kHz. Los pesos se distribuyen en ONNX para inferencia en CPU/GPU y en un formato propio `.pdn` (br11) orientado a carga compacta en el runtime `arbo_wasm`, que permite ejecutar el modelo en navegador vía WebAssembly. El frontend de texto a fonemas es `arbo-g2p`, implementado sin `espeak-ng` ni componentes GPL-3.0.

Los datos de entrenamiento no se detallan en la información disponible en cuanto a número de tokens, horas de audio o composición del dataset. Sí se indica que el audio del modelo maestro (teacher) se sintetizó con `Ekam/Libra-TTS` (Apache-2.0) con la voz `sam`, estilo `documentary` y `lang="id"`, lo que apunta a un esquema de destilación desde un modelo TTS de mayor tamaño. No se menciona el uso de RLHF, DPO ni técnicas de refinamiento por preferencias humanas.

## Capacidades

- Generación de voz (text-to-speech) en indonesio a 24 kHz mono.
- Manejo de cambio de código indonesio-inglés (ID-EN) dentro de una misma utterance.
- Conversión grafema-fonema mediante `arbo-g2p`, sin dependencia de `espeak-ng`.
- Ejecución en navegador mediante el runtime `arbo_wasm` (WebAssembly), con demo pública.
- Inferencia en ONNX (CPU) y en formato `.pdn` br11 para el runtime WASM.
- Velocidad de 41,0x tiempo real (Sam Plus, 7,33 M) y 49,3x tiempo real (Sam, 2,24 M) en CPU de 1 hilo.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Síntesis de voz en el navegador sin servidor: el par `arbo_wasm` + modelo `.pdn` de menos de 3 MB permite generar audio 24 kHz completamente en cliente mediante WebAssembly, útil para aplicaciones web con requisitos de privacidad o sin backend de TTS.
- Atención al cliente en indonesio con mezcla de inglés: el soporte ID-EN permite leer respuestas que combinan terminología técnica en inglés dentro de frases en indonesio, algo habitual en soporte técnico y comercio electrónico en Indonesia.
- Lectura de contenidos en aplicaciones móviles o embebidas: con 2,24 M de parámetros y más de 40x tiempo real en una sola CPU, cabe en dispositivos con recursos limitados para leer noticias, notificaciones o artículos.
- Accesibilidad y lectura de pantalla en indonesio: el reducido tamaño y la licencia Apache-2.0 facilitan integrarlo en lectores de pantalla o extensiones de accesibilidad sin coste de licencia.
- Sistemas de megafonía o IVR de bajo coste: la velocidad en CPU permite desplegar TTS en hardware modesto (un solo núcleo) para mensajes pregrabados dinámicamente o respuestas de centralita.
- Integración en pipelines de generación de audio para prototipado: el formato ONNX permite ejecutar el modelo con ONNX Runtime en scripts de batch para generar locuciones de prueba en indonesio.
- Pruebas de concepto de TTS en entornos sin permisos GPL: la pila `arbo-g2p` + `arbo_wasm` está bajo MIT y evita la obligación de distribuir código GPL-3.0 que impondría `espeak-ng`.

## Benchmarks y rendimiento

Datos publicados en la model card sobre `ARBO-TTS-Bench-ID` (120 enunciados, evaluación con Whisper `large-v3-turbo`):

| Modelo | ONNX | `.pdn` (br11) | CPU 1 hilo | UTMOS | WER | CER | DSP |
|---|---:|---:|---:|---:|---:|---:|---:|
| `arbo_nano_sam_plus_int8` (7,33 M) | 8,09 MB | 7,35 MB | 41,0x RT | 2,841 | 4,12 % | 0,76 % | 100,0 % |
| `arbo_nano_sam_int8` (2,24 M) | 2,71 MB | 2,42 MB | 49,3x RT | 2,142 | 4,77 % | 0,87 % | 100,0 % |

No se han publicado en la información disponible resultados de benchmarks comparativos frente a modelos similares (MMLU, HumanEval u otros no aplican a un modelo TTS). Tampoco hay datos de la variante "Arbo Nano Tiny" (menos de 1 MB en br11), marcada como "Coming Soon".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, la variante Sam int8 (2,71 MB en ONNX) y Sam Plus int8 (8,09 MB en ONNX) requieren una huella de memoria mínima, del orden de decenas de MB incluyendo runtime.
- GPU recomendadas: no se especifican; el modelo está orientado a inferencia en CPU de un solo hilo (41,0x–49,3x tiempo real) y a ejecución en navegador mediante WebAssembly.
- Cabe en GPU de consumo: sí, cualquier GPU con soporte de ONNX Runtime; también en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (formato ONNX), runtime `arbo_wasm` en navegador (formato `.pdn` br11) y la demo web oficial en GitHub Pages. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y velocidad: 41,0x tiempo real (Sam Plus) y 49,3x tiempo real (Sam) en CPU de 1 hilo. DSP al 100,0 % en ambos casos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arbo_nano_sam_plus_int8` | 7,33 M | No aplica (TTS) | UTMOS 2,841; WER 4,12 %; CER 0,76 %; 41,0x RT | Apache-2.0 | ONNX 8,09 MB / `.pdn` 7,35 MB |
| `arbo_nano_sam_int8` | 2,24 M | No aplica (TTS) | UTMOS 2,142; WER 4,77 %; CER 0,87 %; 49,3x RT | Apache-2.0 | ONNX 2,71 MB / `.pdn` 2,42 MB |
| Paradee-8M v1.1 | 8 M (referencia del que deriva) | No aplica (TTS) | No disponible en la información | Apache-2.0 | No disponible en la información |
| Ekam/Libra-TTS (teacher) | No disponible | No aplica (TTS) | No disponible en la información | Apache-2.0 | No disponible en la información |

No se han proporcionado datos de benchmarks ni especificaciones de otros modelos TTS en indonesio para establecer una comparación externa más amplia.

## Limitaciones y advertencias

- Solo cubre indonesio e inglés; no se documenta soporte de otros idiomas.
- El modelo es de síntesis de voz y no tiene ventana de contexto de texto ni capacidades de razonamiento, tool calling o agentes.
- La calidad perceptual medida por UTMOS es baja en términos absolutos (2,142 en Sam int8 y 2,841 en Sam Plus int8), propia de un modelo "nano", por lo que puede no ser adecuada para producción de audio de alta fidelidad.
- Los benchmarks se basan en transcripción automática con Whisper `large-v3-turbo`, que introduce su propio error de medida; los WER y CER deben interpretarse como aproximaciones.
- El repositorio figura con tamaño de 0,0 GB y sin descargas ni valoraciones en el momento de la consulta; conviene verificar que los pesos estén realmente disponibles antes de integrar.
- Los datos de entrenamiento no están detallados; no se puede evaluar la composición del dataset ni posibles sesgos de la voz `sam`.
- La variante "Arbo Nano Tiny" está marcada como "Coming Soon" y no tiene métricas publicadas.
- Aunque la licencia del modelo es Apache-2.0 y la pila `arbo-g2p` / `arbo_wasm` es MIT, el autor remite a `MODEL_CARD.md` para directrices de uso responsable y benchmarks completos, no incluidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbo-team/arbo-nano-sam-24k
- Repositorio GitHub: https://github.com/ARBO-TEAM/arboTTS
- Demo en navegador: https://arbo-team.github.io/arbotts-demo/
- Model card del autor: `MODEL_CARD.md` (referenciado en el README del repositorio)
