# 77ethers/alpa-sense

## Resumen

Alpa-Sense v0.3 (अल्पार्थ) es un modelo especializado en el analisis morfologico y la traduccion al ingles de sanscrito literario y clasico, desarrollado por el autor independiente 77ethers. No es un modelo de proposito general: es una herramienta de nicho que combina un encoder "looped" de inspiracion paniniana con un decoder derivado de google/flan-t5-small para resolver tareas concretas de segmentacion de sandhi, descomposicion de compuestos, etiquetado morfologico y glosa en ingles. Su interes reside en que cabe en un movil: 41,50 millones de parametros en un bundle ONNX INT8 de 40,22 MiB que corre en un solo hilo de CPU.

La version v0.3 introduce un enfoque "sense-first" en el que el modelo emite primero la traduccion al ingles de la frase y despues el desglose palabra por palabra, lo que elimina la truncacion a mitad de verso en estrofas largas. El modelo esta entrenado sobre el Digital Corpus of Sanskrit y sobre referencias humanas de traduccion de epica (Ramayana, Mahabharata), con verificacion morfologica contra Vidyut.

Es relevante ahora para investigadores en humanidades digitales, proyectos de digitalizacion de textos sanscritos y desarrolladores que necesiten procesamiento linguistico de sanscrito en el navegador o en dispositivos sin GPU. La licencia Apache-2.0 facilita su integracion comercial, aunque el alcance de la tarea es muy especifico y no cubre generacion de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder looped de inspiracion paniniana (3x4) + decoder transformer Flan-T5-small con KV cache |
| Parametros totales | 41,50 M (encoder 7,89 M + decoder 33,61 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX); pesos originales en precision completa no publicados en el repo |
| Idiomas soportados | Sanscrito (sa) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_int8.onnx`, `decoder_step_int8.onnx`), tokenizer.json, meta.json |
| Tamano del bundle | 40,22 MiB (INT8, un hilo de CPU) |
| Vocabulario | 8.192 tokens SentencePiece (podado) |

## Arquitectura y entrenamiento

El modelo separa encoder y decoder. El encoder es un "Paninian Looped Encoder" de 7,89 M de parametros con estructura 3x4 (tres bloques repetidos cuatro veces), inicializado por warm-start desde v0.2 y con normalizacion RMS reparametrizada. El decoder es un Flan-T5-small de 33,61 M de parametros con atencion cruzada precalculada (las proyecciones K/V del decoder sobre el encoder se computan por adelantado), lo que reduce el coste de inferencia en el navegador. La decodificacion es por pasos con KV cache (`decoder_step_int8.onnx`).

El entrenamiento de v0.3 uso 184.169 filas de entrenamiento (110.273 con la etiqueta de sentido de frase), sin fuga de datos, y 34.000 pasos con `batch_tokens=16.384`. La composicion incluye 60.237 filas literarias nuevas (19.858 lineas de Ramayana y Mahabharata con parses gold del DCS y referencias humanas de traduccion, 19.678 lineas de Purana, Stotra, Kavya, Upanishad y Darsana, 15.236 cadenas de sandhi sin espacios y compuestos multi-miembro, y 5.465 ejercicios contrastivos de pronombres y negacion). El modelo final es un promedio de pesos (0,35 x paso 27k + 0,65 x paso 34k) con cosine tail y SWA. La auditoria lexica de 5.798 entradas se hizo con Qwen3-235B-A22B-Instruct-2507 como modelo auxiliar offline.

La innovacion principal es el formato "Sense-First Atomic CoT": el modelo genera primero la segmentacion de sandhi, luego la traduccion de la frase completa y solo despues el analisis palabra por palabra, usando etiquetas especiales internas (no las etiquetas think habituales). Esto evita que el volcado de glosas diccionariales contamine la fluidez del ingles generado.

## Capacidades

- Segmentacion de sandhi, incluido sandhi sin espacios en el texto de entrada.
- Descomposicion de compuestos multi-miembro en sus componentes.
- Etiquetado morfologico (lema, caso, numero, genero, tiempo verbal) con precision reportada del 87,49% en obras no vistas.
- Glosa lexica en ingles basada en Monier-Williams, con auditoria para eliminar homonimos secundarios erroneos.
- Traduccion de frases y versos al ingles literario, emitida antes del desglose anatomico.
- Analisis "paniniano" palabra por palabra con etiquetas de categoria gramatical.
- Procesamiento de versos largos (stotra, epica) sin truncacion: 100% de finalizacion en 370 semi-versos ciegos.
- Ejecucion en navegador via onnxruntime-web, sin GPU ni backend.
- Idiomas de salida: ingles; entrada: sanscrito (transliteracion IAST o similar segun el frontend de 62 simbolos).
- No soporta tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Digitalizacion de corpus sanscritos: procesar lotes de versos del DCS o de ediciones digitales para obtener segmentacion de sandhi y analisis morfologico estructurado, aprovechando el 93,63% de F1 en sandhi sobre obras no vistas.
- Herramienta de lectura asistida en el navegador: un lector de textos clasicos puede integrar el bundle ONNX de 40 MiB y ofrecer traduccion y analisis por verso en tiempo real (unos 0,25 s por segmento en movil), sin servidor.
- Investigacion en linguistica computacional del sanscrito: usar las salidas de lema y etiquetas morfologicas como capa de preprocesamiento para estudios de sintaxis o metrica, con la ventaja de que el modelo es pequeno y reproducible.
- Ensenanza de sanscrito: mostrar a estudiantes la separacion de sandhi y la anatomia paniniana de cada palabra junto a una traduccion de la frase, con glosas depuradas y consistentes.
- Verificacion de ediciones criticas: comparar los parses generados con los de Vidyut u otras fuentes para detectar discrepancias en compuestos raros o sandhi ambiguo.
- Aplicaciones offline de campo: investigadores que trabajan con manuscritos en entornos sin conectividad pueden desplegar el modelo en un portatil o telefono mediante ONNX Runtime.
- Preprocesamiento para pipelines de traduccion: generar analisis morfologico y glosas que alimenten un modelo mayor de traduccion sanscrito-ingles, reduciendo el coste de anotacion manual.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, sobre particiones retenidas de la fase 4 y el conjunto ciego Alpa-173:

| Benchmark | v0.1 (19,7M) | v0.2 (41,5M) | v0.3 (41,5M) |
|---|---:|---:|---:|
| Alpa-173 chrF / Word F1 (150 versos) | 0,4262 / 0,2855 | 0,4324 / 0,2975 | 0,4611 / 0,3381 |
| Alpa-173 finalizacion de frase (370 lineas) | 82,2% | 91,62% | 100,00% |
| Obras no vistas DCS chrF / Word F1 (672, 13 obras) | 0,5242 / 0,4663 | 0,5664 / 0,5156 | 0,5909 / 0,5355 |
| Sandhi F1 / lema / etiqueta morfologica (obras no vistas) | 92,18% / 82,62% / 84,76% | 92,13% / 83,71% / 84,87% | 93,63% / 87,60% / 87,49% |
| Sandhi sin espacios F1 / exacto (423) | 74,79% / 64,54% | 74,42% / 64,30% | 80,15% / 70,69% |
| Round-trip Vidyut test (1.405) | 94,88% | 94,66% | 93,95% |
| Round-trip Vidyut test_yaugika (2.138) | 87,28% | 88,12% | 86,11% |
| Yaugika chrF / Word F1 (2.138) | 0,8238 / 0,8132 | 0,8217 / 0,8105 | 0,8207 / 0,8094 |

No se han publicado resultados en benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) porque el modelo no esta disenado para esas tareas.

## Requisitos de hardware

- Inferencia en CPU: el bundle INT8 de 40,22 MiB funciona en un solo hilo de CPU de telefono, segun el autor.
- VRAM: no requiere GPU; en caso de ejecutarse en GPU el consumo seria minimo (inferior a 1 GB), pero no es el escenario previsto.
- GPU recomendadas: no aplica; cualquier GPU consumer (RTX 3060 o superior) ejecutaria el modelo sin problema, pero no aporta ventaja practica.
- Cabe en cualquier dispositivo con 100 MB de RAM libre, incluidos moviles de gama baja.
- Opciones de despliegue: onnxruntime-web (navegador), ONNX Runtime en Python/C++/Java, integracion en aplicaciones moviles via ONNX Runtime Mobile.
- Latencia: aproximadamente 0,25 s por segmento en dispositivo segun el autor; throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpa-Sense v0.3 | 41,5 M | no disponible | Morfologia y traduccion de sanscrito | Apache-2.0 | Hugging Face (ONNX) |
| Vidyut | no disponible | no disponible | Morfologia sanscrita y verificacion | MIT | GitHub (Ambuda) |
| Modelos de traduccion sanscrito-ingles de proposito general (p. ej. variantes de NLLB) | cientos de millones a miles de millones | cientos a miles de tokens | Traduccion generica | variable | Hugging Face |

Vidyut no es un modelo neuronal sino una libreria de reglas y datos morfologicos, por lo que la comparacion es funcional mas que arquitectonica: Alpa-Sense lo usa como oraculo de verificacion. Los modelos de traduccion genericos cubren mas idiomas pero no ofrecen segmentacion de sandhi ni analisis paniniano estructurado. No se dispone de datos de benchmarks comparativos directos con otras alternativas especializadas.

## Limitaciones y advertencias

- Alcance muy restringido: solo sanscrito e ingles, y solo tareas de analisis y traduccion; no es un modelo conversacional ni de proposito general.
- Riesgo de alucinacion en glosas y traducciones de pasajes idiomaticos o muy poco frecuentes; el propio autor documenta correcciones de homonimos en v0.3, lo que indica que versiones anteriores tenian errores de este tipo.
- El rendimiento en sandhi sin espacios (80,15% F1) sigue siendo notablemente inferior al de texto con espacios (93,63%), por lo que entradas sin segmentar requieren revision.
- La verificacion round-trip contra Vidyut baja ligeramente en v0.3 respecto a v0.2 (93,95% frente a 94,66% en test), una regresion pequena que conviene tener en cuenta.
- El vocabulario esta podado a 8.192 tokens, lo que limita la cobertura de formas raras o hapax.
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende de datos DCS (CC-BY-4.0) y Monier-Williams (dominio publico); conviene revisar la atribucion de las fuentes de datos.
- No hay garantias de produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face, sin validacion independiente de terceros.
- Las etiquetas especiales del formato CoT (sense-first) son internas; integrarlas mal en un pipeline puede degradar la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/77ethers/alpa-sense
- Repositorio y demo: https://github.com/77ethers/Alpa
- Demo en navegador: https://alpa.blog/sense/
- Decoder base Flan-T5-small: https://huggingface.co/google/flan-t5-small
- Vidyut (oraculo morfologico): https://github.com/ambuda-org/vidyut
- Digital Corpus of Sanskrit: https://github.com/OliverHellwig/sanskrit
- Dataset de referencia epica: https://huggingface.co/datasets/pari-kulkarni/itihasa-sanskrit-en-filtered
- Modelo auxiliar de auditoria: https://huggingface.co/Qwen/Qwen3-235B-A22B-Instruct-2507
