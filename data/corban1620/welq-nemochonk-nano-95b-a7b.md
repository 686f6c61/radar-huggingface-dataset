# Corban1620/WELQ-NemoChonk-Nano-95B-A7B

## Resumen

WELQ-NemoChonk-Nano-95B-A7B es una cuantizacion de tipo "ultra" del modelo NemoChonk-Nano-95B-A7B, un transformer disperso de arquitectura MoE (mixture of experts) de 95.000 millones de parametros totales y 7.000 millones activos, publicado originalmente por mrfakename en Hugging Face. La cuantizacion la realiza el proyecto WELQ en su version 1.0.0, dentro del tier Ultra, y se distribuye en tres ramas de precision: 2,5, 2,8 y 3,0 bits por peso (bpw), cada una con pesos bloqueados en formato safetensors sin pickle.

El interes practico del modelo radica en que reduce un modelo MoE de 95B a ficheros de entre 31 y 36,8 GB de texto por checkpoint, lo que permite desplegarlo en GPUs de gama alta de consumo o en una unica acelerador profesional, manteniendo una fidelidad alta respecto al profesor BF16: Top-1 de acuerdo con el profesor de 97,01 % (2,5 bpw), 97,55 % (2,8 bpw) y 97,93 % (3,0 bpw) en la suite de evaluacion de 11 dominios.

Es relevante ahora porque, a fecha de publicacion (31 de diciembre de 2026), el repositorio tiene 0 descargas y 0 likes: se trata de una publicacion muy reciente y sin validacion comunitaria, pero con evaluacion interna detallada de KLD, PPL y acuerdo Top-1 frente al profesor en dominios de codigo, matematicas, chat y uso de herramientas. La licencia es "other" y el motor de inferencia WELQ se distribuye bajo AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (segun la model card: "95B sparse MoE"); detalles de capas y atencion no disponibles |
| Parametros totales | 95B (denominacion del modelo; 95.000 millones) |
| Parametros activos | 7B (denominacion A7B en el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WELQ v1.0.0, tier Ultra (`ultra_col256_multibpw`), en variantes de 2,5 bpw, 2,8 bpw y 3,0 bpw |
| Idiomas soportados | ingles (`en`) |
| Licencia | other (licencia del motor WELQ: AGPL-3.0; los pesos base quedan sujetos a sus licencias originales) |
| Formato de pesos | safetensors (sin pickle), por ramas: `2.5bpw`, `2.8bpw`, `3.0bpw`; formato de checkpoint `nemochonk_layer146` |
| Version de WELQ / libreria | 1.0.0 / `welq` |
| Tamano del repositorio | 1,6 GB (metadatos y referencias; los checkpoints se descargan por rama) |
| Modelo base | `mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF` |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE disperso de 95B con 7B de parametros activos (el sufijo A7B lo indica). No se proporcionan detalles tecnicos del transformer base (numero de capas, dimensiones, mecanismo de enrutamiento, funcion de perdida). La cuantizacion es el elemento diferenciador: WELQ v1.0.0 en tier Ultra emplea un esquema `ultra_col256_multibpw` con checkpoints de formato `nemochonk_layer146`, probablemente un esquema de cuantizacion por capas con columnas de 256 elementos y multiples precisiones por bloque; la model card no detalla el algoritmo interno.

No se especifican datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO), ni innovaciones tecnicas del modelo base. La evaluacion se realiza contra el "profesor BF16" (el modelo base sin cuantizar), lo que permite medir la degradacion introducida por la cuantizacion con metricas de destilacion: divergencia KL (KLD, en nats/token), perplejidad de la version cuantizada y acuerdo Top-1 con el profesor.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento en matematicas y resolucion de problemas numericos (dominio "Mathematics" evaluado).
- Generacion y edicion de codigo (dominios "Code Generation" y "Code Editing").
- Codigo agente: capacidades de programacion agentica evaluadas en "Agentic Coding".
- Llamada a herramientas: uso de herramientas en modo simple, paralelo y multi-paso ("Tools (Single)", "Tools (Parallel)", "Tools (Multi-Step)"), asi como la capacidad de *no* invocar herramientas cuando no procede ("Tools (No-Call)").
- Conversacion multiturno y chat corto o general ("General Chat", "Multi-Turn Chat", "Short Chat").
- Modo especializado de inferencia: el motor WELQ soporta `--spec-mode auto` (decodificacion especulativa automatica, segun la orden de arranque).
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni multilingue fuera del ingles.

## Casos de uso

