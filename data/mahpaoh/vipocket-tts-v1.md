# mahpaoh/ViPocket-TTS-v1

## Resumen

ViPocket-TTS v1 es un modelo de síntesis de voz (text-to-speech) bilingüe vietnamita-inglés desarrollado por mahpaoh, diseñado para inferencia en dispositivo (móvil y CPU de escritorio) y construido sobre la arquitectura MB-iSTFT-VITS. Con aproximadamente 10,4 millones de parámetros y salida a 24 kHz, el modelo se distribuye únicamente en formato ONNX con operadores simplificados (sin operaciones complejas, STFT ni flujo de control), lo que permite ejecutarlo con ONNX Runtime en CPU ARM64 y x86 sin dependencias pesadas.

El modelo resuelve la necesidad de TTS de calidad en vietnamita e inglés con recursos muy limitados: el checkpoint FP16 pesa 20,22 MB y alcanza un RTF de 0,0335 en CPU de 4 hilos (más de 30 veces tiempo real). Además, cubre el cambio de código bilingüe (code-switching), un caso frecuente en el contexto vietnamita por la mezcla de términos técnicos en inglés.

La relevancia actual radica en su tamaño reducido, su licencia CC BY-NC 4.0 y la publicación de un fonemizador G2P bilingüe en Rust y TypeScript con paridad verificada, lo que facilita integrar el modelo en aplicaciones móviles y de escritorio sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MB-iSTFT-VITS (4-band PQMF + Conv1d iSTFT) |
| Parametros totales | 10.403.432 (≈10,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; vocabulario de 84 tokens IPA, add_blank = true) |
| Tipos de cuantizacion | ONNX Weight-FP16 (FP32 compute), Hybrid INT8 + FP16, FP32 |
| Idiomas soportados | vietnamita (vi) e inglés (en), incluye conmutacion de codigo bilingue |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | ONNX (opset 17, sin STFT/DFT/Loop/If/Complex) |

## Arquitectura y entrenamiento

El modelo emplea MB-iSTFT-VITS, una variante de VITS que sustituye el generador de waveform convencional por una estructura multi-banda basada en PQMF de 4 bandas y una iSTFT implementada con convoluciones 1D. La exportación a ONNX elimina operaciones complejas, STFT, `Loop` e `If`, manteniendo compatibilidad con ONNX Runtime en CPU. El vocabulario fonético `vipocket-v1` contiene 84 tokens IPA con inserción de blank (`add_blank = true`). Los parámetros de inferencia recomendados son `noise_scale = 0,667`, `length_scale = 1,0` y `noise_scale_w = 0,45`.

El entrenamiento se realizó sobre 15.273 enunciados (15,33 horas de audio mono a 24 kHz, normalizado a -23 LUFS): 14.876 en entrenamiento (8.759 en vietnamita puro, 4.579 en inglés puro y 1.538 bilingües con cambio de código), 250 de validación, 47 de validación de enunciados cortos y 100 de test. La base v1 se entrenó desde cero hasta el paso 150.000 (305 épocas) con batch de 32, precisión mixta FP16 + TF32, decaimiento `ExponentialLR 0,999875` y muestreo estratificado por buckets (55 % VI / 30 % EN / 15 % bilingüe). Un refresco posterior entre los pasos 150.000 y 170.000 (343 épocas, lr = 1e-4) incorporó 635 clips cortos con pausas de puntuación y utterances de 1 a 3 palabras, alcanzando `val_mel_l1 = 0,3942` y `val_short_mel_l1 = 0,3651` (el mejor `val_mel_l1` del run, 0,3934, se obtuvo en el paso 160.000). No se documenta entrenamiento con RLHF ni DPO.

## Capacidades

