# goodmai/Qwen3.8-27B-QTIP-2.0bpw-MLX

## Resumen

Qwen3.8-27B-QTIP-2.0bpw-MLX es un checkpoint cuantizado de Qwen/Qwen3.5-27B, publicado por el usuario goodmai, orientado a ejecucion en Apple Silicon mediante la libreria MLX. Su rasgo diferencial es el uso de cuantizacion QTIP con trellis (Bitshift Trellis) a 2.0 bits por peso (bpw), combinada con Kronecker RHT y BlockLDLQ, con el objetivo de evitar el colapso tipico de la cuantizacion escalar a 2 bits.

El modelo empaqueta los 27 000 millones de parametros del checkpoint base en 8,48 GB de pesos, lo que lo hace viable en Macs de Apple Silicon con 16 GB de memoria unificada. El repo completo ocupa 8,5 GB y se distribuye en formato safetensors para MLX.

Es relevante porque demuestra que es posible degradar un modelo de 27B a 2 bpw con una perdida de calidad acotada: segun el autor, la perplejidad en WikiText-2 (16k, ventana 4x4096) baja a 5,345 frente a 19,146 de la cuantizacion afin de MLX a 2 bits, y la precision medida en System One (N=300) es de 245/300 (81,7%) sobre un M4 Pro de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen 3.5 (family tag `qwen3_5`), derivada de Qwen/Qwen3.5-27B |
| Parametros totales | 27B (segun el nombre del base model; recuento no verificado en este repo) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QTIP 2.0 bpw (Bitshift Trellis, L=16, V=2, HYB Q=9) con Kronecker RHT y BlockLDLQ; pesos etiquetados como 4-bit en los tags |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El repo no documenta detalles de arquitectura ni de entrenamiento mas alla de lo heredado de Qwen/Qwen3.5-27B: es un transformer de la familia Qwen 3.5, del que no se dispone de datos de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO en la informacion proporcionada.

La innovacion tecnica destacable es la propia cuantizacion: un esquema QTIP (Quantization with Trellis-Informed Pruning/Projection) a 2.0 bits por peso con trellis y desplazamiento de bits (L=16, V=2, HYB Q=9), combinado con una rotacion rapida de Hadamard (Kronecker RHT) y un algoritmo BlockLDLQ. El autor indica que este pipeline se reproduce con el comando `basalt models convert mlx-community/Qwen3.8-27B-GPTQ-4bit --experimental-qtip 2.0 --out ./out`. El checkpoint esta pensado para inferencia sobre MLX en Apple Silicon y para servir mediante Basalt, que expone API compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tags `conversational`).
- Razonamiento y matemáticas: el autor reporta 81,7% de acierto en una prueba interna llamada System One (N=300).
- Perfil de codigo no documentado de forma explicita en el repo, pero heredado del base model Qwen3.5-27B.
- Ejecucion local en Apple Silicon sin Python, via Basalt (Swift 6.4 / MLX) o mediante la libreria MLX.
- Servido como API local compatible con OpenAI y Anthropic, y como servidor MCP (`basalt serve --mcp`).
- Capacidades multilingues: no detalladas en la informacion disponible.
- No se mencionan vision, audio ni tool calling explicito en la ficha del repo; el soporte de herramientas se ofrece a traves de la capa de servidor (MCP).

## Casos de uso

- Despliegue local en Mac de 16 GB: el checkpoint ocupa 8,48 GB de pesos, de modo que cabe en equipos con memoria unificada de 16 GB y permite ejecutar un modelo de 27B sin GPU dedicada.
- Asistente conversacional offline: mediante `basalt serve --model ... --rest` se puede levantar un endpoint compatible con OpenAI en un portatil Apple Silicon, util para desarrollo sin conexion.
- Sustitucion de API OpenAI en herramientas existentes: la compatibilidad con `/v1/*` permite apuntar clientes ya configurados para OpenAI a un servidor local (por ejemplo, para pruebas de integracion o entornos privados).
- Integracion con agentes via MCP: el flag `--mcp` expone herramientas a clientes que hablan MCP, pensado para workflows agenticos de escritorio en macOS.
- Investigacion en cuantizacion extrema: la combinacion QTIP + Kronecker RHT + BlockLDLQ hace del repo una referencia practica para medir perplejidad (WikiText-2 5,345 a 2.0 bpw) frente a cuantizacion afin a 2 bits.
- Prototipado de pipelines de generacion de texto con modelos de gran tamano en memoria limitada: util cuando la VRAM disponible no permite cargar el base model sin cuantizar.
- Servicio de texto confidencial en local: al no salir los datos del equipo, encaja en escenarios de documentos sensibles (envios internos, pruebas de redaccion) sobre estaciones de trabajo Apple.

