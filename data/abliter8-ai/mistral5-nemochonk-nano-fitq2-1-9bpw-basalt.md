# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT es un empaquetado nativo de inferencia (Basalt Runtime Pack) para el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, cuantizado a 1,90 bits por peso (1,8907 bpw en asignación de precisión mixta) en formato FITQ 2.0. Lo publica el usuario abliter8-ai el 24 de diciembre de 2026, con el objetivo de reducir drásticamente la huella de memoria de un modelo MoE de 95.000 millones de parámetros totales y 7.000 millones activos, manteniendo la fidelidad numérica respecto a la referencia en BF16/MXFP4.

El paquete incluye un bundle nativo basalt de 28,98 GiB (con visión, MTP s125 y residual rank-3), un parche `basalt_fitq2.patch` para CUDA SM120 con offload de expertos en CPU, una base de steering ortogonal para abliteración (abliteration_edit.safetensors) y los ficheros de verificación `qualification.json` y `SHA256SUMS`. Según el autor, el modelo consigue una perplejidad de 1,76736 frente a 1,83986 del control EXL3 a 1,94 bpw, con una divergencia KL mediana de 0,025721 nats/token (31,9 % inferior al control).

Su relevancia radica en el extremo sub-2-bpw: permite ejecutar un MoE de 95B totales en una única GPU (por ejemplo, una tarjeta consumer o workstation con SM120) descargando expertos a la CPU, con verificación end-to-end documentada en una batería de 94 prompts. No obstante, es un artefacto muy especializado en una familia de runtimes concreta y no incluye pesos estándar en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base mistralai/NemoChonk-Nano-95B-A7B-Preview), cuantizacion FITQ 2.0 tail-biting convolutional split-trellis |
| Parametros totales | 95B (segun nombre del modelo base: 95B) |
| Parametros activos | 7B (segun nombre del modelo base: A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 a 1,90 bpw (16 codigos: fq0p5–fq6 + plain8), asignacion mixta en 4 niveles; tronco y capas shared a >= 4,0 bpw, lm_head a 6,0 bpw; escalas fp32 por fila rotadas (fitq_srow) con refit Hessiano FP64 y rotaciones Walsh-Hadamard de Sylvester 128x128 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Bundle nativo Basalt (.basalt + cabecera .json), patch CUDA, safetensors de abliteracion (1,01 MiB); no disponible en GGUF en este repositorio (hay una variante SNAP-GGUF separada) |

El tamaño total del repositorio es de 31,1 GB, con el bundle principal `Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-vision.basalt` de 28,98 GiB.

## Arquitectura y entrenamiento

Se trata de una cuantización post-entrenamiento de un modelo MoE de la familia Mistral5/NemoChonk. El esquema FITQ 2.0 combina cuantización trellis de convolución bifurcada con codificación tail-biting, 16 niveles de código y una asignación de precisión mixta guiada por sensibilidad: los expertos se reparten en cuatro niveles según su sensibilidad, mientras que las proyecciones de atención, capas compartidas y `lm_head` se mantienen a >= 4,0 bpw y 6,0 bpw respectivamente. Las escalas por fila se rotan con matrices Walsh-Hadamard de Sylvester 128x128 en proyecciones alineadas a 128 y se refinan mediante un refit Hessiano en FP64 en formato cerrado.

El empaquetado Basalt añade el runtime nativo para CUDA SM120 con offload de expertos a CPU, decodificación especulativa mediante el módulo MTP `s125` (aceptación de profundidad-2 del 54,40 %, equivalente a 2,088 tokens por ronda), visión integrada y un residual rank-3. El paquete también incorpora una base de steering ortogonal para abliteración (`OpenUncensored` pl2pcasub en bloques 8..35) con fidelidad de LoRA rank-3 de peor error medio absoluto 2,10e-06. No se proporcionan datos sobre el corpus de entrenamiento del modelo base (número de tokens, composición, fases de RLHF/DPO); el autor solo documenta la metodología de cuantización y el proceso de verificación.

## Capacidades

- Generación de texto y código Python: la batería de evaluación `coding_10` obtiene 8/10, igualando la baseline EXL3 a 3,16 bpw.
- Function calling y tool use estricto: 16/16 nombres correctos y 14/16 argumentos estrictos válidos en `tool_16`.
- Cumplimiento de formatos y salida JSON: 5/6 en `ifeval_json_6`.
- Finalización limpia y estable: 10/10 en `hermes_eng_10`, con 0 de 94 casos de bucles de 8-gramas ni truncado.
- Modo de razonamiento: la evaluación usa un presupuesto de 64 tokens de pensamiento (etiquetas think).
- Capacidades de visión integradas en el bundle `.basalt` (incluye "vision" en el nombre del fichero).
- Decodificación especulativa MTP (`s125`) de profundidad 2 con 54,40 % de aceptación.
- Capacidad multilingüe: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el tool calling estricto y el cumplimiento de formato JSON sugieren compatibilidad con flujos agénticos.

## Casos de uso

- Inferencia local de un MoE de 95B en una única GPU con offload de expertos a CPU: el bundle Basalt (28,98 GiB) con el parche CUDA SM120 permite servir el modelo en hardware sin los 190 GB de BF16; es el caso principal por el que existe este artefacto.
- Asistentes con tool calling en producción: con 16/16 nombres y 14/16 argumentos estrictos, es adecuado para agentes que llaman APIs concretas y requieren enrutado fiable de funciones.
- Generación de código asistida en entornos con VRAM limitada: la puntuación de 8/10 en coding_10 a 1,90 bpw permite mantener un modelo de 95B en tarjetas consumer para autocompletado o generación de scripts.
- Salida estructurada JSON para pipelines de extracción: el 5/6 en ifeval_json_6 lo hace viable en tareas de extracción de entidades y parseo con restricciones de formato, aceptando la tasa de fallo documentada.
- Evaluación de modelos abliterados: el steering ortogonal `abliteration_edit.safetensors` permite aplicar o revertir el efecto de abliteración en 72 proyecciones (144 tensores BF16, 2,22 MiB) para estudios comparativos de seguridad y utilidad.
- Aplicaciones multimodales ligeras: la inclusión de visión en el bundle permite tareas de descripción y análisis de imagen, aunque la calidad no está cuantificada en la model card.
- Inferencia especulativa con MTP: los 2,088 tokens por ronda con 54,40 % de aceptación hacen que el modelo sea útil en escenarios de latencia sensible donde se quiera reducir pasadas de decodificación.

## Benchmarks y rendimiento

| Metrica | 1,90 bpw FITQ 2.0 | Control 1,94 EXL3 | Referencia |
|---|---|---|---|
| Perplejidad (teacher forcing) | 1,76736 | 1,83986 | 1,54897 (MXFP4/BF16) |
| KL mediana (nats/tok) | 0,025721 | 0,037761 | 0,00017 (delta BF16) |
| KL media (nats/tok) | 0,133071 | 0,165492 | — |
| Aceptacion MTP s125 depth-2 | 54,40 % (2,088 tok/ronda) | — | — |
| Fidelidad LoRA abliteracion rank-3 | worst_mean_abs_err 2,10e-06 | — | gate < 8,0e-4 |
| Paridad numerica del motor (BASALT) | cosine 1,0000000; rel_l2 0,0006175 | — | gates >= 0,9998 y < 0,003 |

Evaluaciones de capacidad (batería de 94 prompts, presupuesto de 64 tokens de pensamiento en Basalt):

| Test | Resultado | Referencia |
|---|---|---|
| Python coding (coding_10) | 8/10 | iguala 3,16 bpw EXL3 |
| Tool / function calling (tool_16) | 16/16 nombres, 14/16 argumentos estrictos | — |
| IFEval / JSON (ifeval_json_6) | 5/6 | — |
| Hermes inglés (hermes_eng_10) | 10/10 | — |
| Bucles o truncados | 0/94 | — |
| 48 preguntas x 3 semillas (muestreador Mistral, retrieval/LoRA off) | 137/144 (95,1 %) | mismo resultado que Spark 3,16 bpw EXL3 |

## Requisitos de hardware

- VRAM estimada para inferencia: 28,98 GiB para el bundle Basalt completo en disco; parte de los expertos se descarga a CPU mediante el offload del runtime, por lo que la VRAM residente real puede ser inferior, aunque no está cuantificada.
- GPU objetivo del paquete: CUDA SM120 (por ejemplo, RTX 50xx o Blackwell workstation) con el parche `basalt_fitq2.patch` aplicado.
- Otras variantes de la familia cubren AMD Radeon/Linux (Strata), NVIDIA Hopper/Blackwell (HyperFlare/b12x, FLARE), AMD Strix Halo gfx1151 (Crucible) y ARMv8.6 Oryon Snapdragon en GGUF (SNAP-GGUF).
- Cabida en GPU consumer: sí, en tarjetas con >= 32 GB (o menos, con más expertos en CPU), sujeto a que el usuario compile el parche CUDA SM120.
- Opciones de despliegue: exclusivamente el runtime Basalt con el parche incluido; no se distribuye en este repositorio soporte para vLLM, llama.cpp, Ollama ni TGI. Existe una variante SNAP-GGUF para ARMv8.6 (USMMLA+USDOT).
- Latencia y throughput: no disponibles; solo se reporta la aceptación especulativa MTP (2,088 tok/ronda) y la evaluación se hizo sobre una única GPU SM120.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Calidad documentada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT | 95B totales, 7B activos | FITQ 2.0 a 1,90 bpw | no disponible | Perplejidad 1,76736; PPL KL mediana 0,0257 | no disponible | Bundle Basalt (28,98 GiB) |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT | 95B totales, 7B activos | FITQ 2.0 a 3,15 bpw | no disponible | Perplejidad no disponible; coding_10 8/10 (baseline) | no disponible | Bundle Basalt |
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw (canonico) | 95B totales, 7B activos | FITQ 2.0 a 1,90 bpw | no disponible | Mismo checkpoint, sin bundle de runtime | no disponible | CUDA/PyTorch |
| Control EXL3 1,94 bpw | 95B totales, 7B activos | EXL3 1,94 bpw | no disponible | Perplejidad 1,83986; KL mediana 0,037761 | no disponible | Mencionado como control |
| Spark 3,16 bpw EXL3 | 95B totales, 7B activos | EXL3 3,16 bpw | no disponible | 137/144 (95,1 %) en 48x3 | no disponible | Mencionado como comparador |

## Limitaciones y advertencias

- Licencia no especificada: no consta la licencia del modelo base ni de este paquete; no se debe usar comercialmente sin confirmar los terminos con el autor y con mistralai.
- Idiomas e contexto no documentados: no hay informacion sobre el rango de contexto ni sobre el soporte multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de resistencia a alucinacion; las metricas disponibles son de fidelidad frente al modelo original, no de veracidad absoluta.
- Requiere aplicar un parche CUDA específico (`basalt_fitq2.patch`, 92,2 KiB) a un compromiso concreto del runtime Basalt (`c8735bdad7a4`); sin esa version exacta y sin SM120 la inferencia no es funcional.
- No hay pesos en safetensors ni GGUF locales: el artefacto principal es un contenedor propietario tipo `.basalt`, lo que limita la portabilidad a ecosistemas estándar.
- Incluye módulo de abliteración (`OpenUncensored` pl2pcasub): el comportamiento puede desviarse enpolitica de contenido y seguridad respecto al modelo base.
- Los benchmarks (`coding_10`, `tool_16`, `ifeval_json_6`, `hermes_eng_10`) proceden de una batería autonoma de 94 prompts con presupuesto de pensamiento de 64 tokens, no de evaluaciones académicas estandarizadas; el subconjunto kittyCart se excluye explicitamente de los criterios de aprobacion.
- La verificación de paridad numerica se hizo en una unica GPU SM120 con offload de expertos a CPU, por lo que el rendimiento en otros entornos no está comprobado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante cantónica 3,15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw
- Variante cantónica 1,90 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw
- Variante Basalt 3,15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT
- Variante Strata 1,90 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-STRATA
- Variante Strata 3,15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA
- Variante FLARE 1,90 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-FLARE
- Variante FLARE 3,15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE
- Variante Crucible 1,90 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE
- Variante Crucible 3,15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE
- Variante Snapdragon GGUF: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF
- Variante BreadChonk Merge (-loaf) 3,15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-loaf
- Ficheros de verificación referenciados: `qualification.json` y `SHA256SUMS` dentro del repositorio
