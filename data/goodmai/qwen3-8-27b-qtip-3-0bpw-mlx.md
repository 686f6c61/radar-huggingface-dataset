# goodmai/Qwen3.8-27B-QTIP-3.0bpw-MLX

## Resumen

Qwen3.8-27B-QTIP-3.0bpw-MLX es una cuantizacion experimental de tipo QTIP (trellis quantization a 3,0 bits por peso) del modelo Qwen/Qwen3.5-27B, publicada por el usuario goodmai en formato MLX para Apple Silicon. El checkpoint cuantiza 400 proyecciones lineales mediante dos tecnicas combinadas: Kronecker RHT bilateral y retroalimentacion hessiana BlockLDLQ. Su objetivo es reducir el peso en memoria del modelo de 27.000 millones de parametros a un tamano de 11,52 GB, permitiendo ejecutarlo en un Mac con 24 GB de memoria unificada (probado en un Apple M4 Pro).

Es relevante porque demuestra que una cuantizacion de 3,0 bpw con trellis codificado mantiene una calidad muy cercana a una cuantizacion de 4 bits, con una perplejidad de WikiText-2 de 4,328 frente a 4,130 de GPTQ 4-bit y 4,702 de MLX affine 3-bit, mientras ocupa aproximadamente un 25 % menos de espacio que 4-bit. Todo ello dentro del ecosistema MLX y con soporte del runtime Basalt, que expone endpoints locales compatibles con OpenAI, Anthropic y MCP.

La ficha se centra en el artefacto cuantizado, no en el modelo original Qwen3.5-27B, cuyos detalles de arquitectura, entrenamiento y datos de contextos no se documentan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5), cuantizacion QTIP trellis 3,0 bpw en formato MLX |
| Parametros totales | 27B segun el nombre y el modelo base Qwen/Qwen3.5-27B (no verificado en la informacion) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QTIP 3,0 bpw Bitshift Trellis (L=16, V=2, HYB Q=9) con Kronecker RHT bilateral y BlockLDLQ Hessian feedback; 400 proyecciones lineales cuantizadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (biblioteca mlx) |

## Arquitectura y entrenamiento

El artefacto parte del modelo base Qwen/Qwen3.5-27B y aplica una cuantizacion post-entrenamiento QTIP (Quantization with Trellis In Perturbed space) a 3,0 bits por peso. La cuantizacion utiliza trellis de Bitshift con parametros L=16, V=2 y HYB Q=9, complementado con una transformacion Kronecker RHT (Random Hadamard Transform) en dos lados y retroalimentacion hessiana BlockLDLQ sobre 400 proyecciones lineales. El script de conversion empleado por el autor es `basalt models convert mlx-community/Qwen3.8-27B-GPTQ-4bit --experimental-qtip 3.0 --out ./out`, lo que indica que el punto de partida del proceso fue un checkpoint GPTQ 4-bit.

No se documenta en la informacion disponible la arquitectura detallada del modelo base (atencion, numero de capas, tipo de normalizacion, uso de MoE o modelos hibriles), los datos de entrenamiento (tokens, composicion del corpus, metodos de alineacion como RLHF o DPO) ni si el checkpoint conserva todas las capacidades del modelo original. La innovacion tecnica verificable es la combinacion QTIP trellis + Kronecker RHT bilateral + BlockLDLQ aplicada con MLX sobre Apple Silicon.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Capacidades de "System One" (razonamiento de un paso) segun la evaluacion del autor: 295/300 respuestas correctas (98,3 %).
- Compatibilidad con el runtime Basalt, que expone endpoints compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y soporte MCP mediante `basalt serve --mcp`.
- Ejecucion local en Apple Silicon sin dependencia de Python mediante Basalt (macOS 27+, Swift 6.4, MLX).
- No se documentan capacidades de vision, audio, tool calling, agentes, matematicas o multilingues en la informacion disponible; deben considerarse "no verificadas" heredadas del modelo base.

## Casos de uso

