# DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF

## Resumen

Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF es una cuantizacion en formato GGUF de un ajuste fino (fine-tune) creado por DavidAU sobre una base Qwen 4 de 35B de parametros totales con 3B activos (arquitectura Mixture of Experts). El modelo anade al base las llamadas "Turbo Brilliance 2.0", un conjunto de prompts y constructos de sistema preconfigurados que el autor organiza en 54 modos instruct, 54 modos de razonamiento bajo, 54 de razonamiento alto, 54 de razonamiento muy alto, mas 15 constructos AI, 5 Super AI y 21 AGI. El objetivo declarado es exponer los cuatro modos de razonamiento de Qwen 4 (instruct sin tokens de razonamiento, y niveles de razonamiento creciente) de forma seleccionable desde el prompt o la API.

El modelo esta pensado para uso conversacional y multimodal (image-text-to-text), con soporte de tool calling, agentes y generacion de texto, codigo y escritura creativa. Su licencia es Apache 2.0 y soporta 16 idiomas. Es relevante ahora por su popularidad (casi 485.000 descargas y 241 likes desde su publicacion el 4 de diciembre de 2026) y por las cifras de rendimiento que el autor reporta: mas de 200 tokens por segundo con cuantizacion Q4_K_M y ventanas de contexto de hasta 1 millon de tokens.

Al tratarse de una cuantizacion GGUF y no de un modelo original, buena parte del comportamiento depende del modelo base y de las instrucciones de sistema; el autor no publica resultados de benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Qwen 4 (qwen4_moe) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (el nombre indica 35B-A3B; el recuento exacto del base no se detalla) |
| Parametros activos | 3B (indicado en el nombre del modelo, "A3B") |
| Longitud de contexto | Hasta 1 millon de tokens (maximo declarado); se recomienda minimo 32.000 y 100.000+ para casos complejos |
| Tipos de cuantizacion | GGUF con cuantizaciones "NEO" y "GSQ-RCO" (4 cuantizaciones de esta ultima); tambien se mencionan IQ2_S, Q4_K_M, Q6, Q8 y BF16 |
| Idiomas soportados | 16: arabe, chino, ingles, frances, aleman, hindi, indonesio, italiano, japones, coreano, polaco, portugues, ruso, espanol, tailandes y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros por cuantizacion) y bfloat16 para el tensor Ngram "hot-swappable" |

Datos adicionales del Hub: pipeline image-text-to-text, tamano del repositorio 577,2 GB, creado el 2026-12-04 y actualizado el 2026-12-30, compatible con endpoints, con etiquetas de modelo base DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x.

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture of Experts de Qwen 4 con 3B de parametros activos, etiquetado como qwen4_moe, y con capacidad multimodal (image-text-to-text, con fichero mmproj para imagenes). Sobre ese base, DavidAU aplica un ajuste fino y un sistema de prompts denominado Turbo Brilliance 2.0, que organiza en constructos de razonamiento (54 modos instruct, 54 low, 54 high, 54 Xhigh) y en constructos AI/AGI (15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs), entre ellos Brainstorm, Brainstorm Business, Universal Teacher, Agent ("007") y Coder.

