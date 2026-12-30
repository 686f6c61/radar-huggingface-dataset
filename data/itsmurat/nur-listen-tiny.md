# Itsmurat/nur-listen-tiny

## Resumen

Nur-Quran-Listen-Tiny (v2) es un modelo de reconocimiento automático de voz (ASR) en árabe especializado en el seguimiento en tiempo real de la recitación del Corán y en la generación de avisos fonéticos de Tajweed. Lo desarrolla el autor Itsmurat para la aplicación Nur Quran y se distribuye como un único fichero ONNX cuantizado a INT8 de 19,93 MB, pensado para ejecutarse íntegramente en el dispositivo del usuario (navegador mediante ONNX Runtime Web/WebAssembly o aplicaciones móviles), sin enviar audio a ningún servidor.

La versión 2 se entrenó con una mezcla centrada en aprendices reales (50 % de grabaciones de teléfono de conjuntos como tarteel-ai/tlog, RetaSy y sobolev210/quran-recitation-errors, 12 % de cadenas de palabras aisladas y 38 % de recitadores profesionales de EveryAyah), lo que corrige el principal fallo de la versión 1: su mala generalización a aprendices no profesionales. El modelo es relevante porque demuestra que un ASR causal de streaming de menos de 20 MB puede detectar errores de letra y vocalización con una precisión comparable a modelos alternativos más grandes y solo por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer causal (streaming, sin atención al futuro) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa en trozos de audio de 320 ms) |
| Tipos de cuantizacion | INT8 (fichero `nur_listen_tiny_v2.int8.onnx` de 19,93 MB) |
| Idiomas soportados | Árabe (recitación coránica) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8, exportado para ONNX Runtime Web con cargador `splitModel` de pesos externos) |

## Arquitectura y entrenamiento

El modelo es un Conformer causal de streaming: procesa el audio en fragmentos de 320 ms manteniendo estado interno para la recitación continua, de modo que no necesita reiniciar el contexto entre versículos. La cuantización INT8 reduce el tamaño a 19,93 MB y permite inferencia en CPU a 7,6 ms por fragmento (RTF = 0,024), apta para WebAssembly de un solo hilo.

El entrenamiento parte de la versión 1 (`best_full_fit18.pt`) y se continúa durante 130 minutos en una GPU L4 con una mezcla de datos equilibrada hacia el aprendiz: 50 % de grabaciones reales de teléfono de aprendices (tarteel-ai/tlog, RetaSy, sobolev210/quran-recitation-errors), 12 % de cadenas aleatorias de palabras coránicas aisladas (haidermasood99/quran_asr_final_wbw) para romper la autocorrección por secuencia de versículos y 38 % de recitadores profesionales de EveryAyah, con un 22 % de cadenas de varios versículos y pausas. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Reconocimiento de voz en árabe para recitación coránica, en streaming y en tiempo real.
- Seguimiento de la posición de recitación sobre el texto del Corán (alineación palabra a palabra) mediante el pipeline de la aplicación (`align.ts`, `hints.ts`, `judge.ts`).
- Detección de errores fonéticos: letras incorrectas, vocales incorrectas y errores exclusivos de Tajweed (madd, ghunnah), con indicación de la letra exacta a corregir.
- Avisos fonéticos de práctica de Tajweed (hint generation) con reducción de falsos avisos.
- Procesamiento continuo de varios versículos seguidos sin reiniciar el estado de streaming.
- Ejecución 100 % local en navegador (ONNX Runtime Web / WebAssembly) y en aplicaciones móviles.
- No se documentan capacidades de tool calling, agentes, visión ni audio general fuera del dominio coránico.

## Casos de uso

- Aprendizaje autónomo de recitación en navegador: el modelo corre en WebAssembly en el dispositivo del estudiante y compara su recitación con el texto coránico en tiempo real, resaltando la letra exacta que debe corregir (74,6 % de acierto exacto en letras erróneas sobre hablantes no vistos).
- Aplicaciones móviles de práctica de Tajweed sin conexión: al ocupar 19,93 MB en INT8 y no requerir servidor, se puede empaquetar en apps iOS/Android para uso sin red y con privacidad total (el audio no sale del dispositivo).
- Corrección de vocales y errores de Tajweed en escuelas coránicas: los indicadores de madd y ghunnah (84,1 % de separación entre errores de Tajweed y tomas correctas en el conjunto Al-Ikhlas) permiten dar retroalimentación automática a alumnos principiantes.
- Seguimiento de recitación de varios versículos: la baja tasa de error en cadenas de tres versículos sin reinicio de estado (2,92 % frente al 18,88 % de la v1) lo hace adecuado para sesiones continuas de recitación de suras completas.
- Evaluación formativa a gran escala: integrado en un servicio que solo recibe los eventos de alineación (no el audio), permite generar métricas de progreso por letra, vocal y regla de Tajweed para profesores.
- Prototipado de asistentes de voz en árabe restringidos al dominio coránico: como componente de ASR de bajísima latencia (RTF = 0,024) en demos web o extensiones de navegador.
- Benchmarking y validación de pipelines ASR en el dominio: sirve como referencia reproducible para comparar modelos de reconocimiento de recitación con errores anotados (por ejemplo, con `obadx/qdat_bench`).

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan la v2 con la v1 y con HisnLabs/tajweed-v2 en cuatro conjuntos retenidos:

