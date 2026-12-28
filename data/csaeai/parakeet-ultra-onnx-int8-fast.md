# CSAEAI/parakeet-ultra-onnx-int8-fast

## Resumen

CSAEAI/parakeet-ultra-onnx-int8-fast es una conversión a ONNX con cuantización int8 del modelo de reconocimiento automático del habla Parakeet Ultra de Moondream (a su vez un post-entrenamiento de parakeet-tdt-0.6b-v3 de NVIDIA). Su objetivo es ejecutar transcripción de voz en procesadores sin GPU, manteniendo los pesos originales redondeados a 8 bits sin reentrenamiento. La arquitectura es NeMo Conformer con decodificación TDT (Token-and-Duration Transducer) y soporta 25 idiomas europeos.

El modelo aplica dos optimizaciones concretas sobre el encoder: convierte 48 convoluciones puntuales (originalmente en coma flotante tras desplegar sus pesos en cada frase) en productos matriciales de 8 bits con una escala por canal, y sustituye el cálculo repetido de la proyección de posiciones en 24 capas por una tabla precalculada. Según las mediciones del autor, obtiene una tasa de error inferior a la variante int8 estándar de parakeet-tdt-0.6b-v3 en francés con acentos africanos (3,8 % frente a 6,1 %) y en inglés con acentos variados (14,1 % frente a 14,9 %), y es aproximadamente un 10 % más rápido en CPU con AVX2.

Es relevante ahora porque permite desplegar transcripción multilingüe de calidad en entornos de CPU (VPS, portátiles, servidores sin aceleración), con un repositorio de solo 0,6 GB y licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificación TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (según el modelo base parakeet-tdt-0.6b-v3); no disponible el recuento exacto de la variante ultra |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 segundos de audio por inferencia (límite explícito; los audios más largos deben cortarse en pausas) |
| Tipos de cuantizacion | int8 (una escala por canal en las convoluciones puntuales del encoder) |
| Idiomas soportados | 25 idiomas europeos: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX int8 (encoder-model.int8.onnx, decoder_joint-model.int8.onnx, nemo128.onnx, vocab.txt) |

## Arquitectura y entrenamiento

El modelo parte de parakeet-tdt-0.6b-v3 de NVIDIA, basado en NeMo Conformer con decodificación TDT, sobre el que Moondream realizó un post-entrenamiento para obtener parakeet-ultra. CSAEAI no reentrena: parte del export ONNX de Olicorne (revisión 1024c48eabd5238be40858ec784ddd2c67ab0a5a) y modifica únicamente el encoder. El decoder, nemo128.onnx y vocab.txt son ficheros idénticos a los de Olicorne.

Las dos modificaciones del encoder consisten en sustituir 48 convoluciones puntuales en coma flotante por productos matriciales int8 con una escala por canal, y en convertir la proyección de posiciones, que se recalculaba en cada frase a lo largo de 24 capas pese a depender solo de la longitud, en una tabla precomputada. No se dispone de datos sobre el corpus de entrenamiento, el número de tokens de audio, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Transcripción automática de voz (ASR) multilingüe en 25 idiomas europeos, con salida de palabras con marcas de tiempo mediante decodificación TDT.
- Ejecución en CPU sin GPU: requiere únicamente ONNX Runtime, con rendimiento optimizado para procesadores con AVX2 (y previsiblemente mejor en los que tienen VNNI, no medido).
- Compatibilidad directa de entradas y salidas con los exports ONNX habituales de Parakeet v3, lo que facilita su integración en pipelines existentes.
- Procesamiento por fragmentos de hasta 32 segundos de audio.
- No se mencionan capacidades de traducción, diarización de hablantes, detección de emociones ni tool calling en la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte grabaciones en texto en máquinas sin GPU, por ejemplo portátiles de oficina o servidores de bajo coste, cortando el audio en pausas para respetar el límite de 32 segundos.
- Subtitulado y vídeo multilingüe: gracias a las palabras con marcas de tiempo propias de TDT, se pueden generar subtítulos sincronizados en los 25 idiomas soportados y luego traducirlos con un modelo de texto aparte.
- Atención al cliente con transcripción en directo: en centralitas o servicios telefónicos desplegados en CPU, el modelo puede transcribir llamadas en tiempo real por fragmentos de 32 segundos y alimentar un sistema de análisis o búsqueda posterior.
- Archivado y búsqueda de audio en intranet: transcripción batch de grabaciones (podcasts corporativos, cursos, llamadas) en servidores sin GPU para habilitar búsqueda por texto sobre el contenido hablado.
- Asistentes de voz y dictado en aplicaciones de escritorio: integración local con ONNX Runtime en Windows/Linux/Mac sin depender de la nube, con latencia reducida al ejecutarse en el propio dispositivo.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con dificultades auditivas en entornos educativos o institucionales, aprovechando la licencia CC BY 4.0 y el tamaño reducido (0,6 GB) que permite desplegar en equipos modestos.

## Benchmarks y rendimiento

