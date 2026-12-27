# Eggchad/xajja-tts

## Resumen

Xajja TTS (สัจจะ TTS) es un modelo de síntesis de voz (text-to-speech) para tailandés desarrollado por el usuario Eggchad, publicado en Hugging Face en diciembre de 2026. Su rasgo diferencial es el tamaño extremadamente reducido: el paquete completo, incluyendo el modelo, el diccionario de pronunciación y los binarios WebAssembly, ocupa aproximadamente 0,87 MB, lo que permite ejecutarlo íntegramente en el navegador (Chrome en PC) o en Node.js sin GPU y sin enviar datos a servidores externos.

El modelo genera una única voz masculina a 24 kHz en mono y está entrenado sobre 5.716 clips (4,5 horas) de voz sintética generada con VoxCPM2 de OpenBMB, no con grabaciones de personas reales. La arquitectura y el método de entrenamiento derivan de TinyVoca-Vi, adaptado al tailandés (tonos y fonética) y comprimido mediante cuantización mixta: las partes de control de prosodia a 8 bits y las de generación de onda a 4 bits. Se trata de la versión 0.1, con métricas de calidad subjetiva aún sin medir y sin pruebas de escucha sistemáticas.

Es relevante para desarrolladores que necesiten TTS tailandés offline con huella mínima (web, edge, embedded) y para investigación sobre modelos de voz ultracompactos basados en WebAssembly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal inspirada en TinyVoca-Vi (derivada de tiny-voca), adaptada al tailandés; inferencia vía WebAssembly (Rust/JavaScript) |
| Parametros totales | 750.633 (voice.bin); el motor completo incluye diccionario de 59.345 palabras y binarios WASM |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; entrada por frase/texto sin ventana de contexto definida) |
| Tipos de cuantizacion | Cuantización mixta: 8 bits en control de ritmo/tono, 4 bits en generación de onda |
| Idiomas soportados | Tailandés (th); algunos préstamos en inglés mediante reglas |
| Licencia | other (Apache-2.0 AND CC-BY-SA-4.0; enlace a LICENSE) |
| Formato de pesos | voice.bin (502.362 bytes), words/words.bin (255.885 bytes), WASM gzip: tinyfront.wasm.gz (59.078 bytes) y engine.wasm.gz (20.968 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la línea de TinyVoca, un TTS compacto cuyo diseño se ha portado y adaptado al tailandés (tonos, sistema vocálico y reglas de lectura). El pipeline de inferencia combina dos binarios WebAssembly: `tinyfront.wasm` (normalización y preparación de texto, con un diccionario externo de 59.345 palabras) y `engine.wasm` (generación de la señal acústica a 24 kHz). El peso del modelo se almacena en `voice.bin`, de 750.633 parámetros.

El entrenamiento se realizó en tres fases descritas por el autor: (1) se definió la voz mediante un prompt descriptivo a VoxCPM2 ("A Thai man in his thirties, clear professional announcer voice, steady pace"), sin uso de voz de referencia de personas reales; (2) se generaron 5.716 clips (4,5 horas) con VoxCPM2 a partir de textos de Mozilla Common Voice (solo texto), legislación tailandesa y frases generadas por IA, filtrando clips problemáticos con Qwen3-ASR; (3) se entrenó el modelo con la estructura de TinyVoca-Vi y se comprimió a 8/4 bits. No se emplearon técnicas de RLHF ni DPO propias. El autor advierte que la voz es sintética y que los datos de entrenamiento de VoxCPM2 no están divulgados. El material de entrenamiento (textos y clips) no se publica.

## Capacidades

- Generación de voz tailandesa en voz masculina única, con control de velocidad (rango 0,25 a 4).
- Lectura de texto en tailandés: frases, preguntas, letras, palabras cortas, nombres de personas, números, fechas, horas y cantidades.
- Lectura de palabras en inglés incorporadas en contextos tailandeses (con limitaciones en nombres extranjeros).
- Inferencia local en navegador (Chrome en PC) y en Node.js ≥ 18 sin GPU.
- Ejecución completamente offline sin envío del texto a servicios externos.
- Diccionario de pronunciación integrado (59.345 palabras) y detección de fragmentos no legibles (avisa de lo que omite).
- Generación de archivos WAV etiquetados con la cadena "Synthetic speech, made by a computer" (eliminable).
- No soporta clonación de voz, múltiples voces, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Lectura de avisos breves en aplicaciones web: integración directa en front-end vía WebAssembly (~0,87 MB descargables) para leer notificaciones, confirmaciones o instrucciones en tailandés sin depender de red ni APIs externas.
- Accesibilidad en páginas y apps locales: lectura en voz alta de menús, formularios y mensajes de estado para usuarios con discapacidad visual, con funcionamiento offline y latencia de 0,10-0,12 s desde pulsación hasta sonido (medido en Chrome/PC).
- Sistemas embebidos y edge: por su tamaño (750 k parámetros y binarios WASM de 21 a 59 kB), puede empotrarse en dispositivos con CPU limitado para avisos hablados en tailandés.
- Generación offline de locuciones de interfaz: producción por lotes con Node.js (`example/speak.mjs`) para crear prompts de voz de menús, botones o anuncios locales sin conexión.
- Prototipos de asistentes de voz tailandeses: el modelo actúa como capa de salida TTS en cadenas de ASR + LLM + TTS, aportando una pieza de voz compacta para demos y validación de producto.
- Investigación sobre TTS ultracompacto: base reproducible para experimentos de cuantización (8/4 bits), WebAssembly y adaptación tonal, con ejemplos y métricas publicadas por el autor.
- Contenido educativo y tutoriales en tailandés: lectura de frases modelo o vocabulario (se han publicado muestras de letras, palabras cortas y números) en plataformas web de aprendizaje de idiomas.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Tasa de error de transcripción (Qwen3-ASR, 160 frases) | 2,06 % (156 de 7.563 caracteres) | Medido con el mismo ASR empleado para filtrar el entrenamiento; puede estar sesgado al alza en calidad; sin números ni letras inglesas; medido sobre ONNX antes de la conversión final |
| Palabras inglesas fuera del diccionario | 18/40 (primer conjunto) y 12/45 (segundo); 15/45 tras corrección | Referencias de pronunciación sin revisión por nativos |
| Palabras tailandesas fuera del diccionario | 79,9 % | 8.314 palabras; el propio diccionario contiene errores |
| Frases rechazadas por el sistema (FLEURS tailandés) | 24 de 1.906 | Solo conteo de rechazos, sin escucha |
| Memoria en WebAssembly | 10,6-12,7 MB para generar; 3,7 MB para lectura de texto | Medido en un único PC |
| Velocidad de síntesis | 0,0031 s por cada segundo de audio (160 frases, CPU 1 hilo Intel i5-13500) | Programa local, de inicio a escritura de archivo |
| Latencia percibida | 0,10-0,12 s (5 intentos, página ya abierta); 0,22 s desde carga de página (9 intentos) | Chrome en PC, sin contar descarga |
| Naturalidad y precisión tonal | TO MEASURE (sin evaluar) | Pendiente de pruebas formales |

No se han publicado resultados de benchmarks estándar (MOS, MMLU, WER comparativo con otros sistemas) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 0 MB (ejecución en CPU; el modelo no requiere GPU).
- Memoria en tiempo de ejecución: aproximadamente 10,6-12,7 MB para la generación y 3,7 MB para la lectura de texto en WebAssembly (medido en un PC; no probado en otros entornos).
- Riesgo en GPUs de consumo: ninguno; diseñado para ejecutarse en CPU de consumo (medido en Intel i5-13500, 1 hilo, 0,0031 s por segundo de audio) y en navegadores de escritorio.
- Despliegue: carpeta local con `voices.bin`, `words/words.bin` y binarios WASM; ejemplo Node.js ≥ 18 (`example/speak.mjs`); versión demo en Hugging Face Spaces.
- Soporte de servidores dedicados (vLLM, TGI, llama.cpp, Ollama): no disponible; el formato `voice.bin` + WASM no es compatible con esos runners estándar.
- Latencia y throughput estimados: 0,10-0,12 s hasta la primera voz en Chrome/PC; ~0,0031 s por segundo de audio en síntesis offline; el autor recomienda el entorno demostrado (Chrome en PC).
- Solo probado en Chrome de escritorio; no se ha validado en móviles ni en otros navegadores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xajja TTS 0.1 (este modelo) | 750.633 | No aplica | 2,06 % CER (Qwen3-ASR, 160 frases); TO MEASURE en naturalidad | Apache-2.0 AND CC-BY-SA-4.0 | Hugging Face (Eggchad/xajja-tts) + Space demo |
| VoxCPM2 (OpenBMB) | No disponible | No disponible | No disponible en la información | Pendiente de verificar en su repositorio | Hugging Face (openbmb/VoxCPM2) |
| TinyVoca-Vi (datmt) | No disponible | No disponible | No disponible en la información | Pendiente de verificar en GitHub | GitHub (datmt/tiny-voca-vi) |
| tiny-voca (n4ze3m) | No disponible | No disponible | No disponible en la información | Pendiente de verificar en GitHub | GitHub (n4ze3m/tiny-voca) |

Nota: los tres modelos de referencia son las fuentes tecnológicas y de datos del proyecto; no se dispone de cifras comparativas publicadas en la información proporcionada. No se dispone de otros modelos TTS en tailandés identificados en el material consultado.

## Limitaciones y advertencias

- Voz única masculina, entrenada sobre voz sintética generada con VoxCPM2; los datos de origen de VoxCPM2 no están divulgados, por lo que pueden existir sesgos y artefactos heredados.
- Errores de pronunciación documentados: nombres propios, topónimos, transliteraciones y nombres extranjeros (especialmente no ingleses) se leen con reglas del inglés; se han observado fallos en ejemplos con "Chopin", "Debussy" y "Krakow".
- El diccionario (59.345 palabras) no está revisado exhaustivamente y contiene errores de pronunciación.
- Textos ambiguos como `12/13/14` se omiten y pueden arrastrar a palabras adyacentes; el sistema avisa de lo que descarta.
- Las métricas de CER se midieron con Qwen3-ASR, el mismo ASR usado para filtrar el entrenamiento, por lo que pueden estar sobreestimadas en calidad; no incluyen cifras ni letras inglesas.
- Naturalidad y precisión tonal: sin medir ("TO MEASURE"); no hay pruebas de escucha sistemáticas (solo el autor y algunos conocidos).
- Probado únicamente en Chrome de escritorio (PC); sin validación en móviles ni otros navegadores, y con memoria y velocidad medidas en una sola máquina (Intel i5-13500).
- Licencia mixta Apache-2.0 AND CC-BY-SA-4.0: el autor indica que Apache-2.0 no restringe el uso, pero solicita explícitamente no emplear el modelo para suplantar personas reales, fraude o noticias falsas, y pide declarar siempre que la voz es sintética al difundir audio.
- El WAV incluye una etiqueta de síntesis artificial, pero puede eliminarse; el audio no lleva marca de agua incrustada.
- No usar en aplicaciones donde un error de lectura entrañe riesgo (dosis de medicación, avisos de emergencia).
- No está probado para producción a gran escala; no hay soporte de clonación de voz ni de más de una voz, y el ajuste se limita a la velocidad (0,25-4).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eggchad/xajja-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Eggchad/xajja-tts
- VoxCPM2 (modelo base de la voz sintética): https://huggingface.co/openbmb/VoxCPM2
- TinyVoca-Vi (arquitectura y método de entrenamiento): https://github.com/datmt/tiny-voca-vi
- tiny-voca (proyecto original): https://github.com/n4ze3m/tiny-voca
- Tab de comunidad para reportar errores de lectura: pestaña Community del repositorio en Hugging Face
