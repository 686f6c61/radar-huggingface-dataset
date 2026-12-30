# deshihito/gemma-4-26B-A4B-N2.4B-preview

## Resumen

`deshihito/gemma-4-26B-A4B-N2.4B-preview` es un checkpoint de inferencia experimental publicado por el usuario deshihito y derivado del modelo oficial `google/gemma-4-26B-A4B-it`. No es un modelo entrenado desde cero: se presenta como un formato de pesos propietario denominado "nutoy", que reduce los parametros residentes en memoria a 2,41B (en bfloat16 con un esquema de cuantizacion sin perdida `nibble12_lossless_bf16`) manteniendo 3,83B de parametros activos en inferencia, lo que corresponde a una arquitectura MoE heredada del modelo base de Google.

El problema que aborda es la carga en memoria de un modelo MoE de gran tamano: en lugar de mantener los pesos completos (~26B en la nomenclatura del base) en VRAM, el checkpoint separa un `model.safetensors` principal de ficheros auxiliares de solo lectura (`operators.pages` y `basis.safetensors`) que el runtime `nutoy` reconstruye en tiempo de ejecucion. La relevancia ahora es acotada: se trata de un preview con 0 descargas y 0 likes, creado y actualizado el 30 de diciembre de 2026, orientado a probar el runtime nutoy sobre un modelo conversacional de Google.

