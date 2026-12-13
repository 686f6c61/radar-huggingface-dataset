# degenmeowster/Qwen4-35B-A3B-NVFP4-q8dense

## Resumen

Qwen4-35B-A3B-NVFP4-q8dense es un empaquetado GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Qwen. El paquete lo publica el usuario de Hugging Face degenmeowster y esta pensado especificamente para el motor de inferencia Ember, escrito en C++20 sobre HIP para GPUs AMD con arquitecturas RDNA 3, RDNA 3.5 y RDNA 4. Tambien puede cargarse en compilaciones de llama.cpp que soporten NVFP4.

El modelo base es el checkpoint NVFP4 calibrado por RadixArk. Este repositorio no recalibra los expertos enrutados: los repaqueta de forma sin perdida en super-bloques ggml NVFP4 y anade una etapa densa en Q8_0 para las matrices no expertas, manteniendo un conjunto definido de tensores en BF16 y la tabla n-gram en FP8. El resultado es un unico archivo de 43,7 GB que combina expertos a 4 bits con proyecciones densas a 8 bits.

La relevancia de este paquete es practica: demuestra que un MoE de gran tamano puede ejecutarse de forma residente en una GPU de consumo AMD de 24 GB (RX 7900 XTX) gracias a la combinacion de cuantizacion agresiva de expertos, una tabla n-gram transmitida desde RAM/NVMe y decodificacion especulativa opcional. El modelo se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion, GDN, QSA y experto compartido; tabla n-gram por capa |
| Parametros totales | 56.376.752.001 (dato de safetensors del modelo base) |
| Parametros activos | 35B-A3B (3B activos segun nomenclatura del modelo) |
| Longitud de contexto | 262.144 tokens (segun configuracion de Ember) |
| Tipos de cuantizacion | Expertos NVFP4 (ggml type 40), densas Q8_0, subconjunto BF16, tabla n-gram F8_E4M3, normas F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico de 43.718.486.752 bytes, 40,7 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas de expertos enrutados (capas 0-39) y una capa adicional (blk.40) cuyos expertos se mantienen en BF16 en este paquete. La arquitectura incluye proyecciones de atencion, modulos GDN y QSA, y un experto compartido. Una innovacion destacable es la tabla n-gram por capa: un lookup de 16 filas por token (20.480.458.752 valores en F8_E4M3) que representa el 47% del archivo y que Ember transmite desde RAM/NVMe en lugar de fijarlo en VRAM, ya que es una operacion de busqueda y no una multiplicacion de matrices.

El proceso de construccion parte del checkpoint NVFP4 calibrado con ModelOpt por RadixArk, en dos etapas. Primero, los expertos se repaquetan de forma sin perdida en bloques ggml NVFP4, preservando bytes cuantizados y escalas bit a bit sin recuantizar. Segundo, la etapa densa se cuantiza a Q8_0 con un conjunto de exencion BF16 definido (expertos de blk.40, ssm_alpha/beta/ba, hc_*, ple_key/value/norm/conv, ffn_gate_inp) y se conserva la tabla n-gram FP8 a su precision de origen. No se ha recalculado la calibracion de los expertos; el autor indica que hay una reconstruccion calibrada W4A16 en curso. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno, con pipeline de text-generation.
- Soporte de contexto largo: hasta 262.144 tokens configurados en Ember.
- Ejecucion de expertos enrutados con cuantizacion NVFP4 y proyecciones densas Q8_0.
- Tabla n-gram por capa para busqueda de tokens, integrada en el motor Ember.
- Decodificacion especulativa opcional mediante DFlash 2 (archivo drafter externo) y MTP via `--mtp`.
- Soporte de vision mediante `--mmproj` (proyector multimodal como archivo separado).
- Compatibilidad con llama.cpp en compilaciones que soporten NVFP4.
- Soporte de multiples slots concurrentes en Ember (`--slots 4`).

## Casos de uso

- Inferencia local en GPU AMD de consumo: el paquete esta disenado para ejecutarse de forma residente en una RX 7900 XTX de 24 GB con Ember, lo que permite desplegar un MoE de 56B parametros en hardware de gama alta de consumo sin servidor dedicado.
- Servicio conversacional multi-turno: con 262.144 tokens de contexto y 4 slots concurrentes, puede gestionar conversaciones largas con historial extenso en un unico nodo.
- Despliegue en hardware AMD con ROCm/HIP: al estar orientado a RDNA 3, 3.5 y 4, encaja en estaciones de trabajo y nodos con GPUs AMD donde no se dispone de CUDA.
- Prototipado de agentes con decodificacion especulativa: el uso de DFlash 2 o MTP permite acelerar la generacion en flujos de agente con multiples pasos, a costa de un archivo drafter adicional.
- Evaluacion comparativa de cuantizacion: el paquete incluye mediciones de KLD frente a BF16 y FP8, lo que lo hace util como referencia para estudiar el impacto de NVFP4 en la calidad.
- Entornos con VRAM limitada: la opcion `--vram-cap-gib 16` permite modo hibrido GPU+CPU+NVMe, adecuado para tarjetas de 16 GB a costa de menor throughput.
- Procesamiento multimodal: con el proyector `--mmproj` puede emplearse en tareas de vision-lenguaje, aunque el proyector es un archivo separado no incluido en este repo.