- Atencion al cliente automatizada: el modelo cubre chat general y multiturno, y la ventana de contexto exacta no esta documentada; solo se recomienda si el despliegue no requiere contexto superior al que se mida en pruebas internas.
- Generacion de codigo en produccion: la rama de 3,0 bpw alcanza un KLD de 0,002864 nats/token y un Top-1 del 98,88 % frente al profesor en el dominio de generacion de codigo, lo que la hace adecuada para completado de codigo y generacion asistida con fidelidad alta.
- Edicion de codigo asistida (refactors, parches): la rama de 3,0 bpw logra 0,002213 nats/token de KLD y 98,46 % de acuerdo Top-1; el modelo puede integrarse en pipelines que reciben un diff o un fragmento y devuelven el fragmento modificado.
- Agentes con uso de herramientas (function calling): la rama de 3,0 bpw obtiene el mejor resultado en "Tools (Multi-Step)" con 99,39 % de Top-1 y 0,001499 nats/token de KLD, por lo que es adecuada para agentes que encadenan varias llamadas a APIs o herramientas.
- Asistente de matematicas: la rama de 3,0 bpw alcanza 98,85 % de Top-1 y 0,005550 nats/token en el dominio matematico, apto para tutoria o resolucion de problemas numericos.
- Programacion en entornos con memoria de GPU limitada: la rama de 2,5 bpw ocupa 31.002.134.974 bytes de pesos en texto, lo que reduce el requisito de memoria frente a un modelo BF16 de 95B y permite servir inferencia en una unica GPU profesional de 40 a 48 GB.
- Despliegue local con `welq serve`: la model card ejemplifica el arranque del servidor HTTP en `127.0.0.1:8080` con `--spec-mode auto`, pensado para integraciones on-premise.

## Benchmarks y rendimiento

La model card publica una evaluacion de cuantizacion en 11 dominios con tres metricas (KLD en nats/token, PPL y acuerdo Top-1 con el profesor BF16). No publica benchmarks estandar como MMLU, HumanEval o GSM8K.

### Rama 2.5bpw

| Dominio | KLD (nats/token) | PPL | Top-1 (%) |
|---|---:|---:|---:|
| Agentic Coding | 0,029631 | 2,0784 | 95,97 |
| Code Editing | 0,004513 | 1,7902 | 97,50 |
| Code Generation | 0,006907 | 1,6072 | 97,85 |
| General Chat | 0,015812 | 2,2491 | 95,84 |
| Mathematics | 0,011149 | 1,5839 | 98,48 |
| Multi-Turn Chat | 0,015300 | 2,3137 | 95,72 |
| Short Chat | 0,045759 | 4,8000 | 92,38 |
| Tools (Multi-Step) | 0,003004 | 1,3317 | 99,21 |
| Tools (No-Call) | 0,017174 | 1,8152 | 96,33 |
| Tools (Parallel) | 0,011407 | 2,2845 | 95,76 |
| Tools (Single) | 0,006927 | 1,9084 | 97,84 |
| **Media / global** | **0,012877** | **1,8866** | **97,01** |

### Rama 2.8bpw

| Dominio | KLD (nats/token) | PPL | Top-1 (%) |
|---|---:|---:|---:|
| Agentic Coding | 0,018956 | 2,0378 | 96,46 |
| Code Editing | 0,002675 | 1,7920 | 98,23 |
| Code Generation | 0,003931 | 1,6109 | 98,52 |
| General Chat | 0,009502 | 2,2456 | 96,76 |
| Mathematics | 0,007754 | 1,5847 | 98,45 |
| Multi-Turn Chat | 0,008916 | 2,3297 | 96,51 |
| Short Chat | 0,034178 | 4,8971 | 92,67 |
| Tools (Multi-Step) | 0,002078 | 1,3321 | 99,39 |
| Tools (No-Call) | 0,010091 | 1,8075 | 96,79 |
| Tools (Parallel) | 0,006433 | 2,2910 | 97,36 |
| Tools (Single) | 0,004262 | 1,9112 | 98,12 |
| **Media / global** | **0,008016** | **1,8865** | **97,55** |

### Rama 3.0bpw

| Dominio | KLD (nats/token) | PPL | Top-1 (%) |
|---|---:|---:|---:|
| Agentic Coding | 0,014491 | 2,0413 | 96,94 |
| Code Editing | 0,002213 | 1,7934 | 98,46 |
| Code Generation | 0,002864 | 1,6115 | 98,88 |
| General Chat | 0,006869 | 2,2307 | 96,96 |
| Mathematics | 0,005550 | 1,5769 | 98,85 |
| Multi-Turn Chat | 0,006417 | 2,3253 | 97,29 |
| Short Chat | 0,026362 | 4,9611 | 95,31 |
| Tools (Multi-Step) | 0,001499 | 1,3329 | 99,39 |
| Tools (No-Call) | 0,006813 | 1,8076 | 97,11 |
| Tools (Parallel) | 0,005435 | 2,2914 | 97,52 |
| Tools (Single) | 0,003232 | 1,9255 | 98,29 |
| **Media / global** | **0,005871** | **1,8848** | **97,93** |

