# Mattres/Nanbeige4.3-3B-Dflash2-EXL3-4.0bpw

## Resumen

`Mattres/Nanbeige4.3-3B-Dflash2-EXL3-4.0bpw` es una cuantizacion EXL3 a 4,0 bits por peso (bpw) del modelo borrador (draft) de decodificacion especulativa `Nanbeige/Nanbeige4.3-3B-Dflash2`, publicado por el usuario Mattres. No es un modelo generativo autonomo: se usa como borrador en el motor ExLlamaV3 para acelerar la inferencia del modelo objetivo `Nanbeige/Nanbeige4.3-3B` (y su version cuantizada `Mattres/Nanbeige4.3-3B-EXL3-8.0bpw`).

El modelo base emplea una arquitectura de difusion por bloques (`DFlash2DraftModel`) de 5 capas y 872 millones de parametros, con un tamano de bloque de 8 tokens (7 tokens borrador por paso). La cuantizacion reduce el peso en disco de 1,63 GiB (BF16) a 540 MiB, manteniendo una tasa de aceptacion identica a la del borrador BF16 en las pruebas publicadas (54,6 %), lo que se traduce en una velocidad de decodificacion de 201-204 t/s frente a 181-183 t/s del borrador sin cuantizar.

Su relevancia practica es acotada pero concreta: permite ejecutar decodificacion especulativa en ExLlamaV3 con un borrador que ocupa menos de 0,6 GB de VRAM, dejando mas memoria disponible para el modelo objetivo y el KV cache en GPUs de consumo. La licencia Apache-2.0 facilita su uso comercial y su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (modelo borrador de difusion por bloques, 5 capas) |
| Parametros totales | 872 M (metadatos del Hub: 283.018.496 tensores de pesos; el modelo base en BF16 declara 872M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo y del `cache_size` configurado, p. ej. 8192) |
| Tipos de cuantizacion | EXL3 (QTIP trellis, codebook `mul1`), 4,0 bpw promedio, cabeza de salida a 6 bpw |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa basado en difusion por bloques (`DFlash2DraftModel`), con 5 capas y un tamano de bloque de 8 tokens. En cada paso propone 7 tokens candidatos (`num_draft_tokens = 7`, es decir, tamano de bloque menos uno) que el modelo objetivo verifica en paralelo; la precision del borrador no afecta a la calidad de la salida, solo al equilibrio entre memoria, velocidad y tasa de aceptacion.

La cuantizacion se realizo con exllamav3 1.7.4 mediante `convert.py -b 4.0`, usando el corpus de calibracion por defecto incluido (250 filas x 2048 columnas). El resultado pesa 566.059.675 bytes (540 MiB). El proceso de conversion no es reanudable si se interrumpe, aunque tarda aproximadamente un minuto para 872M de parametros. No se dispone de informacion sobre el dataset de entrenamiento del borrador original ni sobre si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base `Nanbeige/Nanbeige4.3-3B` y no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto como borrador en decodificacion especulativa: propone bloques de 7 tokens que el modelo objetivo verifica.
- No es un modelo autonomo: no genera respuestas finales por si mismo, sino candidatos para el modelo objetivo.
- Soporte de tool calling / function calling: no disponible (depende del modelo objetivo).
- Soporte de agentes y razonamiento multi-paso: no disponible (depende del modelo objetivo).
- Capacidades multilingues: el borrador esta etiquetado para ingles y chino, heredadas del modelo base.
- Capacidad especial: decodificacion especulativa por bloques con verificacion en paralelo; no dispone de modo de razonamiento ni vision.

## Casos de uso

- Aceleracion de inferencia local en ExLlamaV3: usar este borrador junto a `Mattres/Nanbeige4.3-3B-EXL3-8.0bpw` con `num_draft_tokens=7` para obtener 201-204 t/s de decodificacion en una RTX 5060 Ti de 16 GB, frente a 181-183 t/s con el borrador BF16.
- Despliegue en GPUs de consumo con VRAM limitada: el borrador ocupa 540 MiB en lugar de 1,63 GiB, liberando mas de 1 GB para el modelo objetivo y el KV cache en tarjetas de 8-16 GB.
- Servicios de chat de baja latencia: al mantener la tasa de aceptacion del 54,6 % con menor huella de memoria, es adecuado para endpoints interactivos donde el throughput de decodificacion es critico.
- Evaluacion comparativa de motores: sirve como referencia para medir el rendimiento de ExLlamaV3 frente a llama.cpp (Q8_0 + borrador GGUF Q4_K_M, 201,9 t/s en la misma maquina).
- Investigacion sobre decodificacion especulativa: permite experimentar con distintos `num_draft_tokens` (3-6 son mas lentos, 128-168 t/s) y con recorte dinamico de borrador (`dynamic_draft_tokens`, 123-170 t/s) sin el coste de memoria del borrador BF16.
- Pipelines de generacion por lotes en produccion: al no afectar la precision del borrador a la calidad de salida, se puede integrar en servicios de generacion de texto en ingles y chino con verificacion intacta del modelo objetivo.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en RTX 5060 Ti 16 GB, Windows 11, torch 2.13.0+cu132, Python 3.13, exllamav3 1.7.4, objetivo `Mattres/Nanbeige4.3-3B-EXL3-8.0bpw`, decodificacion greedy, 65 tokens de prompt, 400 tokens generados, `cache_size=8192`:

| Borrador | Decode t/s | Aceptados / propuestos | Tamano |
|---|---:|---:|---:|
| DFlash2 BF16 (oficial HF) | 181,3-183,5 | 317 / 581 = 54,6 % | 1,63 GiB |
| DFlash2 EXL3 6,0 bpw | 192,3-198,8 | 316 / 588 = 53,7 % | 727 MiB |
| DFlash2 EXL3 4,0 bpw (este repo) | 201,0-204,3 | 317 / 581 = 54,6 % | 540 MiB |
| llama.cpp Q8_0 + borrador GGUF Q4_K_M (referencia) | 201,9 | 321 / 542 = 59,2 % | 490 MiB |

Ajustes de borrador probados: `num_draft_tokens` entre 3 y 6 resultan mas lentos (128-168 t/s); el recorte dinamico de borrador (`dynamic_draft_tokens`) tambien es mas lento (123-170 t/s). Los bloques completos de 7 tokens son la configuracion optima.

## Requisitos de hardware

- VRAM estimada para el borrador: 540 MiB (0,57 GB) en EXL3 4,0 bpw; el borrador BF16 ocupa 1,63 GiB.
- VRAM total: la suma del modelo objetivo EXL3 8,0 bpw mas el borrador y el KV cache; en la prueba publicada cabe en una RTX 5060 Ti de 16 GB con `cache_size=8192`.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida por el autor); cualquier GPU con al menos 1 GB libre adicional sobre el modelo objetivo.
- Cabe en GPU de consumo: si, siempre que el modelo objetivo y el KV cache quepan en la VRAM restante.
- Opciones de despliegue: ExLlamaV3 1.7.4 (unico motor soportado para este formato EXL3). Para llama.cpp, Ollama o LM Studio el autor recomienda usar los pesos GGUF oficiales (`Nanbeige/Nanbeige4.3-3B-GGUF` y `Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF`), con velocidad esencialmente equivalente.
- Latencia y throughput: 201,0-204,3 t/s de decodificacion en RTX 5060 Ti 16 GB con el objetivo EXL3 8,0 bpw y `num_draft_tokens=7`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (t/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2 EXL3 4,0 bpw (este repo) | 872 M | no disponible | 201,0-204,3 | Apache-2.0 | Hugging Face (EXL3) |
| DFlash2 BF16 oficial | 872 M | no disponible | 181,3-183,5 | Apache-2.0 | Hugging Face (safetensors BF16) |
| DFlash2 EXL3 6,0 bpw | 872 M | no disponible | 192,3-198,8 | Apache-2.0 | Hugging Face (EXL3) |
| DFlash2 GGUF Q4_K_M | 872 M | no disponible | 201,9 (con llama.cpp Q8_0) | Apache-2.0 | Hugging Face (GGUF) |

La comparativa se limita a variantes del mismo borrador, ya que no se dispone de informacion sobre otros borradores de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un modelo objetivo compatible (Nanbeige4.3-3B) y el motor ExLlamaV3; no puede usarse para generar respuestas finales por si solo.
- Dependencia de version: el formato EXL3 generado con exllamav3 1.7.4 puede no ser compatible con versiones anteriores o posteriores del motor.
- Configuracion obligatoria: `num_draft_tokens` debe fijarse en 7 (tamano de bloque menos 1); dejar el valor por defecto 3 degrada el rendimiento a 128-168 t/s.
- La cuantizacion no es reanudable si el proceso de conversion se interrumpe.
- El directorio de entrada para la conversion necesita los ficheros del tokenizer (copiados del modelo objetivo), aunque no son necesarios en inferencia.
- Idiomas limitados a ingles y chino, heredados del modelo base.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; dependen del modelo objetivo, no del borrador.
- Licencia Apache-2.0: permite uso comercial y redistribucion con atribucion; no se identifican restricciones adicionales.
- El autor advierte que, si se usa llama.cpp, Ollama o LM Studio, conviene emplear los pesos GGUF oficiales en lugar de este repo, ya que la velocidad es practicamente la misma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mattres/Nanbeige4.3-3B-Dflash2-EXL3-4.0bpw
- Modelo base (borrador original): https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Modelo objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Objetivo cuantizado complementario: https://huggingface.co/Mattres/Nanbeige4.3-3B-EXL3-8.0bpw
- Pesos GGUF oficiales del objetivo: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Borrador GGUF oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2-GGUF
- Motor ExLlamaV3: https://github.com/turboderp-org/exllamav3