## Benchmarks y rendimiento

Calidad medida con logits teacher-forced frente al checkpoint oficial Qwen BF16 (8.192 posiciones, 16 fragmentos de 512 tokens, KV BF16, greedy, KL top-64 + cola agregada en nats/token):

| Pack | Motor | KLD media | KLD mediana | KLD p99 | top-1 | top-5 | top-1 alta confianza (p1>0,8) |
|---|---|---:|---:|---:|---:|---:|---:|
| Este pack (q8dense) | llama.cpp | 0,1031 | 0,0372 | 1,0522 | 88,35% | 99,48% | 99,19% |
| Repack NVFP4 de RadixArk (densas BF16) | llama.cpp | 0,1015 | 0,0360 | 1,0350 | 88,67% | 99,49% | 99,34% |
| Qwen FP8 oficial (W8A8) | vLLM | 0,0623 | 0,0214 | 0,6465 | 91,26% | 99,76% | 99,85% |

Rendimiento en RX 7900 XTX 24 GB (RDNA 3, Linux nativo), Ember 0.1.0-beta.1, BetterBench greedy, KV NVFP4, contexto 266K, `--slots 4`:

| Configuracion | Single-stream | Concurrencia | Prefill @256K |
|---|---:|---:|---:|
| q8dense (este archivo), plano | 152,3 tok/s | 283,9 tok/s agg (c=4) | 3.866 tok/s |
| + DFlash 2 drafter (FITQ-6.00bpw) | 196,3 tok/s | 242,3 tok/s agg (c=4) | 3.806 tok/s |
| + DFlash 2, `--vram-cap-gib 16` (hibrido GPU+CPU+NVMe) | 137,0 tok/s | 164,0 tok/s agg (c=4) | 2.007 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB para ejecucion residente completa en RX 7900 XTX; modo hibrido con `--vram-cap-gib 16` para tarjetas de 16 GB (GPU+CPU+NVMe).
- GPUs objetivo: AMD RDNA 3 (gfx1100/1101/1102), RDNA 3.5 (gfx1150/1151) y RDNA 4 (gfx1200/1201).
- Cabe en GPU de consumo: si, en RX 7900 XTX 24 GB; en 16 GB mediante modo hibrido con menor throughput.
- Opciones de despliegue: Ember (motor principal, C++20/HIP), llama.cpp con soporte NVFP4.
- Throughput medido: 152,3 tok/s single-stream plano; 196,3 tok/s con DFlash 2; 283,9 tok/s agregados con concurrencia 4; prefill de 3.866 tok/s a 256K.
- Almacenamiento: archivo de 43,7 GB; la tabla n-gram (47% del archivo) se transmite desde RAM/NVMe, por lo que se recomienda almacenamiento rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B NVFP4 q8dense) | 56,4B totales / 3B activos | 262.144 | GGUF (NVFP4 + Q8_0) | Apache-2.0 | Optimizado para Ember en AMD RDNA |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,4B totales / 3B activos | no disponible | NVFP4 (ModelOpt) | Apache-2.0 | Checkpoint base con densas BF16; KLD 0,1015 |
| Qwen4-35B-A3B FP8 oficial (W8A8) | 56,4B totales / 3B activos | no disponible | FP8 | Apache-2.0 | Ejecutado en vLLM; KLD 0,0623, referencia de mayor fidelidad |

## Limitaciones y advertencias

- Los expertos estan calibrados W4A4 por RadixArk, pero Ember ejecuta W4A16; hay una reconstruccion calibrada W4A16 en curso que deberia reducir el KLD sin cambiar el diseno del archivo.
- El KLD medido usa una aproximacion top-64 + cola agregada, estable para comparar packs pero no es un KLD de vocabulario completo.
- Los numeros de calidad provienen de un unico flujo de texto wiki; el top-1 es sensible al corpus.
- El top-1 bruto del 88,35% esta dominado por empates cercanos; en posiciones de alta confianza la coincidencia es del 99,19%.
- FP8 esta aproximadamente 1,65 veces mas cerca de BF16 que este pack, como corresponde a 8 bits frente a 4,5 bits.
- La tabla n-gram representa el 47% del archivo y requiere transmision desde RAM/NVMe, lo que puede limitar el rendimiento si el almacenamiento es lento.
- Los drafters (MTP, DFlash 2) y el proyector de vision son archivos separados no incluidos en este repo.
- No es una release oficial de Qwen ni de RadixArk; es un derivado modificado (repaquetado y cuantizado en densas) bajo la misma licencia Apache-2.0.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/degenmeowster/Qwen4-35B-A3B-NVFP4-q8dense
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Motor Ember: https://github.com/ (enlace incompleto en la model card)
