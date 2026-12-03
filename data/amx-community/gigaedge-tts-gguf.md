# amx-community/GigaEdge-TTS-GGUF

## Resumen

GigaEdge-TTS-GGUF es una conversión al formato GGUF del componente de síntesis de voz del modelo ai-sage/GigaEdge-Models, publicada por la comunidad amx-community para su uso con la librería audio.cpp. Se trata de un modelo TTS compacto de la familia VITS, especializado en ruso, que incorpora características de prosodia basadas en BERT y dos voces integradas (voice_1 femenina, voice_2 masculina). El paquete incluye su propia capa de preparación de texto en ruso: normalización de números, fechas, unidades, abreviaturas, palabras latinas, acentuación, homógrafos y pausas.

El modelo resuelve el problema de disponer de síntesis de voz rusa de calidad en CPU sin GPU, con un peso reducido (306 MB en F32, 208 MB en F16) y un factor de tiempo real de 0.080 a 1 hilo y 0.031 a 4 hilos en un Xeon Gold 5412U. Es relevante porque permite integrar TTS ruso en entornos sin acelerador hardware, con licencia MIT para la mayor parte de los componentes y verificación numérica contra el SDK original del fabricante (correlación ≥ 0.999998 extremo a extremo).

La conversión se ha validado contra el SDK salute-developers/giga-edge-sdk con ONNX Runtime: duraciones idénticas en 2228 de 2228 casos por voz y L2 relativa de audio ≤ 4e-5 etapa por etapa. La salida es mono a 24 kHz. Es importante señalar que los GGUF no incluyen dos diccionarios bajo CC BY-SA 4.0 (yo.dict y morph.dict), que deben descargarse por separado del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (familia) con características de prosodia BERT (primera capa de ai-forever/ruBert-base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | F32 (precisión del checkpoint, por defecto) y F16 (matrices F16, vectores F32) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT (con componentes Apache-2.0, MIT y BSD en el NOTICE embebido) |
| Formato de pesos | GGUF (dos ficheros: gigaedge-tts-f32.gguf de 306 MB y gigaedge-tts-f16.gguf de 208 MB) |

## Arquitectura y entrenamiento

El modelo es un TTS de la familia VITS, compacto, con dos voces integradas y una etapa de prosodia basada en BERT (concretamente la primera capa de ai-forever/ruBert-base y su vocabulario, bajo Apache-2.0). La preparación de texto en ruso es propia e incluye normalización de números, fechas, unidades, abreviaturas, palabras latinas, acentuación, homógrafos y pausas. Los datos de acentuación y homógrafos provienen de RUAccent (Denis Petrov, MIT) y del modelo de homógrafos de Silero Stress (Silero Team, MIT); english.dict deriva del CMU Pronouncing Dictionary (BSD) y de nombres de Wikidata (CC0 1.0).

La conversión a GGUF se realizó con tools/gguf/gigaedge_tts_convert.py de audio.cpp: lectura de inicializadores ONNX sin ejecutar código del modelo, nombrado de pesos anónimos por capa, dequantización de los pesos int8 de los modelos de texto y datos de texto como sidecars. La verificación contra el SDK del fabricante (salute-developers/giga-edge-sdk 2b6ffad3, ONNX Runtime) con ambas escalas de ruido a 0 arroja duraciones idénticas en 2228 de 2228 por voz, L2 relativa de audio ≤ 4e-5 etapa por etapa y, extremo a extremo en 12 frases × 2 voces, misma longitud y correlación ≥ 0.999998. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Síntesis de voz en ruso con dos voces integradas: voice_1 (femenina) y voice_2 (masculina).
- Normalización de texto ruso: números, fechas, unidades, abreviaturas, palabras latinas, acentuación, homógrafos y pausas.
- Control de prosodia mediante opciones de petición: voice_id, speed, gain_db, noise_scale, noise_scale_w, seed y sentence_pause_ms.
- Marcado de acentuación forzada: el símbolo + antes de una vocal fuerza el acento.
- Salida de audio mono a 24 kHz.
- Inferencia en CPU sin GPU, con backend cpu y control de hilos.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- Capacidad multilingüe limitada al ruso, con tratamiento de palabras latinas en el texto de entrada.

## Casos de uso

- Lectura de notificaciones y alertas en ruso: el modelo normaliza fechas, horas y unidades, por lo que puede convertir mensajes como "Встреча назначена на 25 ноября в 14:30" en audio inteligible sin preprocesado adicional.
- Asistentes de voz embebidos en dispositivos sin GPU: con 306 MB en F32 y un factor de tiempo real de 0.080 a 1 hilo, cabe en entornos de CPU modesta y permite síntesis en tiempo real con 4 hilos.
- Audiolibros y contenido largo en ruso: la ventana de contexto no aplica, pero la gestión de pausas (sentence_pause_ms) y la normalización de texto facilitan la lectura por lotes de párrafos completos.
- Accesibilidad y lectores de pantalla: la salida mono a 24 kHz y el control de velocidad permiten adaptar la locución a preferencias del usuario, con dos voces disponibles.
- Generación de avisos automatizados en telecomunicaciones o banca: la normalización de números y unidades reduce errores en la lectura de importes, fechas y cantidades.
- Pruebas y desarrollo de pipelines TTS en CI: el formato GGUF y la integración en audio.cpp permiten ejecutar pruebas de regresión de audio sin dependencias de GPU ni servicios externos.
- Doblaje y prototipado de contenidos en ruso: la posibilidad de forzar el acento con + antes de una vocal ayuda a corregir pronunciaciones en nombres propios y términos técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo TTS. Los datos de validación disponibles son los siguientes:

| Metrica | Resultado |
|---|---|
| Duraciones idénticas vs SDK (por voz) | 2228 / 2228 |
| L2 relativa de audio etapa por etapa | ≤ 4e-5 |
| Correlación extremo a extremo (12 frases × 2 voces) | ≥ 0.999998 |
| Factor de tiempo real, Xeon Gold 5412U, 1 hilo | 0.080 (SDK: 0.128) |
| Factor de tiempo real, Xeon Gold 5412U, 4 hilos | 0.031 (SDK: 0.090) |
| Factor de tiempo real, Ryzen 9 5950X, 1 hilo | 0.108 (SDK: 0.147) |
| Factor de tiempo real, Ryzen 9 5950X, 4 hilos | 0.039 (SDK: 0.097) |
| RSS pico | 0.50 GB |
| Diferencia F16 vs F32 | 2-3 % L2 relativa en audio, mismas duraciones, correlación ≥ 0.9994; no más rápido en CPU |

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo está pensado para inferencia en CPU; el RSS pico medido es de 0.50 GB.
- GPU recomendadas: no disponibles; el backend documentado es cpu.
- Cabe en cualquier CPU consumer moderna; no requiere GPU dedicada.
- Opciones de despliegue: audio.cpp (familia gigaedge_tts), con audiocpp_cli y backend cpu; integrado en upstream 0xShug0/audio.cpp desde el PR #1488 y con cachés de grafo acotadas y descarga del paquete desde este repo en el PR #1514.
- Latencia y throughput: factor de tiempo real de 0.080 (1 hilo) y 0.031 (4 hilos) en Xeon Gold 5412U; 0.108 y 0.039 en Ryzen 9 5950X. El SDK original es más lento (0.128/0.090 y 0.147/0.097 respectivamente).
- Descarga: los ficheros GGUF están en este repositorio; los diccionarios CC BY-SA deben descargarse aparte de ai-sage/GigaEdge-Models en la revisión d73a095e41605a0c943b3058d37b63e62c77fb5f.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos TTS rusos comparables (parámetros, contexto, rendimiento y licencia) que permitan una comparativa rigurosa. La única referencia directa es el SDK original salute-developers/giga-edge-sdk, del que este GGUF es una conversión verificada: mismo modelo subyacente, misma calidad de audio (correlación ≥ 0.999998) y mayor velocidad en CPU (factor de tiempo real 0.031 frente a 0.090 a 4 hilos en Xeon Gold 5412U). Para el resto de alternativas, no disponible.

## Limitaciones y advertencias

- Solo soporta ruso; no es un modelo multilingüe pese a tratar palabras latinas en la entrada.
- Los GGUF no incluyen los diccionarios yo.dict y morph.dict bajo CC BY-SA 4.0. Sin ellos, la etapa de texto funciona en modo suave: en 462 frases de texto ruso mixto, 4 salieron diferentes (sin 'ё' en dos palabras y con concordancia de numerales más débil en dos).
- Riesgo de pronunciación incorrecta en nombres propios y términos no cubiertos por los diccionarios; se mitiga parcialmente forzando el acento con + antes de la vocal.
- El modo F16 no es más rápido que F32 en CPU y añade 2-3 % de L2 relativa en el audio; se recomienda F32.
- La licencia MIT aplica al conjunto, pero el NOTICE embebido describe componentes con licencias Apache-2.0, MIT, BSD y CC0; los diccionarios CC BY-SA 4.0 quedan fuera de los ficheros GGUF y su uso conjunto debe respetar la licencia share-alike.
- Ningún autor de las fuentes respalda esta conversión.
- No dispone de tool calling, agentes ni razonamiento; no debe evaluarse como un LLM.
- No hay información publicada sobre sesgos del modelo más allá de las fuentes de datos de texto indicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amx-community/GigaEdge-TTS-GGUF
- Modelo base: https://huggingface.co/ai-sage/GigaEdge-Models
- Repositorio audio.cpp upstream: https://github.com/0xShug0/audio.cpp
- PR de integración: https://github.com/0xShug0/audio.cpp/pull/1488
- PR de cachés y descarga del paquete: https://github.com/0xShug0/audio.cpp/pull/1514
- Fork amx-community de audio.cpp: https://github.com/amx-community/audio.cpp
- SDK del fabricante: https://github.com/salute-developers/giga-edge-sdk
