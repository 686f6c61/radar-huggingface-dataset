# ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). La variante aqui descrita no es el modelo original, sino una coleccion de cuantizaciones GGUF publicadas por el usuario ji-farthing bajo el identificador `ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF`. Estas cuantizaciones estan especificamente construidas para el runtime ik_llama.cpp (no para llama.cpp estandar) y emplean calibracion con imatrix orientada a tareas agenticas.

El interes de esta publicacion reside en que ofrece formatos de cuantizacion de muy baja precision (hasta IQ1_KT con 4,6 bits por peso) manteniendo el bloque MTP (multi-token prediction) como fichero companion para decodificacion especulativa. Esto permite ejecutar un modelo de 35B parametros totales con activacion de aproximadamente 3B en hardware de consumo, a costa de una degradacion medible en perplejidad y divergencia KL.

El modelo base es de tipo solo texto (la torre de vision no esta incluida en estos ficheros) y se distribuye bajo licencia Apache 2.0. La model card documenta con detalle las metricas de calidad de cada cuantizacion, lo que facilita la eleccion del compromiso entre tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con bloque MTP; cuantizaciones GGUF para ik_llama.cpp |
| Parametros totales | 35B (modelo base); el tensor safetensors reportado en el repo es 395.158.784 |
| Parametros activos | A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de la model card (`-c 65536`); limite maximo del modelo base no disponible |
| Tipos de cuantizacion | FP8, IQ4_KS, IQ3_KS, IQ2_KS, IQ1_KT; tabla PLE en Q8_0 (ficheros IQ) o F8_E4M3_KS (FP8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ik_llama.cpp); no compatible con llama.cpp estandar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con aproximadamente 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional por inferencia manteniendo la capacidad representacional de un modelo grande. Incluye un bloque MTP (multi-token prediction) pensado para decodificacion especulativa. Los detalles sobre composicion del dataset, numero de tokens de entrenamiento y etapas de alineamiento (RLHF/DPO) no estan disponibles en la informacion proporcionada.

Esta publicacion concreta es un trabajo de cuantizacion: emplea una imatrix calibrada sobre datos agenticos (`qwen4-35b-a3b-agentic.imatrix`) y produce ficheros con cuantizaciones K-quant de la familia IQ. Las metricas de fidelidad se miden contra el GGUF BF16 del modelo original en la revision `c06f0c1`, sobre 16 fragmentos de 512 tokens de wikitext-2 y sobre texto de codigo reservado. La perplejidad de referencia en BF16 es 7,856, y un Q8_0 plano de todos los tensores mide 0,025 de KLD en wiki, que sirve como suelo de comparacion. Se documenta tambien el soporte de decodificacion especulativa MTP con ficheros companion (Q8_0, BF16 y un IQ4_KS compartido que reutiliza embeddings y cabeza de salida del modelo objetivo).

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento multi-paso y tareas agenticas, gracias a la imatrix calibrada especificamente sobre trazas agenticas.
- Generacion de codigo y extraccion de informacion estructurada: la model card indica que la decodificacion especulativa MTP aporta ganancias notables en codigo, extraccion, matematicas y llamadas a herramientas.
- Razonamiento matematico (se cita GSM8K como caso de uso del benchmark MTP).
- Decodificacion especulativa mediante bloque MTP con ficheros companion, con `--spec-type mtp:n_max=3,p_min=0.0`.
- Soporte de plantillas de chat via `--jinja` en llama-server.
- Capacidades multimodales: no incluidas; estos ficheros son solo texto y no incorporan la torre de vision.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de codigo en local: con la cuantizacion IQ4_KS (42,1 GB) y decodificacion especulativa MTP, la model card reporta 67,1 t/s en codigo frente a 43,7 t/s sin draft, lo que lo hace viable para autocompletado y generacion en un equipo con GPU de consumo y expertos en RAM.
- Extraccion de datos estructurados: la MTP ofrece 64,3 t/s en tareas de extraccion (frente a 43,7 sin draft), adecuado para pipelines de parsing de documentos y clasificacion a gran escala.
- Razonamiento matematico y resolucion de problemas: 63,4 t/s en GSM8K con MTP n_max=3, util para tutoria automatica o verificacion de calculos.
- Agentes con llamadas a herramientas: la imatrix agentica y el soporte de tool calling del modelo base permiten construir agentes multi-paso que quepan en VRAM reducida manteniendo contexto largo (`-c 65536`).
- Despliegue en hardware limitado: con IQ2_KS (33,9 GB, 9,0 GB de expertos en RAM) o IQ1_KT (32,0 GB, 7,2 GB en RAM) se puede servir el modelo en configuraciones con poca VRAM usando `-ot exps=CPU`, aceptando mayor degradacion (KLD 0,38 y 0,52 respectivamente).
- Servidor de chat conversacional: `llama-server` con `--jinja` y plantilla de chat, para prototipos de atencion al cliente o asistentes internos con contexto de 8K-64K tokens.
- Experimentacion con decodificacion especulativa: los ficheros companion MTP permiten medir el impacto de la decodificacion especulativa en distintos dominios sin reentrenar ni recuantizar.

## Benchmarks y rendimiento

