# duckpage/ornith-15-35b-a3b-mls4

## Resumen

Ornith-15-35B-A3B MLS4 es una conversion de cuantizacion del modelo multimodal ornith-ai/Ornith-1.5-35B-A3B, realizada por el autor duckpage para el motor de inferencia Malleus, orientado a APU AMD RDNA 3.5 (gfx1150 y gfx1151). El modelo original maneja texto e imagenes, tiene 35B parametros de los cuales unos 3B estan activos, 256 expertos y una ventana de contexto nativa de 262 144 tokens.

La conversion a MLS4 almacena los pesos en 4 bits con tamano de grupo 128, rotacion Hadamard aleatoria y calibracion GPTQ, dentro de un contenedor GGUF v3 con extension `.malleus`. La innovacion principal es que una unica copia de pesos de 4 bits (20,3 GB en disco) sirve tanto para decodificacion como para prefill, sin una segunda copia mas ancha en el dispositivo.

Segun las mediciones del autor en gfx1150 (Radeon 890M), el prefill alcanza 968,5 tok/s en sesion nueva y 196,1 tok/s a 131 072 tokens de contexto, frente a 467,6 y 69,4 tok/s de llama.cpp Q4_K_M con flash attention. La decodificacion ronda 29,08 tok/s, y con la cabeza MTP para decodificacion especulativa llega a unos 35 tok/s en contexto corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 256 expertos, con cabeza MTP (capa `nextn`) |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | MLS4: pesos de 4 bits, tamano de grupo 128, rotacion Hadamard aleatoria y calibracion GPTQ (W4A8) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo original) |
| Formato de pesos | GGUF v3 en contenedor `.malleus` (formato MLS4) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal (pipeline image-text-to-text) con 35B parametros totales y aproximadamente 3B activos por token a traves de 256 expertos. La ventana de contexto nativa es de 262 144 tokens. El checkpoint incluye una capa `nextn` (cabeza MTP) que se emplea para decodificacion especulativa dentro del motor Malleus.

La version publicada no es un modelo entrenado desde cero: es una conversion de formato y precision desde ornith-ai/Ornith-1.5-35B-A3B. La cuantizacion MLS4 aplica pesos de 4 bits con grupo de 128, rotacion Hadamard aleatoria y calibracion GPTQ, y la misma copia de pesos se usa en prefill y decode. El autor no detalla datos de entrenamiento originales (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto multiturno con contexto nativo de 262 144 tokens.
- Procesamiento multimodal imagen-texto segun el pipeline declarado por el autor.
- Razonamiento multi-paso y conversaciones largas, con foco del motor en el prefill de prompts extensos.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Inferencia cuantizada en 4 bits con calidad verificada frente al checkpoint bf16 mediante `malleus golden`.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes: no disponible en la informacion.
- Idiomas soportados: no disponible en la informacion.

## Casos de uso

- Procesamiento de documentos largos: prompts de 110 000 tokens se procesan en unos 4,5 minutos en gfx1150 segun las mediciones del autor, gracias a la ventana de 262 144 tokens y al prefill optimizado.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text permite consultar imagenes dentro de conversaciones largas.
- Asistentes con historial extenso: la ventana de 262 144 tokens permite mantener conversaciones de cientos de miles de tokens sin truncar.
- Despliegue en estaciones de trabajo con APU AMD RDNA 3.5: el formato MLS4 cabe en 28,7 GiB activos con 96 GB GTT, lo que permite ejecutar el modelo en hardware integrado sin GPU dedicada.
- Aplicaciones con presupuesto de memoria estricto: una sola copia de pesos de 4 bits evita duplicar el modelo en el dispositivo para prefill y decode.
- Pipelines de generacion con baja latencia de decodificacion: unos 35 tok/s en contexto corto con la cabeza MTP frente a 29,08 tok/s sin ella.
- Evaluacion comparativa de cuantizacion: la conversion sirve como referencia reproducible para medir calidad MLS4 frente a bf16 usando los tensores golden publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. Los unicos datos numericos son mediciones de rendimiento del motor Malleus en gfx1150 (Radeon 890M) frente a llama.cpp Q4_K_M con flash attention:

| Metrica | Malleus MLS4 | llama.cpp Q4_K_M + FA | Mejora |
|---|---|---|---|
| Prefill en sesion nueva | 968,5 tok/s | 467,6 tok/s | 2,07x |
| Prefill a 131 072 tokens | 196,1 tok/s | 69,4 tok/s | 2,83x |
| Decodificacion | 29,08 tok/s | 28,30 tok/s | ~1,0x |
| Decodificacion con MTP (contexto corto) | ~35 tok/s | no disponible | ~20 % mas |

## Requisitos de hardware

- VRAM/dispositivo: 18,9 GiB de pesos, 5,6 GiB de estado de sesion y 5,3 GiB de working set a 262 144 tokens, es decir, 28,7 GiB activos sobre un GTT de 96 GB.
- GPU objetivo: APUs AMD RDNA 3.5 gfx1150 (Radeon 890M) y gfx1151. Otras GPU no estan soportadas segun la informacion.
- Cabe en GPU de consumo especifica: si, en APUs integradas RDNA 3.5 con 96 GB de GTT.
- Opciones de despliegue: motor Malleus (`malleus serve --model ... --ctx 262144 --prefill-chunk 8192`), con imagen de contenedor via Podman (`deploy/Containerfile`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Ajuste clave: `MALLEUS_PREFILL_CHUNK=8192` multiplica por dos el rendimiento de prefill frente a 2048, segun el autor.
- Throughput: 968,5 tok/s de prefill en sesion nueva y 196,1 tok/s a 131 072 tokens; 29,08 tok/s de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-15-35B-A3B MLS4 (este) | 35B (3B activos) | 262 144 | MIT | HF (20,3 GB) | Formato `.malleus`, motor Malleus, APU AMD RDNA 3.5 |
| ornith-ai/Ornith-1.5-35B-A3B | 35B (3B activos) | 262 144 | MIT | HF | Modelo original en bf16, ~70 GB |
| Otras alternativas MoE con cuantizacion 4 bits | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion: no evaluado en la informacion; la calidad de la cuantizacion MLS4 solo se valida frente al checkpoint bf16 con `malleus golden`.
- Limitaciones de idioma: no available la lista de idiomas soportados.
- Licencia: MIT heredada del modelo original; la conversion no cambia la licencia ni los derechos de autor. El codigo del motor Malleus es Apache-2.0.
- Portabilidad: el formato `.malleus` y el motor Malleus solo cubren APUs AMD RDNA 3.5 (gfx1150/gfx1151); no hay soporte para vLLM, llama.cpp ni otros motores.
- Despliegue en 262 144 tokens requiere 96 GB de GTT y deja 28,7 GiB activos, lo que limita el hardware objetivo.
- El prefill optimizado depende de un valor de chunk de 8192; con 2048 se produce relectura de los expertos por tile.
- El modelo es una conversacion de formato y precision: cualquier limitacion del modelo original se hereda.
- El numero de descargas y likes es 0 y la fecha de creacion es reciente (16-11-2026), sin adopcion publica documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckpage/ornith-15-35b-a3b-mls4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio Malleus: https://github.com/duckpage/malleus
- Mediciones y metodo (MODELS.md): https://github.com/duckpage/malleus/blob/main/MODELS.md
- Containerfile de despliegue: https://raw.githubusercontent.com/duckpage/malleus/main/deploy/Containerfile
- Tensores golden para validacion de calidad: https://huggingface.co/datasets/duckpage/malleus-golden
