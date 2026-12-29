# JackAgentLead/NemoChonk-Diet-95B-A7B-K384-GGUF

## Resumen

NemoChonk Diet (95B-A7B, K384) es una variante podada y rehabilitada del modelo MoE NemoChonk-Nano-95B-A7B-Preview de ISTA-DASLab, publicada por Jonathan Michael Langford (JackAgentLead) dentro de su proyecto de investigacion Jack Kernel. El modelo parte de una arquitectura Mixture-of-Experts con 512 expertos enrutados por capa y reduce esa cifra a 384 mediante una poda guiada por importancia medida con `llama-imatrix` sobre una mezcla de calibracion 80% codigo y 20% etiquetas think y tool calls.

El objetivo no es superar al modelo base en precision completa, sino restaurar el comportamiento de codigo y agentes tras la cuantizacion IQ3_XXS y reducir el peso en disco un 22,3% (de 34,47 GB a 26,80 GiB), lo que permite ejecutar el modelo en configuraciones de 16 GB de VRAM con offload parcial de las capas MoE a CPU. Ademas incluye una plantilla de chat ajustada para suprimir prosa antes de las llamadas a herramientas, enderezamiento de relleno conversacional ("perhaps", "could", "maybe", "hmm") y preservacion de razonamiento multirronda.

Se distribuye como GGUF cuantizado (formato IQ3_XXS segun la nomenclatura del build del autor) listo para llama.cpp y LM Studio, con soporte opcional de vision a traves de un proyecto multimodal mmproj BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) podado: 384 expertos enrutados por capa, heredero del base con 512 expertos |
| Parametros totales | 72.632.847.503 (~72,6 B segun metadatos del Hub; la nomenclatura del modelo indica 95B totales/A7B activos) |
| Parametros activos | ~7 B (designacion A7B) |
| Longitud de contexto | 128.000 tokens (configuracion recomendada en la model card) |
| Tipos de cuantizacion | GGUF IQ3_XXS (cuantizacion del build base); KV cache recomendada q8_0/q4_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp); proyecto multimodal mmproj opcional en BF16 |

## Arquitectura y entrenamiento

El modelo es una variante de un transformer MoE con 512 expertos enrutados por capa (el base NemoChonk Nano de ISTA-DASLab), al que se han eliminado 128 expertos por capa mediante "cold-expert liposuction". La seleccion de expertos se hizo ordenando el estadistico `ffn_down_exps.weight.in_sum2` generado por `llama-imatrix` (build b13728) sobre 64 chunks de una mezcla 80% codigo / 20% think + tool calls, y recortando de forma conjunta los cuatro tensores de rutado (`exp_probs_b.bias`, `ffn_gate_inp.weight`, `ffn_up_exps.weight`, `ffn_down_exps.weight`), actualizando `nemochonk.expert_count` a 384. El autor reporta que se retiene entre el 95,44% y el 99,58% de la "energia enrutada" por capa (capa 3: 95,44%; capa 10: 98,84%; capa 20: 99,05%; capa 30: 99,58%).

Sobre el checkpoint podado se aplican dos ajustes adicionales: una plantilla de chat higienizada (4.958 bytes, SHA-256 a6569b8e826edb51) que fija el esfuerzo de razonamiento a max/off y acota las instrucciones anti-borrador dentro del bloque de pensamiento, y un nudge de escala FP16 (`d`) de 0,97 aplicado solo a 13 de las 262.144 filas correspondientes a familias de relleno ("Perhaps", "Could", "Maybe", "Hmm"), dejando intactos todos los tokens de control, sintaxis y verificacion. No se documentan tokens de entrenamiento originales, composicion del dataset del modelo base ni si hubo RLHF/DPO en este modelo derivado: no disponible.

## Capacidades

- Generacion de texto conversacional con razonamiento extendido activado por defecto (etiquetas think, esfuerzo max).
- Resolucion de tareas de codigo: escritura y edicion de archivos, corregir bugs, parcheo y ejecucion de tests.
- Tool calling y function calling bajo protocolo `[TOOL_CALLS]`, con supresion de texto previo a la llamada.
- Uso agente en multiples turnos con preservacion del razonamiento entre turnos (activable/desactivable).
- Depuracion multirronda con foco explicito en un solo bug mediante system prompt.
- Capacidades de vision-language opcionales a traves del proyecto mmproj BF16 de NemoChonk (pipeline image-text-to-text).
- Contexto largo de 128.000 tokens para tareas de codigo de largo horizonte.
- Multilingue: no disponible.

## Casos de uso

