# Kawlyn/devstral-small-2-24b-iq4_xs-loom

## Resumen

Devstral Small 2 24B Instruct 2512 es un modelo de lenguaje de 24.000 millones de parámetros orientado a generación de texto y programación, desarrollado por Mistral AI y publicado en formato GGUF por Unsloth. Este repositorio concreto, Kawlyn/devstral-small-2-24b-iq4_xs-loom, no contiene pesos propios: es un paquete de despliegue para el runtime AMD Loom (hrx-loom v0.3.0) que apunta a una cuantización IQ4_XS de 12,78 GB alojada en el repositorio de Unsloth.

El paquete resuelve un problema operativo muy concreto: ejecutar un modelo de 24B en una GPU de consumo AMD Radeon RX 9070 XT con 16 GB de VRAM (gfx1201, arquitectura RDNA4), usando kernels nativos iq4_xs. El autor reporta una mejora del 31-33 % en velocidad de decodificación frente a Q3_K_M y un arranque en frío de 2,03 s frente a 9,03 s de llama.cpp ROCm b12973, además de un throughput de decodificación de 38-43 tok/s con contexto de 10.240 tokens.

Es relevante ahora porque la familia Devstral está pensada para tareas de ingeniería de software y agentes de código, y este paquete demuestra que es viable servirla con latencias interactivas en hardware AMD de gama de consumo, sin depender de CUDA ni de GPU de centro de datos. La licencia del modelo base es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Mistral 3 (herencia del modelo base; detalles de configuración interna no disponibles) |
| Parámetros totales | 24B (según nombre del modelo y repositorio base) |
| Parámetros activos | No disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | Una longitud configurada en el paquete de 10.240 tokens; la longitud máxima nativa del modelo base no está indicada |
| Tipos de cuantización | IQ4_XS (12,78 GB); se menciona Q3_K_M como alternativa de comparación |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Devstral-Small-2-24B-Instruct-2512-IQ4_XS.gguf); empaquetado hrx-loom |
| Librería de ejecución | hrx-loom v0.3.0 / loom-serve, integrable en Lemonade Server |
| Hardware objetivo | AMD Radeon RX 9070 XT, gfx1201, RDNA4, 16 GB VRAM |
| SHA-256 del GGUF | 6b8270a839e7a1263f34a799c18fb9eb0ca6f1d039cdbfa4a11f9ac9552a118a |
| Revisión del repo base | 6e458b8add42681bfd023de5eab93637694aaf82 |
| Pipeline | text-generation |
| Descargas / likes | 26 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Mistral 3 según los tags del repositorio y se distribuye como un modelo denso de 24B parámetros, con nombre de variante "Devstral Small 2 24B Instruct 2512". La información disponible no detalla el número de capas, dimensiones de atención, tipo de atención (full o sliding window) ni el mecanismo de tokenización, por lo que esos datos deben consultarse en la model card de Mistral AI o de Unsloth.

Los datos de entrenamiento no están descritos en la información proporcionada: no se indica el volumen de tokens, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF, DPO o SFT configurado. Tampoco se documentan innovaciones internas de inferencia del modelo (decodificación especulativa, atención lineal, etc.). La única innovación técnica documentada en este repositorio es de nivel de runtime: los kernels nativos `iq4_xs` de Loom para gfx1201, que aceleran la decodificación sobre RDNA4 respecto a la alternativa Q3_K_M y respecto a llama.cpp ROCm en el caso de la carga en frío.

## Capacidades