La licencia es `gemma`, heredada del modelo base, y el repositorio ocupa 39,1 GB. No hay model card detallada, ni datos de entrenamiento, ni resultados de benchmarks, ni informacion de idiomas soportados mas alla de lo que se deriva del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (etiqueta `gemma4_text`, `moe`), derivada de `google/gemma-4-26B-A4B-it` |
| Parametros totales | 2.405.874.236 segun metadatos del Hub para el checkpoint residente; el modelo base se denomina 26B-A4B |
| Parametros activos | 3,83B segun la model card |
| Parametros residentes (N) | 2,41B (`bfloat16 + lossless nibble12_lossless_bf16`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat16` y `nibble12_lossless_bf16` (esquema sin perdida propio del formato nutoy) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | safetensors (`model.safetensors` unico) mas `operators.pages` y `basis.safetensors` de solo lectura |
| Libreria | transformers |
| Tamano del repositorio | 39,1 GB |
| Modelo base | google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base `google/gemma-4-26B-A4B-it`, identificado en las etiquetas como `gemma4_text` con arquitectura MoE. La model card declara 2,41B de parametros residentes (`N`) y 3,83B de parametros activos (`NA`), lo que indica que en cada paso de inferencia se activa un subconjunto de expertos. El checkpoint se distribuye en un unico `model.safetensors` acompanado de dos ficheros de solo lectura, `operators.pages` y `basis.safetensors`, que el runtime `nutoy` utiliza para expandir o recomponer los pesos en memoria.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del corpus, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documenta ninguna innovacion en atencion, decodificacion especulativa ni estrategia de context window. La unica innovacion tecnica declarada es el propio formato de checkpoint nutoy, que empaqueta los pesos en representacion `nibble12_lossless_bf16` con reconstruccion mediante paginas de operadores y una base de solo lectura; el autor no detalla el algoritmo de compresion ni su coste computacional en inferencia.

## Capacidades

- Generacion de texto conversacional: la etiqueta de pipeline es `text-generation` y el modelo base tiene sufijo `-it`, orientado a instrucciones y dialogo.
- Mixture-of-Experts con activacion parcial: 3,83B de parametros activos sobre un checkpoint residente de 2,41B, lo que reduce el coste de calculo por token respecto a un modelo denso equivalente.
- Carga mediante la libreria `transformers` con el runtime `nutoy` (`load_nutoy_model`), que acepta `device_map`, `dtype` y un parametro `epsilon`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el repositorio puede desplegarse en infraestructura de Inference Endpoints del Hub.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes y multilingue: no documentadas en la informacion disponible; se asume lo heredado del modelo base, sin verificar.
- Modos especiales (thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de formatos de checkpoint comprimido: el caso principal es medir si el formato nutoy con `nibble12_lossless_bf16` mantiene la perplejidad del modelo base `google/gemma-4-26B-A4B-it` tras la reconstruccion en inferencia. Uso apropiado para laboratorios que investigan tecnicas de compresion sin perdida.
- Pruebas de inferencia en VRAM limitada: con 2,41B de parametros residentes, el checkpoint permite ejecutar un MoE derivado de un modelo de 26B en GPUs donde los pesos completos no caben, siempre que el runtime nutoy gestione la recomposicion de paginas.
- Prototipado conversacional interno: despliegue de un asistente de chat para evaluar el comportamiento del modelo base antes de adoptar la version oficial de Google, con `transformers` y `AutoTokenizer` sobre el directorio local.
- Integracion en pipelines de generacion de texto de solo lectura: el pipeline `text-generation` y la compatibilidad con Inference Endpoints permiten exponer el modelo como servicio HTTP para pruebas de carga.
- Investigacion sobre intercambio de expertos: los 3,83B activos permiten instrumentar que expertos se seleccionan por token y compararlo con el modelo base, útil para analisis de enrutamiento.
- Comparativa de latencia entre cuantizaciones: ejecutar el mismo prompt con `epsilon=0.0` y con otros valores del runtime nutoy para medir el compromiso entre tamano residente y calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 39,1 GB en disco, aunque los parametros residentes declarados son 2,41B; el espacio en disco debe contemplarse completo por los ficheros `operators.pages` y `basis.safetensors`.
- VRAM estimada: no disponible de forma exacta. Con 2,41B en bfloat16 el peso residente rondaria 4,8 GB, pero el runtime debe materializar los 3,83B activos y las paginas de operadores, por lo que la huella real no se puede calcular sin documentacion del runtime nutoy.
- GPU recomendadas: no disponible. Por el tamano del checkpoint (39,1 GB) y los 3,83B activos, se puede asumir que cabe en GPUs de datacenter tipo A100 40/80 GB o H100, pero no hay datos publicados que lo confirmen.
- ¿Cabe en GPU de consumo? No verificado. El limite de 39,1 GB en disco impide cargar el repositorio completo en GPUs de 24 GB como una RTX 4090 sin un mecanismo de carga por paginas; el runtime nutoy podria habilitarlo, pero no esta documentado.
- Opciones de despliegue: `transformers` con el paquete `nutoy` (`load_nutoy_model`, `set_nutoy_epsilon`). No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deshihito/gemma-4-26B-A4B-N2.4B-preview | 2,41B residentes (base 26B) | 3,83B | no disponible | gemma | 0 descargas, 0 likes |
| google/gemma-4-26B-A4B-it | 26B (segun nomenclatura) | 4B aprox. segun nomenclatura | no disponible | gemma | Modelo base oficial |
| Alternativas comparables (otros MoE derivados con runtime propio) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado preview: el nombre incluye `preview`, el repositorio se creo el 30 de diciembre de 2026 y tiene 0 descargas y 0 likes; no hay evidencia de estabilidad ni de mantenimiento.
- Formato propietario: la carga requiere el paquete `nutoy`, que no es estandar; sin el, los ficheros `operators.pages` y `basis.safetensors` no se pueden interpretar con `transformers` por si solos.
- Licencia Gemma: el uso del checkpoint derivado esta sujeto a los Gemma Terms of Use y a la Prohibited Use Policy de Google; el uso comercial no es libre y requiere cumplir esas condiciones.
- Sin datos de entrenamiento ni de evaluacion: no se puede verificar la fidelidad del checkpoint respecto al modelo base, ni cuantificar perdida de calidad tras `nibble12_lossless_bf16`.
- Sin informacion de idiomas: no se puede asumir un buen rendimiento en castellano u otros idiomas distintos del ingles.
- Riesgo de alucinacion: no documentado; corresponde al comportamiento del modelo base, que no se ha medido aqui.
- Sesgos conocidos: no disponibles.
- Contexto maximo: no disponible, lo que impide planificar aplicaciones con ventanas largas.
- Soporte de tooling conversacional: la model card menciona `conversational` en las etiquetas, pero no documenta plantilla de chat ni capacidades de function calling.

## Enlaces

- https://huggingface.co/deshihito/gemma-4-26B-A4B-N2.4B-preview
- https://huggingface.co/google/gemma-4-26B-A4B-it (modelo base)
- https://ai.google.dev/gemma/terms (Gemma Terms of Use, referenciados en la model card)
- https://ai.google.dev/gemma/prohibited_use_policy (Prohibited Use Policy, referenciada en la model card)