El autor declara que el sistema apoya los cuatro modos de razonamiento de Qwen 4 de forma dinamica, controlables desde el chat, el prompt o la API, y que la version 2.01 corrige errores menores de la 2.0. Se menciona un sistema de ayuda interactivo que se activa escribiendo "help" en un chat nuevo, y cuantizaciones GGUF "hot-swappable" donde el tensor Ngram se carga en RAM o SSD de forma independiente del resto de los pesos. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en 16 idiomas, con soporte de razonamiento en cuatro niveles (instruct sin tokens de razonamiento, low, high y Xhigh).
- Generacion de codigo y asistencia de programacion, con constructo Coder dedicado.
- Escritura creativa, ficcion y roleplaying, declarado para "todos los generos".
- Soporte de tool calling y function calling, con configuracion recomendada (temperatura 0,6-0,7 y modos de razonamiento medium o high).
- Soporte de agentes y razonamiento multi-paso mediante los constructos AI/AGI, incluido un constructo Agent ("007") y versiones AGI.
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text) y fichero mmproj separado.
- Modos de razonamiento configurables desde el prompt o la API, con etiquetas think propias del base Qwen 4.
- Sistema de ayuda interactivo integrado al escribir "help" en un chat nuevo.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventanas de 32.000 a 100.000 tokens recomendadas, y con hasta 1 millon de tokens maximos, manteniendo contexto largo en hilos de soporte y cambiando entre modo instruct rapido y modo de razonamiento alto cuando se requiere.
- Generacion de codigo asistida: el constructo Coder y el soporte de tool calling permiten integrarlo en asistentes de IDE o pipelines de revision de codigo, usando Q6 o Q8 para tool calling segun recomienda el autor.
- Agentes autonomos de multiples pasos: el constructo Agent ("007") y sus versiones AGI estan disenados para tareas de varios pasos con llamadas a herramientas; el autor advierte probar con cuidado y considerar la reduccion de velocidad por el tamano del constructo.
- Escritura creativa y generacion editorial: los modos de escritura creativa y ficcion cubren generacion de relatos, guiones y contenidos por genero, con ejemplos de hasta 31.000 tokens en modo instruct.
- Asistencia educativa: el constructo Universal Teacher esta orientado a explicaciones didacticas en cualquiera de los 16 idiomas soportados.
- Analisis de imagenes con texto: al cargar el fichero mmproj junto al GGUF, el modelo puede describir imagenes y responder preguntas sobre ellas en entornos con interfaz multimodal.
- Prototipado local de bajo coste: las cuantizaciones IQ2_S y Q4_K_M caben en tarjetas de 16 y 24 GB respectivamente (con offload a SSD en el caso de Q4_K_M), lo que permite ejecutar un MoE de gran tamano en un equipo de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta datos de velocidad y memoria: mas de 200 tokens por segundo con Q4_K_M (el README indica un rango de 170-195 T/s en una RTX 5090), aproximadamente 23,3 GB de VRAM con Q4_K_M y contexto de 100.000 tokens en BF16 sin compresion, y la posibilidad de ejecutar IQ2_S en tarjetas de 16 GB con contexto de 50.000 a 100.000 tokens.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa aproximadamente 36 GB de "tamano" declarado, pero con unos 14 GB en offload a SSD y el resto en GPU y contexto; 100.000 tokens de contexto con Q4_K_M requieren aproximadamente 23,3 GB de VRAM. IQ2_S puede ejecutarse en una GPU de 16 GB con la misma estrategia de offload.
- GPU recomendadas: el autor reporta 170-195 T/s en una RTX 5090. No se publican mediciones para A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB (IQ2_S) y 24 GB (Q4_K_M) con offload de tensores a SSD o RAM.
- Opciones de despliegue: LMStudio, Unsloth Studio, llama-server y, en general, cualquier motor compatible con GGUF actualizado; el autor insiste en usar versiones recientes de la aplicacion o de llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput: mas de 200 T/s con Q4_K_M segun el README; 170-195 T/s en RTX 5090. Para tool calling el autor recomienda Q6 o Q8 y advierte de reduccion de velocidad con los constructos Agent/AGI.
- Requiere descargar dos ficheros por cuantizacion (el segundo se carga en SSD o RAM) y el fichero mmproj para capacidades de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF | 35B-A3B (MoE) | Hasta 1M tokens | Apache 2.0 | Mas de 200 T/s con Q4_K_M; sin benchmarks publicados | GGUF en Hugging Face (descarga masiva) |
| Qwen4-35B-A3B base (DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x) | 35B-A3B (MoE) | No disponible | Apache 2.0 | No disponible | Repo base en Hugging Face |
| Qwen 4 base (referencia de arquitectura) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible en la informacion |

Solo se dispone de informacion detallada del propio modelo y de su repositorio base; no hay datos suficientes para comparar rendimiento frente a modelos equivalentes de otros autores.

## Limitaciones y advertencias

- Ajuste fino de terceros: no es un modelo oficial de Qwen; los constructos y modos de razonamiento son prompts y ajustes de DavidAU sin validacion independiente.
- Sin benchmarks estandarizados: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento reclamado ("SOTA", "200x") no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado de forma documentada por el autor.
- El modelo esta cuantizado en GGUF: la perdida de calidad frente a BF16 no esta medida y varia segun la cuantizacion elegida.
- Tool calling: el autor recomienda Q6 o Q8 como minimo y advierte que IQ4xs o Q4_K_M pueden ser insuficientes en algunos casos.
- Velocidad reducida con los constructos Agent ("007") y AGI por su tamano.
- Requiere contexto minimo recomendado de 32.000 tokens y no usar caching; el maximo de 1 millon de tokens no esta verificado en produccion y exige mucha memoria.
- Licencia Apache 2.0: permite uso comercial, pero incluyendo las condiciones de la licencia (atribucion y aviso).
- El sistema de ayuda se activa con la palabra "help"; en aplicaciones de produccion puede interferir con entradas del usuario.
- El repositorio pesa 577,2 GB y cada cuantizacion consta de dos ficheros, lo que complica el almacenamiento y la gestion de versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos del autor (busqueda): https://huggingface.co/models?sort=trending&search=DavidAU
- Preguntas frecuentes y soporte: https://huggingface.co/DavidAU/support
- Apoyo economico al autor: https://buymeacoffee.com/davidbelton