- Inferencia local en portatiles Apple Silicon: el checkpoint ocupa 11,52 GB de pesos, lo que permite ejecutar un modelo de 27B en un Mac con 24 GB de memoria unificada (medido en M4 Pro), sin GPU dedicada.
- Asistente local de chat y productividad personal: con `basalt serve --model ... --rest` se levanta un servidor local compatible con OpenAI que integra clientes existentes (ChatGPT-style, editores, clientes MCP) sin enviar datos a la nube.
- Integracion en flujos de desarrollo con Apple Silicon: el modelo puede servir como backend local para herramientas de generacion de texto y autocompletado en entornos Swift/MLX, al no requerir Python en el despliegue.
- Experimentacion en investigacion sobre cuantizacion: el checkpoint y el comando de reproduccion permiten comparar QTIP 3,0 bpw frente a GPTQ 4-bit y MLX affine 3-bit en perplejidad y tareas System One.
- Servidor de desarrollo con APIs compatibles: al exponer endpoints OpenAI y Anthropic, sirve para testear aplicaciones basadas en chat y completions antes de pasar a un proveedor en la nube o a un servidor Linux.
- Uso en prototipos MCP: `basalt serve --mcp` habilita la conexion a herramientas externas mediante Model Context Protocol, util para entornos locales de agentes o asistentes conectados a servicios del Mac.
- Evaluacion comparativa de la calidad de cuantizacion: la metrica de perplejidad (WikiText-2 16k, ventana 4x4096) y la precision System One (N=300) permiten validar el impacto de la cuantizacion QTIP frente a alternativas mas convencionales.

## Benchmarks y rendimiento

Datos publicados por el autor (medidos en Apple M4 Pro 24 GB):

| Metrica | Qwen3.8-27B-QTIP-3.0bpw-MLX | GPTQ 4-bit | MLX affine 3-bit |
|---|---|---|---|
| Perplejidad WikiText-2 16k (4x4096) | 4,328 | 4,130 | 4,702 |
| Precision System One (N=300) | 295/300 (98,3 %) | No disponible | No disponible |
| Huella de pesos | 11,52 GB | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 11,52 GB de pesos segun el autor; medido en Apple M4 Pro con 24 GB de memoria unificada, por lo que se recomienda al menos 16-24 GB de memoria unificada en Apple Silicon para inferencia con margen para contexto y cache KV.
- GPU compatibles: solo Apple Silicon (M1/M2/M3/M4, ventaja decisiva en M4 Pro segun la medicion del autor). No apto directamente para GPUs NVIDIA con el formato MLX.
- Cabida en GPU de consumo: cabe en Macs con chip M-series y memoria unificada de 16 GB o superior; en GPU dedicadas de consumo no es utilizable sin reconvertir a otro formato.
- Opciones de despliegue: runtime Basalt (Swift 6.4 / MLX, sin Python), biblioteca MLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Repositorio: 11,5 GB en Hugging Face, 44 descargas en el momento de la consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Perplejidad WikiText-2 16k | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen3.8-27B-QTIP-3.0bpw-MLX | 27B (segun nombre) | QTIP 3,0 bpw trellis | 4,328 | Apache 2.0 | MLX / Basalt |
| Qwen3.8-27B-GPTQ-4bit (mlx-community) | 27B (segun nombre) | GPTQ 4-bit | 4,130 | No disponible en la ficha | MLX |
| Qwen3.8-27B MLX affine 3-bit | 27B (segun nombre) | MLX affine 3-bit | 4,702 | No disponible en la ficha | MLX |

No se dispone de datos de otros modelos comparables (por ejemplo, versiones oficiales de Qwen3.5-27B sin cuantizar) en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion experimental: la etiqueta y el proceso de conversion indican que QTIP 3,0 bpw es una tecnica experimental, con mayor riesgo de degradacion en tareas sensibles si se compara con 4-bit (perplejidad 4,328 frente a 4,130 de GPTQ 4-bit).
- Modelo base no documentado en la ficha: no se especifican contexto, idiomas, capacidades de herramientas (tool calling), agentes o multimodalidad; cualquier funcionalidad del modelo base no esta verificada.
- Compatibilidad limitada: solo Apple Silicon / MLX; no se indica soporte en vLLM, llama.cpp, Ollama ni GPU NVIDIA.
- Uso comercial: la licencia Apache 2.0 aplica al checkpoint, pero el autor advierte que cada repositorio de modelo lleva su propia licencia de pesos; comprobar terminos del modelo base Qwen3.5-27B antes de uso comercial.
- Sesgos y alucinacion: no hay informacion disponible sobre sesgos del modelo base ni sobre tasas de alucinacion; la cuantizacion QTIP puede aumentar errores en tareas fuera de distribucion.
- Comportamiento en contexto largo: la medicion de perplejidad usa ventana 4x4096, pero no hay datos sobre ventanas mayores.
- Descargas muy bajas (44) y 0 likes: la validacion comunitaria es escasa; tratar el checkpoint como no verificado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-QTIP-3.0bpw-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio Basalt (GitHub, v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Release Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Website de Basalt: https://bas-alt.vercel.app
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- Lanzador 1-click: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-QTIP-3.0bpw-MLX&role=chat
- Indice ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
