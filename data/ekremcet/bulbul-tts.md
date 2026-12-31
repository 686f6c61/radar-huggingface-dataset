# ekremcet/bulbul-tts

## Resumen

Bülbül TTS (`ekremcet/bulbul-tts`) es un modelo de síntesis de voz (text-to-speech) para turco desarrollado por el usuario ekremcet, diseñado para funcionar íntegramente en navegador y en dispositivos de borde (edge AI). Su rasgo distintivo es que sintetiza voz a 24 kHz directamente desde texto UTF-8 en turco sin fonemizador, sin léxico IPA y sin dependencias de runtime externas: el frontend completo se compila a WebAssembly con el lenguaje Blood (`wasm32-unknown-unknown`, SIMD128, cero importaciones del host). El modelo tiene solo 420 739 parámetros, lo que lo sitúa en la categoría de modelos ultraligeros.

La propuesta técnica es notable por sus cifras de empaquetado: el motor `bulbul_core.wasm` pesa 43,70 KiB en bruto (19,39 KiB con Brotli-11) y los checkpoints cuantizados en contenedor `.btts` v1 ocupan 240,90 KiB en la variante Hybrid-Q3 y 180,33 KiB en Ultra-Q2. En total, el stack completo pesa 284,60 KiB en bruto con Q3 (247,31 KiB sobre la red con Brotli-11), frente a los 12,47 MiB que requeriría descargar `onnxruntime-web`. Esto reduce entre 44,9 veces (en bruto) y 9,2-12,4 veces (en red) el peso frente a soluciones ONNX equivalentes.