### Notas del autor sobre calidad

La model card incluye comparaciones internas con otras variantes de cuantizacion. Senala que NemoChonk 2.50 presenta fallos de PPL y KL mediana en WT2 frente a sc260 y fallos de PPL en WT2 frente a v146; que Cascade-3 pierde frente a Honkware SC en calidad aunque su escalera de KL media pasa; y que Muse-Glimmer pierde en PPL frente a Honkware pero gana en KL media y mediana y en Top-1. No se incluyen tablas numericas de estas comparaciones en la model card; se remiten a la evidencia de release del repositorio WELQ.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la rama. La rama de 2,5 bpw ocupa 31.002.134.974 bytes de texto, lo que aproximadamente supone entre 31 y 33 GB de VRAM con overhead de KV cache y activaciones; la de 2,8 bpw, 34.383.792.574 bytes, alrededor de 34 a 37 GB; y la de 3,0 bpw, 36.839.033.278 bytes, entre 37 y 40 GB. Se trata de estimaciones a partir del tamano de los ficheros; no hay datos medidos.
- GPUs recomendadas: A100 40 GB o 80 GB para las ramas 2,5 bpw y 2,8 bpw; A100 80 GB o H100 para la rama de 3,0 bpw con margen para contexto. En GPUs de consumo de 24 GB ninguna de las ramas cabe en su totalidad segun el tamano en disco.
- GPUs de consumo: una RTX 4090 (24 GB) no puede alojar el modelo completo en una sola tarjeta; se requiere descarga por capas o inferencia distribuida, no documentada por el autor.
- Opciones de despliegue: el motor `welq serve` (libreria `welq`, AGPL-3.0) es el unico soportado explicitamente, con `--spec-mode auto` para decodificacion especulativa automatica. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WELQ-NemoChonk-Nano-95B-A7B | 95B totales / 7B activos (MoE) | no disponible | KLD global 0,012877 (2,5 bpw), 0,008016 (2,8 bpw), 0,005871 (3,0 bpw); Top-1 97,01 / 97,55 / 97,93 % frente al profesor | other; motor AGPL-3.0 | Hugging Face, 3 ramas safetensors |
| NemoChonk-Nano-95B-A7B-Preview-HF (modelo base) | 95B totales / 7B activos (MoE) | no disponible | Sirve como profesor BF16 de referencia | no disponible | Hugging Face (`mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF`) |
| Cuantizaciones alternativas citadas en la model card: WT2 (v146, sc260), Cascade-3, Honkware SC, Muse-Glimmer | no disponible | no disponible | Comparaciones cualitativas descritas por el autor, sin puntuaciones numericas en la model card | no disponible | no disponible |

No se han encontrado comparaciones con modelos de referencia externos (Llama, Qwen, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta evaluado.
- Contexto: la longitud de ventana no se documenta, por lo que no se puede garantizar el rendimiento en tareas de contexto largo.
- Alucinacion: no se publican tasas de alucinacion; como toda cuantizacion a baja precision, existe degradacion acumulativa medible en KLD (0,012877 nats/token en 2,5 bpw media global) frente al profesor.
- Rama de chat corto: la peor metrica de la suite es "Short Chat", con PPL de 4,80 a 4,96 y Top-1 de 92,38 a 95,31 %, lo que sugiere mayor degradacion en respuestas cortas.
- Licencias: el repositorio figura como "other" y el motor WELQ como AGPL-3.0; los pesos base quedan sujetos a las licencias upstream del modelo de mrfakename. El uso comercial de los pesos y del motor exige revision legal especifica, no documentada.
- Adopcion: 0 descargas y 0 likes a fecha de publicacion; el repositorio tiene 1,6 GB, por debajo del tamano de los checkpoints listados en la model card (31 a 36,8 GB de texto cada uno), lo que sugiere que los ficheros de pesos pueden no estar subidos al repositorio o que la descarga de cada rama se gestiona por separado. Debe verificarse antes de integrar en produccion.
- Herramientas: el motor de inferencia `welq` es requisito practico para el despliegue, lo que introduce dependencia de un proyecto cuyo soporte no se documenta.
- Evidencia de evaluacion: los datos de benchmarks de la model card son de evaluacion interna del autor frente al propio profesor, sin benchmarks publicos estandar ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Corban1620/WELQ-NemoChonk-Nano-95B-A7B
- Modelo base: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Evidencia de release de WELQ v1.0.0 (referenciada en la model card, sin URL): `exp_opt/exp_opt166/README.md` y `RELEASE_v1.0.md` en el repositorio WELQ.
- No se han encontrado en la informacion proporcionada articulos, papers, blogs, repositorios o demos adicionales del modelo.
