# lackonendes/PAW-56B-X3.1-GGUF

## Resumen

PAW-56B-X3.1 es una cuantizacion GGUF del modelo Qwen4-35B-A3B (Qwen), empaquetada por el usuario lackonendes y publicada bajo licencia Apache 2.0. No es un modelo nuevo: es un formato de distribucion optimizado para ejecutar un modelo Mixture-of-Experts de gran tamano en una unica GPU de consumo. El nombre hace referencia a los 56.000 millones de parametros "tal como se distribuye", que incluyen una tabla n-gram PLE de 20.500 millones de filas ademas de los 35.500 millones de parametros del modelo activo.

La innovacion principal es el uso del codec trellis EXL3 (procedente de exllamav3) para recodificar cada experto enrutado por separado, junto con un motor de inferencia especifico llamado TRUSS (rama `q4lite`). Esto permite mantener todos los expertos residentes en VRAM y servir el contexto completo de 262.144 tokens en una RTX 3090 de 24 GB, algo que llama.cpp estandar no puede hacer con estos tensores.

El modelo se distribuye como un fichero base (tronco denso Q8_0 mas tabla PLE int8) y un unico overlay de expertos intercambiable, lo que permite ajustar el punto calidad/tamano sin recargar el tronco. Incluye ademas un drafter MTP opcional que acelera la decodificacion entre un 30 % y un 54 % segun el tipo de trafico. Es relevante para desarrolladores que quieran desplegar un MoE de 35B activos en hardware de gama alta de consumo con contexto muy largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Qwen4-35B-A3B), con tabla n-gram PLE y bloque MTP |
| Parametros totales | 4.105.236.480 (dato safetensors del repo); 56.000 millones contando la tabla PLE de 20.500 millones de filas |
| Parametros activos | 35.500 millones (modelo activo declarado en la model card) |
| Longitud de contexto | 262.144 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | Trellis EXL3 a 4.0, 3.5, 3.0, 2.5 y 2.0 bpw; tronco Q8_0; tabla PLE int8; drafter MTP a 4.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tensores `m3_trellis` para expertos) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (256 expertos enrutados, segun se deduce del empaquetado) y 35.500 millones de parametros activos. Sobre esa base, PAW anade dos componentes propios del empaquetado: una tabla n-gram PLE (probablemente "positional lookup embedding" o similar) de 20.500 millones de filas que se sirve en int8 y que explica la diferencia entre los 35,5B activos y los 56B "tal como se distribuye"; y un bloque MTP (multi-token prediction) que actua como drafter especulativo.

La recodificacion usa el codec trellis de exllamav3 (codebook `mul1`) aplicado experto a experto, con todos los 256 expertos conservados en cada pack. La calidad se mide como divergencia KL media hacia el modelo BF16 sobre 4.088 tokens de codigo retenidos (8 secuencias de 1.024, contexto 1.024), con activaciones fp16. Los datos de entrenamiento del modelo base no se detallan en la informacion disponible; tampoco se especifica si hubo RLHF, DPO u otras fases de alineamiento.

La innovacion tecnica destacable es el motor TRUSS, que permite cargar los tensores trellis de expertos en GPU y combinarlos con un overlay externo, mas el drafter MTP con verificacion exacta por parte del modelo objetivo (la salida es byte-identica con y sin drafter en 8 de 8 prompts greedy).

## Capacidades

- Generacion de texto y codigo, incluyendo escritura de codigo three.js/WebGL en una sola pasada (demos de jardin pagoda a 100k de contexto y jardin Eiffel a 200k).
- Razonamiento de multiples pasos y uso como agente, segun el enfoque de la model card ("agent traffic", respuestas de 100 a 2.000 tokens).
- Contexto muy largo: hasta 262.144 tokens, con ejemplos de generacion a 100k y 200k.
- Decodificacion especulativa mediante el bloque MTP propio del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision: no soportada (la model card indica explicitamente "Text only. No vision tower.").
- Audio: no disponible.

## Casos de uso

- Agentes de codigo con contexto de repositorio completo: con 262.144 tokens se puede inyectar un arbol de proyecto grande y mantener el estado entre turnos; el modo agente es el escenario para el que el autor recomienda el pack de 4.0 bpw (134,8 tok/s en respuestas de 100 a 2.000 tokens con drafter).
- Generacion de escenas 3D y shaders en una sola pasada: las demos de la model card muestran codigo three.js/WebGL completo generado a partir de un prompt de texto y renderizado en navegador, util para prototipado de contenido interactivo.
- Asistente de escritura larga de codigo o HTML: con respuestas de mas de 2.000 tokens el modelo mantiene 94,8 tok/s con drafter y 72,3 tok/s sin el, adecuado para generar ficheros completos.
- Servicio local de inferencia en una unica RTX 3090: el pack de 2.0 bpw deja 4,1 GiB de VRAM libres a 262k de contexto, lo que permite convivir con otros procesos en la misma GPU.
- Analisis de documentos extensos: contratos, especificaciones o bases de codigo de cientos de miles de tokens caben en la ventana sin truncar, con la salvedad de que mas alla de 262.144 tokens el modelo extrapola.
- Despliegue con requisitos de licencia permisiva: al ser Apache 2.0, se puede integrar en productos comerciales sin las restricciones de licencias copyleft o de uso limitado.
- Evaluacion comparativa de cuantizaciones: los cinco packs (2.0 a 4.0 bpw) con sus valores de KL y top-1 permiten medir el impacto de la tasa de bits en una carga concreta antes de fijar el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card solo aporta metricas de fidelidad de cuantizacion y de velocidad:

| Metrica | 4.0 bpw | 3.5 bpw | 3.0 bpw | 2.5 bpw | 2.0 bpw |
|---|---|---|---|---|---|
| Tamano del pack | 15,15 GiB | 13,27 GiB | 11,40 GiB | 9,52 GiB | 7,65 GiB |
| KL media (vs BF16) | 0,0303 | 0,0367 | 0,0432 | 0,0486 | 0,0788 |
| Top-1 coincidencia | 95,74 % | 95,87 % | 95,69 % | 95,11 % | 92,98 % |

| Metrica de velocidad (RTX 3090, TRUSS) | Sin drafter | Con drafter MTP |
|---|---|---|
| Decodificacion greedy, 4.0 bpw | 100,9 tok/s | 155,3 tok/s |
| Respuestas de 100 a 2.000 tokens | 83,4 tok/s | 134,8 tok/s |
| Respuestas de 2.000 tokens o mas | 72,3 tok/s | 94,8 tok/s |
| Prefill | ~3.900 tok/s | ~3.900 tok/s |
| Tasa de aceptacion del drafter | — | 24-41 % con 3-5 drafts; 65-71 % con 1 draft |

Notas: la KL es una media sobre 4.088 tokens de codigo; la mediana por token es 0,0011 frente a la media de 0,0303, y el 1 % peor de tokens concentra el 44 % de la media. La media recortada (descartando el 1 % peor) es 0,019. El tiempo de carga es de aproximadamente 40 s.

## Requisitos de hardware

- VRAM: el pack base ocupa 22,24 GiB (tronco Q8_0 mas tabla PLE int8 a 262.144 de contexto). El overlay de expertos anade 15,15 GiB a 4.0 bpw, 13,27 GiB a 3.5 bpw, 11,40 GiB a 3.0 bpw, 9,52 GiB a 2.5 bpw y 7,65 GiB a 2.0 bpw. El drafter anade 0,43 GiB.
- GPU recomendada segun el autor: una RTX 3090 de 24 GB, con 1,2 GiB de VRAM libre a 4.0 bpw y 262k de contexto, y 4,1 GiB libres a 2.0 bpw.
- Cabe en GPU de consumo: si, en RTX 3090 (arquitectura sm_86, la que usa la compilacion documentada). No se documenta compatibilidad con otras consumer GPU.
- Opciones de despliegue: exclusivamente TRUSS (rama `q4lite`), compilado con CMake y CUDA; se sirve con `python3 -m server.app` y dependencias fastapi, uvicorn, anyio, numpy, transformers y torch. llama.cpp estandar no puede leer los tensores `m3_trellis`.
- Latencia y throughput: 155 tok/s de generacion con drafter y 101 tok/s sin el; unos 3.900 tok/s de prefill; carga de aproximadamente 40 s.
- Restriccion operativa: un solo overlay por servidor; cambiar de tasa de bits exige reiniciar con otra variable `TRUSS_EXPERT_OVERLAY`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAW-56B-X3.1 (este) | 35,5B activos / 56B empaquetados | 262.144 | Trellis 2.0-4.0 bpw | Apache 2.0 | GGUF, requiere TRUSS |
| Qwen4-35B-A3B (base) | 35B activos | no disponible | BF16 y formatos estandar | no disponible en la informacion | Hugging Face (Qwen) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- Solo texto: no incluye torre de vision, por lo que no procesa imagenes.
- Es una cuantizacion, no un modelo nuevo: la calidad depende de la tasa de bits de los expertos enrutados; 4.0 bpw es el archivo recomendado para uso con agentes y 3.5 bpw la opcion cuando falta VRAM.
- Mas alla de 262.144 tokens el modelo extrapola y la calidad no esta garantizada.
- Dependencia de un motor no estandar (TRUSS, rama `q4lite`): no funciona con llama.cpp, Ollama, vLLM ni TGI, lo que limita el despliegue en infraestructura convencional.
- Un unico overlay por servidor: no se puede cambiar de tasa de bits en caliente.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los demos de codigo generado no constituyen una evaluacion de fidelidad factual.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas: no disponibles; la presencia de un fichero `draft_vocab_en.bin` sugiere un enfoque principal en ingles, pero no se confirma.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, cuya licencia no se detalla en la informacion disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 5 de diciembre de 2026: es un artefacto muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/lackonendes/PAW-56B-X3.1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor TRUSS: https://github.com/irawanw/truss (rama `q4lite`)
- Documentacion de serving: SERVING.md en el repositorio del modelo
- Demo jardin pagoda (100k contexto): https://huggingface.co/lackonendes/PAW-56B-X3.1-GGUF/resolve/main/assets/pagoda_100k.webm
- Demo jardin Eiffel (200k contexto): https://huggingface.co/lackonendes/PAW-56B-X3.1-GGUF/resolve/main/assets/eiffel_200k.mp4
- Codec trellis: exllamav3 (EXL3, codebook `mul1`)
