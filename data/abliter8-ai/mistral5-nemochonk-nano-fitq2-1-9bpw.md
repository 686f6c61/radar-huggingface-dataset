# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-1.9bpw es una cuantizacion extrema de 1,90 bits por peso (bpw) del modelo MoE mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por abliter8-ai con el formato propietario FITQ 2.0 (contenedor de doble recipiente con trellis dividido y convolucion tail-biting). El paquete incluye un contenedor canonico de 25,18 GiB con vision y una cabeza MTP `s125` calibrada en BF16, junto con una LoRA de abliteracion de rango 3 y el loader de referencia `Fitq2ManifestReader`.

La relevancia del checkpoint radica en su nivel de compresion: con 1,90 bpw reduce la divergencia KL mediana un 31,9% y la media un 19,6% respecto al control EXL3 de 1,94 bpw, manteniendo el tronco de atencion y las capas compartidas a 4,0 bpw o mas y `lm_head` a 6,0 bpw. Es una de las variantes de la familia de release de abliter8-ai para el modelo base de 95B parametros totales y 7B activos (segun la nomenclatura A7B del modelo base).

La ficha cubre la variante canonica para CUDA/PyTorch; el autor publica variantes adicionales para Basalt, Strata (AMD), HyperFlare (Hopper/Blackwell), Crucible (Strix Halo), GGUF para Snapdragon y merges BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Mistral5 NemoChonk Nano, 95B-A7B) |
| Parametros totales | 95B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 7B (segun nomenclatura A7B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 a 1,90 bpw (1,8907 bpw asignacion mixta); 16 codigos (`fq0p5`-`fq6` + `plain8`), escalas por fila rotadas en fp32 con refit de Hessian en FP64, rotaciones Walsh-Hadamard de Sylvester 128x128; asignacion mixta en 4 niveles ponderada por sensibilidad MoE |
| Idiomas soportados | no disponibles (el modelo base no declara lista en la informacion proporcionada) |
| Licencia | no disponible |
| Formato de pesos | safetensors dentro de contenedor FITQ 2.0 alineado a 256B/16KiB, con `fitq_manifest.json`; LoRA PEFT BF16 de rango 3 en safetensors; loader Python `mistral5_fitq2_loader.py` |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral (95B totales, 7B activos) sobre el que el autor aplica cuantizacion post-entrenamiento FITQ 2.0. El esquema FITQ 2.0 combina un trellis dividido con convolucion tail-biting de 16 codigos (`fq0p5` a `fq6` mas `plain8`), escalas por fila rotadas en fp32 refinadas mediante refit cerrado de Hessian en FP64, y rotaciones Walsh-Hadamard de Sylvester 128x128 aplicadas a proyecciones alineadas a 128. La asignacion de precision es mixta y ponderada por sensibilidad MoE en 4 niveles, con el tronco de atencion y las capas compartidas en 4,0 bpw o superior y `lm_head` en 6,0 bpw.

El paquete incorpora ademas una cabeza MTP (multi-token prediction) `s125` de profundidad 2 calibrada en BF16, con 18/18 tensores restaurados (max_abs_diff = 0,0) y una tasa de aceptacion del 54,40% (2,088 tokens por ronda) en decodificacion especulativa. Incluye una LoRA de abliteracion de rango 3 (72 escritores residuales densos en bloques 8..35) con fidelidad de media absoluta peor caso de 2,10e-06, y una base de proyeccion ortogonal cruda. La verificacion end-to-end en CUDA cubre logits completos sobre held-out, generacion MTP `s125` de profundidad 2, reconstruccion de la LoRA de abliteracion y round-trip de shards con `Fitq2ManifestReader`.

## Capacidades

- Generacion de texto en ingles con verificacion de formato y parada limpia (10/10 en bateria `hermes_eng_10`, 0/94 bucles de 8-gramas o atascos por truncamiento).
- Programacion en Python: 8/10 en `coding_10`, igualando al baseline EXL3 de 3,16 bpw.
- Function calling / tool calling estricto: 16/16 nombres y 14/16 argumentos estrictos en `tool_16`.
- Seguimiento de restricciones de formato y JSON: 5/6 en `ifeval_json_6`.
- Modo thinking con presupuesto de 64 tokens (bateria de 94 prompts sobre Basalt).
- Decodificacion especulativa MTP de profundidad 2 (`s125`, 2,088 tokens por ronda, 54,40% de aceptacion).
- Vision segun la descripcion del contenedor (incluye vision); el detalle no se especifica en la informacion disponible.
- Multi-turno, agentes y razonamiento multi-paso: no disponible; no se detallan capacidades especificas en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no consta lista de idiomas).

