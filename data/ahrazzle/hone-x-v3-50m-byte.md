# ahrazzle/Hone-X-v3-50M-Byte

## Resumen

Hone-X v3 50M Byte es un modelo de lenguaje de 50.050.560 parámetros desarrollado por el usuario ahrazzle y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una arquitectura de investigación entrenada desde cero que opera a nivel de byte (raw byte-level): lee texto como bytes UTF-8 sin tokenizador y predice el siguiente byte. Su rasgo más distintivo es la ausencia total de capas de atención ("zero-attention"), sustituidas por un estado constante de 56 bytes por stream (28 direcciones int16), independiente de la longitud del contexto.

El modelo se entrena nativamente sobre una rejilla de cómputo entero ("integer forward grid"), lo que hace la inferencia exacta y repetible, y se empaqueta en un binario de 12,31 MiB (2,0635 bits por peso) mediante proyecciones ocultas de cuatro niveles, matrices de refinamiento ternario y pesos de lectura int8. Está pensado para investigación en modelos de estado constante y streaming, no para chat ni seguimiento de instrucciones. Su relevancia actual radica en que demuestra una alternativa viable a la atención con caché KV de coste O(L), con una ganancia de 0,1592 BPB frente a una línea base de atención de 2 bits con almacenamiento equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sin atención (zero-attention), estado constante por stream; forward en aritmética entera |
| Parametros totales | 50.050.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el estado por stream es constante de 56 bytes, independiente de la longitud; el benchmark usa context=1024) |
| Tipos de cuantizacion | Binario empaquetado de 2,0635 bits por peso (proyecciones ocultas de 4 niveles, refinamiento ternario, lectura int8); checkpoint maestro FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint FP32 `model.safetensors`), binario empaquetado propio `hone-x-v3-50m.bin` |

## Arquitectura y entrenamiento

La arquitectura elimina por completo las capas de atención: en lugar de mantener una caché KV que crece con el contexto, el modelo conserva un resumen fijo de 56 bytes (28 direcciones int16) que se actualiza byte a byte. Todo el cómputo se ejecuta sobre una rejilla entera (integer forward grid), lo que evita la aritmética en coma flotante y garantiza resultados exactos y repetibles. El almacenamiento comprimido combina proyecciones ocultas de cuatro niveles de detalle con una corrección ternaria de tres valores sobre el nivel base, más una capa de lectura en int8.

El entrenamiento se realizó desde cero sobre flujos de bytes UTF-8 crudos y disjuntos de WikiText-103: 33.554.432 bytes de entrenamiento y 1.144.248 bytes de validación (divisiones verificadas por SHA-256). Se ejecutaron 2.000 pasos con context=1024, batch=8, acumulación=2 (16.384 bytes por paso, 32.768.000 bytes vistos), semilla 17, autocast bf16 y medición de energía por NVML en una NVIDIA H200 SXM. No se menciona uso de RLHF ni DPO. Como referencia pareada se entrenó una línea base de atención causal RoPE de parámetros equivalentes (50.052.864 parámetros, d=768, profundidad 10, 12 cabezas) con idéntico presupuesto y datos.

## Capacidades

- Generación de texto a nivel de byte: predice el siguiente byte sobre texto UTF-8 crudo, sin tokenizador.
- Modelado de lenguaje y estimación de probabilidad por byte (BPB), métrica principal reportada.
- Inferencia en streaming con estado constante: el consumo de memoria no crece con la longitud de la entrada.
- Cómputo entero determinista y repetible, adecuado para reproducibilidad experimental.
- Inferencia con pesos empaquetados de muy baja precisión (2,0635 bits por peso) mediante runtime propio en Python puro.
- No soporta tool calling ni function calling (no disponible en la documentación).
- No soporta modo agente ni razonamiento multi-paso (el autor indica explícitamente que no es para chat ni seguimiento de instrucciones).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni etiquetas think.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como referencia reproducible para estudiar modelos de estado constante frente a atención causal con caché KV, gracias a su forward entero determinista y a los datos de entrenamiento verificados.
- Inferencia en streaming con memoria acotada: al mantener 56 bytes de estado por stream independientemente del contexto, es adecuado para procesar flujos largos de bytes en entornos con presupuesto de memoria estrictamente fijo.
- Evaluación de compresión extrema de pesos: el binario de 12,31 MiB con 2,0635 bits por peso permite estudiar el impacto de proyecciones de cuatro niveles y refinamiento ternario en la calidad del modelado.
- Benchmarking de eficiencia energética: los datos de entrenamiento en H200 (397.184 bytes/s, 10,758 Wh) sirven como línea base para comparar coste energético de arquitecturas alternativas.
- Prototipado de tokenizadores libres de vocabulario: al operar sobre bytes crudos, puede emplearse para experimentar con modelado de texto sin dependencias de tokenizador en idiomas o dominios con vocabulario abierto.
- Análisis de perplejidad por byte en corpus de investigación: útil para medir BPB en conjuntos como WikiText-103 y comparar con líneas base cuantizadas a 2 bits.
- Educación y divulgación técnica: su runtime en Python puro y su tamaño reducido facilitan explicar el funcionamiento de modelos de lenguaje de baja precisión y estado constante.

