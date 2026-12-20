# loom-draft/HauhauCS-Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-loom

## Resumen

`loom-draft/HauhauCS-Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-loom` es un paquete de despliegue en formato Loom (`.loom` más una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-Q4_K_M.gguf`, derivado a su vez del modelo base `HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced`. Lo publica el usuario `loom-draft` y esta pensado para ejecutarse sobre GPUs AMD mediante el runtime `hrx-loom`/`loom-serve`, con foco en el acelerador Strix Halo.

El modelo subyacente tiene 12.000 millones de parametros, es una variante afinada de Gemma 4 con cuantizacion consciente de cuantizacion (QAT) y un ajuste "uncensored" que relaja los filtros de rechazo del modelo original. El paquete en si no es un modelo nuevo: es una compilacion de programas Loom generados con `loom-port` a partir del GGUF sin modificar, con medidas de rendimiento frente a llama.cpp ROCm en hardware AMD.

Su relevancia es acotada pero concreta: documenta el estado experimental del ecosistema Loom para ejecutar GGUF de 12B en GPUs AMD de memoria unificada, y sirve como referencia de rendimiento (decode y prefill) en Strix Halo a 85 W. Es un artefacto de borrador ("draft runtime"), no una version estable de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles finos no disponibles) |
| Parametros totales | 12.000 millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF se sirve con `-c 65536` en la comparativa con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas Loom (`.loom` + `model.json`); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo Gemma 4 subyacente ni su proceso de entrenamiento. Se sabe que el checkpoint base emplea QAT (quantization-aware training), lo que implica que la cuantizacion Q4_K_M se incorporo durante el entrenamiento para reducir la perdida de calidad respecto a una cuantizacion post-hoc. El sufijo "Uncensored" indica un ajuste fino que elimina o relaja las politicas de rechazo del modelo original, y "Balanced" sugiere un compromiso entre utilidad y alineacion, aunque no se documenta la metodologia exacta (RLHF, DPO u otros).

El paquete Loom anade una capa de ejecucion: `loom-port` genera programas `.loom` (kernels compilados para el runtime `hrx-system`) a partir del GGUF sin modificar el modelo, y `loom-serve` expone una API compatible con OpenAI. El runtime soportado es `hrx-loom` 0.3.0 con backports de `loom-port` en el commit `85a695125d`; las versiones publicadas de hrx-loom y Lemonade aun no pueden servir estos programas. La decodificacion especulativa no aplica (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo).

## Capacidades

- Generacion de texto conversacional via API OpenAI-style `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea en la configuracion medida.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la soporta).
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en GPU AMD: el modelo puede servir chat multi-turno con hasta 40.960 tokens de contexto a traves de `loom-serve`, adecuado para entornos donde no se quiere depender de APIs en la nube y se dispone de un acelerador Strix Halo.
- Procesamiento de documentos largos en local: con 40k tokens de contexto y un prefill medido de 572,7 tok/s a 32k, es viable resumir o extraer informacion de documentos extensos en una estacion de trabajo con memoria unificada.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye medidas reproducibles (decode y prefill a 1k, 2k, 8k, 16k y 32k) que sirven para decidir entre motores de inferencia en hardware AMD.
- Prototipado de aplicaciones con API compatible OpenAI: al exponer `/v1/chat/completions`, se puede integrar con clientes existentes (SDKs de OpenAI, frameworks de agentes) sin cambios de codigo, siempre que no se requieran imagenes ni audio.
- Generacion de texto sin filtros de rechazo: la variante "Uncensored" permite experimentar con prompts que el Gemma 4 estandar rechazaria, util en investigacion sobre alineacion y evalucion de sesgos, con las cautelas legales correspondientes.
- Benchmarking de kernels ROCm: los programas `.loom` generados permiten medir el rendimiento de kernels compilados para AMD frente a las implementaciones de llama.cpp ROCm y Vulkan en el mismo GGUF.

## Benchmarks y rendimiento

Medidas publicadas por el autor frente a llama.cpp ROCm `llamacpp-rocm/b1412`, mismo GGUF, mismo runner AMD DevLab Dispatch Strix Halo a 85 W, mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 27,9 | +5 % |
| Decode tok/s, contexto 2k | 26,4 | +9 % |
| Decode tok/s, contexto 32k | 18,1 | -18 % |
| Prefill tok/s, documento 1k | 1006,2 | +50 % |
| Prefill tok/s, documento 2k | 1034,3 | +43 % |
| Prefill tok/s, documento 8k | 920,6 | +30 % |
| Prefill tok/s, documento 16k | 765,5 | +18 % |
| Prefill tok/s, documento 32k | 572,7 | +6 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`, con ruido de +-3 % considerado empate. Medicion del 2026-12-20 en runner X2-LA05-S01-D08, Linux, `hrx-loom` desde `loom-port 85a695125d`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 12B ocupa aproximadamente 7-8 GB de pesos, mas overhead de contexto (hasta 40.960 tokens) y del pool de memoria fijo (`--pool_backing=fixed`).
- GPU recomendadas: AMD Strix Halo (memoria unificada) es el objetivo declarado y el hardware de las mediciones; no hay datos para NVIDIA ni otras AMD.
- Cabe en GPU consumer: si, en GPUs con al menos ~16 GB de memoria efectiva, aunque el soporte de Loom esta orientado a AMD.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`); requiere compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel si se usa el runtime en borrador.
- Latencia y throughput: decode de 18,1 a 27,9 tok/s segun contexto; prefill de 572,7 a 1034,3 tok/s segun tamano del documento, en Strix Halo a 85 W.
- Concurrencia: 1 peticion simultanea en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| HauhauCS-Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced (este paquete Loom) | 12B | 40.960 (preset Loom) | MIT | GGUF + Loom | Runtime AMD en borrador |
| HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced (GGUF original) | 12B | no disponible | MIT | GGUF | Mismo checkpoint, sin capa Loom; ejecutable con llama.cpp |
| Gemma 4 12B (familia base) | 12B | no disponible | no disponible | safetensors/GGUF | Modelo original con filtros de seguridad; vision y audio soportados |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 12B | hasta 65.536 (`-c 65536`) | MIT (herramienta) | GGUF | Referencia de rendimiento; -5 % a -50 % en prefill, +18 % en decode a 32k |

La comparativa de rendimiento con llama.cpp esta documentada en la tabla de benchmarks; no hay comparativas de calidad con otros modelos de 12B en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence" o fallidas en la model card, por lo que no hay garantia de que la salida coincida token a token con la referencia de llama.cpp.
- El ajuste "Uncensored" relaja los filtros de rechazo del modelo original, lo que incrementa el riesgo de generar contenido inapropiado o danoso; la licencia MIT no exime de responsabilidad legal por el uso.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- Sin soporte de vision ni audio en Loom, aunque el modelo upstream si los tiene.
- Concurrencia limitada a 1 peticion simultanea en la configuracion medida.
- Decode a contexto 32k es un 18 % mas lento que llama.cpp en la misma GPU, por lo que para contextos largos puede ser preferible llama.cpp.
- No hay datos de calidad (benchmarks) que permitan comparar el modelo con alternativas de 12B.
- El paquete de 0,1 GB no incluye los pesos completos; estos se descargan aparte con `loom-fetch`.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced-loom
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced
- Runtime hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50561254625
