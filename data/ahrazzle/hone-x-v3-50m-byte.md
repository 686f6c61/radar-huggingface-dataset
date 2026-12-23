# ahrazzle/Hone-X-v3-50M-Byte

## Resumen

Hone-X v3 50M Byte es un modelo de lenguaje de 50.050.560 parámetros desarrollado por el usuario ahrazzle, entrenado desde cero para predecir el siguiente byte sobre texto crudo (representación byte-level) en lugar de tokens subword. Su rasgo más distintivo es que prescinde por completo de capas de atención: en su lugar mantiene un estado de trabajo constante de 56 bytes por flujo (28 direcciones int16), independiente de la longitud del contexto, lo que elimina el KV cache de crecimiento lineal típico de los transformers.

La arquitectura se apoya en un "integer forward grid": toda la computación se ejecuta en aritmética entera en lugar de coma flotante, lo que hace la inferencia exacta y reproducible y encaja con pesos empaquetados de muy baja precisión. El binario de inferencia empaquetado ocupa 12,31 MiB (2,0635 bits por peso) gracias a proyecciones ocultas de cuatro niveles, matrices de refinamiento ternario y pesos de lectura en int8. Está pensado explícitamente para investigación sobre modelos de estado constante e inferencia en streaming, no para chat ni seguimiento de instrucciones.

Su relevancia actual es experimental: demuestra que, a igualdad de almacenamiento (~12,3 MiB), un modelo byte-level sin atención supera a una línea base de atención de 2 bits en 0,1592 bits por byte en WikiText-103 y consume un 18,6 % menos de energía de entrenamiento, aunque con 2x-15x más memoria un modelo de atención en INT4 o BF16 sigue siendo más preciso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zero-attention, byte-level, estado constante (56 bytes por flujo), integer-forward grid |
| Parametros totales | 50.050.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el estado es constante independientemente del contexto; entrenado con context=1024) |
| Tipos de cuantizacion | Empaquetado nativo a 2,0635 bits por peso (proyecciones de 4 niveles, refinamiento ternario, lectura int8); checkpoint maestro FP32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint FP32 maestro) y binario empaquetado propio `hone-x-v3-50m.bin` de 12.910.096 bytes |

## Arquitectura y entrenamiento

El modelo sustituye el mecanismo de atención por un resumen de estado fijo de 56 bytes (28 direcciones int16) que se actualiza a medida que llega cada byte. No existe KV cache: la memoria de inferencia por flujo no crece con la longitud de la entrada. Toda la forward pass se ejecuta sobre una rejilla de aritmética entera, lo que garantiza resultados exactos y repetibles y permite almacenar los pesos en formatos de muy baja precisión sin pérdida de determinismo. Las proyecciones ocultas se guardan en cuatro niveles de detalle con una corrección ternaria (tres valores) sobre el nivel base, y la capa de salida (readout) se almacena en enteros de 8 bits.

El entrenamiento se realizó desde cero sobre flujos de bytes UTF-8 crudos y disjuntos de WikiText-103: 33.554.432 bytes de entrenamiento y 1.144.248 bytes de validación, con splits verificados por SHA-256. Se ejecutaron 2.000 pasos con context=1024, batch=8, acumulación=2 (16.384 bytes por paso, 32.768.000 bytes vistos en total), semilla 17 y autocast bf16 sobre una NVIDIA H200 SXM. La línea base de comparación es un transformer causal con RoPE de parámetros equivalentes (50.052.864, d=768, profundidad 10, 12 cabezas) entrenado con los mismos datos y ajustes. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto a nivel de byte: predice el siguiente byte sobre texto UTF-8 crudo, sin tokenizador subword.
- Modelado de lenguaje y cálculo de perplejidad/bits por byte (BPB) sobre corpus como WikiText-103.
- Inferencia en streaming con estado constante: procesa entradas arbitrariamente largas con 56 bytes de estado por flujo.
- Ejecución en aritmética entera exacta y reproducible mediante el runtime pure-Python incluido (`honex/`).
- Carga del binario empaquetado de 12,31 MiB o del checkpoint FP32 maestro.
- No soporta tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo thinking.
- No está entrenado para chat ni seguimiento de instrucciones; solo inglés.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como referencia reproducible para estudiar modelos de estado constante frente a transformers con KV cache, gracias a su rejilla integer-forward y a los receipts de entrenamiento publicados.
- Inferencia en streaming con memoria acotada: al mantener 56 bytes de estado por flujo, es adecuado para experimentos de procesamiento continuo de flujos de bytes donde el coste de memoria no debe crecer con la longitud de la entrada.
- Evaluación de compresión extrema de pesos: su empaquetado a 2,0635 bits por peso (proyecciones de 4 niveles, refinamiento ternario, readout int8) permite estudiar el compromiso entre tamaño, precisión (BPB) y energía de entrenamiento.
- Benchmarking de eficiencia energética: los datos de NVML en H200 (10,758 Wh, 844,9 B/J) permiten reproducir comparativas de bytes por julio frente a líneas base de atención.
- Docencia y divulgación sobre modelado byte-level: un modelo de 50M con runtime pure-Python facilita explicar tokenización, estado recurrente y cuantización sin infraestructura pesada.
- Prototipado de runtimes de inferencia empaquetada: el binario único de 12,31 MiB y el runtime `honex/` sirven para validar cargadores y formatos de pesos de muy baja precisión.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni aplicaciones conversacionales.