El autor reporta mediciones sobre 438 frases de tres colecciones públicas (African Accented French / SLR57, MInDS-14 de telefonía y EdAcc de acentos ingleses), con decodificación greedy y tasa de palabras erróneas (WER), comparando con istupakov/parakeet-tdt-0.6b-v3-onnx (int8). El intervalo es un bootstrap al 95 % sobre frases de la diferencia.

| Conjunto | parakeet v3 int8 | Este modelo | Diferencia |
|---|---|---|---|
| Francés con acentos africanos (110 frases) | 6,1 % | 3,8 % | −2,3 (−4,9 a −0,4) |
| Francés de Francia, telefonía (110 frases) | 16,4 % | 16,4 % | −0,1 (−0,7 a +0,6) |
| Inglés con acentos variados (218 frases) | 14,9 % | 14,1 % | −0,8 (−1,6 a −0,1) |

Velocidad: transcripción completa de 74 pares alternados en un procesador de portátil (AVX2, 3 hilos), el modelo tarda 0,895 veces lo que la variante v3 int8 (intervalo 0,844 a 0,923). Los otros 23 idiomas no se midieron en esta ficha y se remite a las cifras de los autores originales.

## Requisitos de hardware

- VRAM/RAM: solo CPU es viable; el repositorio completo ocupa 0,6 GB (encoder int8 de unos 605 MB, decoder int8 de unos 18 MB, nemo128 de unos 140 KB y vocab.txt de unos 94 KB), por lo que se necesita aproximadamente 1 GB de RAM libre durante la inferencia.
- GPU recomendadas: no se requieren; el modelo está pensado para procesadores sin tarjeta gráfica. Si se dispone de GPU, no se han publicado cifras.
- CPU: procesador con AVX2 es la referencia medida (3 hilos); procesadores con VNNI probablemente obtendrán mejor rendimiento, pero no se ha cuantificado.
- Cabe en cualquier equipo de consumo y servidor: portátiles, mini-PC, VPS y Raspberry Pi de gama media (por tamaño; velocidad no medida).
- Opciones de despliegue: ONNX Runtime (librería onnx); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son el formato previsto.
- Latencia y throughput: en el equipo de prueba, aproximadamente 0,895 × la duración del audio procesado por la variante v3 int8, es decir, ligeramente más rápido que tiempo real en CPU con AVX2 y 3 hilos (comparación relativa, no absoluta).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Cuantización | Idiomas | Licencia | Notas de rendimiento |
|---|---|---|---|---|---|---|
| CSAEAI/parakeet-ultra-onnx-int8-fast (este) | 0,6 B (base) | 32 s | int8 | 25 europeos | CC BY 4.0 | WER 3,8 % FR-África, 14,1 % EN variado; 0,895× tiempo vs v3 int8 |
| istupakov/parakeet-tdt-0.6b-v3-onnx (int8) | 0,6 B | no disponible en la información | int8 | no disponible | no disponible | WER 6,1 % FR-África, 14,9 % EN variado; referencia de velocidad |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible en la información | no aplica (original) | 25 europeos | CC BY 4.0 | Modelo original de NVIDIA; cifras de referencia de los autores originales |
| moondream/parakeet-ultra | no disponible | no disponible en la información | no aplica | 25 europeos (según la model card) | CC BY 4.0 | Modelo base sobre el que se construye esta variante |

## Limitaciones y advertencias

- Límite estricto de 32 segundos de audio por inferencia; los audios más largos deben cortarse en pausas, lo que puede degradar la precisión si el corte parte palabras o frases.
- Solo se han medido tres conjuntos de evaluación (francés africano, francés telefónico y varios acentos de inglés); no hay mediciones para los otros 23 idiomas en esta ficha.
- Las mejoras de WER respecto a v3 int8 son pequeñas en inglés (−0,8 puntos) y nulas en francés telefónico (−0,1 puntos, con intervalo que cruza el cero); no debe asumirse una superioridad general.
- La medición de velocidad se realizó en una sola máquina con AVX2 y 3 hilos; en procesadores con VNNI u otras configuraciones los resultados pueden variar.
- El modelo puede presentar sesgos derivados de los datos de entrenamiento de los modelos base (no detallados en la información disponible) y errores en audio con ruido de fondo, hablantes superpuestos o acentos poco representados.
- Riesgo de alucinación y errores de puntuación o de nombres propios propio de los modelos ASR; se recomienda validación humana en dominios sensibles.
- Licencia CC BY 4.0: permite uso comercial y modificación con atribución a los autores originales (NVIDIA, Moondream, Olicorne y CSAEAI). Los autores originales no avalan esta conversión.
- No se han publicado figuras de latencia absoluta, consumo de memoria en distintos tamaños de entrada ni pruebas en GPU; en producción habrá que medirlas con el hardware objetivo.

## Enlaces

- https://huggingface.co/CSAEAI/parakeet-ultra-onnx-int8-fast
- https://huggingface.co/moondream/parakeet-ultra
- https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx
- https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- https://creativecommons.org/licenses/by/4.0/