Es relevante ahora porque demuestra que es viable ofrecer TTS multilingüe con calidad de pronunciación específica de un idioma (alomorfia velar y lateral, `ğ` suave, acento en topónimos según el criterio de Sezer) con un consumo de ancho de banda inferior a 250 KiB, lo que abre la puerta a TTS embebido en PWA, extensiones de navegador, wearables y dispositivos IoT sin necesidad de servidor. El modelo está entrenado sobre el dataset `atasoglu/turkish-emotional-speech-100h` y se publica con licencia Apache-2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoPE Conv-Transformer con predictor de duración depthwise-separable, codificador de `frame_position` de 11 dimensiones y vocoder cepstral complejo SourceFilter FFT Radix-2 (512/256 puntos, SIMD128) |
| Parametros totales | 420 739 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS orientado a frase; no se especifica ventana de contexto textual) |
| Tipos de cuantizacion | Hybrid-Q3 (3 bits, 8 centroides K-Means + Cholesky-GPTQ G=40 en 20 capas Linear; 6 bits, 64 centroides en 9 capas; FP16 exacto en 87 tensores 1D/depthwise/head) y Ultra-Q2 (2 bits, 4 centroides + GPTQ en 20 capas; 4 bits, 16 centroides en 9 capas; FP16 exacto en 87 tensores) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.btts` v1 (cabecera de 280 bytes) con códecs Lloyd-Max K-Means y Cholesky-GPTQ; inferencia compilada a WebAssembly (`wasm32-unknown-unknown`); no se publica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo combina un frontend de texto UTF-8 NFC de 106 tokens superficiales (letras turcas A-ZÇĞİÖŞÜ/a-zçğıöşü, vocales con circunflejo â/î/û, apóstrofo, puntuación y dígitos/símbolos `0-9 % / + = ° ₺ $ €`) factorizado en 71 vectores base y 2 vectores de plegado de mayúsculas, que alimenta un backbone RoPE Conv-Transformer. Sobre el backbone se sitúa un predictor de duración depthwise-separable y una codificación de posición de frame mediante 11 dimensiones de Fourier. La síntesis acústica final la realiza un vocoder SourceFilter de cepstrum complejo basado en FFT Radix-2 de 512/256 puntos con SIMD128, implementado en Blood v0.0.28.

El entrenamiento se realizó con el dataset `atasoglu/turkish-emotional-speech-100h` en una receta que el autor describe como «soup» de 300 000 pasos con prosodia calmada y una voz femenina de estudio identificada como `v01` a 24 kHz. No se documentan detalles sobre composición del dataset más allá del identificador, ni sobre fases de RLHF, DPO o ajuste por instrucciones. La innovación técnica principal no está en el backbone sino en el pipeline de compresión y despliegue: cuantización por Lloyd-Max K-Means combinada con GPTQ de Cholesky (G=40) y empaquetado en un contenedor `.btts` mínimo, junto con la compilación del runtime completo a WASM sin dependencias del host. El modelo adapta la base `n4ze3m/tiny-voca` según se indica en la model card.

## Capacidades

- Síntesis de voz a 24 kHz desde texto UTF-8 en turco sin fonemizador ni léxico IPA.
- Manejo explícito de fenómenos fonéticos del turco: alomorfia velar y lateral (`gol` [ɡol] frente a `göl` [ɟøl]), palatalización de `l` en préstamos (`Başroldeki`, `kalp`, `kontrol`), alargamiento de `ğ` suave con deslizamiento [j] (`dağ`, `yağmur`, `değil`, `eğitim`) y acento en topónimos según el criterio de Sezer (`AN-ka-ra'dan`, `İs-TAN-bul'da`).
- Ejecución 100% en navegador mediante WebAssembly SIMD128, con 0 bytes de ONNX Runtime, 0 bytes de eSpeak-NG y 0 dependencias externas.
- Conmutación en caliente entre los checkpoints Q3 y Q2 en la demo pública.
- Calidad de prosodia descrita como «calm-prosody» y voz femenina de estudio (`v01`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni clonación de voz.

## Casos de uso

- Lectores de pantalla en navegador para usuarios de turco: al ejecutarse en WASM con 0 bytes de runtime externo, el TTS puede integrarse en una PWA o extensión de navegador sin instalar motores nativos, con un peso total inferior a 285 KiB en bruto (Q3).
- Asistentes de voz embebidos en dispositivos IoT o wearables: los modelos ultraligeros (180-240 KiB) caben en memoria flash de microcontroladores o dispositivos con restricciones de almacenamiento, y el motor WASM de 43,7 KiB es desplegable en entornos edge.
- Aplicaciones de accesibilidad offline en turco: una app móvil o web puede embarcar el modelo y generar voz sin conexión a red ni API, gracias a que la pila completa ocupa menos de 0,3 MiB.
- Prototipado rápido de interfaces de voz en turco: desarrolladores que no quieran gestionar dependencias de fonemización o servidores TTS pueden integrar el modelo en un `<audio>` mediante la demo y el contenedor `.btts` con unas pocas líneas de carga WASM.
- Pruebas A/B de calidad frente a peso: la presencia de dos tier (Q3 y Q2) permite medir el impacto de la cuantización en prosodia y pronunciación con la misma frase y comparar directamente en la demo pública.
- Educación y entrenamiento de pronunciación turca: el modelo expone ejemplos de fenómenos fonéticos concretos (alomorfia velar, `ğ` suave, acento en topónimos) que pueden usarse para generar material de escucha controlado sobre pronunciación estándar.
- Evaluación de pipelines de compresión: el formato `.btts` y la cuantización Lloyd-Max K-Means + Cholesky-GPTQ son un caso de estudio para investigadores interesados en comprimir modelos TTS por debajo de 1 MiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de inferencia por muestra (duración de audio, tiempo de síntesis y factor de tiempo real) para los diez clips de demostración, no tablas de MMLU, WER/MOS ni comparativas formales. Algunos de los datos reportados por el autor para la variante `1T` en Blood WASM son:

| Muestra | Duración de audio | Tiempo de síntesis | Factor tiempo real | F0 medio |
|---|---|---|---|---|
| `01_velar_lateral_gol_gol.wav` (Q3) | 4,89 s | 109,7 ms | 44,6× RT | 216,3 Hz |
| `02_palatal_l_kalp_kontrol.wav` (Q3) | 4,96 s | 107,7 ms | 46,0× RT | 233,2 Hz |
| `03_soft_g_dag_yagmur_degil_egitim.wav` (Q3) | 4,82 s | 103,0 ms | 46,8× RT | 207,7 Hz |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; los checkpoints ocupan 240,9 KiB (Q3) y 180,3 KiB (Q2) en memoria, y el motor WASM 43,7 KiB. La inferencia se realiza en CPU en el navegador.
- GPU recomendadas: no se requiere GPU. La pila está pensada para ejecutarse en CPU de navegador o dispositivo edge con WebAssembly SIMD128.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo; también en CPU de teléfono o dispositivo embebido sin aceleración dedicada.
- Opciones de despliegue: WebAssembly con Blood v0.0.28 (`wasm32-unknown-unknown`), con 0 importaciones del host; la demo pública en `spaces/ekremcet/bulbul-tts` usa exclusivamente WASM en el navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es LLM y su formato es `.btts`).
- Latencia y throughput estimados: el autor reporta 103,0-109,7 ms por frase de ~4,8-5,0 s, equivalente a 44,6×-46,8× tiempo real en su benchmark `1T` en Blood WASM.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / runtime | Contexto / idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Bülbül TTS (este modelo) | 420 739 | `.btts` v1 + WASM Blood, 0 runtime externo | Turco, 24 kHz, sin ventana de contexto textual especificada | Apache-2.0 | 180-241 KiB en disco, 184-247 KiB en red |
| `n4ze3m/tiny-voca` (base) | No disponible en la información | No disponible | Inglés (según la referencia del autor) | Apache-2.0 (según referencia) | Base que el autor adapta a turco |
| Soluciones ONNX TTS en navegador con `onnxruntime-web` | Depende del modelo | ONNX + ORT WASM | Multilingüe según el modelo base | Variable según modelo | Requieren descargar `ort-wasm-simd-threaded.wasm` de 12,67 MB (2 010,64 KiB en Brotli-11) |
| eSpeak-NG | No aplica (motor de reglas) | Binario nativo / extensión | Multilingüe, incluido turco | GPL-3.0 (eSpeak-NG) | Emplea fonemizador y léxico IPA; no es una red neuronal cuantizada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. La evaluación de la model card se circunscribe a fenómenos fonéticos aislados del turco y a una voz femenina concreta (`v01`), por lo que la generalización a otras voces, registros o estilos no está demostrada.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la salida está condicionada a los 106 caracteres del vocabulario NFC; caracteres fuera de ese conjunto (por ejemplo, texto con alfabetos distintos o marcas diacríticas no contempladas) pueden producir pronunciaciones degradadas o silencios.
- Limitaciones de idioma y contexto: solo soporta turco; no hay ventana de contexto textual publicada y el diseño está orientado a síntesis por frase. No se documenta manejo de textos largos, números complejos o abreviaturas más allá de los símbolos del vocabulario.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantía; el autor declara que adapta `n4ze3m/tiny-voca` y que usa el dataset `atasoglu/turkish-emotional-speech-100h`. Los términos de ese dataset condicionan el uso del modelo y no se detallan en la ficha.
- Caveats para producción: el contenedor `.btts` v1 y la pila Blood v0.0.28 son formato y toolchain minoritarios; el soporte de Blood en infraestructura de producción no está documentado. El repositorio aparece con tamaño 0.0 GB y 0 descargas, lo que sugiere que el material se ha publicado muy recientemente y carece de validación independiente. No hay evidencia de MOS, WER ni evaluaciones humanas más allá de los diez clips de ejemplo.

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/bulbul-tts
- Demo en navegador (Space): https://huggingface.co/spaces/ekremcet/bulbul-tts
- Motor WASM: https://huggingface.co/ekremcet/bulbul-tts/blob/main/blood/bulbul_core.wasm
- Checkpoint Q3: https://huggingface.co/ekremcet/bulbul-tts/blob/main/weights/bulbul_q3.btts
- Checkpoint Q2: https://huggingface.co/ekremcet/bulbul-tts/blob/main/weights/bulbul_q2.btts
- Vocabulario: https://huggingface.co/ekremcet/bulbul-tts/blob/main/vocab.json
- Licencia: https://huggingface.co/ekremcet/bulbul-tts/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/atasoglu/turkish-emotional-speech-100h
- Base adaptada: https://github.com/n4ze3m/tiny-voca
- Lenguaje Blood: https://blood-lang.org/
