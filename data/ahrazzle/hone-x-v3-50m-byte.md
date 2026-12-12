# ahrazzle/Hone-X-v3-50M-Byte

## Resumen

Hone-X v3 50M Byte es un modelo de lenguaje de 50.050.560 parámetros entrenado desde cero por el autor independiente ahrazzle (Moissanite Labs) sobre bytes UTF-8 en crudo, sin tokenizador BPE. Su rasgo definitorio es una arquitectura sin capas de atención ("zero-attention") con un estado de inferencia estrictamente constante de 56 bytes por flujo (28 direcciones de slot en int16), independiente de la longitud de contexto, lo que elimina por completo la caché KV de complejidad O(L).

El modelo se distribuye en dos formatos: un checkpoint maestro exacto en FP32 (model.safetensors, ligado a config.json mediante un hash SHA-256) y un binario de inferencia empaquetado de 12.910.096 bytes (12,31 MiB, 2,0635 bits por peso) que combina proyecciones ocultas de cuatro niveles, matrices de refinamiento ternarias y pesos de lectura int8. Se trata de un artefacto de investigación orientado a medir el compromiso entre tamaño de almacenamiento, coste energético de entrenamiento y calidad de modelado del lenguaje, no un modelo listo para producción conversacional.

Su relevancia actual reside en la comparación pareada publicada contra un baseline Transformer causal con RoPE de parámetros equivalentes (50.052.864), entrenado sobre los mismos flujos de bytes disjuntos de WikiText-103. A igualdad de almacenamiento (~12,3 MiB), Hone-X v3 obtiene 1,8439 BPB frente a 2,0032 BPB del baseline cuantizado a 2 bits, con un 18,6 % menos de energía de entrenamiento en H200, aunque queda por detrás de las variantes INT4 y BF16 del baseline cuando se permite un almacenamiento entre 2 y 15 veces mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sin atención (zero-attention), estado constante por flujo, forward nativo en enteros |
| Parametros totales | 50.050.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana formal; entrenado con context=1024 bytes y estado de 56 bytes independiente de la longitud |
| Tipos de cuantizacion | Empaquetado nativo a 2,0635 bpw (proyecciones ocultas de 4 niveles, matrices ternarias de refinamiento, readout int8); checkpoint maestro FP32 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP32 maestro) y binario empaquetado propio hone-x-v3-50m.bin (12,31 MiB) |

## Arquitectura y entrenamiento

La arquitectura abandona las capas de atención: el modelo opera con un grafo de forward en enteros sobre bytes y mantiene un estado de 56 bytes por flujo compuesto por 28 direcciones de slot en int16, gestionadas por el módulo honex.routing.addresses. El binario de inferencia empaquetado usa proyecciones ocultas de cuatro niveles, matrices de refinamiento ternarias y pesos de lectura en int8, lo que da lugar a los 2,0635 bits por peso. El checkpoint maestro se mantiene en FP32 exacto y se vincula a la configuración mediante el campo de metadatos config_sha256. Existe además un runtime de streaming en Python puro (honex/) y kernels en C11 con AVX-512F/VNNI en el repositorio de origen.

El entrenamiento se realizó desde cero sobre flujos de bytes UTF-8 en crudo de WikiText-103, con particiones disjuntas verificadas por SHA-256: 33.554.432 bytes de entrenamiento y 1.144.248 bytes de validación. Se ejecutaron 2.000 pasos con context=1024, batch=8, accum=2 (16.384 bytes por paso, 32.768.000 bytes vistos en total), seed=17, autocast bf16 y medición energética por NVML en una NVIDIA H200 SXM. El presupuesto equivale aproximadamente a 8 millones de tokens en términos de BPE. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto a nivel de byte: predice el siguiente byte UTF-8 directamente, sin tokenizador intermedio.
- Modelado de lenguaje sobre texto en inglés (WikiText-103), con perplejidad medida en bits por byte.
- Estado de inferencia constante: 56 bytes por flujo a cualquier longitud, sin caché KV.
- Inferencia nativa en enteros a 2,0635 bpw mediante el binario empaquetado.
- Streaming incremental con el runtime Python incluido (honex.stream.Stream).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés; no se documenta soporte de otros idiomas.

## Casos de uso

- Investigación en arquitecturas sin atención: sirve como referencia reproducible para estudiar el compromiso entre estado constante O(1) y calidad de modelado, con un baseline pareado y artefactos de verificación publicados.
- Evaluación de cuantización extrema: el binario de 2,0635 bpw permite medir el impacto de la cuantización nativa frente a PTQ de 2 bits sobre un Transformer convencional de igual tamaño.
- Experimentos de eficiencia energética: las lecturas NVML por paso (10,758 Wh frente a 13,213 Wh) permiten replicar estudios de coste energético por byte procesado en H200.
- Despliegue en entornos con memoria ultrarrestringida: el binario de 12,31 MiB y el estado de 56 bytes por flujo hacen viable la inferencia en dispositivos embebidos o procesos con presupuesto de memoria mínimo, siempre que se acepte la calidad limitada.
- Prototipado de runtimes de streaming: el runtime Python puro y los kernels C11 AVX-512F/VNNI sirven de base para probar decodificación incremental byte a byte sin gestión de caché.
- Educación y divulgación: la reproducibilidad del entrenamiento (2.000 pasos, seed fija, splits verificados) facilita su uso en cursos y talleres sobre arquitecturas alternativas a la atención.
- Comparación de tokenizadores: al operar sobre bytes en crudo, permite analizar diferencias de comportamiento frente a modelos BPE en tareas de modelado de texto.

