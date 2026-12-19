# jdziat/Inkling-2-Mini-QTIP-FLUTE-BITCOS-GGUF

## Resumen

Inkling-2-Mini-QTIP-FLUTE-BITCOS-GGUF es una coleccion de builds cuantizados en formato GGUF del modelo thinkingmachines/Inkling-2-Mini, publicada por el usuario jdziat. El modelo base es un Mixture-of-Experts (MoE) de 26.4B parametros totales con 24 capas y un nucleo recurrente de triple pasada (L6-L17) con 128 expertos y top-8 de enrutamiento. Esta ficha cubre las variantes cuantizadas (FLUTE 4-bit, QTIP 2-bit y BITCOS ternario) junto con cabezas de borrador especulativo DFlash y EAGLE-3 emparejadas.

La relevancia de esta publicacion reside en que aplica tecnicas de cuantizacion agresivas (FLUTE 4-bit, QTIP 2-bit y BITCOS ternario de ~1.48 bpw) sobre un modelo post-entrenado con RLVR de dos olas (DAPO verificado por ejecucion), logrando que un modelo MoE de 26.4B quepa en GPUs de consumo de 12-24 GB con velocidades de decodificacion superiores a 100 t/s en RTX 4090 gracias a la decodificacion especulativa.

Estas builds son solo de texto (el codificador de vision se excluye) y requieren el runtime Newt, ya que llama.cpp upstream no soporta los kernels `inkling2_loop`, FLUTE, QTIP, BITCOS, Super-Expert ni DFlash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con nucleo recurrente de triple pasada (L6-L17), 24 capas, 128 expertos top-8 |
| Parametros totales | 26.4B (modelo base); 7.016.308.890 en metadatos del Hub para esta build |
| Parametros activos | no disponible |
| Longitud de contexto | 16K (configuracion de referencia en la model card) |
| Tipos de cuantizacion | FLUTE 4-bit, QTIP 2-bit (4HP+20), BITCOS ternario (~1.48 bpw), Q6_K en capas densas |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 24 capas y un nucleo recurrente de triple pasada en las capas L6-L17 (loop recurrente), con 128 expertos y enrutamiento top-8. Sobre esta arquitectura se aplico post-entrenamiento con SFT + KL seguido de dos olas de RLVR on-policy con DAPO verificado por ejecucion, alcanzando 26/26 (100%) en BF16 fusionado segun la model card. El checkpoint oficial NVFP4 + MXFP8 se reconstruyo a BF16 bit-exacto como profesor antes de cuantizar.

Las builds GGUF incorporan "Super-Experts" (top-4) sobre el MoE, capas densas en Q6_K y los formatos FLUTE 4-bit, QTIP 2-bit o BITCOS ternario. Se emparejan con cabezas DFlash (4 capas o 2 capas, 5 taps) y EAGLE-3 (3 taps, vocabulario de 32K) para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Generacion de codigo en tareas de programacion competitiva y funcional (LiveCodeBench v5, HumanEval, MBPP).
- Tool calling / function calling (20/20 en evaluacion de tool calling segun la model card).
- Razonamiento multi-paso y uso de agentes.
- Modo de razonamiento con etiquetas think (soportado via `--think-branch-penalty`).
- Decodificacion especulativa con DFlash y EAGLE-3.
- Solo texto: el codificador de vision se excluye en estas builds GGUF.

## Casos de uso

- Asistente de codigo en local para GPUs de 16-24 GB: la variante FLUTE4-SE4-RLVR (14.42 GiB) ofrece 60.91% en LiveCodeBench v5 con 75.7 t/s en RTX 4090, adecuada para autocompletado y generacion de funciones en entornos de desarrollo sin conexion.
- Generacion de codigo acelerada en escritorio: con DFlash2L-Q8_0 (120 MiB) y `--draft-max 3` se alcanzan 106.4 t/s en Python, util para iteracion interactiva en notebooks o editores.
- Agentes de tool calling: el modelo puntua 20/20 en evaluacion de tool calling, lo que permite integrarlo en pipelines de agentes que invocan APIs y funciones de forma multi-paso.
- Servidor OpenAI-compatible local: `llama-server` con `-c 16384` permite exponer el modelo como endpoint compatible con la API de OpenAI para prototipado y pruebas de aplicaciones.
- Despliegue en GPUs de 12 GB: la variante BITCOS-SE4-RLVR (9.00 GiB, ~11.3 GiB VRAM) permite ejecutar el modelo en tarjetas consumer de gama media para tareas de chat y generacion de codigo ligera.
- Evaluacion de tecnicas de cuantizacion: los distintos formatos (FLUTE, QTIP, BITCOS) y cabezas especulativas permiten comparar precision y rendimiento en un mismo modelo base para investigacion en compresion de modelos.
- Razonamiento con modo think: el modelo soporta cadenas de razonamiento extensas, util para resolver problemas de matematicas y logica en entornos educativos o de analisis.