## Benchmarks y rendimiento

Resultados del benchmark pareado de 50M en NVIDIA H200 sobre WikiText-103 (1.143.808 bytes de validación retenidos):

| Modelo (50M, parámetros emparejados) | Almacenamiento de inferencia | Estado por stream | Velocidad de entrenamiento H200 | Energía de entrenamiento H200 | BPB de validación (menor es mejor) |
|---|---:|---:|---:|---:|---:|
| Hone-X v3 50M (integer-forward nativo) | 12,31 MiB (2,0635 bpw) | 56 bytes (O(1)) | 397.184 B/s | 10,758 Wh (844,9 B/J) | 1,8439 |
| RoPE 50M INT2 (PTQ por fila de 4 niveles, almacenamiento equivalente) | 12,5 MiB | Caché KV O(L) | 389.088 B/s | 13,213 Wh (686,2 B/J) | 2,0032 (+0,1592 peor) |
| RoPE 50M INT4 (2,03x más almacenamiento) | 25,0 MiB | Caché KV O(L) | 389.088 B/s | 13,213 Wh | 1,7193 |
| RoPE 50M FP32 / BF16 (15,5x / 7,75x más almacenamiento) | 191 MiB / 100,1 MiB | Caché KV O(L) | 389.088 B/s | 13,213 Wh | 1,7129 |

Conclusiones reportadas por el autor: con almacenamiento equivalente (~12,3–12,5 MiB), Hone-X v3 50M supera a la línea base de atención de 2 bits en 0,1592 BPB, elimina la caché KV O(L) y consume un 18,6% menos de energía de entrenamiento (+23,1% bytes/J). Cuando se dispone de 2x–15x más almacenamiento, la línea base RoPE en INT4 (1,7193 BPB) o BF16 (1,7129 BPB) obtiene menor perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el binario empaquetado ocupa 12,31 MiB (2,0635 bits por peso) más el estado de 56 bytes por stream; el checkpoint maestro FP32 en safetensors ocupa aproximadamente 0,2 GB en el repositorio.
- GPU recomendadas: la documentación cita ejecución en NVIDIA H200; no se especifican otras GPU recomendadas.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo; el runtime incluido es Python puro y no se confirma soporte en RTX 4090 u otras.
- Opciones de despliegue: runtime propio en Python puro (`honex/`) con el binario empaquetado de streaming o el checkpoint FP32 exacto. La ruta CUDA eager es la fiable, ya que torch.compile falla actualmente en el código de enrutamiento. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se reportan 397.184 bytes/s en H200.

## Comparativa con modelos similares

| Modelo | Parámetros | Almacenamiento | Estado/contexto | BPB WikiText-103 | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| Hone-X v3 50M Byte | 50.050.560 | 12,31 MiB (2,0635 bpw) | 56 bytes constantes | 1,8439 | Apache 2.0 | Hugging Face (safetensors + binario) |
| RoPE 50M INT2 (línea base emparejada) | 50.052.864 | 12,5 MiB | Caché KV O(L) | 2,0032 | No disponible | Benchmark interno del autor |
| RoPE 50M INT4 (línea base emparejada) | 50.052.864 | 25,0 MiB | Caché KV O(L) | 1,7193 | No disponible | Benchmark interno del autor |
| RoPE 50M BF16 (línea base emparejada) | 50.052.864 | 100,1 MiB | Caché KV O(L) | 1,7129 | No disponible | Benchmark interno del autor |

No se dispone de comparativas con otros modelos públicos de 50M en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni de seguimiento de instrucciones; su uso previsto es la investigación.
- Solo soporta inglés; el entrenamiento se realizó sobre bytes UTF-8 de WikiText-103 en inglés.
- El checkpoint empaquetado de 12,31 MiB es menos preciso que modelos de atención con más memoria: INT4 (1,7193 BPB) y BF16 (1,7129 BPB) obtienen mejor perplejidad.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; al ser un modelo de modelado de lenguaje sin alineación (sin RLHF/DPO documentado), no hay garantías de salida fiable.
- La ruta de compilación `torch.compile` falla en el código de enrutamiento; debe usarse CUDA eager.
- Los datos de telemetría energética se describen como provisionales (NVML de centro de datos, con estado de energía no controlable).
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- El estado constante de 56 bytes limita la retención de información a largo plazo en comparación con una caché KV completa.
- El repositorio tiene muy poca adopción (47 descargas, 0 likes); no hay validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Hone-X-v3-50M-Byte
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
