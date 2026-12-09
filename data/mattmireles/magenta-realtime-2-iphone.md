# mattmireles/magenta-realtime-2-iphone

## Resumen

Magenta RealTime 2 para iPhone es una conversión a Core ML del modelo `mrt2_small` de Google DeepMind (230 millones de parámetros), orientada a la generación de música en tiempo real directamente en el Neural Engine de dispositivos Apple. El autor del port, mattmireles, fragmenta el modelo original en tres grafos Core ML independientes y asigna cada uno al motor de ejecución que mejor le conviene: el transformer temporal y el decodificador de códec van al Neural Engine (ANE), mientras que el transformer de profundidad se ejecuta en CPU. El resultado declarado es de diez minutos de generación musical estéreo continua a 48 kHz en un iPhone 15 Pro Max (A17 Pro) a 1,03× tiempo real, sin underruns y sin trabajo de GPU por parte de la aplicación.

El interés técnico del trabajo no está en el modelo base, sino en la metodología de conversión y despliegue: el autor documenta que el obstáculo real para compilar en el ANE no es la atención sino la mutación de estado dentro del grafo, que las activaciones del decodificador exceden el rango de FP16 y que el coste de cada recorrido de pesos fija un suelo de latencia. Estas conclusiones se recogen en los artículos *Surgical Inference* y *Throughput Is Not Liveness*, enlazados desde el repositorio.

Es, por tanto, una ficha relevante para quien necesite evaluar inferencia de audio generativo en dispositivo, no para quien busque un modelo de propósito general: el alcance es música en streaming sobre iOS 18 / macOS 15, con licencia CC BY 4.0 y un repositorio de 1,3 GB que incluye pesos, recibos de validación y fixtures de referencia en MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `mrt2_small` de Magenta RealTime 2), exportado como tres grafos Core ML `mlprogram`: temporal, profundidad y decodificador SpectroStream |
| Parámetros totales | 230 M (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; el estado temporal se reinicia cada 10 s y se mantiene un búfer de audio de hasta ~21 s |
| Tipos de cuantización | FP16 (ANE y CPU) y FP32 (referencia y decodificador para A14); tabla de codebooks RVQ en F32 |
| Idiomas soportados | no disponible (modelo de audio; la condición de entrada es un vector de prompt, no texto multilingüe) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML `.mlpackage` (`mlprogram`), más `.bin` F32 para los codebooks RVQ |
| Modelo base | google/magenta-realtime-2 |
| Tamaño del repo | 1,3 GB |
| Librería | coreml |
| Destino mínimo | iOS 18 / macOS 15 |
| Pipeline | text-to-audio |
| Descargas / likes | 34 / 4 |

## Arquitectura y entrenamiento

El modelo base es un transformer autorregresivo para generación musical en streaming que opera sobre tokens de un códec neuronal (SpectroStream) con 12 niveles de RVQ. La conversión a Core ML descompone ese pipeline en cuatro etapas encadenadas: un paso temporal sin estado que produce el siguiente frame de 40 ms con 48 cachés K/V gestionadas por el host en un anillo de 41 frames; un rollout de profundidad que muestrea los 12 niveles RVQ en una sola predicción a partir de ruido Gumbel generado en el host; un gather de codebooks en CPU; y un decodificador SpectroStream que se ejecuta cada 12 frames sobre una ventana de 25 frames, seguido de iSTFT y overlap-add en el host.

No se documenta en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). Sí se documentan tres hallazgos de ingeniería que condicionan el diseño: los grafos con `ct.StateType` multiframe fallan la compilación en ANE con error −14, por lo que el estado se externaliza como entradas y salidas ordinarias; las activaciones del decodificador exceden el rango FP16 y sin un reescalado exacto el resultado es NaN en CPU/GPU y aproximadamente 0 dB de SNR en ANE; y el coste mínimo por recorrido de pesos viene impuesto por bytes de peso divididos por ancho de banda de DRAM, de modo que el beneficio de FP16 proviene de reducir a la mitad esos bytes.

## Capacidades

