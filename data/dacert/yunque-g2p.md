# dacert/yunque-g2p

## Resumen

yunque-g2p es un modelo de conversión grafema-fonema (G2P) desarrollado por dacert para español (es-ES, es-419) e inglés (en-US). Su función es transformar texto escrito en representación fonética, con dos formatos de salida: IPA canónico (silabificado, con acento primario y secundario) y la notación fonética específica de Kokoro-82M, lista para alimentar directamente a ese sintetizador de voz.

Arquitectura transformer encoder-decoder a nivel de carácter con aproximadamente 17 millones de parámetros, exportado a ONNX para ejecutarse en CPU con ONNX Runtime. Se procesa palabra por palabra; el paquete Python yunque-g2p añade el ensamblado de frases. El repositorio ocupa 0,1 GB e incluye pesos en ONNX y safetensors (formato Candle, float32, 178 tensores, 67 MB).

Su relevancia radica en ofrecer una alternativa abierta (Apache-2.0) y ligera a los G2P por defecto de pipelines TTS, con evaluación específica frente a Kokoro y un rendimiento muy alto en español (WER del 0,1 % en palabras no vistas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder a nivel de caracter |
| Parametros totales | ~17 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa palabra por palabra; longitudes maximas en config.json) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Espanol (es-ES, es-419) e ingles (en-US) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx) y safetensors (candle/model.safetensors, float32) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder a nivel de carácter con d_model de 384, 6 cabezas de atención, d_ff de 1536 y 4 capas tanto en encoder como en decoder. El decoder opera paso a paso con caché. En inferencia se antepone a la palabra etiquetas de dialecto y formato, se decodifica de forma greedy y se restringe cada paso a los símbolos permitidos para ese dialecto y formato (definidos en vocab.json). El paquete yunque-g2p añade reglas para resolver casos que requieren contexto de frase, como heterónimos y palabras funcionales.

Datos de entrenamiento: para inglés, el CMU Pronouncing Dictionary (BSD-2-Clause) convertido a IPA canónico y notación Kokoro. Para español, unas 105.000 palabras frecuentes (lista del Santiago Spanish Lexicon, Apache-2.0, con frecuencias de Common Voice, CC0) con pronunciaciones generadas mediante reglas propias para ambos dialectos. El dataset no está publicado por ahora.

## Capacidades

- Conversión grafema-fonema para español (es-ES, es-419) e inglés (en-US).
- Dos formatos de salida: IPA canónico silabificado con acento primario y secundario, y notación Kokoro lista para síntesis.
- Procesamiento a nivel de carácter, palabra por palabra, con ensamblado de frases mediante el paquete Python.
- Ejecución en CPU con ONNX Runtime y exportación adicional a safetensors para frameworks nativos (por ejemplo Candle en Rust).
- Integración directa con pipelines TTS basados en Kokoro-82M.
- No dispone de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Síntesis de voz en español con Kokoro: el modelo genera directamente la notación fonética que Kokoro-82M espera, evitando el G2P por defecto y con WER del 0,1 % en palabras no vistas en español.
- Síntesis de voz en inglés con Kokoro: genera la notación Kokoro para en-US, útil en pipelines TTS que requieren control sobre la fonemización.
- Sistemas de lectura en voz alta en CPU: al ejecutarse con ONNX Runtime sobre CPU y ~17 M de parámetros, es adecuado para dispositivos sin GPU.
- Aplicaciones de accesibilidad: generación de transcripciones fonéticas IPA para herramientas de aprendizaje de idiomas o apoyo a la pronunciación.
- Evaluación y depuración de pipelines TTS: comparar la salida IPA canónica con la notación Kokoro para detectar discrepancias (el autor reporta un 6 % de palabras inglesas donde ambas salidas no coinciden exactamente).
- Integración en aplicaciones nativas en Rust: los pesos safetensors permiten ejecutar el modelo con Candle sin depender de Python ni de ONNX Runtime.
- Investigación en fonética computacional: corpus de 105.000 palabras españolas con transcripción IPA y notación Kokoro generadas por reglas.

## Benchmarks y rendimiento

Evaluación en particiones de test con palabras no vistas durante el entrenamiento:

| Metrica | Espanol (es-ES, es-419) | Ingles (en-US) |
|---|---|---|
| WER, salida kokoro / ipa | 0,1 % / 0,1 % | 25,4 % / 25,7 % |
| WER solo sonidos y acento primario | 0,1 % | 23,1 % / 23,2 % |
| Phoneme error rate ignorando acento | < 0,1 % | 5,0 % / 5,3 % |

Además, en una prueba de escucha ciega de 52 frases sintetizadas con Kokoro, ninguna sonó peor con yunque que con el G2P por defecto de Kokoro.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia CPU; ~67 MB de pesos en float32 (safetensors) y un tamaño de repo de 0,1 GB.
- GPU recomendadas: no requerida; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- Cabe en cualquier GPU consumer (y en CPU convencional) por su tamaño de ~17 M de parámetros.
- Opciones de despliegue: ONNX Runtime (vía paquete yunque-g2p), Candle en Rust (pesos safetensors), demo en navegador en Hugging Face Spaces.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yunque-g2p | ~17 M | No disponible (palabra a palabra) | WER 0,1 % es / 25,4 % en (kokoro) | Apache-2.0 | ONNX + safetensors |
| G2P por defecto de Kokoro-82M | Integrado en Kokoro | No disponible | Referencia en prueba de escucha ciega; yunque no resultó peor en ninguna de 52 frases | Apache-2.0 (Kokoro) | Incluido en Kokoro |
| Otros G2P abiertos (p. ej. eSpeak NG, g2p_en) | No disponible | No disponible | No disponible en la información proporcionada | Variables | No disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- En inglés, los nombres propios y las palabras extranjeras concentran la mayoría de los errores (WER del 25,4 % en palabras no vistas).
- Las dos salidas (kokoro e ipa) se generan por separado: en el 6 % de las palabras inglesas no coinciden exactamente.
- El modelo no ve el contexto de la frase; el paquete resuelve algunos casos (heterónimos, palabras funcionales) mediante reglas.
- Solo cubre español (es-ES, es-419) e inglés americano (en-US).
- El texto debe estar normalizado (números, abreviaturas y símbolos escritos en palabras) antes de la inferencia.
- El dataset de entrenamiento no está publicado.
- Licencia Apache-2.0 con atribuciones de datos en NOTICE (incluye el aviso BSD del CMU Pronouncing Dictionary).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dacert/yunque-g2p
- Demo en el navegador: https://huggingface.co/spaces/dacert/yunque-g2p-demo
- Paquete y repositorio en GitHub: https://github.com/dacert/yunque-g2p
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Candle (framework Rust): https://github.com/huggingface/candle