- Depuracion de bugs en produccion: usar el modelo con el system prompt de "single-bug debugger" y una ventana de 128k para mantener el repositorio en contexto; el autor reporta cero fugas de prosa y cero bucles de reintento en ciclos de herramienta.
- Agentes de edicion de codigo en multi-turno: la plantilla obliga a emitir cero texto antes de una llamada a herramienta y a terminar de leer y parchear antes de ejecutar tests, lo que reduce friccion en pipelines de agente.
- Generacion de proyectos autocontenidos de largo horizonte: el benchmark interno del autor (sandbox orbital de fisica en HTML/JS de un solo archivo) paso de 58.602 tokens de razonamiento en 31m15s a 45.870 tokens en 20m45s, un 33,6% mas rapido.
- Asistentes de patching automatizado en CI/CD: al estar en GGUF y ser compatible con llama-server + `--jinja`, puede desplegarse detras de una API local para tareas de lectura-diagnostico-parche sobre un runner con 16 GB de VRAM.
- Razonamiento con imagenes (opcional): cargando el mmproj BF16 se puede usar el modelo para describir diagramas de arquitectura o capturas de error y proponer cambios de codigo, aunque en 16 GB conviene mantenerlo en CPU.
- Investigacion sobre poda de expertos MoE: el modelo sirve como caso de estudio reproducible de poda guiada por imatrix (`in_sum2`) con metricas de retencion de energia por capa, util para disenar recetas similares en otros MoE.
- Prototipado local en estaciones de trabajo modestas: con K8V4 (q8_0 en K, q4_0 en V) y Flash Attention, o con offload MoE a CPU (`--n-cpu-moe`), se ejecuta en GPUs consumer de 16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta mediciones internas comparativas entre el base de 512 expertos y NemoChonk Diet:

| Metrica | Base 512 expertos | Diet 384 expertos | Diferencia |
|---|---|---|---|
| Tamano en disco | 34,47 GB | 26,80 GiB | -22,3% (-7,7 GiB) |
| Velocidad sostenida de decode (16 GB VRAM + CPU MoE offload, 128k ctx) | ~33-36 tok/s | ~40-44 tok/s | +20-25% |
| Tarea de codigo de largo horizonte (sandbox HTML/JS, 128k ctx) | 58.602 tokens en 31m15s | 45.870 tokens en 20m45s | -21,7% tokens, -33,6% tiempo |
| Uso de herramientas multirronda | Fugas de prosa antes de tool calls | 0 fugas, 0 bucles de reintento | Protocolo limpio |
| Suites internas de codigo, parser, pathfinding y herramientas | Baseline | Todas pasan | Sin regresion detectada |

Todas estas cifras proceden de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB permiten ejecutar el modelo con KV cache K8V4 y 128k de contexto usando offload de capas MoE a CPU (`--n-cpu-moe 21` segun la receta del autor). El archivo pesa 26,80 GiB, por lo que una ejecucion completamente en GPU necesita mas de 32 GB.
- GPU recomendadas: tarjetas de 16 GB (RTX 4080/4090, A4000, 4060 Ti 16GB) con offload parcial de MoE; A100 40/80GB y H100 para ejecucion integra en GPU con 128k de contexto.
- Cabe en consumer GPU: si, en GPUs consumer de 16 GB o superiores con offload de expertos a CPU y KV cache cuantizado; en menos de 16 GB el rendimiento se degradara significativamente.
- Opciones de despliegue: llama.cpp / llama-server (recomendado, con `-fa on --jinja`), LM Studio; no se menciona soporte verificado en vLLM, Ollama o TGI.
- Latencia y throughput: ~40-44 tok/s en un equipo de 16 GB VRAM con offload a CPU y 128k de contexto, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Diet 95B-A7B-K384 (este) | ~72,6 B totales / ~7 B activos, 384 expertos | 128k | Baseline interno; +20-25% tok/s y -33,6% tiempo en tarea de codigo frente al base | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (base ISTA-DASLab) | 95B / A7B, 512 expertos | no disponible | Base de referencia: mejor cobertura general, mas lento y 7,7 GiB mayor | no disponible | Hugging Face GGUF |
| Jack-v.3-NemoChonk-95B-A7B-GSQ-IQ3_XXS (build de partida de JML) | 95B / A7B, 512 expertos | no disponible | Similar al base, sin la poda a 384 | no disponible | no disponible |

No hay en la informacion proporcionada benchmarks comparativos frente a otros modelos MoE del mismo tamano (por ejemplo, familias Qwen-MoE o Mixtral), por lo que esa comparativa figura como no disponible.

## Limitaciones y advertencias

- La poda de expertos degrada conocimiento fuera de dominio: el propio autor advierte de menor rendimiento en trivia, historia, conocimiento general y escritura creativa, areas que dependen ahora de los 384 expertos supervivientes.
- No es un sustituto del modelo full precision ni del base de 512 expertos para tareas generalistas.
- Riesgo de alucinacion en tareas de razonamiento abierto no evaluado de forma independiente; el modelo se ha optimizado para codigo y ciclos de herramientas.
- La licencia mistral-5-ecosystem-open-weight-license es "other": hay que revisar el archivo LICENSE.md del repositorio antes de uso comercial; no se detallan restricciones concretas en la informacion disponible.
- Al ser un derivado cuantizado (IQ3_XXS) de un checkpoint experimental (Preview), la reproducibilidad y el soporte son limitados; el autor indica que es un proyecto de investigacion en curso.
- El veredicto de "0 fugas de prosa" y las metricas de velocidad proceden solo de pruebas del autor, no de evaluaciones independientes.
- El soporte de vision depende de un mmproj separado y en 16 GB se recomienda mantenerlo en CPU, con riesgo de cuello de botella en tareas multimodales intensivas.
- Idiomas soportados no documentados: no existen garantias de calidad multilingue fuera del ingles, idioma en el que estan escritas las plantillas y prompts de ejemplo.
- No se registran descargas ni "likes" en el Hub en el momento de redactar esta ficha, lo que dificulta validar su adopcion en comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/JackAgentLead/NemoChonk-Diet-95B-A7B-K384-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Repositorio Jack Kernel: https://github.com/mlangford75-lgtm/Jack-Kernel