## Casos de uso

- Atendimiento de clientes con presupuesto de VRAM ajustado: el checkpoint ocupa 25,18 GiB y puede desplegarse en GPU consumer de 32 GB o en configuraciones con offload de expertos MoE a CPU, permitiendo servir el modelo base sin necesitar hardware de centro de datos.
- Generacion de codigo Python en entornos de desarrollo con GPU limitada: el 8/10 en `coding_10` y la parada limpia (0/94 atascos) hacen viable usarlo como asistente de codigo local comparable al baseline EXL3 de 3,16 bpw.
- Integracion en pipelines con function calling: 16/16 nombres y 14/16 argumentos estrictos en `tool_16` permiten conectar el modelo a herramientas externas con validacion de esquema JSON.
- Validacion de restricciones de formato estructural: 5/6 en `ifeval_json_6` lo hace util para tareas de extraccion de entidades con salida JSON acotada.
- Inferencia acelerada por decodificacion especulativa: la cabeza `s125` de profundidad 2 con 54,40% de aceptacion reduce el numero de rondas de decodificacion en entornos de baja latencia.
- Evaluacion de tecnicas de abliteracion: el paquete incluye la LoRA de rango 3 y la base ortogonal cruda, lo que permite reproducir, revertir o comparar el efecto de la abliteracion sobre el modelo.
- Experimentacion en hardware ARM o AMD: variantes GGUF para Snapdragon (ARMv8.6 Oryon) y formatos para AMD Radeon y Strix Halo permiten inferencia fuera de CUDA con el mismo esquema de cuantizacion.

## Benchmarks y rendimiento

| Metrica | 1,90 bpw FITQ 2.0 | Control 1,94 EXL3 | Notas |
|---|---:|---:|---|
| Perplejidad teacher-forced | 1,76736 | 1,83986 | Menor es mejor; referencia MXFP4/BF16: 1,54897 |
| Divergencia KL mediana (nats/tok) | 0,025721 | 0,037761 | Fidelidad en tokens tipicos |
| Divergencia KL media (nats/tok) | 0,133071 | 0,165492 | Sensibilidad en cola |
| Aceptacion MTP `s125` profundidad 2 | 54,40% (2,088 tok/ronda) | no disponible | 18/18 tensores BF16 restaurados (max_abs_diff 0,0) |
| Fidelidad LoRA abliteracion rango 3 | error medio abs. peor caso 2,10e-06 | umbral < 8,0e-04 | 72 proyecciones, 144 tensores BF16, 2,22 MiB |
| Paridad numerica entre motores | cosine 0,9999985 | umbral >= 0,9998 | rel_l2 0,0017514 (umbral < 0,003) |

Bateria estandar de 94 prompts (presupuesto de thinking de 64 tokens sobre Basalt):

| Prueba | Resultado | Comparacion |
|---|---:|---|
| `coding_10` (Python) | 8/10 | Igual que baseline EXL3 3,16 bpw |
| `tool_16` | 16/16 nombres, 14/16 argumentos estrictos | no disponible |
| `ifeval_json_6` | 5/6 | no disponible |
| `hermes_eng_10` | 10/10 paradas limpias, 0/94 bucles 8-gramas | no disponible |
| Evaluacion 48 preguntas x 3 semillas (comparativa 3,15 bpw Strata vs Spark 3,16 bpw EXL3, retrieval/LoRA off) | 137/144 (95,1%) ambos | Empate |

