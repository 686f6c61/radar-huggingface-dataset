# koidn/bs-roformer-sw-onnx-vocals

## Resumen

BS-RoFormer SW — Vocals (ONNX, 1-stem) es una exportación a formato ONNX del modelo de separación de fuentes musicales BS-RoFormer SW-Fixed, especializada exclusivamente en la extracción del canal de voces. Lo publica el usuario koidn como puerto del checkpoint original de enerjazzer/BS-ROFO-SW-Fixed, un duplicado de jarredou/BS-ROFO-SW-Fixed. El modelo resuelve una tarea concreta: aislar la pista vocal de una mezcla musical estéreo a 44,1 kHz, sin necesidad de GPU ni de frameworks de deep learning pesados.

La relevancia práctica está en su contrato de ejecución: es un grafo de máscaras, no un modelo de audio de extremo a extremo. Cada forward consume la STFT de un fragmento de 588.800 muestras (13,35 s) y devuelve una máscara compleja que el pipeline externo aplica antes de la ISTFT. Solo requiere onnxruntime, numpy y soundfile en tiempo de inferencia, lo que lo hace desplegable en CPU convencional.

El archivo contiene 51.039.176 de los 174.656.500 parámetros del checkpoint completo (solo la cabeza de voces), lo que supone entre 3,4 y 12,2 veces menos peso que la versión de 6 stems. Se ofrecen cuatro variantes: fp32 de referencia y tres cuantizaciones int8 con distintos compromisos de velocidad y fidelidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (transformer con atención de banda dividida) exportado como grafo ONNX de máscaras; opset 18 |
| Parámetros totales | 51.039.176 (subconjunto del checkpoint de 174.656.500) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 588.800 muestras (13,35 s) por chunk, T estático = 1151 |
| Tipos de cuantización | fp32, int8 weights-only block-32, int8 dinámico, int8 dinámico per-channel |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | unknown (desconocida) |
| Formato de pesos | ONNX (cuatro ficheros, con SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo subyacente es BS-RoFormer, una arquitectura transformer con atención de banda dividida (band-split) diseñada para separación de fuentes musicales. Esta exportación no reentrena nada: toma el checkpoint BS-ROFO-SW-Fixed y recorta el grafo para conservar únicamente la cabeza de voces, eliminando las otras cinco cabezas del modelo de 6 stems. El resultado es un grafo de máscaras que opera sobre STFT estéreo con n_fft 2048, hop 512, ventana Hann periódica de 2048 puntos, reflect-pad central de 1024 y STFT no normalizada; el bin DC se anula tras el enmascarado.

El procesamiento por chunks usa fragmentos de 588.800 muestras con num_overlap=2 (paso de 294.400 y crossfade lineal de 58.880 muestras, con normalización por contador). Las pistas de cualquier duración funcionan mediante reflect-pad en los bordes, verificado hasta 28,98 s (7 chunks). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO, ya que la model card no lo detalla. La innovación destacable es la cuantización int8 selectiva: en el grafo completo de 6 stems el error de cuantización por tensor se amplifica en la pila de 12 capas y destruye los stems casi silenciosos de guitarra y piano (correlación 0,79–0,85 frente al CLI), pero al eliminar esas cabezas el stem vocal restante se mantiene por encima del umbral de 0,999.

## Capacidades

- Extracción de la pista vocal de una mezcla musical estéreo a 44,1 kHz, con salida de una única máscara compleja por chunk.
- Separación de cualquier duración de pista mediante chunking con solapamiento y crossfade.
- Inferencia en CPU con onnxruntime 1.32 (probado), sin GPU ni CUDA.
- Cuatro variantes con distinto equilibrio fidelidad/velocidad: fp32 como referencia, int8wo block-32 para máxima fidelidad, int8dyn e int8dyn_pc para velocidad.
- Paridad de bits con el canal de voces del modelo de 6 stems en la variante fp32 (correlación 1,0 − 4,1e-13, max|d| 1,013e-5).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de audio.

## Casos de uso

- Eliminación de voces para karaoke: se procesa la mezcla con la variante int8dyn_pc y se usa la máscara para atenuar la voz, generando una pista instrumental utilizable en aplicaciones de karaoke o streaming.
- Creación de versiones a capela: extracción del stem vocal para remixes, versiones a capela o samples en producción musical, con fidelidad suficiente (SNR de 28–47 dB según variante) para masterización no crítica.
- Preprocesado para transcripción de letras: aislar la voz antes de pasarla a un sistema ASR mejora la relación señal-ruido y la precisión de la transcripción en canciones con instrumentación densa.
- Limpieza de samples para bibliotecas de sonido: separar voces de grabaciones para reutilizar o descartar componentes vocales en bancos de samples.
- Investigación en separación de fuentes: servir como referencia reproducible en CPU para comparar pipelines de separación sin depender de GPU.
- Despliegue en entornos con recursos limitados: al requerir solo onnxruntime, numpy y soundfile, puede integrarse en servicios de procesamiento por lotes en servidores sin acelerador.
- Análisis musical y musicología computacional: aislar la voz para estudiar melodía, prosodia o técnicas vocales en grabaciones.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad frente al CLI de producción q8_0 GGUF (BSRoformer.cpp) sobre dos clips estéreo:

| Variante | 8,391 s (corr / SNR) | 28,98 s (corr / SNR) | Corr de máscara vs fp32 | Velocidad |
|---|---|---|---|---|
| fp32 | 0,9999542 / 40,4 dB | 0,9999732 / 42,7 dB | referencia | 1,00× |
| int8wo block-32 | 0,9999759 / 43,2 dB | 0,9999892 / 46,7 dB | 0,9998721 | ~1,0× |
| int8dyn | 0,9992897 / 28,1 dB | 0,9994887 / 29,0 dB | 0,9956626 | ~1,24× |
| int8dyn per-channel | 0,9997065 / 32,3 dB | 0,9998275 / 34,4 dB | 0,9982422 | ~1,27× |

Las cuatro variantes superan el umbral de correlación 0,999 frente al CLI en ambas duraciones. La variante int8wo supera a fp32 frente al CLI porque incorpora los pesos q8_0 block-32 exactos del CLI.

Tiempos de forward por chunk en CPU x86 de 14 núcleos (WSL compartido), onnxruntime 1.32, 14 hilos, enable_cpu_mem_arena=0, warm 1+3:

| Variante | Forward por chunk (media / mínimo) |
|---|---|
| fp32 | 48,94 s / 47,96 s |
| int8wo block-32 | 49,43 s / 48,74 s (sin mejora: DQ → GEMM f32) |
| int8dyn | 39,35 s / 38,27 s |
| int8dyn per-channel | 38,58 s / 38,18 s |

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. Con la arena de memoria desactivada, un forward del grafo de 6 stems (709 MB) pico ~1,4 GB de RSS en lugar de ~10,4 GB.
- GPU: no requerida ni soportada en la configuración documentada; el modelo está pensado para onnxruntime CPU.
- Consumer GPU: no aplica en esta exportación.
- Despliegue: onnxruntime 1.32 (probado) con numpy y soundfile; el código de pipeline está en el repositorio de GitHub del autor.
- Latencia: ~38–49 s por chunk de 13,35 s de audio en un CPU de 14 núcleos, según variante; el throughput efectivo es de aproximadamente 0,27–0,35× tiempo real en ese hardware.
- Advertencia de memoria: con las opciones de sesión por defecto (arena de CPU activada, hilos intra-op = número de núcleos) el primer forward agotó la memoria de un host WSL de 14 núcleos y 16 GB (~14 GB RSS, exit 137). La corrección es `enable_cpu_mem_arena = False` y fijar `intra_op_num_threads`.

## Comparativa con modelos similares

| Modelo | Parámetros | Stems | Formato | Licencia | Ejecución |
|---|---|---|---|---|---|
| koidn/bs-roformer-sw-onnx-vocals | 51,0 M (solo voces) | 1 | ONNX | unknown | CPU (onnxruntime) |
| koidn/bs-roformer-sw-onnx | 174,7 M | 6 | ONNX | unknown | CPU (onnxruntime) |
| enerjazzer/BS-ROFO-SW-Fixed | 174,7 M | 6 | checkpoint original | no disponible | requiere framework DL |
| jarredou/BS-ROFO-SW-Fixed | 174,7 M | 6 | checkpoint original | no disponible | requiere framework DL |

La ventaja frente a las versiones de 6 stems es el tamaño (3,4–12,2× menor) y que la cuantización int8 no degrada la calidad del stem vocal, algo que sí ocurre en el grafo completo. No se dispone de datos de benchmarks de otros modelos de separación en la información proporcionada.

## Limitaciones y advertencias

- Licencia desconocida: no se puede asumir uso comercial sin verificar los términos del checkpoint original y de sus dependencias.
- Solo extrae voces: no separa batería, bajo, guitarra, piano ni otros stems; para eso hace falta el modelo de 6 stems.
- No es un modelo de extremo a extremo: requiere el pipeline externo (STFT → chunk/OA → máscara → zero-DC → ISTFT) del repositorio de código; usar el grafo aislado sin ese pipeline produce resultados incorrectos.
- Ventana fija: T estático de 1151 y chunks de 588.800 muestras; no hay ejes dinámicos.
- Riesgo de OOM en CPU con las opciones de sesión por defecto de onnxruntime; es obligatorio desactivar la arena de memoria en hosts con poca RAM.
- La cuantización int8 dinámica reduce el SNR hasta ~28 dB en el clip corto, inferior a fp32 (40,4 dB); para máxima fidelidad debe usarse int8wo block-32 o fp32.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni evaluación en géneros musicales concretos; el rendimiento puede variar en mezclas muy densas o con voces procesadas.
- El modelo base es un duplicado de un solo commit de jarredou/BS-ROFO-SW-Fixed, lo que limita la trazabilidad de la procedencia original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koidn/bs-roformer-sw-onnx-vocals
- Modelo complementario de 6 stems: https://huggingface.co/koidn/bs-roformer-sw-onnx
- Modelo base: https://huggingface.co/enerjazzer/BS-ROFO-SW-Fixed
- Repositorio de código, scripts de exportación y documentación: https://github.com/tehakal/bs-roformer-sw-onnx
- Análisis de cuantización: https://github.com/tehakal/bs-roformer-sw-onnx/blob/main/docs/quantization.md
- onnxruntime: https://onnxruntime.ai
