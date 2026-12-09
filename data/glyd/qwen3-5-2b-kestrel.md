# glyd/Qwen3.5-2B-kestrel

## Resumen

Qwen3.5-2B-kestrel es una cuantizacion de aproximadamente 6,5 bits por peso del modelo Qwen/Qwen3.5-2B, publicada por el usuario glyd bajo el nivel de compresion "kestrel" de su motor propio. El checkpoint ocupa 1,5 GB en disco, un 59 % menos que los 3,8 GB del bf16 original, y esta pensado para ejecutarse exclusivamente sobre el motor Glyd en Linux con GPU NVIDIA, no sobre vLLM ni transformers.

El modelo base es un transformer de Qwen con 1.881.825.088 parametros (el dato de safetensors del repo, 1.531.143.091, corresponde a los tensores empaquetados del checkpoint cuantizado). La cuantizacion es con perdida: la divergencia KL frente al bf16 medida en WikiText-2 es de 0,00581, un valor mas bajo que el de la variante "swift" del mismo autor (0,0224), lo que indica mayor fidelidad a costa de un tamano ligeramente superior.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion experimental con 36 descargas y una unica valoracion, sin model card detallada del modelo base, sin idiomas declarados y sin resultados de benchmarks de calidad. Es util para quien ya use el motor Glyd y quiera reducir huella de memoria, pero no es una via recomendada para despliegues estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B); detalles no disponibles |
| Parametros totales | 1.881.825.088 (modelo base); 1.531.143.091 en safetensors del checkpoint empaquetado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k tokens soportados en el motor Glyd (RTX 4090, L40S, RTX A6000) |
| Tipos de cuantizacion | ~6,5 bits por peso, cuantizado una vez desde bf16 original; etiqueta del Hub "8-bit" (cuenta bytes empaquetados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos, heredada del modelo base); motor Glyd tambien Apache-2.0 |
| Formato de pesos | safetensors (formato propio del motor Glyd, libreria `glyd`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.5-2B en la documentacion proporcionada: no se detalla si emplea atencion completa, atencion lineal, capas hibridas o componentes multimodales, aunque la model card menciona que el modelo original tiene una "parte de vision" que no se incluye en este checkpoint. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo unico documentado es el proceso de cuantizacion: una unica pasada desde los pesos bf16 del commit `15852e8c` del modelo base, con un resultado de aproximadamente 6,5 bits por peso y una divergencia KL de 0,00581 frente al bf16 evaluada en WikiText-2. El autor no describe el algoritmo de cuantizacion (no se especifica si es GPTQ, AWQ, un esquema de cuantizacion por bloques propio u otro), solo que es un esquema con perdida y que se ejecuta mediante su propio runtime.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y generacion de codigo: capacidades presumibles del modelo base Qwen3.5-2B, pero no verificadas ni documentadas en esta ficha.
- Capacidades multilingues: no disponibles; el campo de idiomas del repo esta vacio.
- Vision: no incluida. La model card indica explicitamente que la parte de vision del modelo original no forma parte de este checkpoint.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking: no documentado.

## Casos de uso

- Prototipado local en GPU de consumo: con 1,5 GB de pesos y 2,4 GB de memoria en uso a contexto de 4k en una RTX 4090, permite experimentar con un modelo conversacional de 2B sin agotar la VRAM, dejando espacio para otras tareas en la misma GPU.
- Despliegue de contexto largo en una sola GPU: el checkpoint soporta 32k tokens en RTX 4090, L40S y RTX A6000, lo que habilita resumen y analisis de documentos extensos en hardware de gama media-alta.
- Evaluacion comparativa de cuantizaciones: al publicar metricas de KL y velocidad frente a la variante swift y al bf16, sirve como referencia para decidir el equilibrio tamano/fidelidad en el ecosistema Glyd.
- Generacion de texto en pipelines internos con requisito de baja latencia: 396 tok/s en RTX 4090 y 44 ms hasta el primer token son adecuados para tareas interactivas de chat o autocompletado dentro de una herramienta interna.
- Experimentacion en investigacion sobre compresion: el par de checkpoints (kestrel y swift) del mismo autor permite estudiar el impacto de distintos niveles de cuantizacion sobre la distribucion de probabilidad del siguiente token.
- Base para ajuste fino ligero en entornos con VRAM limitada: el reducido tamano del checkpoint facilita cargar el modelo junto con estados de optimizador en GPUs de 24 GB, siempre que se trabaje fuera del runtime Glyd para el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos publicados son de eficiencia y fidelidad de cuantizacion:

| Metrica | bf16 (original) | kestrel (este repo) | swift |
|---|---|---|---|
| Tamano en disco | 3,8 GB | 1,5 GB | 1,3 GB |
| Reduccion frente a bf16 | – | 59 % | 65 % |
| KL vs bf16 (WikiText-2) | 0 | 0,00581 | 0,0224 |
| Tokens/s en RTX 4090 | no disponible | 396 | 443 |

| GPU | Tokens/s | Primer token | Memoria a 4k | Contexto 32k |
|---|---|---|---|---|
| RTX 4090 | 396 | 44 ms | 2,4 GB | si |
| L40S | 317 | 41 ms | 2,5 GB | si |
| RTX A6000 | 285 | 71 ms | 2,2 GB | si |

Mediciones del 2026-10-09 con glyd 0.29.4, una GPU por prueba y contexto de 4k tokens.

## Requisitos de hardware

- VRAM estimada: 2,2-2,5 GB en uso a contexto de 4k segun GPU; el autor confirma que cabe un contexto de 32k en RTX 4090, L40S y RTX A6000.
- GPU recomendadas: RTX 4090, L40S y RTX A6000 son las validadas por el autor. Cualquier GPU NVIDIA con driver 580 o superior deberia poder ejecutarlo, aunque no hay mediciones publicadas para otras.
- GPU de consumo: si, cabe holgadamente en cualquier GPU consumer con 8 GB o mas; el limite practico es el soporte del motor, no la memoria.
- Opciones de despliegue: exclusivamente el motor Glyd (`glyd run Qwen/Qwen3.5-2B:kestrel`), version 0.33.0 o superior, en Linux con GPU NVIDIA y driver 580+. La model card indica explicitamente que no es compatible con vLLM ni con transformers "todavia".
- Latencia y throughput: 396 tok/s y 44 ms de primer token en RTX 4090; 317 tok/s y 41 ms en L40S; 285 tok/s y 71 ms en RTX A6000.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | KL vs bf16 | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-kestrel | 1,88B (base) | 1,5 GB | 32k | 0,00581 | Apache-2.0 | Glyd |
| Qwen3.5-2B-swift | 1,88B (base) | 1,3 GB | no disponible | 0,0224 | Apache-2.0 | Glyd |
| Qwen3.5-2B bf16 | 1,88B | 3,8 GB | no disponible | 0 | Apache-2.0 | generico |

No se dispone de datos para comparar con cuantizaciones de otros ecosistemas (GGUF, AWQ, GPTQ) del mismo modelo base, ni con modelos de 2B de otros fabricantes, en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion con perdida: la divergencia KL de 0,00581 implica una desviacion medible en las probabilidades del siguiente token respecto al bf16; puede afectar a tareas sensibles a la precision como generacion de codigo o matematicas.
- Compatibilidad restringida: solo funciona con el motor Glyd en Linux con GPU NVIDIA y driver 580+. No hay soporte para vLLM, transformers, llama.cpp, Ollama ni TGI, lo que limita su integracion en infraestructura existente.
- Sin vision: la parte multimodal del modelo base ha sido eliminada del checkpoint.
- Idiomas no declarados: no hay garantia documentada de calidad en castellano ni en otros idiomas distintos del que use el modelo base.
- Sin benchmarks de calidad: no hay datos de MMLU, HumanEval ni similares, ni para el modelo base ni para el checkpoint, por lo que el rendimiento real en tareas concretas es desconocido.
- Riesgo de alucinacion: inherente a un modelo de 2B; no hay evaluaciones de factualidad publicadas.
- Sesgos: no documentados por el autor; se heredan los del modelo base Qwen3.5-2B, no caracterizados en esta ficha.
- Madurez: 36 descargas y una valoracion en el momento de la consulta; es un artefacto experimental de un autor individual, no un modelo con soporte de produccion.
- Licencia: Apache-2.0 permite uso comercial de los pesos, pero conviene revisar las condiciones del modelo base Qwen3.5-2B y del motor Glyd por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glyd/Qwen3.5-2B-kestrel
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Commit del modelo base usado: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Variante swift del mismo autor: https://huggingface.co/glyd/Qwen3.5-2B-swift
- Motor Glyd (codigo fuente): https://github.com/surya-koritala/Glyd
- Instalador del motor Glyd: https://getglyd.com/install.sh