## Benchmarks y rendimiento

| Metrica | Valor medido (segun autor) |
|---|---|
| Metodo | QTIP 2.0 bpw Bitshift Trellis (L=16, V=2, HYB Q=9) + Kronecker RHT + BlockLDLQ (#409) |
| Huella de pesos | 8,48 GB |
| WikiText-2 16k PPL (4x4096) | 5,345 (frente a 19,146 de MLX afin a 2 bits; -72,1%) |
| System One Accuracy (N=300) | 245/300 (81,7%) |
| Hardware de medicion | Apple M4 Pro 24 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,48 GB solo de pesos, mas overhead de contexto y KV cache; el autor lo posiciona para Macs Apple Silicon de 16 GB.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4), medido en un M4 Pro de 24 GB. No se documenta soporte en GPUs NVIDIA/AMD para este repo MLX.
- GPUs consumer: si, en el sentido de que cabe en un Mac de 16 GB de memoria unificada; no se indica compatibilidad con RTX u otras consumer GPU (no disponible).
- Despliegue: Basalt v0.11.0 y v0.23.0 explicito en la ficha; libreria MLX. Compatibilidad con vLLM, llama.cpp, Ollama, TGI no disponible para este repo.
- Latencia y throughput: no disponibles; el autor no publica tasas de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / peso | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-QTIP-2.0bpw-MLX | 27B (base Qwen3.5-27B) | QTIP 2.0 bpw, 8,48 GB | No disponible | Apache-2.0 | HF, MLX, Basalt |
| mlx-community/Qwen3.8-27B-GPTQ-4bit (citado como origen del convert) | 27B | GPTQ 4 bits | No disponible | Apache-2.0 (segun base) | HF, MLX |
| Cuantizacion afin MLX a 2 bits (referencia del autor) | 27B | 2 bits afin | No disponible | Segun base | MLX |

En calidad medida (WikiText-2 PPL), el QTIP 2.0 bpw obtiene 5,345 frente a 19,146 del afin a 2 bits segun el autor; no hay comparativa con el GPTQ-4bit en la informacion disponible.

## Limitaciones y advertencias

- Es un checkpoint cuantizado a 2.0 bpw: la perdida de precision frente al modelo base Qwen3.5-27B en 16 bits no esta cuantificada mas alla de WikiText-2 y de la prueba interna System One; el uso en tareas sensibles a exactitud (matemáticas, código, agentes) debe validarse.
- Solo soportado oficialmente en Apple Silicon con MLX / Basalt; no hay artefactos GGUF ni pesos para otras plataformas.
- La model card mezcla el nombre Qwen3.8-27B con base Qwen3.5-27B y cita como origen `mlx-community/Qwen3.8-27B-GPTQ-4bit`; conviene verificar el base model exacto antes de producción.
- Repo de 49 descargas y 0 likes: sin comunidad que valide los resultados reportados por el autor.
- No se documenta contexto, idiomas, tool calling nativo ni sesgos; deben heredarse del base model no disponible en esta informacion.
- Licencia Apache-2.0 declarada en este repo, pero la ficha avisa de que "cada repositorio de modelo lleva su propia licencia": revisar la del base model antes de uso comercial.
- Riesgo de alucinacion propio de modelos generativos; sin datos de evaluacion de seguridad ni de tasas de alucinacion disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-QTIP-2.0bpw-MLX
- Base model: https://huggingface.co/Qwen/Qwen3.5-27B
- Repo de Basalt: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Release citada v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Web de Basalt: https://bas-alt.vercel.app
- Agent index (llms.txt): https://bas-alt.vercel.app/llms.txt
- 1-Click launcher: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-QTIP-2.0bpw-MLX&role=chat
- ModelScope de goodmai/Basalt: https://www.modelscope.ai/models/goodmai/Basalt
