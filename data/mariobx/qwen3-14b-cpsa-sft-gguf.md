# mariobx/Qwen3-14B-CPSA-SFT-GGUF

## Resumen

Qwen3-14B-CPSA-SFT-GGUF es la distribucion en formato GGUF del modelo `mariobx/Qwen3-14B-CPSA-SFT`, un ajuste fino supervisado (SFT, etapa 1, LoRA en BF16) sobre `Qwen/Qwen3-14B`. Lo desarrolla el usuario independiente mariobx y esta especializado en una tarea muy concreta: sintetizar especificaciones formales de protocolos criptograficos en el formato MITRE CPSA 4.4.8/4.4.9 (ficheros `.scm`). El modelo base Qwen3-14B aporta la arquitectura transformer densa de 14.768.307.200 parametros y una ventana de contexto nativa de 32.768 tokens.

La relevancia de esta publicacion es de nicho: no compite como modelo generalista, sino que empaqueta los pesos cuantizados en Q4_K_M (8,4 GB) junto con un `Modelfile` preconfigurado para que la especializacion en metodos formales sea desplegable con un solo comando en Ollama, LM Studio o `llama.cpp`. El repositorio GGUF ocupa 9,0 GB e incluye unicamente la cuantizacion Q4_K_M, pensada para ejecucion local en hardware de consumo.