## Requisitos de hardware

- VRAM estimada para inferencia: contenedor canonico FITQ 2.0 de 25,18 GiB en disco. En VRAM, el tamano de pesos depende del empaquetado FITQ 2.0 (no se proporciona medida directa de VRAM; 25,18 GiB es el tamano del paquete en disco).
- GPU recomendadas: CUDA/PyTorch para la variante canonica; NVIDIA Hopper/Blackwell para HyperFlare (`b12x`); AMD Radeon y Strix Halo `gfx1151` para Strata y Crucible.
- GPU consumer: 25,18 GiB cabe en tarjetas de 32 GB; con offload de expertos MoE a CPU (variante Basalt) se apunta a GPU consumer de 16-24 GB.
- Despliegue: PyTorch con `mistral5_fitq2_loader.py` (`Fitq2ManifestReader`) en CUDA; variantes para ExLlamaV3 (`-loaf` merge BF16), HyperFlare, Strata, Crucible, Basalt y GGUF para Snapdragon ARMv8.6 Oryon (USMMLA+USDOT). vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles directamente; la decodificacion especulativa MTP `s125` rinde 2,088 tokens por ronda con 54,40% de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Fidelidad / rendimiento |
|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw | 95B totales / 7B activos (base) | no disponible | 1,90 bpw FITQ 2.0 | no disponible | PPL 1,76736; KLD mediana 0,025721 |
| Control 1.94 bpw EXL3 (mismo base) | 95B / 7B (base) | no disponible | 1,94 bpw EXL3 | no disponible | PPL 1,83986; KLD mediana 0,037761 |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw | 95B / 7B (base) | no disponible | 3,15 bpw FITQ 2.0 | no disponible | Empate 137/144 en evaluacion de 48 preguntas x 3 semillas |
| Spark 3.16 bpw EXL3 (mismo base) | 95B / 7B (base) | no disponible | 3,16 bpw EXL3 | no disponible | Empate 137/144; baseline `coding_10` 8/10 |

## Limitaciones y advertencias

- Modelo abliterado: se ha aplicado una LoRA de abliteracion de rango 3 en los bloques 8..35, lo que puede alterar el comportamiento y los sesgos respecto al modelo base.
- Licencia no disponible: no consta la licencia del checkpoint ni la del modelo base, por lo que no puede confirmarse el uso comercial sin consultar los repositorios de origen.
- Idiomas no disponibles: no hay lista de idiomas soportados; no debe asumirse cobertura multilingue.
- Formato propietario: FITQ 2.0 requiere el loader `Fitq2ManifestReader` y no es directamente compatible con ecosistemas estandar como vLLM, llama.cpp u Ollama, salvo variantes GGUF/ExLlamaV3 publicadas aparte.
- Recuento de parametros sin verificar: el autor indica que el recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de la nomenclatura 95B-A7B.
- Riesgo de alucinacion: no se han publicado metricas de alucinacion en la informacion disponible; la perplejidad 1,76736 frente a 1,54897 del BF16 de referencia implica cierta degradacion numerica que conviene validar en produccion.
- Compresion extrema de 1,90 bpw: incluso con fidelidad KL superior al control EXL3, el nivel de cuantizacion es muy agresivo; conviene validar en el dominio de uso antes de desplegar.
- Evaluacion mayoritariamente en ingles: `hermes_eng_10` sugiere prompts en ingles; el comportamiento en castellano no esta evaluado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 3.15 bpw canonica: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw
- Variante 1.9 bpw Basalt: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT
- Variante 1.9 bpw Strata: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA
- Variante 1.9 bpw HyperFlare: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE
- Variante 1.9 bpw Crucible: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE
- Variante GGUF para Snapdragon: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF
- Merge BF16 (`-loaf`): https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-loaf
- Metricas y hashes del checkpoint: `qualification.json` y `SHA256SUMS` en el propio repositorio
