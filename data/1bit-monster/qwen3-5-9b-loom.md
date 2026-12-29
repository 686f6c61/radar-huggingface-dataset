# 1bit-MONSTER/qwen3.5-9b-loom

## Resumen

Qwen3.5-9B-loom es un paquete de inferencia en formato `.loom` (programas `.loom` más una tarjeta `model.json`) construido sobre el checkpoint GGUF sin modificar `Qwen3.5-9B-Q5_K_M.gguf` de unsloth, que a su vez deriva del modelo multimodal Qwen3.5-9B. El paquete lo publica el usuario 1bit-MONSTER y está orientado específicamente a la ejecución en GPU integradas AMD Ryzen AI Max+ 395 («Strix Halo», gfx1151) mediante el motor Loom (`hrx-loom` 0.3.0) y el flujo de trabajo `loom-skills`. Es, por tanto, una distribución de rendimiento y despliegue, no un modelo nuevo entrenado desde cero.

Su relevancia reciente es de doble naturaleza. Por un lado, fija un criterio reproducible de selección de cuantización: de la escalera de cuantizaciones medidas frente al BF16 de referencia, elige la menor que supera un umbral del 95 % de coincidencia en el token top-1 (Q5_K_M con 95,81 % en una escalera de 16 fragmentos y 95,578 % en una ejecución de asentamiento de 80 fragmentos), descartando Q4_K_XL (94,90 %). Por otro lado, incorpora decodificación especulativa propia (DFlash, profundidad 3) que eleva la decodificación de 34,48 a 49,88 tok/s en el mismo hardware.

