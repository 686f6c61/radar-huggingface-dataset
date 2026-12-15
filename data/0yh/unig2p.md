# 0yh/unig2p

## Resumen

UniG2P es un modelo multilingue de conversion grafema-fonema (G2P) desarrollado por el usuario 0yh, disenado para generar lecturas y secuencias de fonemas directamente a partir de texto UTF-8 en el formato solicitado. A diferencia de las soluciones clasicas de G2P, que dependen de diccionarios externos y analizadores morfologicos como MeCab, OpenJTalk, espeak-ng o CMUdict, UniG2P funciona con un unico fichero ONNX INT8 de 51,07 MB sin tokenizador ni recursos auxiliares.

El modelo emplea una arquitectura no autoregresiva (NAR) de una sola pasada que combina un encoder de 8 capas con un MoE disperso de 64 expertos (48,8M parametros) y CTC con sobremuestreo 6x, mas un refinador de 2 capas. Soporta seis idiomas (japones, ingles, chino, coreano, espanol y portugues) sin necesidad de identificar el idioma de entrada, y maneja cambios de codigo entre idiomas en una sola pasada.

Su relevancia radica en la eficiencia: procesa frases naturales de 50 caracteres en menos de 15 ms en CPU de un solo hilo con batch 1, lo que lo hace adecuado para pipelines de sintesis de voz (TTS) en entornos sin GPU. Todo el codigo y los pesos se publican bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UniG2P-NAR (encoder de 8 capas, MoE disperso de 64 expertos, CTC 6x, refinador de 2 capas) |
| Parametros totales | 48,8 millones |
| Parametros activos | no disponible (MoE con top-1 disperso por token) |
| Longitud de contexto | no disponible (modelo no autoregresivo; procesa frases completas en una pasada) |
| Tipos de cuantizacion | INT8 (unico fichero ONNX de 51,07 MB) |
| Idiomas soportados | ja, en, zh, ko, es, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8, sin tensores externos, sin nodos Loop) |

## Arquitectura y entrenamiento

UniG2P-NAR es una arquitectura no autoregresiva de una sola pasada. Combina un encoder de 8 capas con un Token-Level Top-1 Sparse MoE de 64 expertos (48,8M parametros totales) y una cabeza CTC con sobremuestreo 6x, seguida de un refinador de 2 capas. Al ser no autoregresiva, evita la latencia acumulada de la decodificacion secuencial y permite procesar frases completas en paralelo.

Los datos de entrenamiento y los modelos maestros (teacher models) provienen integramente de fuentes publicas con licencias Apache 2.0, MIT o de dominio publico. Para el japones, se utilizaron datos de destilacion generados con el modelo Google Mecari, tambien bajo Apache 2.0. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento ni sobre la composicion exacta del dataset. El modelo soporta reglas de sobrescritura de lectura en tiempo de inferencia (pares superficie=lectura) para nombres propios o palabras acunadas.

## Capacidades

- Conversion grafema-fonema multilingue para ja, en, zh, ko, es y pt sin necesidad de especificar el idioma de entrada.
- Generacion de lecturas en multiples formatos de salida: kana_pron, kana, kana_accent, ipa, arpabet, pinyin, pinyin_pron, entre otros.
- Manejo de entradas con cambio de codigo (code-switching) entre japones, ingles, chino y coreano en una sola pasada.
- Soporte de numeros, fechas, contadores y acento tonal (pitch accent) en japones mediante kana_accent.
- Sobrescritura de lecturas en linea en tiempo de inferencia para nombres propios o palabras acunadas, con multiples reglas por llamada.
- Inferencia rapida en CPU de un solo hilo sin tokenizador ni diccionarios externos.
- Interfaz CLI y API de Python (clase UniG2POnnx y OverrideRule).

## Casos de uso

- Sintesis de voz (TTS) en produccion: UniG2P genera la secuencia de fonemas o lecturas que alimenta un sintetizador TTS. Su latencia inferior a 15 ms para frases de 50 caracteres en CPU de un solo hilo lo hace viable en pipelines de baja latencia sin GPU.
- Atencion al cliente con TTS multilingue: al soportar seis idiomas y cambios de codigo en una sola pasada, puede procesar respuestas que mezclan japones e ingles (por ejemplo, nombres de producto o terminos tecnicos) sin fragmentar el texto.
- Normalizacion de texto para sistemas de reconocimiento de voz: convierte texto escrito en representaciones foneticas (IPA, ARPABET, pinyin) para alinear transcripciones o generar pronunciaciones de referencia en evaluacion de ASR.
- Aplicaciones de lectura asistida en japones: el soporte de kana_accent permite generar lecturas con acento tonal correcto para textos con homografos y contadores, util en herramientas de accesibilidad o aprendizaje de idiomas.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en ONNX Runtime con un unico fichero INT8 y lectura por stdin linea a linea, es adecuado para tareas de conversion masiva de corpus (diccionarios, subtitulos, catalogos) en entornos de CPU.
- Personalizacion de pronunciacion de nombres propios: mediante las reglas de sobrescritura en tiempo de inferencia, se pueden fijar pronunciaciones de marcas o entidades para asegurar consistencia en productos de voz.
- Investigacion en G2P y TTS: al liberarse bajo Apache 2.0 con codigo y pesos, sirve como linea base reproducible para experimentos de conversion grafema-fonema multilingue.