Conviene subrayar que se trata de un modelo orientado a un dominio tecnico estrecho (verificacion formal de protocolos de seguridad) y con soporte declarado solo en ingles. Su utilidad fuera de ese dominio es limitada, y los pesos completos en BF16 (28 GB), el adaptador LoRA (491 MB) y los resultados de benchmark se alojan en el repositorio del modelo base, no en este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el `Modelfile` como `num_ctx 32768`) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Ingles (declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen3-14b-cpsa-sft-Q4_K_M.gguf`, 8,4 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-14B. Sobre esa base se aplico un ajuste fino supervisado de etapa 1 mediante LoRA en BF16, cuyo resultado es `mariobx/Qwen3-14B-CPSA-SFT`. La especializacion se orienta a generar especificaciones formales de protocolos en el formato MITRE CPSA, es decir, ficheros `.scm` que describen el comportamiento de protocolos criptograficos de forma verificable.

El dataset de entrenamiento es `mariobx/rfc-cpsa-formal-verification`, construido por el pipeline RFC-LLM. Las especificaciones de entrada proceden de estandares publicos reales (IETF RFCs y Drafts, 3GPP, ITU-T, Noise), mientras que el pipeline emplea modelos docentes de IA (`kimi-k3.1-pro`, `mistral-large-4-0`, `deepseek-v4-pro`) para sintetizar las trazas de razonamiento y los candidatos de fichero `.scm`. Esos candidatos se validan formalmente contra las herramientas MITRE `cpsa4` y `cpsa4roletran`. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO posteriores al SFT.

## Capacidades

- Generacion de texto especializada en la sintesis de especificaciones formales de protocolos criptograficos en formato MITRE CPSA 4.4.8/4.4.9 (ficheros `.scm`).
- Razonamiento tecnico sobre estandares de seguridad (IETF RFCs, 3GPP, ITU-T, Noise) y traduccion de su descripcion natural a artefactos formales verificables.
- Generacion de trazas de razonamiento orientadas a la verificacion formal, derivadas del pipeline de datos de entrenamiento.
- Conversacion multi-turno (etiqueta `conversational` en el repositorio), con contexto de hasta 32.768 tokens.
- Compatibilidad con tool calling y function calling heredada de la base Qwen3, aunque no se documenta explicitamente en esta model card.
- Capacidades multilingues limitadas al ingles segun la declaracion del autor.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Generacion de especificaciones CPSA a partir de RFCs: dado el texto de un estandar IETF, el modelo produce un borrador de fichero `.scm` que despues se valida con `cpsa4`, reduciendo el trabajo manual de transcripcion formal.
- Auditoria de protocolos criptograficos: el modelo ayuda a contrastar la descripcion informal de un protocolo (por ejemplo, variantes de Noise o handshakes TLS) con su modelo formal, senalando posibles discrepancias antes de la verificacion automatica.
- Formacion e investigacion en metodos formales: sirve como asistente para quien aprende el formato MITRE CPSA, ya que genera ejemplos estructurados y razonamiento paso a paso sobre como modelar mensajes, roles y transformaciones criptograficas.
- Prototipado de pipelines de verificacion: integrado en un flujo que encadene generacion del `.scm`, ejecucion de `cpsa4` y realimentacion de errores, el modelo puede iterar sobre correcciones de sintaxis y semantica del formalismo.
- Documentacion tecnica de seguridad: traduccion de especificaciones de 3GPP o ITU-T a un formato formal que sirva como anexo verificable en informes de evaluacion de protocolos.
- Despliegue local en estaciones de trabajo de seguridad: gracias a la cuantizacion Q4_K_M (8,4 GB) y al `Modelfile` incluido, se puede ejecutar en Ollama sin conexion, algo relevante cuando se trabaja con material de estandares bajo confidencialidad.
- Experimentacion con modelos especializados: util como referencia para comparar el efecto de un SFT de dominio frente al Qwen3-14B original en tareas de formalizacion.

## Benchmarks y rendimiento

La model card indica que los resultados de benchmark sobre MITRE CPSA 4.4.8 se alojan en el repositorio del modelo base (`mariobx/Qwen3-14B-CPSA-SFT`), no en este repositorio GGUF. En la informacion disponible no se incluyen cifras concretas.

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado es orientativo de inferencia: aproximadamente 25-28 tok/s en hardware Strix Halo con la cuantizacion Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 9-10 GB con Q4_K_M (fichero de 8,4 GB mas overhead de contexto); con contexto completo de 32K la demanda de memoria KV cache aumenta de forma apreciable.
- GPU recomendadas: tarjetas con 12 GB o mas de VRAM para Q4_K_M con contexto moderado; RTX 4090 (24 GB), RTX 3090, A100 y H100 permiten contexto completo y mayor throughput.
- Cabe en GPU de consumo: si, en modelos con 12-16 GB de VRAM (RTX 4070 Ti Super, RTX 4080, RTX 4090) usando Q4_K_M; en GPUs de 8 GB requeriria reducir contexto o usar cuantizaciones mas agresivas no publicadas en este repo.
- Opciones de despliegue: Ollama (via `ollama run hf.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF:Q4_K_M` o `Modelfile` incluido), LM Studio, `llama.cpp`. Para vLLM o TGI seria necesario convertir el GGUF o usar los safetensors BF16 del repositorio base.
- Latencia y throughput estimados: aproximadamente 25-28 tok/s en Strix Halo segun el autor; no se aportan datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-14B-CPSA-SFT-GGUF (este) | 14,77 B | 32.768 | CPSA / metodos formales | Apache 2.0 | GGUF Q4_K_M |
| Qwen/Qwen3-14B | 14,77 B | 32.768 (nativo, extensible) | Generalista | Apache 2.0 | safetensors, GGUF |
| mariobx/Qwen3-14B-CPSA-SFT | 14,77 B | 32.768 | CPSA / metodos formales | Apache 2.0 | safetensors BF16 + LoRA |

La comparacion con alternativas especializadas en metodos formales o seguridad criptografica no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: fuera de la generacion de especificaciones MITRE CPSA y del razonamiento sobre protocolos criptograficos, su calidad puede degradarse respecto al Qwen3-14B original.
- Riesgo de alucinacion en la sintesis de `.scm`: los candidatos generados deben validarse siempre con `cpsa4`/`cpsa4roletran`; el pipeline de entrenamiento ya asume esa verificacion formal como paso obligatorio.
- Sesgos heredados: al derivar de Qwen3-14B y de un dataset construido con modelos docentes de IA, puede arrastrar sesgos de esos modelos y errores de las trazas sinteticas.
- Idioma: soporte declarado solo en ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Ventana de contexto: 32.768 tokens configurados; especificaciones muy extensas pueden requerir troceado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la correccion formal de las salidas; la responsabilidad de validacion recae en el usuario.
- Procedencia de datos: el dataset combina estandares publicos con datos sintetizados por IA, lo que introduce riesgo de errores no verificados en las trazas de razonamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT-GGUF
- Modelo base (SFT, safetensors BF16): https://huggingface.co/mariobx/Qwen3-14B-CPSA-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/mariobx/rfc-cpsa-formal-verification
- Modelo original Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo o demos adicionales.