- Generación de texto en inglés y probablemente multilingüe, aunque los idiomas no están listados en el repositorio.
- Programación y asistencia de código: es la especialidad declarada mediante el tag `coding` y el linaje Devstral.
- Razonamiento y respuesta instruccional: la variante es "Instruct 2512".
- Servido como API local de generación de texto vía loom-serve en `127.0.0.1:8080`, con presets configurables (`chat-16gb`).
- Integración con Lemonade Server mediante `lemonade pull`.
- Ejecución sobre GPU AMD RDNA4 con kernels nativos iq4_xs; no requiere CUDA.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistencia de programación en estación de trabajo local: el modelo se serviría en la RX 9070 XT a 38-43 tok/s de decodificación, adecuado para autocompletado y chat sobre código con hasta 10.240 tokens de contexto, sin depender de servicios en la nube.
- Revisión y refactorización de código en lotes: con 43 tok/s y un prefill de ~1.100 tok/s a 8k, se pueden procesar archivos individuales o diffs largos de forma interactiva en un bucle de revisión humano.
- Agente de código sobre repositorio pequeño/medio: el preset `chat-16gb` permite mantener un contexto de 10.240 tokens, suficiente para tareas acotadas de resolución de issues o generación de tests en un repositorio concreto.
- Servidor de inferencia personal con Lemonade: `lemonade pull` expone el modelo como endpoint local compatible con clientes de chat y herramientas de autocompletado (extensiones de editor, scripts CLI).
- Prototipado de pipelines de generación de texto en hardware AMD: el paquete serve de referencia para comparar latencias entre runtimes (Loom vs llama.cpp ROCm) sin reescribir la capa de modelo.
- Evaluación de cuantización IQ4_XS en 16 GB: gracias a que el GGUF pesa 12,78 GB, cabe completo en VRAM y deja margen para KV cache y estado de ejecución, útil para caracterizar calidad frente a cuantizaciones más agresivas como Q3_K_M.
- Entorno de pruebas para desarrolladores que necesitan una alternativa a CUDA: permite validar aplicaciones de programación asistida sobre RDNA4 antes de portarlas a otras arquitecturas.

## Benchmarks y rendimiento

El autor publica benchmarks de runtime (no de calidad del modelo) comparando Loom con llama.cpp ROCm b12973 en RX 9070 XT con preset `chat-16gb` (ctx=10240, rows=1, prefill=512):

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| short | 130,8 | 54,5 | 43,1 | 37,4 | 114,7 | 10401,0 |
| essay | 252,7 | 49,1 | 43,2 | 39,7 | 87,1 | 11698,1 |
| code | 253,7 | 47,7 | 43,0 | 39,6 | 114,3 | 12170,6 |
| 1k_pp | 939,6 | 555,3 | 42,0 | 38,9 | 1080,3 | 2821,7 |
| 2k_dec | 1879,5 | 1209,3 | 40,9 | 38,6 | 1077,9 | 2131,9 |
| 8k_pp | 7193,0 | 4413,6 | 38,4 | 35,9 | 1114,3 | 1941,0 |

Notas: la carga en frío de Loom es de 2,03 s frente a 9,03 s de llama.cpp (4,45× más rápido). Loom gana en decodificación en todos los casos (entre un 5 % y un 16 % sobre llama.cpp) pero es más lento en TTFT y, en prefills cortos, muy inferior en throughput de prefill (87-115 tok/s frente a 10.400-12.200 tok/s de llama.cpp). En prefill largo (1k_pp, 2k_dec, 8k_pp) Loom queda por debajo (1.080-1.114 tok/s frente a 1.941-2.822 tok/s).

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF IQ4_XS pesa 12,78 GB; el preset `chat-16gb` reserva 15.000.000.000 bytes de memoria (`--memory_bytes=15000000000`), por lo que se asume una GPU con al menos 15 GB disponibles.
- GPU objetivo: AMD Radeon RX 9070 XT (16 GB, gfx1201, RDNA4), para la que existen kernels `iq4_xs` optimizados. Otras GPU AMD con arquitectura RDNA4 o gfx12 pueden requerir kernels compatibles; no se documenta.
- GPU CUDA: no se documenta ejecución de este paquete en NVIDIA; el formato Loom apunta específicamente a gfx1201 y driver amdgpu.
- Ajustes de ejecución del preset: `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`, `--workers=8`, `--listen=127.0.0.1:8080`.
- Opciones de despliegue: Lemonade Server (`lemonade pull Kawlyn/devstral-small-2-24b-iq4_xs-loom`) o `loom-serve` independiente con descarga manual del GGUF desde Unsloth.
- Latencia y throughput medidos en la RX 9070 XT: TTFT de 130,8 ms (caso short) a 7.193 ms (8k_pp); decodificación de 38,4 a 43,2 tok/s; prefill de 87,1 a 1.114,3 tok/s.
- No cabe en Consumer GPU con menos de 16 GB si se mantiene el contexto de 10.240 tokens; cuantizaciones más agresivas (Q3_K_M o inferiores) o contextos menores podrían reducir el requisito, pero no se dan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Devstral Small 2 24B (este paquete, IQ4_XS + Loom) | 24B | 10.240 (preset) | 38-43 tok/s dec; 2,03 s carga en RX 9070 XT | Apache 2.0 | Hugging Face (Kawlyn / Unsloth) |
| Devstral Small 2 24B GGUF (Unsloth, llama.cpp / ROCm) | 24B | Depende del runtime | 35,9-39,7 tok/s dec; 9,03 s carga en RX 9070 XT | Apache 2.0 | Hugging Face (unsloth) |
| Devstral Small 2 24B IQ4_XS en llama.cpp (mismo GGUF, otro runtime) | 24B | Variable | Prefill 1.941-12.200 tok/s, muy superior a Loom en prefill corto | Apache 2.0 | Hugging Face |

