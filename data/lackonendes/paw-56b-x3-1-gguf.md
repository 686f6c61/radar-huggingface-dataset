# lackonendes/PAW-56B-X3.1-GGUF

## Resumen

PAW-56B-X3.1 es una cuantizacion del modelo Qwen4-35B-A3B (Qwen, arquitectura MoE con 35,5 B de parametros activos) publicada por el usuario lackonendes. No es un modelo nuevo, sino un empaquetado GGUF en dos piezas: un tronco denso (base) y un overlay de expertos que se puede intercambiar para mover el punto de calidad/tamano sin tocar el tronco. El objetivo declarado es ejecutar el modelo completo con sus 256 expertos en una unica RTX 3090 de 24 GB a la ventana de contexto nativa de 262.144 tokens.

La innovacion tecnica es el codec `m3_trellis` (basado en EXL3 de exllamav3, codebook mul1) re-codificado experto a experto, que requiere un fork especifico del motor (TRUSS, rama `q4lite`); llama.cpp estandar no puede leer estos tensores. El autor reporta 155 tok/s de generacion con el drafter MTP adjunto y unos 3.900 tok/s de prefill en una 3090, con 1,2 GiB de VRAM libres a 4,0 bpw.

Es relevante porque demuestra que un MoE de ~56 B (contando la tabla PLE de n-gramas de 20,5 B filas) puede servirse en hardware de consumo con contexto completo, algo que normalmente exige A100/H100. La licencia es Apache 2.0 y el modelo base es Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con tabla PLE de n-gramas; cuantizacion trellis `m3_trellis` |
| Parametros totales | 4.105.236.480 (dato safetensors del repo); 56,0 B "as shipped" contando la tabla PLE de 20,5 B filas segun el autor |
| Parametros activos | 35,5 B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 262.144 tokens (ventana entrenada) |
| Tipos de cuantizacion | 2,0 / 2,5 / 3,0 / 3,5 / 4,0 bpw (overlays expertos) + base Q8_0 tronco e int8 en tabla PLE + drafter MTP a 4,0 bpw |
| Idiomas soportados | no disponible (la model card no los detalla; heredados del base Qwen4) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: base + overlay; drafter MTP opcional) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (256 expertos segun la model card) y 35,5 B de parametros activos. PAW-56B-X3.1 no reentrena nada: es una re-codificacion de los pesos BF16 originales a un formato trellis por experto. La pieza "base" contiene el tronco denso en Q8_0 y la tabla PLE de n-gramas en int8 (22,24 GiB); el overlay contiene solo los expertos enrutados a la tasa elegida (de 7,65 GiB a 2,0 bpw hasta 15,15 GiB a 4,0 bpw). Cada pack conserva los 256 expertos, de modo que la calidad depende unicamente de la tasa de bits de los expertos enrutados.

El codec procede de EXL3 (exllamav3, codebook mul1) y se re-codifica por experto para el motor TRUSS/llama-paw. Se anade un bloque MTP (multi-token prediction) opcional, tambien trellis-encoded a 4,0 bpw, que actua como drafter especulativo: el modelo objetivo verifica cada token propuesto, por lo que la salida es exacta (byte-identical 8/8 en 8 prompts greedy). La tasa de aceptacion reportada es del 24-41 % con 3-5 drafts y del 65-71 % con 1 draft. No hay datos de composicion del dataset ni de RLHF/DPO en la informacion disponible (se heredan del base).

## Capacidades

- Generacion de texto y razonamiento (heredados del base Qwen4-35B-A3B).
- Generacion de codigo: la model card incluye demos de codigo three.js/WebGL generado en un solo tiro (escenas de 100k y 200k voxels).
- Contexto largo: ventana nativa de 262.144 tokens, util para repos completos o documentos extensos.
- Decodificacion especulativa con drafter MTP integrado (aceleracion 1,3-1,5x en decode).
- Tool calling / function calling: no confirmado explicitamente en la model card; depende de las capacidades del base Qwen4 (no disponible como dato verificado).
- Soporte de agentes multi-paso: el autor menciona "real agent traffic" y recomienda el pack de 4,0 bpw para uso con agentes, pero no detalla capacidades especificas de agente.
- Multilingue: no disponible (no se listan idiomas).
- Vision: no soportada (texto unicamente, sin torre de vision).

## Casos de uso