- Generación de música estéreo a 48 kHz en streaming continuo, con frames de 40 ms.
- Condicionamiento mediante un vector de prompt precompilado en un Mac; el CFG queda incorporado en el momento del condicionamiento.
- Muestreo reproducible: RNG y ruido Gumbel permanecen en el host, lo que permite paridad a nivel de token y semillas reproducibles.
- Ejecución íntegra en dispositivo sin trabajo de GPU por parte de la aplicación en el A17 Pro.
- Reparto heterogéneo de cómputo entre Neural Engine y CPU según el grafo.
- No se documentan soporte de tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Instrumento musical en directo sobre iPhone: el modelo mantiene 1,03× tiempo real en A17 Pro con cero underruns, lo que permite usarlo como capa generativa acompañando una interpretación en escenario.
- Aplicaciones de creación musical en iOS sin conectividad: al ejecutarse íntegramente en el dispositivo, no requiere subir audio a la nube ni depender de red, útil en entornos con conectividad limitada.
- Prototipado de ideas musicales en movilidad: el búfer de hasta 21 s y el reinicio de estado cada 10 s permiten generar fragmentos acotados y exportarlos desde la app.
- Investigación en inferencia en dispositivo: los exportadores, el arnés de validación y los recibos de paridad del repositorio sirven para reproducir el reparto ANE/CPU y medir latencias por etapa.
- Evaluación de compilación Core ML en ANE: el material documenta el fallo de compilación con estado multiframe y su solución, útil para equipos que porten otros transformers a Core ML.
- Demostración educativa de decodificación de códec neuronal: la separación entre rollout RVQ, gather de codebooks y decodificador SpectroStream facilita explicar y depurar cada etapa por separado.
- Benchmark de precisión mixta: la comparación FP16 frente a FP32 del decodificador (38,8 dB en ventana reservada) sirve como caso de estudio de los límites de FP16 en ANE.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Velocidad frente a tiempo real | 1,03× | iPhone 15 Pro Max (A17 Pro), ejecución de 610 s |
| Latencias por frame de 40 ms | 11,2 ms (temporal) + 9,8 ms (profundidad) + 2,3 ms (decodificador) | p50 normalizado por iteración |
| Underruns | 0 | Ejecución de 610 s en A17 Pro |
| Reparto de coste en ANE | 1.000 | 10 de 10 lanzamientos en frío en ambos teléfonos |
| SNR del decodificador FP16 | 38,8 dB | Frente al decodificador FP32 en ANE del A17 Pro, ventana reservada |
| SNR del decodificador FP32 | 118,85 dB | Frente a la referencia MLX |
| Fallos del decodificador FP16 | 1 de 600 ventanas | Activaciones que exceden el rango FP16 tras el reescalado |
| Paridad del rollout FP32 | 0 de 900 discrepancias | Frente al muestreador de referencia |
| Rendimiento en iPhone 12 Pro (A14) | 0,90× tiempo real | Agota el audio en búfer a los 294 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 1,3 GB de repositorio; los `.mlpackage` empaquetados ocupan 366 MB (temporal), 74 MB (profundidad FP16), 148 MB (profundidad FP32), 68 MB (decodificador FP16) y 136 MB (decodificador FP32).
- VRAM: no aplica; la inferencia es en dispositivo con memoria unificada. No se dispone de cifras de memoria residente.
- GPU recomendadas: ninguna; el diseño evita explícitamente el trabajo de GPU. El cómputo se reparte entre Neural Engine (temporal y decodificador en A17 Pro) y CPU (profundidad y decodificador en A14).
- Cabe en hardware de consumo: sí, en iPhone 15 Pro Max (A17 Pro) a 1,03× tiempo real. En iPhone 12 Pro (A14) cae a 0,90× y agota el búfer a los 294 s.
- Opciones de despliegue: Core ML en iOS 18 / macOS 15; el repositorio incluye exportadores y arnés de validación. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 23,3 ms de cómputo por frame de 40 ms en A17 Pro, con margen de 16,7 ms por frame.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| magenta-realtime-2-iphone (este) | 230 M | estado reiniciado cada 10 s, búfer ~21 s | 1,03× tiempo real en A17 Pro; 0,90× en A14 | CC BY 4.0 | Core ML, iOS 18 / macOS 15 |
| google/magenta-realtime-2 | 230 M (variante `mrt2_small`) | no disponible | referencia MLX; emite muestras a o por encima de escala completa a los 600 s sin reinicio de estado | no disponible en la información proporcionada | Hugging Face, pesos originales |
| Decodificador SpectroStream FP32 de referencia | no disponible | ventana de 25 frames | 118,85 dB SNR frente a MLX | CC BY 4.0 (en este repo) | incluido en este repositorio |

No se dispone de datos de otros modelos comparables de generación musical en dispositivo en la información proporcionada.

## Limitaciones y advertencias

- El funcionamiento es con búfer, no en vivo: se acumulan hasta unos 21 s de audio en cola y el estado temporal se reinicia cada 10 s. Sin ese reinicio, la propia referencia MLX emite muestras a o por encima de escala completa a los 600 s.
- El decodificador FP16 es aproximado: 38,8 dB frente a FP32 y erróneo en ventanas cuyas activaciones exceden el rango FP16 tras el reescalado (1 de 600 en el escaneo del host).
- El decodificador FP16 no debe usarse en el ANE del A14; en ese dispositivo se emplea el decodificador FP32 en CPU.
- En iPhone 12 Pro (A14) el sistema no sostiene tiempo real y agota el búfer a los 294 s.
- El condicionamiento por prompt se compila una vez en un Mac; no hay entrada de texto libre en el dispositivo.
- Licencia CC BY 4.0: permite uso comercial con atribución; conviene verificar los términos del modelo base `google/magenta-realtime-2`, cuya licencia no consta en la información disponible.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática; al ser un modelo de audio, esas métricas no aplican directamente.
- El modelo tiene 34 descargas y 4 likes: validación externa muy limitada.
- La paridad y las cifras de rendimiento proceden de los recibos de validación del propio autor; no se han replicado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mattmireles/magenta-realtime-2-iphone
- Modelo base: https://huggingface.co/google/magenta-realtime-2
- Repositorio con exportadores y arnés de validación: https://github.com/mattmireles/magenta-realtime-2-iphone
- Artículo *Surgical Inference* (conversión y admisión, sección 5): enlazado desde el repositorio de GitHub
- Artículo *Throughput Is Not Liveness* (estudio de runtime extremo a extremo): enlazado desde el repositorio de GitHub