Metricas de fidelidad de cuantizacion (contra BF16, revision `c06f0c1`, wikitext-2 y codigo reservado):

| Fichero | Tamano | BPW | En GPU con `-ot exps=CPU` | Expertos en RAM/VRAM | Wiki KLD | Code KLD | Same top | PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FP8 | 62,0 GB | 8,928 | 4,7 GB | 33,2 GB | 0,0309 | 0,0265 | 92,9 % | 7,815 |
| IQ4_KS | 42,1 GB | 6,064 | 2,5 GB | 17,2 GB | 0,0561 | 0,0468 | 90,2 % | 7,934 |
| IQ3_KS | 37,8 GB | 5,438 | 2,5 GB | 12,9 GB | 0,1374 | 0,1128 | 85,3 % | 8,186 |
| IQ2_KS | 33,9 GB | 4,882 | 2,5 GB | 9,0 GB | 0,3836 | 0,2919 | 75,8 % | 9,189 |
| IQ1_KT | 32,0 GB | 4,613 | 2,5 GB | 7,2 GB | 0,5222 | 0,3993 | 71,0 % | 9,766 |

Rendimiento de decodificacion especulativa MTP (objetivo IQ4_KS, en 4070 con `-ot exps=CPU`, `-temp 0`, thinking activo, hasta 256 tokens por prompt):

| Dominio | Sin draft (t/s) | Companion Q8_0, n_max=1 | Companion Q8_0, n_max=3 | Tokens por ronda, n_max=3 |
|---|---:|---:|---:|---:|
| Codigo | 43,7 | 55,7 | 67,1 | 3,74 |
| Extraccion | 43,7 | 55,5 | 64,3 | 3,53 |
| Relato | 43,7 | 48,1 | 39,6 | 1,97 |
| GSM8K | 43,8 | 55,9 | 63,4 | 3,39 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde 2,5 GB en GPU (con expertos en CPU) hasta 33,2 GB de expertos en VRAM para FP8; el reparto exacto por fichero figura en la tabla de benchmarks.
- GPU recomendadas: la model card cita mediciones en GB10 y en RTX 4070; para FP8 completo se requiere una GPU con al menos 33 GB libres (A100 40GB, H100, etc.).
- Cabe en GPU de consumo: si, con IQ4_KS o inferiores y `-ot exps=CPU` para volcar los expertos enrutados a RAM; el ejemplo de la model card usa una 4070.
- Opciones de despliegue: exclusivamente ik_llama.cpp (rama `main` con soporte Qwen4, PRs #3083 y #3101); no carga en llama.cpp estandar. Comando de referencia: `llama-server -m ... -ngl 999 -fa on -dple -c 65536 --jinja`.
- Latencia y throughput: 43,7 t/s de decodificacion sin draft en IQ4_KS sobre 4070; hasta 67,1 t/s con MTP n_max=3 en codigo.
- Nota de memoria: las columnas de memoria excluyen la tabla PLE (retenida en fichero con `-dple`) y los embeddings de tokens (0,5 GB en ficheros IQ, 1,0 GB en FP8); la cache KV y los buffers de computo se suman y crecen con `-c`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors, GGUF BF16 | Referencia de calidad; incluye torre de vision y bloque MTP original |
| Esta publicacion (IQ4_KS) | 35B / ~3B activos | hasta 65.536 en ejemplo | Apache 2.0 | GGUF ik_llama.cpp | 42,1 GB, KLD wiki 0,0561, 90,2 % same top |
| Esta publicacion (IQ1_KT) | 35B / ~3B activos | idem | Apache 2.0 | GGUF ik_llama.cpp | 32,0 GB, KLD wiki 0,5222, 71,0 % same top; solo para hardware muy limitado |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo compatible con ik_llama.cpp; no carga en llama.cpp estandar, lo que limita las herramientas de despliegue disponibles.
- Solo texto: la torre de vision del modelo base no esta incluida.
- Los ficheros no incluyen el bloque MTP; para decodificacion especulativa es obligatorio descargar un companion, y sin el `--spec-type mtp` aborta con "target GGUF contains no MTP tail".
- La decodificacion especulativa MTP empeora el rendimiento en prosa libre y relatos (39,6 t/s frente a 43,7 sin draft con n_max=3); desaconsejada para escritura creativa.
- Con `-np` mayor que 1 el servidor descarta MTP; requiere un solo slot.
- Las cuantizaciones de baja precision degradan la calidad de forma medible: IQ2_KS e IQ1_KT presentan KLD de 0,38 y 0,52 y solo retienen el 75,8 % y 71,0 % de los top tokens, respectivamente; no recomendadas para produccion con requisitos de fidelidad.
- Riesgo de alucinacion inherente al modelo base; no cuantificado en la informacion disponible.
- Sesgos conocidos e idiomas soportados: no disponibles.
- El widget de descargas de Hugging Face no reconoce los GGUF `_KS`, `_KT` y `NVFP4_KS`; hay que usar los enlaces directos de la tabla.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision BF16 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Revision con MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- PR de soporte Qwen4 en ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp/pull/3083
- Segundo PR de soporte Qwen4: https://github.com/ikawrakow/ik_llama.cpp/pull/3101
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