- Servicio de inferencia en una sola GPU de consumo: desplegar Qwen4-35B-A3B completo (256 expertos) en una RTX 3090 de 24 GB a contexto completo de 262k, ideal para laboratorios o desarrolladores sin acceso a A100/H100.
- Generacion de codigo frontend/WebGL: el modelo produce escenas three.js completas en un solo paso, segun los demos; util para prototipado de visualizaciones 3D.
- Analisis de repositorios o codebases largos: con 262k tokens de contexto se puede cargar un repositorio mediano y hacer preguntas cross-file sin trocear.
- Agentes de codigo en produccion: el pack de 4,0 bpw esta recomendado para trafico de agente (respuestas de 100-2.000 tokens a 134,8 tok/s con drafter), adecuado para pipelines de edicion de codigo.
- Investigacion sobre cuantizacion trellis: el repo sirve como referencia para estudiar el codec `m3_trellis`, la mezcla de expertos por tasa de bits y el impacto de KL/top-1 en calidad.
- Despliegue con VRAM ajustada: con el pack de 2,0 bpw (7,65 GiB) caben 4,1 GiB libres a 262k, permitiendo servir en GPUs de 16 GB o menos con perdida de calidad controlada (top-1 92,98 %).
- Evaluacion comparativa de motores: comparar TRUSS frente a llama.cpp/vLLM estandar para modelos MoE cuantizados con codecs exoticos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media (4.088 tokens de codigo, 8x1.024, ctx 1.024) a 4,0 bpw | 0,0303 |
| KL media a 3,5 bpw | 0,0367 |
| KL media a 3,0 bpw | 0,0432 |
| KL media a 2,5 bpw | 0,0486 |
| KL media a 2,0 bpw | 0,0788 |
| Top-1 agreement a 4,0 bpw | 95,74 % |
| Top-1 agreement a 3,5 bpw | 95,87 % |
| Top-1 agreement a 3,0 bpw | 95,69 % |
| Top-1 agreement a 2,5 bpw | 95,11 % |
| Top-1 agreement a 2,0 bpw | 92,98 % |
| Generacion greedy 4,0 bpw sin drafter | 100,9 tok/s |
| Generacion greedy 4,0 bpw con drafter | 155,3 tok/s |
| Respuestas 100-2.000 tokens sin/con drafter | 83,4 / 134,8 tok/s |
| Respuestas >=2.000 tokens sin/con drafter | 72,3 / 94,8 tok/s |
| Prefill | ~3.900 tok/s |
| VRAM libre a 262k y 4,0 bpw | 1,2 GiB |
| VRAM libre a 262k y 2,0 bpw | 4,1 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas de KL y top-1 son frente al modelo BF16 en tokens de codigo, no frente a benchmarks academicos.

## Requisitos de hardware

- VRAM estimada: base 22,24 GiB + overlay de 7,65 GiB (2,0 bpw) a 15,15 GiB (4,0 bpw); el drafter MTP anade 0,43 GiB.
- GPU recomendada: RTX 3090 (24 GB) es el objetivo declarado y medido; tambien cabe en RTX 4090 (24 GB), A100 40/80 GB y H100.
- Consumer GPU: si, en 3090/4090 con el pack de 2,0 bpw (7,65 GiB de overlay, 4,1 GiB libres a 262k). Con 4,0 bpw quedan 1,2 GiB libres en una 3090.
- Despliegue: exclusivamente TRUSS (rama `q4lite`, compilacion con CUDA arch 86); llama.cpp estandar no lee los tensores `m3_trellis`. No compatible con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia/throughput: 155 tok/s decode con drafter, ~3.900 tok/s prefill en una 3090; carga inicial ~40 s.
- Nota: solo se puede usar un overlay por servidor; cambiar de tasa de bits exige reiniciar con otro `TRUSS_EXPERT_OVERLAY`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAW-56B-X3.1 | 35,5 B activos / 56 B shipped | 262.144 | GGUF trellis (TRUSS) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35,5 B activos | 262.144 (heredado) | safetensors/BF16 | Apache 2.0 (heredada) | Hugging Face |
| Cuantizaciones GGUF estandar de Qwen4-35B-A3B | 35,5 B activos | 262.144 | GGUF (llama.cpp) | Apache 2.0 | no disponible como dato verificado |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada. La comparativa se limita al modelo base y a cuantizaciones estandar del mismo; no se han verificado otras alternativas MoE de tamano similar.

## Limitaciones y advertencias

- Solo texto: no hay torre de vision.
- Requiere un motor no estandar (TRUSS, rama `q4lite`); no funciona con llama.cpp, vLLM, TGI ni Ollama sin adaptacion.
- Un unico overlay por servidor: cambiar de tasa de bits implica reiniciar el proceso.
- Es una cuantizacion, no un modelo nuevo: la calidad depende de la tasa de bits de los expertos enrutados; a 2,0 bpw el top-1 cae al 92,98 % y la KL sube a 0,0788.
- La ventana de 262.144 tokens es la entrenada; mas alla el modelo extrapola.
- Riesgo de alucinacion: no documentado en la model card; se hereda del base Qwen4-35B-A3B.
- Sesgos: no documentados; se heredan del base y del dataset de entrenamiento (no disponible).
- Idiomas soportados: no especificados; no se puede confirmar cobertura multilingue sin consultar el base.
- Tool calling y capacidades de agente: no confirmadas explicitamente para este empaquetado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y del codec EXL3 (exllamav3) antes de produccion.
- El autor no publica benchmarks academicos (MMLU, HumanEval, GSM8K); las metricas son de fidelidad de cuantizacion, no de capacidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lackonendes/PAW-56B-X3.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor TRUSS: https://github.com/irawanw/truss (rama `q4lite`)
- Demo pagoda garden (100k voxels): https://huggingface.co/lackonendes/PAW-56B-X3.1-GGUF/resolve/main/assets/pagoda_100k.webm
- Demo Eiffel garden (200k voxels): https://huggingface.co/lackonendes/PAW-56B-X3.1-GGUF/resolve/main/assets/eiffel_200k.mp4
- Guia de serving: SERVING.md en el repositorio
- Codec EXL3 (exllamav3): no disponible como enlace directo en la informacion proporcionada