| Conjunto de evaluación (aprendices no vistos) | Nur-Quran-Listen-Tiny v2 | v1 | HisnLabs / tajweed-v2 |
|---|---|---|---|
| Letras correctas oídas correctamente en aprendices reales por teléfono (mayor es mejor) | 85,2 % | 41,4 % | 81,3 % |
| Sonidos erróneos frente a transcripción humana, `qdat_bench`, 159 aprendices (menor es mejor) | 11,35 % | 14,97 % | 9,0 % |
| Vocal errónea puntuada peor que una toma correcta, Al-Ikhlas (mayor es mejor) | 83,6 % | 84,0 % | 86,5 % |
| Error solo de Tajweed puntuado peor que una toma correcta, Al-Ikhlas (mayor es mejor) | 84,1 % | 82,6 % | 87,5 % |
| Sonidos erróneos en tres versículos seguidos sin reinicio (menor es mejor) | 2,92 % | 18,88 % | 3,78 % |
| Tamaño INT8 y streaming en vivo | 19,93 MB, en vivo (320 ms) | 19,93 MB, en vivo (320 ms) | 23,17 MB, solo por lotes |

Evaluación en el runtime WASM real de la aplicación (`onnxruntime-web 1.31.1`, un solo hilo, con pipeline de alineación y avisos):

| Benchmark WASM en producción | v2 + quran-asr-tiny (39 MB) | v2 solo (20 MB) | v1 + quran-asr-tiny (39 MB) | tajweed-v2 + quran-asr-tiny (42 MB) |
|---|---|---|---|---|
| RetaSy no visto (teléfonos): palabras correctas | 94,1 % (208/221) | 83,3 % (184/221) | 92,8 % (205/221) | 95,5 % (211/221) |
| RetaSy no visto: letras erróneas cercanas detectadas | 81,5 % (141/173) | 93,1 % | 22,0 % (38/173) | 65,3 % (113/173) |
| RetaSy no visto: letra exacta resaltada | 74,6 % (129/173) | 74,6 % | 12,1 % (21/173) | 59,0 % (102/173) |
| RetaSy no visto: letras erróneas lejanas detectadas | 82,3 % (177/215) | 93,5 % | 47,9 % (103/215) | 75,3 % (162/215) |
| RetaSy no visto: vocales erróneas detectadas | 81,0 % (145/179) | 89,9 % | 22,3 % (40/179) | 73,7 % (132/179) |

El autor también indica 42 % menos de avisos falsos (23 frente a 40 en 221 palabras) y una inferencia WASM entre un 20 % y un 38 % más rápida respecto a la comparativa.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; 19,93 MB en INT8, ejecutable en CPU.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizó en una GPU L4 (130 minutos).
- Cabe en cualquier dispositivo: CPU de portátil, teléfono o navegador; inferencia en CPU de 7,6 ms por fragmento de 320 ms (RTF = 0,024).
- Opciones de despliegue: ONNX Runtime Web / WebAssembly (con `onnxruntime-web 1.31.1` y el cargador `splitModel` de pesos externos), aplicaciones móviles con ONNX Runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: streaming en vivo con latencia de fragmento de 320 ms y 7,6 ms de cómputo por fragmento; el modo «v2 solo» alcanza tasas de detección superiores (93,1 % de letras cercanas detectadas) que la combinación con `quran-asr-tiny` (81,5 %).

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño INT8 | Contexto / modo | Rendimiento clave (aprendices no vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nur-Quran-Listen-Tiny v2 | Conformer causal, streaming | 19,93 MB | Streaming en vivo, 320 ms por fragmento | 85,2 % de letras correctas; 2,92 % de error en tres versículos | MIT | Hugging Face, ONNX |
| Nur-Quran-Listen-Tiny v1 | Conformer causal, streaming | 19,93 MB | Streaming en vivo | 41,4 % de letras correctas; 18,88 % en tres versículos | MIT | Hugging Face |
| HisnLabs / tajweed-v2 | No disponible en la información | 23,17 MB | Solo por lotes | 81,3 % de letras correctas; 3,78 % en tres versículos | No disponible | Usado en la comparativa del autor |

## Limitaciones y advertencias

- El modelo está restringido al árabe coránico: no es un ASR general y puede degradarse fuera del dominio de la recitación.
- En el conjunto `obadx/qdat_bench` obtiene un 11,35 % de sonidos erróneos, frente al 9,0 % de tajweed-v2; en los conjuntos Al-Ikhlas queda por detrás en separación de errores de vocal (83,6 % frente a 86,5 %) y de Tajweed (84,1 % frente a 87,5 %).
- En modo solo (sin `quran-asr-tiny`) las métricas de detección son mejores, pero la tasa de palabras correctas baja al 83,3 % frente al 94,1 % de la combinación.
- Riesgo de falsos avisos: el autor reporta 23 avisos falsos en 221 palabras en su evaluación, no cero.
- La ventana de contexto no se documenta; el modelo trabaja por fragmentos de 320 ms con estado interno, por lo que los resultados en recitaciones muy largas sin pausas no están verificados más allá de tres versículos.
- Licencia MIT: no se indican restricciones comerciales, pero el autor no publica términos de atribución específicos para el uso de los datos de entrenamiento.
- El repositorio ocupa 0,2 GB en total (con pesos externos y ficheros auxiliares) aunque la inferencia use el fichero INT8 de 19,93 MB; las métricas de producción dependen del pipeline de la aplicación (ears.ts, align.ts, hints.ts, judge.ts), no solo del ONNX.

## Enlaces

- [Modelo en Hugging Face: Itsmurat/nur-listen-tiny](https://huggingface.co/Itsmurat/nur-listen-tiny)
- [Aplicación Nur Quran](https://app.nurquran.org)
- [Conjunto de datos obadx/qdat_bench](https://huggingface.co/datasets/obadx/qdat_bench)
- [Conjunto Surah Al-Ikhlas Error Detection (Mendeley Data)](https://data.mendeley.com/datasets/sxtmmr6mvk/1)