- Sintesis de voz neuronal a 24 kHz en vietnamita e ingles con salida PCM16 o Float32.
- Conmutacion de codigo bilingue dentro de una misma frase (terminos tecnicos en ingles mezclados con vietnamita).
- Control de prosodia y duracion mediante los parametros `noise_scale`, `length_scale` y `noise_scale_w`.
- Gestion de enunciados cortos y pausas de puntuacion, mejorada en el refresco v1.
- Fonemizacion integrada mediante el G2P bilingue `vipocket-phonemizer` (Rust y TypeScript) y el diccionario `sea_g2p.bin` (Apache-2.0).
- Inferencia en CPU sin GPU ni operadores complejos, mediante ONNX Runtime.
- No soporta tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Sintesis en moviles Android/iOS: el modelo FP16 (20,22 MB) puede empaquetarse en una app y ejecutarse con ONNX Runtime en CPU ARM64, siendo adecuado para lectores de noticias, accesibilidad y asistencia por voz sin conexion.
- Asistentes de voz offline en vietnamita: con RTF de 0,0335 en CPU de 4 hilos, la generacion de una frase se completa en una fraccion del tiempo real, permitiendo interfaces conversacionales en dispositivos sin GPU.
- Lectura de documentacion tecnica bilingue: el soporte de code-switching permite pronunciar terminos tecnicos en ingles dentro de frases en vietnamita, util para tutoriales y guias de desarrollo.
- Sistemas de navegacion y anuncios en vehiculos: la latencia baja y el consumo reducido de memoria permiten generar avisos de trafico o navegacion en tiempo real en hardware embebido.
- Audiolibros y contenido educativo en vietnamita: el modelo produce audios a 24 kHz con calidad de sintesis neuronal, adecuado para narrar articulos, lecciones o libros mediante procesado por lotes.
- Accesibilidad y lectura de pantalla: integracion en herramientas de lectura de texto que requieren sintesis local y sin coste de API, aunque condicionada a la licencia no comercial.
- Doblaje de prototipos y pruebas de UX: generacion rapida de locuciones de prueba en aplicaciones antes de contratar voces humanas, con costes computacionales minimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| val_mel_l1 (step 170.000) | 0,3942 |
| val_short_mel_l1 (step 170.000) | 0,3651 |
| best_val_mel_l1 (step 160.000) | 0,3934 |

Y rendimiento de inferencia en CPU de 4 hilos:

| Variante ONNX | Tamano | RTF (4 hilos CPU) |
|---|---:|---:|
| Weight-FP16 (recomendada) | 20,22 MB | 0,0335 |
| Hybrid INT8 + FP16 | 12,27 MB | 0,0374 |
| FP32 | 40,01 MB | 0,0364 |

## Requisitos de hardware

- Inferencia en CPU sin GPU: el modelo esta disenado para CPU; el RTF de 0,0335 en 4 hilos equivale a mas de 30 veces tiempo real.
- VRAM estimada en GPU: no disponible, aunque por tamano (hasta 40 MB en FP32) cabria en cualquier GPU consumer.
- GPU recomendadas: no aplica como requisito; opcionalmente cualquier GPU consumer (RTX 4090, RTX 3060, etc.) puede ejecutar ONNX Runtime con `CUDAExecutionProvider`.
- Cabe en cualquier GPU consumer y en dispositivos moviles ARM64 con la variante FP16.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, Rust) en CPU o GPU; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo LLM.
- Latencia y throughput: con RTF de 0,0335 en CPU de 4 hilos, un audio de 10 segundos se genera aproximadamente en 0,335 segundos en el caso FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Licencia | Despliegue | Idiomas |
|---|---|---|---|---|---|
| ViPocket-TTS v1 | ≈10,4 M | 24 kHz | CC BY-NC 4.0 | ONNX Runtime | vi, en (bilingue) |
| Piper | no disponible | 22,05 kHz (por defecto) | MIT (por defecto) | ONNX Runtime | multiplen (depende de la voz) |
| MMS-TTS (Meta) | no disponible | 16 kHz | CC-BY-NC 4.0 | PyTorch/ONNX | multiplen (por modelo) |
| Coqui XTTS v2 | no disponible | 24 kHz | CPML | PyTorch | 17 idiomas (incluye vi) |

El detalle de rendimiento comparativo entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia CC BY-NC 4.0 prohibe el uso comercial del modelo y de los audios generados derivados del mismo; cualquier despliegue en produccion comercial requiere autorizacion del autor.
- Es un modelo TTS de un solo hablante: la model card no documenta clonacion de voz ni control de estilos ni emociones.
- El vocabulario fonetico esta limitado a 84 tokens IPA y a los idiomas vietnamita e ingles; no se documenta soporte para otros idiomas o acentos.
- Riesgo de alucinacion prosodica y artefactos en palabras fuera del vocabulario o en textos muy largos: se recomienda fragmentar las entradas en chunks, tal como propone `phonemize_chunks` en el fonemizador.
- La generacion depende de un G2P externo (`sea_g2p.bin`, Apache-2.0) y de la libreria `vipocket-phonemizer`; su calidad influye directamente en la inteligibilidad del audio.
- El modelo se ha entrenado con unas 15 horas de audio, lo que puede limitar la cobertura de terminologia tecnica o nombres propios poco frecuentes.
- El repo ocupa 0,2 GB y no se documentan datos sobre sesgos de genero o acento mas alla del propio dataset.
- Los audios de muestra en la model card aparecen truncados, por lo que no se han podido verificar ejemplos de salida completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahpaoh/ViPocket-TTS-v1
- Fonemizador G2P bilingue (Rust y TypeScript): https://github.com/HoaPham98/vipocket-phonemizer
- Diccionario G2P `sea_g2p.bin` (release v0.11.0): https://github.com/pnnbao97/sea-g2p/releases/tag/v0.11.0
- Repositorio `sea-g2p`: https://github.com/pnnbao97/sea-g2p