El resultado es un paquete listo para `loom-fetch` y `loom-serve` que sirve un endpoint compatible con chat completions y ofrece un prefill sostenido de en torno a 1.500 tok/s y decodificación cercana a 50 tok/s en un SoC de memoria unificada, sin depender de una GPU discrete de gran formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Qwen3.5-9B; empaquetado para el motor Loom |
| Parametros totales | No disponible en la informacion proporcionada (la nomenclatura del modelo base indica 9B) |
| Parametros activos | No aplica (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible de forma explicita; las mediciones cubren hasta 32k tokens de prefill y contexto |
| Tipos de cuantizacion | Escalera medida: BF16 (referencia, 17,92 GB), Q8_0 (9,53 GB), Q6_K (7,46 GB), Q5_K_M (6,58 GB, elegida), UD-Q4_K_XL (5,97 GB), Q3_K_M (4,67 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-9B-Q5_K_M.gguf`) empaquetado en `.loom` con tarjeta `model.json` |

## Arquitectura y entrenamiento

No hay información sobre el entrenamiento original del modelo base Qwen3.5-9B en la información proporcionada (datos, número de tokens, composición, técnicas de alineación como RLHF o DPO). Las etiquetas del repositorio indican que es un modelo multimodal de tipo image-text-to-text con soporte de visión, y que el paquete conserva las etiquetas `thinking` del modelo base, con un modo de pensamiento opcional desactivable mediante `chat_template_kwargs` (`enable_thinking: false`) en la petición. Tampoco se dispone de datos sobre innovaciones de la arquitectura base (atención lineal, decodificación especulativa nativa, etc.).

La innovación técnica documentada está en la capa de despliegue. El paquete emplea decodificación especulativa «drafted» con un mecanismo denominado DFlash a profundidad 3, además de una decodificación sin borrador (`draft_depth` 0). Medido sobre el mismo Q5_K_M, el modo con borrador pasa de 34,48 a 49,88 tok/s en decodificación de 300 tokens y de 29,90 a 47,26 tok/s tras un prompt de ~2k tokens, con un ligero coste en prefill (1.608,2 → 1.546,6 tok/s a ~1k). La selección de cuantización se validó con `llama-perplexity --kl-divergence` frente a los logits de referencia BF16 de unsloth (PPL 9,1043 ± 0,37701) sobre wikitext-2-raw (16 ventanas × 512 tokens).

## Capacidades

- Generación de texto y conversaciónmulti-turno servida por una API compatible con `/v1/chat/completions`.
- Comprensión de imagen y texto (pipeline `image-text-to-text`, etiqueta `vision` en el paquete).
- Modo de razonamiento opcional mediante etiquetas think, activable o desactivable por petición.
- Decodificación especulativa con borrador DFlash a profundidad 3 para reducir la latencia de generación.
- Servicio concurrente: se han medido 4 flujos simultáneos con un agregado de decodificación de 134,9 tok/s en Loom frente a 111,3 tok/s en llama.cpp.
- Rango de contexto trabajado hasta 32k tokens en las mediciones de prefill.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Servicio de chat multimodal en local sobre un Ryzen AI Max+ 395: con `loom-serve --model=Qwen3.5-9B` y el preset `chat` se obtiene un endpoint compatible con OpenAI; el paquete incluye los parámetros exactos de arranque (`completion_spin_ns=4294967295`, `--pool_backing=fixed`) que producen las cifras publicadas.
- Asistentes sobre documentos de hasta 32k tokens: el motor mantiene un prefill de 1.309,5 tok/s en documentos de 32k (frente a 811,5 tok/s de llama.cpp), lo que permite ingerir contratos, manales o expedientes largos en una sola petición sin esperas de minutos.
- Analizadores de imagen en segundo plano: al ser un paquete image-text-to-text, puede describir capturas de pantalla, extraer texto de imágenes o clasificar documentación escaneada en flujos locales sin enviar datos a la nube.
- Múltiples usuarios concurrentes en un mismo equipo: con 4 flujos simultáneos el agregado medido es de 134,9 tok/s, suficiente para un pequeño equipo de desarrollo compartiendo una estación con memoria unificada.
- Evaluación reproducible de cuantizaciones frente a BF16: el paquete y su metodología (KL-divergence sobre wikitext-2-raw con `llama-perplexity --kl-divergence` de un fork de llama.cpp) sirven de plantilla para comparar Q5_K_M frente a Q8_0, Q6_K o Q4_K_XL en un equipo propio antes de fijar un despliegue.
- Integración en pipelines de pruebas de motores de inferencia: el instrumento `loom-benchmark perf.py` (modo `--kind loom`, conteo de tokens desde el bloque `usage`, mediana de 5 repeticiones en prefill) permite automatizar la comparación entre Loom y llama.cpp ROCm `b1395` sobre el mismo GGUF y la misma máquina.
- Despliegue de bajo coste con calidad controlada: Q5_K_M ocupa 6,58 GB en disco y cae dentro de un presupuesto de memoria unificada del SoC, manteniendo un 95,578 % de coincidencia top-1 con el BF16, lo que permite huéspedes de inferencia sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información proporcionada. Sí hay métricas de fidelidad de cuantización y de rendimiento del motor:

| Archivo | Tamano | KLD medio vs BF16 | Mismo top-1 |
|---|---|---|---|
| Qwen3.5-9B-BF16.gguf (referencia) | 17,92 GB | 0,0000 | 100,00 % |
| Qwen3.5-9B-Q8_0.gguf | 9,53 GB | 0,0014 | 98,68 ± 0,18 % |
| Qwen3.5-9B-Q6_K.gguf | 7,46 GB | 0,0077 | 96,52 ± 0,29 % |
| Qwen3.5-9B-Q5_K_M.gguf (este paquete) | 6,58 GB | 0,0126 | 95,81 ± 0,31 % (16 fragmentos); 95,578 ± 0,144 % naive, SE agrupado 0,157 % (80 fragmentos) |
| Qwen3.5-9B-UD-Q4_K_XL.gguf (paquete anterior) | 5,97 GB | 0,0160 | 94,90 ± 0,34 % |
| Qwen3.5-9B-Q3_K_M.gguf | 4,67 GB | 0,0737 | 88,87 ± 0,49 % |

Rendimiento medido en el paquete Q5_K_M (2026-12-16, AMD Ryzen AI Max+ 395):

| Paquete | Modo | Decode tok/s (300) | Decode tok/s tras ~2k (256) | Prefill tok/s (~1k) | Prefill tok/s (~2k) |
|---|---|---|---|---|---|
| Q5_K_M (este) | con borrador DFlash, profundidad 3 | 49,88 | 47,26 | 1.546,6 | 1.569,1 |
| Q5_K_M (este) | sin borrador (`draft_depth` 0) | 34,48 | 29,90 | 1.608,2 | 1.565,1 |
| UD-Q4_K_XL | con borrador | 55,91 | 49,86 | 1.503,1 | 1.544,1 |
| UD-Q4_K_XL | sin borrador | 34,85 | 34,68 | 1.399,7 | 1.370,1 |

Comparativa Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1395`), medida sobre el paquete UD-Q4_K_XL anterior y no repetida sobre Q5_K_M:

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 36,1 | 58,3 | +61 % |
| Decode tok/s, contexto 2k | 34,2 | 53,2 | +56 % |
| Decode tok/s, contexto 32k | 29,9 | 43,2 | +44 % |
| Prefill tok/s, documento 1k | 998,3 | 1.494,5 | +50 % |
| Prefill tok/s, documento 2k | 1.020,2 | 1.490,7 | +46 % |
| Prefill tok/s, documento 8k | 989,6 | 1.516,5 | +53 % |
| Prefill tok/s, documento 16k | 906,0 | 1.458,7 | +61 % |
| Prefill tok/s, documento 32k | 811,5 | 1.309,5 | +61 % |
| 4 flujos, decode agregado tok/s | 111,3 | 134,9 | +21 % |

Las cifras de Loom corresponden a una sola sesión (mediana de 1; 4 flujos, mediana de 1), con espera activa en las finalizaciones de GPU y el cliente midiendo los tiempos en el caso de Loom y el servidor en el caso de llama.cpp.

## Requisitos de hardware

- Memoria estimada: el archivo Q5_K_M pesa 6,58 GB en disco; con el pool fijo (`--pool_backing=fixed`) la memoria del presupuesto se reserva por adelantado, por lo que hay que contar además con el espacio de la caché KV hasta el contexto objetivo (las mediciones llegan a 32k tokens).
- Hardware validado: AMD Ryzen AI Max+ 395 (gfx1151, «Strix Halo») con memoria unificada. Todas las cifras publicadas provienen de ese SoC.
- GPU discretas compatibles: no disponibles en la información proporcionada; el paquete está dirigido a `amdgpu://` y no se documentan pruebas en NVIDIA ni en consumer GPU convencionales.
- Herramientas: `pipx install "hrx-loom[hf]==0.3.0"` para obtener `loom-fetch` y `loom-serve`; la generación del paquete se hizo con el flujo `loom-skills`.
- Arranque recomendado: `loom-serve --model=Qwen3.5-9B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`. La espera activa consume CPU mientras hay trabajo de GPU en vuelo y es la configuración usada para las cifras de rendimiento.
- Latencia y throughput: 49,88 tok/s decodificando con borrador (300 tokens), 47,26 tok/s tras un prompt de ~2k, y prefill de 1.546,6 tok/s a ~1k y 1.569,1 tok/s a ~2k; la caída de prefill a 32k solo está medida en Loom sobre el paquete Q4_K_XL anterior (1.309,5 tok/s).
- Otros motores: el mismo GGUF funciona con llama.cpp (comparado con ROCm `b1395`); no se documentan vLLM, Ollama ni TGI en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con otros modelos de 9B. La comparativa disponible es interna al propio repositorio (cuantizaciones y motores):

| Alternativa | Tipo | Tamano | Coincidencia top-1 vs BF16 | Rendimiento decode | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-9B-Q5_K_M (este paquete) | GGUF + Loom, con DFlash | 6,58 GB | 95,81 % (ladder) / 95,578 % (80 fragmentos) | 49,88 tok/s con borrador | Apache 2.0 |
| Qwen3.5-9B-UD-Q4_K_XL (paquete anterior) | GGUF + Loom | 5,97 GB | 94,90 % (por debajo del umbral) | 55,91 tok/s con borrador | Apache 2.0 |
| Qwen3.5-9B-Q6_K | GGUF | 7,46 GB | 96,52 % | no medido en Loom | Apache 2.0 |
| Qwen3.5-9B-Q8_0 | GGUF | 9,53 GB | 98,68 % | no medido en Loom | Apache 2.0 |
| unsloth/Qwen3.5-9B-GGUF (BF16) | GGUF de referencia | 17,92 GB | 100,00 % (auto-referencia) | no medido en Loom | Apache 2.0 |

Frente a llama.cpp como motor alternativo del mismo modelo, Loom reporta entre +44 % y +61 % en decodificación y entre +46 % y +61 % en prefill, con la salvedad de que ese margen se midió sobre el paquete 4 bits anterior y no sobre el Q5_K_M actual.

## Limitaciones y advertencias

- Sesgos conocidos del modelo base Qwen3.5-9B: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se aportan datos de evaluación en tareas abiertas; las únicas métricas publicadas son de fidelidad de cuantización y de rendimiento del motor, no de calidad generativa.
- Seguridad del benchmarking: la comparativa Loom frente a llama.cpp se hizo con mediana de 1 sesión y con instrumentos asimétricos (cliente frente a servidor), y la tabla de márgenes corresponde al paquete UD-Q4_K_XL previo, no al Q5_K_M actual. Los porcentajes de «% de roofline» superiores al 100 % en decodificación están marcados en la fuente con el símbolo ‡ y no se explican; conviene tratarlos con cautela.
- Plataforma: el paquete está validado exclusivamente en AMD Ryzen AI Max+ 395 (gfx1151) con `hrx-loom` 0.3.0. En otra GPU o en otro motor los rendimientos no son extrapolables.
- Memoria: `--pool_backing=fixed` reserva la memoria por adelantado; en equipos con poca RAM unificada libre o con muchos procesos compitiendo puede provocar fallos de reserva. La espera activa (`completion_spin_ns=4294967295`) ocupa CPU durante la inferencia.
- Idiomas soportados y cobertura multilingüe: no disponibles, lo que impide garantizar calidad fuera de los idiomas que el modelo base tenga entrenados.
- Licencia: Apache 2.0, permisiva para uso comercial; no obstante, la licencia del modelo base Qwen3.5-9B debe verificarse por separado por si impone condiciones adicionales sobre pesos derivados.
- Modo de razonamiento: las etiquetas think están presentes y el modo se controla por petición; si no se desactiva explícitamente (`enable_thinking: false`), la latencia y el consumo de tokens aumentan.
- Formato propietario: los programas `.loom` y `model.json` requieren el motor Loom y una versión concreta (`hrx-loom==0.3.0`); no son cargables por herramientas que solo entiendan GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-9b-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Motor Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Página del pipeline Loom en Hugging Face: https://huggingface.co/pipeline/chat
- Página del pipeline de corpus de evaluación: https://huggingface.co/pipeline/fill-mask
