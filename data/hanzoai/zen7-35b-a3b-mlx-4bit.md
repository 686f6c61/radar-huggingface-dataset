# hanzoai/zen7-35b-a3b-mlx-4bit

## Resumen

Zen 7 35B-A3B en formato MLX 4-bit es la edición de Hanzo AI (Hanzo AI, Inc. y Zoo Labs Foundation) optimizada para servir en memoria unificada de Apple Silicon. Deriva del modelo canónico `zenlm/zen7-35b-a3b` y se distribuye como finetune de `zenlm/zen7-35b-a3b-mlx-4bit`. Se trata de un modelo de mezcla de expertos (MoE) híbrido con 35 000 millones de parámetros totales y 3 000 millones activos por token, lo que reduce los FLOPs activos y hace viable la inferencia local en equipos con memoria unificada.

La arquitectura combina 40 capas con 256 expertos enrutados (8 activos por token) y un mecanismo recurrente complementario empaquetado en un fichero de pesos auxiliar. El contexto declarado en `config.json` es de 1 048 576 posiciones. La cuantización MLX affine con `group_size=64` aplica 4 bits a 586 módulos indexados y 8 bits a 76 módulos, lo que reduce el peso principal a unos 31,4 GB repartidos en 7 shards.

Su interés inmediato es que ofrece una distribución Apache-2.0 de un MoE de clase 35B orientado a código agéntico y protocolo MCP, con una ruta de despliegue específica para Apple Silicon (MLX y Hanzo Engine) y ediciones complementarias en BF16, NVFP4 y GGUF ternario para otras plataformas. La ficha no incluye cifras de benchmarks verificables en el repositorio, por lo que la evaluación de rendimiento debe remitirse a los enlaces externos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (transformer con 40 capas, 256 expertos enrutados, 8 activos por token, capa recurrente adicional `ple_layer_ids = [2]`) |
| Parametros totales | 35B (35 000 millones, segun la denominacion del modelo; recuento sin verificar) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1 048 576 posiciones (segun `config.json`) |
| Tipos de cuantizacion | MLX affine, `group_size=64`: 586 modulos a 4 bits y 76 modulos a 8 bits |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX): 2 271 tensores en 7 shards (31 391 799 657 bytes) mas `extras/zen7_loop_weights.safetensors` (24 549 787 bytes); total 31 416 349 444 bytes en 8 ficheros |

## Arquitectura y entrenamiento

El modelo es un MoE híbrido con 40 capas y 256 expertos enrutados, de los cuales 8 se activan por token. Ademas del bloque de mezcla de expertos incorpora pesos de recurrencia complementarios (`zen7_loop_weights.safetensors`) y una particion `ple_layer_ids = [2]`, lo que indica una capa con tratamiento diferenciado dentro de la pila. El `config.json` declara 1 048 576 posiciones maximas de contexto, un orden de magnitud por encima de los MoE abiertos habituales de este tamaño.

La edicion distribuida por Hanzo AI es un finetune de la version canonica MLX 4-bit y se empaqueta especificamente para inferencia en memoria unificada de Apple Silicon con MLX affine (`group_size=64`). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento. El autor referencia diagnosticos propios (Satori Witness Explorer con `Cl(4,1)` y Cayley-Dickson, y pruebas formales verificadas por maquina), pero no se proporcionan detalles tecnicos del procedimiento de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino, con soporte multilingue declarado.
- Codificacion agente: el autor etiqueta el modelo como `agentic-coding` y orientado a `mcp` (Model Context Protocol).
- Razonamiento multi-paso y uso dentro de flujos de agentes, segun las etiquetas del repositorio.
- Soporte de herramientas y `function calling`: no confirmado de forma explicita en la model card disponible; figura solo a traves de la etiqueta `mcp`.
- Contexto largo: hasta 1 048 576 posiciones declaradas en configuracion.
- Integracion con el ecosistema MLX (`mlx_lm`) y con Hanzo Engine (`hanzo-engine serve`).
- Modo de razonamiento explicito o etiquetas think: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el pipeline es `text-generation`.

## Casos de uso

