# ggufvault/Ornith-1.0-9B-GGUF

## Resumen

Ornith-1.0-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Ornith-1.0-9B, desarrollado por ornith-ai y convertido por ggufvault mediante llama.cpp. El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration y cuenta con 8.953.803.264 parametros (aproximadamente 9B), lo que lo situa en la categoria de modelos de rango medio aptos para despliegue local en hardware de consumo.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas K-Quant (Q8_0 y Q6_K) junto con el proyector multimodal mmproj, lo que permite ejecutar un modelo de vision-lenguaje en entornos como Ollama, llama.cpp, LM Studio o Jan sin necesidad de GPU de datacenter. El pipeline image-text-to-text indica que el modelo acepta imagenes y texto como entrada y genera texto como salida.

Al estar publicado bajo licencia MIT, el modelo puede utilizarse en aplicaciones comerciales sin restricciones significativas, lo que lo convierte en una opcion atractiva para prototipado y produccion en entornos con presupuesto limitado de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (los ejemplos usan `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K (y se mencionan Q5_K_M y Q4_K_M en la descripcion del metodo); variantes iQuant en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal disenado para tareas de image-text-to-text. Incluye un proyector multimodal (mmproj) que se distribuye como archivo GGUF independiente (`mmproj-Ornith-1.0-9B-Q8_0.gguf`, 0.62 GB) y que debe cargarse junto con los pesos principales para habilitar las capacidades de vision.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card se centra en los aspectos de cuantizacion y despliegue, no en el proceso de entrenamiento del modelo base. Para obtener esos datos seria necesario consultar la model card del modelo original ornith-ai/Ornith-1.0-9B.

## Capacidades

- Generacion de texto conversacional con formato ChatML (`<|im_start|>` / `<|im_end|>`).
- Comprension de imagenes y texto (image-text-to-text) mediante el proyector mmproj.
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt de sistema.
- Capacidades multimodales de vision integradas en el pipeline.
- Compatibilidad con endpoints OpenAI a traves de llama-server (`--jinja` para tool calling nativo).
- Razonamiento y generacion de codigo (la model card menciona "near-perfect reasoning & coding retention" en Q6_K, aunque sin datos de benchmarks).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- **Asistente local con vision para escritorio**: cargar el modelo con `llama-server --mmproj-auto` y exponer un endpoint OpenAI-compatible en `http://127.0.0.1:8080/v1` para que una aplicacion de escritorio pueda describir capturas de pantalla, analizar imagenes o responder preguntas sobre documentos escaneados sin enviar datos a la nube.
- **Automatizacion de atencion al cliente multimodal**: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta imagenes (capturas de error, fotos de productos) y el modelo responde en texto, usando el formato ChatML y tool calling para invocar APIs internas.
- **Generacion de codigo asistida en IDE local**: integrar el modelo via Ollama o LM Studio con `num_ctx 8192` para autocompletado, explicacion de fragmentos y generacion de tests, aprovechando la retencion de capacidades de codigo en Q6_K.
- **Analisis de imagenes en pipelines de documentacion**: procesar capturas de diagramas, esquemas o graficos y generar descripciones textuales o resumenes estructurados, usando el proyector mmproj junto con los pesos Q6_K.
- **Agentes con tool calling en entornos air-gapped**: desplegar el modelo con `--jinja` en llama-server y conectarlo a herramientas locales (sistemas de archivos, bases de datos) mediante el formato `<tool_call>`, sin dependencia de servicios externos.
- **Prototipado rapido de aplicaciones multimodales**: gracias a la licencia MIT y a la disponibilidad en Ollama (`ollama run hf.co/ggufvault/Ornith-1.0-9B-GGUF:Q6_K`), un equipo puede validar una idea de producto con vision y texto en cuestion de minutos en una RTX 4090 o incluso en una GPU de 12 GB con cuantizaciones menores.
- **Evaluacion comparativa de cuantizaciones**: el repositorio incluye Q8_0 y Q6_K con tamanos y requisitos de VRAM documentados, lo que permite medir el impacto de la cuantizacion en calidad y velocidad antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona de forma cualitativa que Q8_0 es "virtually indistinguishable from BF16" y que Q6_K ofrece "near-perfect reasoning & coding retention", pero no incluye cifras de MMLU, HumanEval, GSM8K ni de ningun otro benchmark.

## Requisitos de hardware

- **VRAM/RAM estimada segun cuantizacion**:
  - Q8_0 (9.53 GB): ~11.6 GB de VRAM/RAM recomendados.
  - Q6_K (7.96 GB): ~9.8 GB de VRAM/RAM recomendados (opcion recomendada por el autor).
  - mmproj (0.62 GB): ~1.2 GB adicionales para habilitar vision.
- **GPU recomendadas**: el modelo cabe en GPU de consumo de gama alta como RTX 4090 (24 GB) con Q8_0 + mmproj sin problemas; en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) es viable con Q6_K y margen ajustado, o con cuantizaciones menores del repositorio i1-GGUF. Para despliegue en servidor, A100 o H100 permiten mayor contexto y concurrencia.
- **Opciones de despliegue**: llama.cpp (`llama-cli`, `llama-server`, `llama serve`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante conexion OpenAI-compatible.
- **Latencia y throughput**: no disponibles en la informacion proporcionada. El autor recomienda `-ngl 99` (offload completo a GPU) y Flash Attention cuando este soportado para maximizar rendimiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo comparte arquitectura (Qwen3_5ForConditionalGeneration) con la familia Qwen3.5, pero no se han facilitado cifras que permitan contrastar parametros, contexto o rendimiento frente a alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.0-9B-GGUF | ~9B | no disponible | MIT | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles en la informacion proporcionada; al ser un modelo derivado de Qwen3.5, hereda los sesgos del modelo base, que no se documentan aqui.
- **Riesgo de alucinacion**: no se han publicado evaluaciones de fidelidad factual; como cualquier LLM de 9B, es propenso a alucinaciones en tareas de conocimiento abierto.
- **Limitaciones de contexto e idioma**: la longitud de contexto no se especifica en la model card; los ejemplos usan 8192 tokens, pero no se confirma cual es el maximo soportado. Los idiomas soportados no estan documentados.
- **Restricciones de licencia**: licencia MIT, permisiva para uso comercial, modificacion y redistribucion, con la obligacion habitual de incluir el aviso de copyright.
- **Caveats para produccion**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una publicacion reciente y sin validacion comunitaria extensa. La cuantizacion Q6_K es la recomendada por el autor, pero no hay benchmarks que respalden la afirmacion de retencion de calidad. Para vision es obligatorio cargar el archivo mmproj junto con los pesos; omitirlo deshabilita las capacidades multimodales. El prompt de sistema debe respetar el formato ChatML para un funcionamiento correcto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ornith-1.0-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Repositorio iQuant (variantes IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Ornith-1.0-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