## Benchmarks y rendimiento

| Variante | LiveCodeBench v5 | HumanEval / HE+ | MBPP / MBPP+ | Coding-26 | Tool | t/s (RTX 4090) |
|---|---:|---:|---:|---:|---:|---:|
| FLUTE4-SE4-RLVR | 60.91% | 94.5% / 88.4% | 91.5% / 77.8% | 25/26 | 20/20 | 75.7 |
| QTIP2-4HP-SE4-RLVR | 55.00% | 95.1% / 87.8% | 90.7% / 78.0% | 24/26 | 20/20 | 64.7 |
| BITCOS-SE4-RLVR | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Rendimiento con decodificacion especulativa (RTX 4090, Python code):

| Variante + borrador | t/s | Notas |
|---|---:|---|
| FLUTE4 + DFlash2L-Q8_0 (`--draft-max 3`) | 106.4 | +49% vs base, 120 MiB |
| FLUTE4 + DFlash2L-F16 (`--draft-max 3`) | 106.8 | 226 MiB |
| FLUTE4 + DFlash-F16 | ~40% acceptance | +20.8% en GPUs limitadas por ancho de banda |
| FLUTE4 + EAGLE-3-F16 | 77.1 | 1.84 tok/verify |
| FLUTE4 + EAGLE-3-Q8_0 | 82.8 | 36.8% acceptance a `--draft-max 2` |
| QTIP2 + DFlash2L-Q8_0 (`--draft-max 3`) | 80.1 | +21% vs 66.3 t/s base |
| QTIP2 + EAGLE-3-Q8_0 | 73.4 | 37.7% acceptance a `--draft-max 2` |

## Requisitos de hardware

- VRAM estimada a contexto 16K: FLUTE4-SE4-RLVR 16.59 GiB; QTIP2-4HP-SE4-RLVR 12.35 GiB; BITCOS-SE4-RLVR ~11.3 GiB.
- GPU recomendadas: RTX 4090 (24 GB) para la variante FLUTE4; GPUs de 16 GB para QTIP2; GPUs de 12 GB para BITCOS.
- Cabe en GPU consumer: si, en RTX 4090 (FLUTE4), RTX 4080/4070 Ti Super (QTIP2) y GPUs de 12 GB (BITCOS).
- Opciones de despliegue: exclusivamente el runtime Newt (llama-cli y llama-server de la release de Newt). llama.cpp upstream no soporta los formatos.
- Latencia y throughput: 75.7 t/s base en RTX 4090 con FLUTE4; hasta 106.4 t/s con DFlash2L-Q8_0 en codigo Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini FLUTE4 (esta build) | 26.4B totales | 16K | apache-2.0 | GGUF | 60.91% LCB v5, 75.7 t/s |
| Inkling-2-Mini QTIP2 (esta build) | 26.4B totales | 16K | apache-2.0 | GGUF | 55.00% LCB v5, 64.7 t/s |
| thinkingmachines/Inkling-2-Mini (base BF16) | 26.4B totales | 16K | apache-2.0 | safetensors | Referencia sin cuantizar |
| Otros MoE GGUF comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la informacion disponible |

## Limitaciones y advertencias

- Solo texto: el codificador de vision se excluye en estas builds GGUF.
- Idioma: soporte unicamente en ingles (`language: en`).
- Dependencia de runtime: requiere Newt; llama.cpp upstream no soporta `inkling2_loop`, FLUTE, QTIP, BITCOS, Super-Expert ni DFlash.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado tasas especificas.
- Las cuantizaciones de 2-bit y ternarias (QTIP, BITCOS) pueden degradar la precision en tareas fuera de codigo; los benchmarks publicados se centran en generacion de codigo y tool calling.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales del modelo base.
- No se han publicado resultados de benchmarks para la variante BITCOS.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/jdziat/Inkling-2-Mini-QTIP-FLUTE-BITCOS-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Runtime Newt (releases): https://github.com/jdziat/newt/releases