- Servicio local de codigo agente en Apple Silicon: cargar el modelo con `mlx_lm` o `hanzo-engine` en un Mac Studio con memoria unificada suficiente y exponerlo como endpoint de generacion de parches o explicaciones de codigo, aprovechando que los 3B parametros activos reducen el coste por token.
- Automatizacion via MCP: integrar el modelo como backend de un cliente MCP que invoque herramientas (sistema de ficheros, terminal, APIs internas) en tareas de varios pasos, dado el etiquetado explicito `mcp` del repositorio.
- Asistente de desarrollo en IDE con contexto largo: usar la ventana declarada de 1 048 576 posiciones para indexar repositorios completos y responder consultas sobre ellos, con la cautela de que la ventana efectiva no esta verificada por benchmarks publicos.
- Atencion al cliente bilingue en ingles y chino: conversaciones multi-turno con historial extenso, apoyado en el soporte declarado de `en` y `zh` y en la ventana de contexto amplia.
- Documentacion tecnica y resumen de ficheros extensos: procesar logs, informes o documentacion larga en una sola pasada sin troceado, reduciendo perdida de contexto entre fragmentos.
- Evaluacion comparativa de cuantizaciones: desplegar esta edicion MLX 4-bit junto a las variantes BF16, NVFP4 y GGUF ternario del mismo modelo base para medir el compromiso entre calidad y memoria en un mismo conjunto de tareas.
- Prototipado en estaciones de trabajo sin GPU dedicada: usar memoria unificada de Apple Silicon para ejecutar un MoE de 35B donde una GPU consumer de 24 GB no puede alojar los pesos completos en precision alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El autor enlaza conjuntos de evaluacion propios ("HIP-0311 SEI v1.0" y "RSI Bench") en `zenlm.io/benchmarks`, pero las cifras no aparecen en el repositorio proporcionado. Tampoco se incluyen comparaciones con MMLU, HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan aproximadamente 31,4 GB en disco (8 ficheros), por lo que la inferencia en memoria unificada requiere holgadamente mas de 32 GB una vez anadidas las activaciones y la cache KV; no se proporciona una cifra oficial de memoria pico.
- GPU o plataforma recomendada: Apple Silicon con memoria unificada amplia (MLX e Hanzo Engine son las rutas documentadas). Para GPUs NVIDIA, el autor remite a la edicion NVFP4 (`zenlm/zen7-35b-a3b-nvfp4`), no a esta.
- GPU consumer: no cabe en GPUs consumer de 24 GB en este formato; los 31,4 GB de pesos superan esa cifra.
- Opciones de despliegue: `mlx_lm.generate` y `hanzo-engine serve -m hanzoai/zen7-35b-a3b-mlx-4bit --port 36900`. vLLM, TGI, llama.cpp u Ollama no son compatibles directamente con pesos MLX; para ello el autor ofrece la edicion GGUF ternario.
- Latencia y rendimiento: no disponible. No se publican medidas de tokens por segundo.
- Almacenamiento: 31,4 GB para el modelo; se recomienda verificar la integridad con `SHA256SUMS` y fijar `--revision <commit-sha>` en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen7-35b-a3b-mlx-4bit | 35B totales / 3B activos (MoE) | 1 048 576 posiciones (declarado) | Sin benchmarks publicados en la informacion disponible | Apache-2.0 | MLX safetensors, Apple Silicon |
| zenlm/zen7-35b-a3b | 35B totales / 3B activos (MoE) | 1 048 576 posiciones (misma base) | Sin datos en la informacion disponible | Apache-2.0 (edicion canonica) | BF16 |
| zenlm/zen7-35b-a3b-nvfp4 | 35B totales / 3B activos (MoE) | No disponible | No disponible | No disponible | NVFP4, orientado a NVIDIA |
| zenlm/zen7-mini-35b-a3b-GGUF | 35B totales / 3B activos (MoE) | No disponible | No disponible | No disponible | GGUF ternario |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros autores de la misma categoria, por lo que no se incluyen cifras frente a alternativas externas.

## Limitaciones y advertencias

- Ausencia de benchmarks: no hay resultados verificables de MMLU, HumanEval, GSM8K ni de evaluaciones de codigo en el repositorio; el rendimiento real no esta acreditado en la informacion disponible.
- Contexto declarado no verificado: 1 048 576 posiciones figura en `config.json`, pero no hay evidencia publicada de la calidad de recuperacion a esa longitud ni del coste de memoria de la cache KV.
- Compatibilidad limitada de formato: los pesos MLX son especificos de Apple Silicon; en otras plataformas es necesario usar las ediciones NVFP4 o GGUF del mismo modelo base.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad, tasas de alucinacion ni alineamiento (RLHF/DPO no mencionados); en tareas de codigo y agentes conviene validar las salidas.
- Cobertura de idiomas: la model card declara `en`, `zh` y `multilingual`; no se detalla que idiomas concretos estan cubiertos ni su calidad. El espanol no esta declarado explicitamente.
- Recuento de parametros sin verificar: la informacion advierte de que el conteo no esta confirmado y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- Uso de herramientas y agentes: la capacidad MCP figura solo como etiqueta; no se documenta el formato de llamada a herramientas ni la tasa de exito en tareas encadenadas.
- Licencia: Apache-2.0 permite uso comercial, pero deben conservarse las atribuciones indicadas en `NOTICE`, que incluye avisos de terceros no detallados en la informacion disponible.
- Adopcion: el repositorio presenta 0 descargas y 0 "likes" en el momento de crear la ficha, por lo que no existe validacion de la comunidad.
- Nomenclatura: las referencias del autor a pruebas formales y diagnosticos propios no son verificables con los datos disponibles; no deben interpretarse como garantias de rendimiento.

## Enlaces

- Repositorio principal: https://huggingface.co/hanzoai/zen7-35b-a3b-mlx-4bit
- Modelo canonico MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Modelo base BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Edicion NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Edicion GGUF ternario: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/LICENSE
- Avisos y atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/NOTICE
- Sumas de verificacion: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit/raw/main/SHA256SUMS
- Benchmarks del autor: https://zenlm.io/benchmarks
- Diagnosticos y witness: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Organizacion Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai y https://api.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo y https://zoo.network
- Perfil de la CEO: https://www.linkedin.com/in/antje-worring/
- Perfil del CTO: https://www.linkedin.com/in/zeekay/