## Benchmarks y rendimiento

| Suite | Metrica | v0.1.0 (NAR) |
|---|---|---|
| es_ipa_dict (1.000) | 1 - PER | 100,00% |
| pt_ipa_dict (1.000) | 1 - PER | 99,45% |
| ja_ita (420) | 1 - kana CER | 98,77% |
| ja_jsut (2.831) | 1 - kana CER | 97,98% |
| ja_rohan (4.146) | 1 - kana CER | 97,82% |
| zh_cpp_polyphone (1.000) | Precision objetivo | 95,70% |
| ko_ipa_dict (1.000) | 1 - PER | 95,20% |
| ja_jvs_nonpara (1.000) | 1 - CER | 95,02% |
| ja_jkyb_parakeet (2.000) | Precision de acierto | 93,85% |
| zh_aishell3 (23.941) | 1 - error de silaba con tono | 93,03% |
| ja_ipa_dict (1.000) | 1 - PER | 92,41% |
| en_ipa_dict (1.000) | 1 - PER | 91,73% |
| ko_ugtphon (272) | 1 - IPA CER | 91,65% |
| en_cmudict_oov (2.000) | 1 - PER | 89,35% |
| en_wiki_homograph (1.602) | Precision de 2 opciones | 87,14% |
| en_sig21 (1.806) | 1 - PER | 84,90% |
| Prueba de estres de sobrescritura (1.189 spans) | Span exacto | 99,58% |

Latencia medida en CPU de un solo hilo, batch 1 (mediana):

| Caso | Latencia |
|---|---|
| Japones 20 caracteres (JA20) | 7,97 ms |
| Japones 50 caracteres (JA50) | 13,63 ms |
| Ingles 20 caracteres (EN20) | 8,69 ms |
| Ingles 50 caracteres (EN50) | 13,64 ms |
| Chino 24 caracteres pinyin (ZH24) | 9,25 ms |
| Chino 49 caracteres pinyin (ZH49) | 12,30 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecutarse en CPU. El fichero ONNX INT8 ocupa 51,07 MB y la memoria en tiempo de ejecucion es del orden de decenas de MB.
- GPU recomendadas: no disponibles ni necesarias; el modelo se ejecuta en CPU mediante ONNX Runtime.
- Cabe en cualquier CPU moderna de escritorio, portatil o servidor; no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime (libreria onnxruntime), con CLI (comando unig2p o script runtime/python/unig2p_cli.py) y API de Python (clase UniG2POnnx). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: inferior a 15 ms por frase de 50 caracteres en CPU de un solo hilo con batch 1; el soporte de lectura por stdin linea a linea permite procesar lotes grandes.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Parametros | Licencia | Ejecucion | Notas |
|---|---|---|---|---|---|---|
| UniG2P (este modelo) | G2P NAR con MoE disperso | ja, en, zh, ko, es, pt | 48,8M | Apache 2.0 | ONNX INT8 en CPU | Sin diccionarios externos; 51,07 MB |
| Google Mecari | G2P japones (teacher) | ja | no disponible | Apache 2.0 | no disponible | Usado como fuente de destilacion para japones |
| espeak-ng | G2P basado en reglas | multilingue | no aplica (reglas) | GPLv3 | CPU | Requiere reglas por idioma; sin modelo neuronal |
| CMUdict | Diccionario de pronunciacion | en | no aplica (diccionario) | licencia propia | CPU | Solo cubre palabras del diccionario; no generaliza a OOV |

No se dispone de comparativas con otros modelos neuronales de G2P en la informacion proporcionada.

## Limitaciones y advertencias

- No se han documentado sesgos especificos en la informacion disponible; al derivarse de fuentes publicas (Apache 2.0, MIT, dominio publico), pueden heredar sesgos de esos corpus.
- Riesgo de alucinacion en la generacion de lecturas: el modelo puede producir pronunciaciones incorrectas en palabras poco frecuentes, nombres propios o terminos fuera de dominio; las metricas en conjuntos OOV (en_cmudict_oov 89,35%) y homografos (87,14%) reflejan esta limitacion.
- La cobertura por idioma es desigual: espanol y portugues muestran resultados muy altos en diccionarios, mientras que ingles en conjuntos generales (en_sig21 84,90%) y coreano presentan margen de mejora.
- No se especifica la longitud maxima de entrada soportada; al ser no autoregresivo, entradas muy largas pueden degradar la precision.
- La licencia Apache 2.0 permite uso comercial con atribucion y sin garantias; es necesario revisar las obligaciones de la licencia (incluir aviso de copyright y licencia).
- El modelo se distribuye como un unico fichero ONNX INT8; no se ofrecen versiones en otros formatos (safetensors, GGUF) ni variantes de mayor precision.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0yh/unig2p
- Repositorio GitHub: https://github.com/yh2237/unig2p
- Documentacion de arquitectura: https://github.com/yh2237/unig2p/blob/main/docs/architecture.md
- Especificaciones y fuentes de benchmarks: https://github.com/yh2237/unig2p/blob/main/docs/benchmarks.md