## Benchmarks y rendimiento

Resultados del benchmark emparejado de 50M en NVIDIA H200 SXM sobre WikiText-103 (1.143.808 bytes de validación retenidos):

| Modelo (50M, parametros emparejados) | Almacenamiento de inferencia | Estado por flujo | Velocidad de entrenamiento H200 | Energia de entrenamiento H200 | BPB validacion (menor es mejor) |
|---|---:|---:|---:|---:|---:|
| Hone-X v3 50M (integer-forward nativo) | 12,31 MiB (2,0635 bpw) | 56 bytes (O(1)) | 397.184 B/s | 10,758 Wh (844,9 B/J) | 1,8439 |
| RoPE 50M INT2 (PTQ por fila de 4 niveles, almacenamiento emparejado) | 12,5 MiB | KV cache O(L) | 389.088 B/s | 13,213 Wh (686,2 B/J) | 2,0032 (+0,1592 peor) |
| RoPE 50M INT4 (2,03x mas almacenamiento) | 25,0 MiB | KV cache O(L) | 389.088 B/s | 13,213 Wh | 1,7193 |
| RoPE 50M FP32 / BF16 (15,5x / 7,75x mas almacenamiento) | 191 MiB / 100,1 MiB | KV cache O(L) | 389.088 B/s | 13,213 Wh | 1,7129 |

Conclusiones declaradas por el autor: a igualdad de almacenamiento (~12,3-12,5 MiB), Hone-X v3 50M mejora en 0,1592 BPB a la línea base de atención de 2 bits, elimina el KV cache O(L) y consume un 18,6 % menos de energía de entrenamiento (+23,1 % bytes/julio). Con 2x-15x más memoria, el modelo de atención en INT4 o BF16 obtiene menor perplejidad. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~12,31 MiB para el binario empaquetado (2,0635 bpw) y ~191 MiB para el checkpoint FP32 maestro; el estado por flujo añade solo 56 bytes.
- GPU recomendadas: NVIDIA H200, única plataforma citada en la documentación del modelo; el runtime pure-Python incluido se ha validado en esa GPU.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; el modelo está descrito para ejecutarse en H200.
- Opciones de despliegue: runtime pure-Python propio (`honex/`) con el binario empaquetado o el checkpoint FP32; la ruta CUDA eager es la fiable, ya que torch.compile falla actualmente en el código de enrutamiento. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se reportan 397.184 bytes/s en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / estado | Calidad (WikiText-103 BPB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hone-X v3 50M Byte | 50.050.560 | Estado constante de 56 bytes por flujo | 1,8439 (12,31 MiB) | Apache 2.0 | Hugging Face (139 descargas) |
| RoPE 50M INT2 (línea base del autor) | 50.052.864 | KV cache O(L) | 2,0032 (12,5 MiB) | No disponible | Línea base interna del benchmark, no publicada como modelo |
| RoPE 50M INT4 / BF16 (línea base del autor) | 50.052.864 | KV cache O(L) | 1,7193 / 1,7129 (25 MiB / 100,1 MiB) | No disponible | Línea base interna del benchmark, no publicada como modelo |

No se dispone de comparación con otros modelos públicos de 50M en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni de seguimiento de instrucciones; el autor lo restringe explícitamente a investigación.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Con 2x-15x más memoria, un transformer de atención en INT4 (1,7193 BPB) o BF16 (1,7129 BPB) es más preciso que Hone-X v3 50M (1,8439 BPB).
- La longitud de contexto no está especificada; el entrenamiento usó context=1024 y el estado es constante, pero no se documenta el comportamiento en contextos largos.
- torch.compile falla en el código de enrutamiento; la ruta CUDA eager es la única fiable según el autor.
- El runtime es pure-Python y solo se ha validado en H200; no hay soporte documentado para vLLM, llama.cpp, Ollama ni GPU de consumo.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- La telemetría de energía se etiqueta como provisional (NVML de datacenter) y el estado de alimentación aparece como `UNCON` (truncado en la información disponible).
- Modelo con 0 likes y 139 descargas: adopción mínima y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Hone-X-v3-50M-Byte
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