## Benchmarks y rendimiento

Resultados de la comparación pareada publicada en la model card, sobre 1.143.808 bytes de validación reservados de WikiText-103, entrenados en NVIDIA H200 SXM:

| Modelo (50M parámetros pareados) | Almacenamiento de inferencia | Estado por flujo | Velocidad de entrenamiento en H200 | Energía de entrenamiento en H200 | BPB en validación (menor es mejor) |
|---|---:|---:|---:|---:|---:|
| Hone-X v3 50M (forward nativo en enteros) | 12,31 MiB (2,0635 bpw) | 56 bytes (O(1)) | 397.184 B/s | 10,758 Wh (844,9 B/J) | 1,8439 |
| RoPE 50M INT2 (PTQ de 4 niveles por fila, almacenamiento pareado) | 12,5 MiB | O(L) caché KV | 389.088 B/s | 13,213 Wh (686,2 B/J) | 2,0032 (+0,1592 peor) |
| RoPE 50M INT4 (2,03 veces más almacenamiento) | 25,0 MiB | O(L) caché KV | 389.088 B/s | 13,213 Wh | 1,7193 |
| RoPE 50M FP32 / BF16 (15,5 / 7,75 veces más almacenamiento) | 191 MiB / 100,1 MiB | O(L) caché KV | 389.088 B/s | 13,213 Wh | 1,7129 |

Telemetría energética provisional de centro de datos (NVML, estado no controlado):

| Ejecución (32.768.000 bytes vistos, BF16 eager en CUDA) | Throughput final | Potencia media final | Energía por byte | Energía acumulada |
|---|---:|---:|---:|---:|
| Hone-X v3 50M | 397.184 B/s | 470,086 W | 0,001184 J/byte (844,9 B/J) | 10,757996 Wh |
| RoPE 50M | 389.088 B/s | 566,982 W | 0,001457 J/byte (686,2 B/J) | 13,213104 Wh |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el binario empaquetado ocupa 12,31 MiB y el estado por flujo 56 bytes, por lo que el modelo cabe holgadamente en cualquier GPU consumer, CPU o dispositivo embebido.
- Checkpoint maestro FP32: aproximadamente 200 MB en disco (tamaño del repo 0,2 GB), también holgado en cualquier GPU consumer.
- GPU recomendadas: NVIDIA H200 SXM para reproducir los benchmarks publicados; cualquier GPU CUDA sirve para inferencia, y el runtime Python puro funciona sin GPU.
- Cabe en GPU consumer: sí, en cualquier RTX o superior, e incluso en CPU.
- Opciones de despliegue: runtime propio honex/ (Python puro) y CLI honex.generate; kernels C11 AVX-512F/VNNI en el repositorio de origen. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 397.184 B/s en entrenamiento eager BF16 sobre H200; no se publican cifras de throughput de inferencia.
- Nota de compatibilidad: en PyTorch 2.11 y 2.15, torch._inductor lanza un error de comparabilidad SymPy Max al compilar honex.routing.addresses (clamp_min(-1)); la ejecución eager en CUDA funciona sin problemas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Almacenamiento | BPB en validación | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Hone-X v3 50M Byte | 50.050.560 | 1024 bytes de entrenamiento; estado O(1) | 12,31 MiB (2,0635 bpw) | 1,8439 | Apache 2.0 | Hugging Face |
| RoPE 50M INT2 (baseline pareado) | 50.052.864 | 1024 | 12,5 MiB | 2,0032 | no disponible | artefacto de benchmark |
| RoPE 50M INT4 (baseline pareado) | 50.052.864 | 1024 | 25,0 MiB | 1,7193 | no disponible | artefacto de benchmark |
| RoPE 50M BF16 (baseline pareado) | 50.052.864 | 1024 | 100,1 MiB | 1,7129 | no disponible | artefacto de benchmark |

No se dispone de comparación con modelos públicos de terceros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con 32,77 millones de bytes UTF-8 (unos 8 millones de tokens equivalentes en BPE) sobre WikiText-103; no está pensado para seguir instrucciones ni para conversación.
- Calidad de modelado inferior a un Transformer con RoPE en INT4 o BF16 cuando se permite entre 2 y 15 veces más almacenamiento y caché KV de complejidad O(L).
- Solo inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación y de texto incoherente alto dado el escaso presupuesto de entrenamiento y el objetivo declarado de investigación.
- No soporta tool calling, agentes ni modos de razonamiento; no hay ajuste por instrucciones ni RLHF/DPO.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción conversacional por su calidad y alcance limitados.
- Las lecturas energéticas son telemetría provisional de centro de datos no controlado (estado térmico, temperatura ambiente, curva de ventiladores y límites dinámicos de potencia), por lo que no son estrictamente reproducibles.
- Incompatibilidad conocida con torch.compile en PyTorch 2.11 y 2.15 (error SymPy Max en honex.routing.addresses).
- El formato de pesos empaquetado es propio; requiere el runtime honex/ incluido, no es directamente compatible con ecosistemas estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Hone-X-v3-50M-Byte
- Repositorio de origen (arquitectura y kernels C11 AVX-512F/VNNI): https://github.com/Moissanite-Labs/hone
