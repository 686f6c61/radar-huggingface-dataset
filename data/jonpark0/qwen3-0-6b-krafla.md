# jonpark0/Qwen3-0.6B-krafla

## Resumen

Qwen3-0.6B-krafla es una conversión cuantizada del modelo Qwen/Qwen3-0.6B, publicada por el desarrollador jonpark0 para su uso con Krafla, un runtime de inferencia en C11 sin dependencias externas orientado a ejecución en CPU. El repositorio no contiene un modelo nuevo ni un ajuste fino, sino tres ficheros de pesos en formato propio `.mlb` (Q4_0, Q4_0 mixto y Q8_0) más un tokenizador en formato `.mlt`, generados a partir de los safetensors originales de Qwen3-0.6B.

El modelo base es un transformer denso de 0,6 mil millones de parámetros de la familia Qwen3, con una ventana de contexto de 40 960 posiciones y licencia Apache 2.0. La conversión preserva esa arquitectura y ese contexto; lo que cambia es el formato de almacenamiento y el motor de ejecución, pensado para portabilidad en x86-64 (desde SSE2 hasta AVX-512 VNNI) y ARM (desde ARMv7 NEON hasta i8mm y SVE), sin necesidad de GPU.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización con cero descargas y cero likes en el momento de la consulta, útil para quien quiera desplegar Qwen3-0.6B en entornos sin acelerador gráfico con un binario pequeño y sin dependencias. No aporta mejoras de calidad sobre el modelo original; de hecho, la perplejidad medida en wikitext-2 empeora a medida que baja la precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-0.6B) |
| Parámetros totales | 0,6 mil millones (heredados del modelo base) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40 960 posiciones registradas en los ficheros; por defecto 4096 en `ml_run`/`ml_server` salvo `--ctx N` |
| Tipos de cuantización | Q4_0 (4,5 bits/peso), Q4_0 mixto con `emb,v,o,down` en Q8_0, Q8_0 (8,5 bits/peso) |
| Idiomas soportados | no disponible en la información proporcionada (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlb` propietario de Krafla; tokenizador `.mlt` |

Ficheros publicados y métricas declaradas por el autor:

| Fichero | Pesos | Tamaño | Perplejidad (wikitext-2) | Prefill | Decode |
|---|---|---:|---:|---:|---:|
| `Qwen3-0.6B-Q4_0.mlb` | Q4_0 en todas las matrices | 320 MiB | 31,70 | 273 tok/s | 65,6 tok/s |
| `Qwen3-0.6B-Q4_0-mixed.mlb` | Q4_0 con `emb,v,o,down` en Q8_0 | 478 MiB | 28,81 | 228 tok/s | 49,2 tok/s |
| `Qwen3-0.6B-Q8_0.mlb` | Q8_0 en todas las matrices | 604 MiB | 27,89 | 185 tok/s | 40,4 tok/s |
| `tokenizer.mlt` | tokenizador | 3468 KiB | — | — | — |

Las cifras de velocidad se midieron en un runner de GitHub con CPU Intel Xeon Platinum 8370C a 2,80 GHz, 4 hilos, build `avx2` de Krafla, con `ml_bench -n 128` (128 tokens de prompt y 128 tokens decodificados). La perplejidad se calculó con `tools/perplexity.py --ctx 512 --chunks 4`, 4 fragmentos de 512 tokens del conjunto de test de wikitext-2.

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen3-0.6B: un transformer denso decoder-only. Esta publicación no entrena ni ajusta nada; su proceso es puramente de conversión y cuantización. Según la model card, los ficheros se generaron con Krafla 0.8.0 (commit `0b527a0`) el 3 de noviembre de 2026 a partir de los safetensors de `Qwen/Qwen3-0.6B`, mediante tres comandos de `tools/convert.py` con `--wtype q4`, `--wtype q4 --q8 emb,v,o,down` y `--wtype q8`, más `tools/convert_tokenizer.py` para el tokenizador.

La innovación técnica no está en el modelo sino en el formato y el runtime. Q4_0 y Q8_0 mantienen una escala por bloque de 32 pesos, con escalas en f16, lo que resulta en 4,5 y 8,5 bits por peso respectivamente. Krafla es un runtime en C11 sin dependencias que compila para x86-64 (SSE2 hasta AVX-512 VNNI) y ARM (ARMv7 NEON hasta i8mm y SVE), selecciona en tiempo de ejecución la build más capaz que soporte la CPU y expone tanto un binario de inferencia (`ml_run`) como un servidor compatible con la API de OpenAI (`ml_server`). No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF/DPO en esta publicación; todo ello corresponde al modelo base y no se detalla aquí.

## Capacidades

- Generación de texto autoregresiva con el tokenizador original de Qwen3 (chat template `chatml` en los ejemplos de la model card).
- Modo de razonamiento del modelo base, con etiquetas think: el ejemplo de la model card muestra una respuesta que abre y cierra dichas etiquetas y, con el sufijo `/no_think`, las deja vacías antes de contestar.
- Conversación multi-turno a través de `ml_server`, que expone un endpoint compatible con `/v1` de la API de OpenAI.
- Control explícito del tamaño de la caché KV mediante `--ctx N`, con un máximo registrado de 40 960 posiciones.
- Ejecución en CPU sin GPU ni dependencias externas, con builds específicos por conjunto de instrucciones (SSE2, AVX2, AVX-512, NEON, SVE).
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada (no se documenta en esta publicación).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en servidores sin GPU: el fichero Q4_0 ocupa 320 MiB y corre con un binario C11 sin dependencias, lo que permite servir generación de texto en máquinas virtuales pequeñas o contenedores mínimos donde no hay acelerador disponible.
- Prototipado local en estaciones de trabajo x86-64: `ml_run` selecciona automáticamente la build más rápida que soporte la CPU (SSE2, AVX2 o AVX-512), de modo que un desarrollador puede probar prompts y plantillas de chat sin instalar CUDA ni PyTorch.
- Sustitución de un endpoint compatible con OpenAI en pruebas de integración: `ml_server` levanta un servicio en `http://127.0.0.1:8080/v1`, útil para validar clientes y pipelines que esperan el esquema de la API de OpenAI antes de apuntar a un modelo mayor en producción.
- Inferencia en dispositivos ARM: los builds para ARMv7 NEON, AArch64, i8mm y SVE permiten ejecutar el modelo en placas y equipos ARM de 64 y 32 bits, un escenario donde muchas pilas de inferencia habituales no están disponibles.
- Ajuste de compromiso precisión/velocidad: con tres variantes publicadas (Q4_0 a 65,6 tok/s de decode y perplejidad 31,70; Q8_0 a 40,4 tok/s y perplejidad 27,89) se puede elegir el fichero según la tolerancia a la pérdida de calidad y el presupuesto de cómputo.
- Evaluación comparativa de runtimes: al existir una comparación documentada con llama.cpp en el repositorio de Krafla, el modelo sirve como banco de pruebas reproducible para medir throughput de prefill y decode en CPU con distintos conjuntos de instrucciones.
- Tareas de generación corta con contexto moderado: con la caché KV por defecto de 4096 posiciones, encaja en resúmenes, clasificación de texto y respuestas de chat de un solo turno donde no se necesita la ventana completa de 40 960.

## Benchmarks y rendimiento

La model card solo publica perplejidad en wikitext-2 y velocidades de prefill/decode medidas en el hardware indicado. No hay resultados de MMLU, HumanEval, GSM8K ni de otras suites estándar en la información disponible.

| Métrica | Q4_0 | Q4_0 mixto | Q8_0 |
|---|---:|---:|---:|
| Perplejidad wikitext-2 (menor es mejor) | 31,70 | 28,81 | 27,89 |
| Prefill (tok/s) | 273 | 228 | 185 |
| Decode (tok/s) | 65,6 | 49,2 | 40,4 |
| Tamaño | 320 MiB | 478 MiB | 604 MiB |

Las cifras corresponden a un Intel Xeon Platinum 8370C a 2,80 GHz con 4 hilos y build `avx2`. La perplejidad solo es comparable entre ficheros del mismo modelo, según advierte el propio autor.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU.
- Memoria principal: el fichero Q4_0 requiere unos 320 MiB de pesos más la caché KV, cuyo tamaño crece con `--ctx N`; Q8_0 sube a 604 MiB de pesos.
- CPU x86-64: cualquier procesador con SSE2 como mínimo; se aprovechan AVX2 y AVX-512 VNNI cuando están disponibles.
- CPU ARM: ARMv7 con NEON, AArch64, y extensiones i8mm y SVE en los builds correspondientes.
- GPU: no se soportan GPU en este runtime; no hay backend CUDA, ROCm ni Metal documentado.
- Sistemas operativos con binarios publicados: Linux x86-64, AArch64, ARMv7 y Windows x86-64.
- Despliegue: releases de Krafla 0.8.0 o superior; `ml_run` para CLI y `ml_server` para servicio compatible con la API de OpenAI. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Throughput de referencia: 65,6 tok/s de decode y 273 tok/s de prefill con Q4_0 en el hardware de la model card; el rendimiento real variará según CPU e instrucciones disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen3-0.6B-krafla (esta ficha) | 0,6 B | 40 960 (4096 por defecto) | `.mlb` + Krafla (CPU) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-0.6B (original) | 0,6 B | 40 960 | safetensors, ecosistema transformers | Apache 2.0 | Hugging Face |
| Conversiones GGUF de Qwen3-0.6B para llama.cpp | 0,6 B | 40 960 | GGUF + llama.cpp (CPU/GPU) | Apache 2.0 (según conversión) | Hugging Face |

La comparación relevante es de formato y motor, no de capacidad: el modelo subyacente es el mismo en los tres casos. Frente a las conversiones GGUF, esta publicación ofrece un runtime más pequeño y sin dependencias, pero con mucha menos adopción (cero descargas) y sin datos de benchmarks estándar que permitan comparar calidad más allá de la perplejidad. No se dispone de datos para comparar con alternativas de otros fabricantes en la misma franja de tamaño.

## Limitaciones y advertencias

- La cuantización degrada la calidad respecto al modelo original: la perplejidad pasa de 27,89 en Q8_0 a 31,70 en Q4_0, una diferencia notable para un modelo de 0,6 B.
- El formato `.mlb` es propietario de Krafla; no es cargable por transformers, llama.cpp, vLLM ni otras pilas habituales, lo que limita la portabilidad y las herramientas de evaluación disponibles.
- El contexto efectivo por defecto es de 4096 posiciones, muy por debajo de las 40 960 registradas; usar la ventana completa exige pasar `--ctx N` y aumenta el consumo de memoria de la caché KV.
- No hay resultados publicados de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad o sesgo; no se puede caracterizar el comportamiento del modelo en tareas de razonamiento o código a partir de esta publicación.
- No se documentan idiomas soportados en esta ficha; las capacidades multilingües dependen del modelo base y no están verificadas aquí.
- Riesgo de alucinación inherente a un modelo de 0,6 B, agravado por la cuantización a 4 bits; no se recomienda para producción sin validación humana en dominios sensibles.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado en noviembre de 2026; no hay evidencia de uso comunitario ni de mantenimiento a largo plazo.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y debe verificarse contra los términos de Qwen3-0.6B antes de desplegar.
- No se documenta soporte de tool calling, agentes, visión ni audio en esta publicación; asumir esas capacidades requeriría validarlas contra el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jonpark0/Qwen3-0.6B-krafla
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Runtime Krafla: https://github.com/JonPark0/krafla
- Releases de Krafla: https://github.com/JonPark0/krafla/releases
- Commit de conversión: https://github.com/JonPark0/krafla/commit/0b527a04aebd4234ed3c2197bfbb0248a1628ac7
- Guía de usuario (formatos Q8, Q4 y mixto): https://github.com/JonPark0/krafla/blob/main/docs/user-guide.md#q8-q4-or-mixed
- Comparativa con llama.cpp: https://github.com/JonPark0/krafla/blob/main/docs/benchmarks.md
