# JackAgentLead/Jack-v.3-NemoChonk-95B-A7B-GSQ-IQ3_XXS-GGUF

## Resumen

Jack-v.3-NemoChonk-95B-A7B-GSQ-IQ3_XXS es una cuantización GGUF de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 95.192.439.439 parámetros totales y unos 7.000 millones de parámetros activos (nomenclatura A7B), derivada del modelo base ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO. Está publicado por JackAgentLead (Jonathan Michael Langford, investigador independiente) dentro del proyecto denominado Jack Kernel, y se distribuye en formato llama.cpp con cuantización IQ3_XXS (pesos principales) e IQ4_XS (proyecciones de salida).

El modelo se presenta con orientación *agentic*: soporta tool calling, conversaciones multi-turno, modo de razonamiento (etiquetas think) y capacidades de visión-lenguaje según su pipeline `image-text-to-text`. La propuesta técnica del autor no es mejorar el modelo base, sino recuperar problemas de comportamiento introducidos por la cuantización agresiva a 3 bits: bucles de auto-duda, reescritura completa de ficheros durante el razonamiento y fugas de prosa en las llamadas a herramientas.

Es relevante porque ejemplifica una línea de trabajo incipiente en el ecosistema abierto: calibrar modelos MoE de 95B totales para que quepan en GPU de consumo mediante *offload* de expertos a CPU, mediante ajustes quirúrgicos de filas del `output.weight` y plantillas de chat. La parte "de pesos" queda mayoritariamente heredada del base; el "tune" consiste sobre todo en calibración y plantilla, no en reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (512 expertos), del linaje NemoChonk/Mistral-5, formato Tekken-v7, vocabulario de 262.144 tokens |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (nomenclatura A7B) |
| Longitud de contexto | no disponible oficialmente; las pruebas del autor usan ventanas de 32.768, 128.000 y hasta 120.000 tokens de generación |
| Tipos de cuantizacion | IQ3_XXS para los pesos principales; IQ4_XS para `output.weight`; cuantización con matriz de importancia (*imatrix*) |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`, con `LICENSE.md` en el repo) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE disperso de 512 expertos, con 95B parámetros totales y ~7B activos por token, procedente del linaje NemoChonk / Mistral-5 en formato Tekken-v7 y con un vocabulario de 262.144 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset del modelo base, ni sobre etapas de RLHF o DPO.

El trabajo de JackAgentLead no reentrena los pesos nucleares, sino que aplica "Trace-Driven Anchor Calibration (MoE Edition)": (1) una plantilla `tokenizer.chat_template` de longitud exacta (4.958 bytes, SHA-256 `d042a602da4728e2`) aplicada *in-place* sobre el tokenizador, y (2) amortiguación de escalas de bloque en FP16 sobre 20 de las 262.144 filas (0,0076 %) de `output.weight`, calculada desde el modelo base sin "tocar" (`rest_eq = True`). La hipótesis subyacente distingue tokens de contenido/sintaxis (márgenes amplios en logits, robustos a perturbaciones de cuantización) de tokens de control/bifurcación (<1 % del vocabulario: `Could`, `Should`, `Maybe`, `Perhaps`, `Wait`, `Actually`, `Hmm`, `Alternatively` y delimitadores estructurales), cuyo pequeño desplazamiento de probabilidad se amplifica en rollouts largos y provoca bucles de duda o reescrituras reiteradas.

El autor reporta, frente al base cuantizado con las mismas condiciones de carga (LM Studio, razonamiento `max`): reducción de hasta −48,4 % en tokens de razonamiento en tareas de construcción completa con contexto de 128k, entre −30 % y −54 % en tareas complejas de código y depuración no vistas, y eliminación de fugas de prosa en turnos de herramienta (2 → 0) en pruebas de aislamiento 2×2 con 18 ejecuciones por brazo.

## Capacidades

- Generación de texto conversacional en pipeline `image-text-to-text` (entrada de imagen y texto).
- Modo de razonamiento explícito mediante etiquetas think, con niveles de esfuerzo (`max` / `off` en las pruebas del autor).
- Tool calling / function calling y protocolo de llamadas a herramientas (`[TOOL_CALLS]`), con mitigación específica de narración espuria antes de invocar herramientas.
- Flujos agentic multi-paso, incluido el uso de MCP (Model Context Protocol) mencionado en la model card.
- Generación de código en múltiples lenguas, con edición de ficheros y depuración iterativa.
- Capacidades multilingües: no disponibles (no se declara lista de idiomas).
- *Scratchpad* interno para borradores y razonamiento extenso de larga duración.
- Compatibilidad con el ecosistema llama.cpp / GGUF e *endpoints_compatible* en el Hub.

## Casos de uso

- Agentes de programación local en PC con GPU de 16 GB: el MoE de ~7B activos y cuantización IQ3_XXS permite cargar un 95B con offload de expertos a CPU y ejecutar bucles de edición y depuración de código en contextos de hasta 32k-128k tokens.
- Integración con MCP y herramientas externas: el tune reduce la narración de estado antes de `[TOOL_CALLS]` y evita invocaciones prematuras de `run_tests`, lo que hace más fiable un bucle de herramientas conservador en local.
- Construcción de aplicaciones completas desde cero: el autor reporta 2/2 tareas superadas en una sandbox de gravedad orbital con 128k de contexto y ~96k tokens de razonamiento, útil para generación de proyectos largos con presupuesto de tokens acotado.
- Atención al cliente multi-turno con contexto largo: la ventana de generación observada (>120k tokens) y el perfil conversacional permiten sesiones extensas, aunque el idioma y la licencia deben revisarse antes de desplegar.
- Automatización de depuración y refactorización: con 7/7 superadas en la suite "unseen generalization" descendiendo de ~85,7k a ~61,9k tokens de razonamiento y un −38,5 % de bloques de código en el scratchpad, es adecuado para iterar sobre bases de código medianas sin agotar la ventana.
- Investigación en cuantización y calibración: ideal como artefacto reproducible para estudiar cómo pequeñas perturbaciones en tokens de control afectan a rollouts largos, usando el base como control y el tune como tratamiento.
- Prototipado multimodal ligero: la etiqueta `image-text-to-text` sugiere entrada de imagen junto con texto, aunque las capacidades concretas y su calidad no están detalladas.

## Benchmarks y rendimiento

| Prueba | Jack v.3 IQ3_XXS | Base IQ3_XXS | Delta |
|---|---|---|---|
| Sandbox 128k (semillas 107, 419; max_tokens 120.000) | 2/2 PASS, 96.096 r_tok | 1/2 PASS, 186.061 r_tok | −48,4 % r_tok |
| Generalización 128k + reloj analógico (7 tareas) | 7/7 PASS, 61.897 r_tok, 123 bloques scratchpad | 7/7 PASS, 85.705 r_tok, 200 bloques | −27,8 % r_tok; −38,5 % bloques |
| Progresión multitarea bloqueada (seed 733, 6 tareas, ctx 32.768) | 5/6 PASS, 37.627 r_tok | 4/6 efectivas, 58.750 r_tok | −36,0 % r_tok |
| Aislamiento de herramientas 2×2 (6 semillas, 18 ejecuciones/brazo) | 0 fugas, r_tok reducidos | 2 fugas | −30,5 % vs. solo plantilla; −23,2 % vs. base |

No se reportan MMLU, HumanEval, GSM8K ni otros benchmarks estandarizados en la información disponible. La cifra "Trust Me, Bro: 110 %" citada en la model card es humorística y no equivale a un resultado medido.

## Requisitos de hardware

- Peso del GGUF validado: 34,47 GB (el repo total pesa 40,4 GB), lo que exige ~35 GB de almacenamiento en disco para una sola cuantización.
- VRAM estimada: entre 32 y 40 GB para ejecución completa en GPU; con `llama.cpp` y offload de expertos MoE a CPU puede funcionar en tarjetas de 16 GB de VRAM + ~16-24 GB de RAM según la configuración de `n_gpu_layers` y de expertos.
- GPUs recomendadas: A100 40/80 GB, H100, RTX 6000 Ada, o configuraciones duales tipo RTX 3090/4090 (24 GB × 2). En una sola RTX 4090 (24 GB) requiere offload parcial.
- GPUs consumer: cabe en RTX 3090/4090 con offload CPU, y en 16 GB (ej. RTX 4060 Ti 16 GB, RTX 5060 Ti 16 GB) con offload de expertos sustancial como describe el autor.
- Despliegue: llama.cpp, LM Studio (condiciones usadas en las pruebas), Ollama (si se añade compatibilidad MoE), vLLM y TGI solo con soporte GGUF/MoE validado; no se documenta despliegue en vLLM/TGI en la información disponible.
- Latencia y throughput: no disponibles de forma cuantificada; las pruebas reportan alto uso de tokens de razonamiento (96k-186k por tarea larga), lo que implica tiempos de minutos por trabajo en equipos consumer con offload.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jack-v.3-NemoChonk-95B-A7B-GSQ-IQ3_XXS | 95,19B totales / ~7B activos, MoE 512 expertos | ≥128k en pruebas (no oficial) | Mejor comportamiento agentic que su base cuantizado en tareas específicas del autor; sin benchmarks estandarizados | mistral-5-ecosystem-open-weight-license | GGUF en HF, 1 like, 0 descargas en el momento de la ficha |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO (base) | 95B / ~7B activos | Similar | Punto de referencia; 1/2 PASS en sandbox 128k; mayor gasto de tokens de razonamiento | misma familia | GGUF en HF (repo del autor original) |
| Jack-v.3-Sub-Agent-MTP (trabajo previo del autor) | Modelo denso de 27B con MTP | no disponible | Referencia previa de la metodología Trace-Driven Anchor Calibration | no disponible | mencionado en la documentación del autor |

No se dispone de comparaciones con alternativas de terceros (p. ej. Mixtral, DeepSeek MoE, Qwen MoE) en la información proporcionada; por tanto, no se ofrecen cifras comparativas adicionales.

## Limitaciones y advertencias

- Sesgos: no disponibles; el modelo no documenta evaluación de sesgos ni composición de datos.
- Riesgo de alucinación: propio de cualquier LLM; además el base está cuantizado a 3 bits (IQ3_XXS), lo que puede amplificar derivas probabilísticas que el tune mitiga pero no elimina, según la propia hipótesis del autor.
- Idiomas soportados no declarados: conviene validar el idioma de destino antes de usarlo en producción en español.
- Licencia: `mistral-5-ecosystem-open-weight-license` (etiquetada `other`, con `LICENSE.md` en el repo); las condiciones de uso comercial no se detallan en la información disponible y deben revisarse en el fichero de licencia del repo antes de desplegar.
- Modelo muy reciente (creado el 26-12-2026) con 0 descargas y 1 like: escasa validación por parte de terceros y ausencia de benchmarks independientes.
- El autor declara explícitamente que es un proyecto de investigación en curso y no "el mejor tune", y que su objetivo es restaurar problemas introducidos por la cuantización, no igualar al modelo en precisión completa.
- La etiqueta `image-text-to-text` indica entrada de imagen, pero no se documenta arquitectura de visión ni calidad de la modalidad; espere comportamiento limitado sin validarlo.
- La calibración de tokens de control se hizo con prompts y tareas inglesas (terminología como `Maybe`, `Hmm`, `Alternatively`, `Wait`); puede no generalizar a otros idiomas ni a dominios distintos.
- Despliegue: requiere llama.cpp o LM Studio recientes con soporte MoE; no se garantiza disponibilidad en otros motores (vLLM, TGI) en este momento.
- Consumo elevado de tokens de razonamiento: incluso con el tune, las tareas agentic compuestas requieren decenas de miles de tokens, lo que puede agotar presupuestos de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JackAgentLead/Jack-v.3-NemoChonk-95B-A7B-GSQ-IQ3_XXS-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- GitHub del proyecto Jack Kernel: https://github.com/mlangford75-lgtm/Jack-Kernel
- Licencia en el repo: https://huggingface.co/JackAgentLead/Jack-v.3-NemoChonk-95B-A7B-GSQ-IQ3_XXS-GGUF/blob/main/LICENSE.md