La comparativa se limita al mismo modelo bajo distintos runtimes y cuantizaciones, porque la información proporcionada no incluye modelos alternativos de otros autores con datos de rendimiento verificables en esta misma GPU. No se dispone de comparaciones de calidad de salida (benchmarks de tarea) ni de modelos como Devstral Small 1 o Qwen-Coder de tamaños similares en el material disponible.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: solo un manifiesto de runtime y documentación. Descargar el paquete no es suficiente; hay que obtener el GGUF desde `unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF` en la revisión fijada.
- Compatibilidad muy específica: los kernels `iq4_xs` están optimizados para gfx1201 / RX 9070 XT. En otras GPU el paquete puede no arrancar o degradar a rutas no optimizadas; no se documenta.
- El TTFT de Loom en los casos medidos es 2-4 veces peor que el de llama.cpp ROCm, y el throughput de prefill corto es dos órdenes de magnitud inferior (87-115 tok/s frente a 10.000+). Para cargas con prompts cortos y muchas peticiones simultáneas, este paquete no es la mejor opción.
- El rendimiento está medido con `rows=1` (una única secuencia). El comportamiento con concurrencia batching no está documentado.
- No se documentan capacidades de tool calling, agentes o modos de razonamiento; no asumir que el paquete las exponga aunque el modelo base podría soportarlas.
- Idiomas soportados no disponibles en el repositorio; si el caso de uso requiere español u otro idioma, debe verificarse contra la documentación de Mistral AI del modelo base.
- Riesgo de alucinación no medido en este paquete: no hay evaluación de calidad, y el autor no publica resultados de benchmarks de tarea.
- Licencia Apache 2.0 en el paquete, heredada del modelo base; usar el modelo en producción requiere cumplir las condiciones de la licencia del modelo base de Mistral AI, que no se detallan aquí.
- El repositorio tiene 26 descargas y 0 likes, y fue creado el 24 de diciembre de 2026: es un paquete muy reciente y sin validación de la comunidad.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Kawlyn/devstral-small-2-24b-iq4_xs-loom
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF
- Repositorio con scripts y reportes de benchmarks: https://github.com/kawlyn/rx9070xt-loom-models
- Descarga directa del GGUF en revisión fijada: `hf download unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF Devstral-Small-2-24B-Instruct-2512-IQ4_XS.gguf --revision 6e458b8add42681bfd023de5eab93637694aaf82 --local-dir ./parameter`
- Runtime Lemonade Server: `lemonade pull Kawlyn/devstral-small-2-24b-iq4_xs-loom`
- Documentación del modelo base Devstral Small 2 24B Instruct: no disponible en la información proporcionada.
