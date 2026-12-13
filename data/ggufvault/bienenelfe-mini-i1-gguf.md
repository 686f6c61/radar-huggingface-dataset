# ggufvault/Bienenelfe-Mini-i1-GGUF

## Resumen

Bienenelfe-Mini es un modelo de lenguaje de tipo transformer con arquitectura MoE (mezcla de expertos) desarrollado por Aleph-Alpha, con 11.924.513.024 parámetros totales y una ventana de contexto de 262.144 tokens. Está orientado a generación de texto conversacional y soporta tool calling nativo mediante un formato ChatML extendido. Los idiomas cubiertos son alemán e inglés.

La ficha que nos ocupa no es el modelo original, sino una cuantización GGUF publicada por el usuario ggufvault bajo la edición i1-GGUF, construida con llama.cpp y una matriz de importancia (imatrix) sobre el corpus de referencia bartowski_v6. El único archivo disponible es una cuantización IQ4_NL de 7,00 GB, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Su relevancia práctica es doble: por un lado, permite ejecutar un modelo de casi 12.000 millones de parámetros en hardware de consumo con unos 8,5 GB de memoria disponible; por otro, la protección de tensores de salida y embeddings en Q8_0 dentro del perfil sota_protect busca preservar la calidad de las capas más sensibles en una cuantización de 4 bits no lineal (~4,50 bpw).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (transformer MoE, según tags del repositorio) |
| Parámetros totales | 11.924.513.024 (11,92B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | IQ4_NL (i1-GGUF con imatrix, protección Q8_0 en salida/embeddings) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantización); modelo base en safetensors |
| Tamaño del repositorio | 13,8 GB |
| Tamaño del archivo recomendado | 7,00 GB (IQ4_NL) |
| Memoria mínima estimada | ~8,5 GB RAM/VRAM |
| Formato de prompt | ChatML con etiquetas im_start / im_end |
| Librería declarada | transformers (tags), ejecución vía llama.cpp |

## Arquitectura y entrenamiento

La model card de esta cuantización identifica la arquitectura como Bienenelfe1ForCausalLM y etiqueta el modelo como MoE, aunque no detalla el número de expertos, el reparto de parámetros activos ni la estrategia de enrutamiento. Tampoco se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Estos datos corresponden al modelo base Aleph-Alpha/Bienenelfe-Mini, cuya model card no se ha incluido en la información proporcionada.

La innovación técnica documentada en este repositorio es la metodología de cuantización: se emplea una matriz de importancia (imatrix) para agrupar de forma no lineal los pesos en IQ4_NL, con protección específica de los tensores de salida y de embeddings en Q8_0. El perfil se denomina sota_protect y usa el corpus de calibración bartowski_v6. Según el autor, esta cuantización supera a Q4_K_S con un tamaño similar, a costa de un rendimiento ligeramente inferior en inferencia puramente CPU.

## Capacidades

- Generación de texto conversacional multi-turno en alemán e inglés.
- Razonamiento y respuesta a instrucciones en formato ChatML.
- Tool calling y function calling nativo mediante el bloque de herramientas en el system prompt y las etiquetas tool_call en la respuesta.
- Integración con servidores compatibles con la API de OpenAI (llama-server con --jinja).
- Capacidad de contexto largo: hasta 262.144 tokens teóricos, aunque en la práctica limitados por la memoria disponible para la caché KV.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Asistente conversacional local en alemán e inglés: el modelo puede mantener diálogos multi-turno con contexto amplio, adecuado para despliegues en escritorio con Ollama o LM Studio donde la privacidad de los datos es prioritaria.
- Automatización de atención al cliente en entornos con recursos limitados: con 7 GB de pesos y ~8,5 GB de memoria, cabe en estaciones de trabajo modestas y puede gestionar conversaciones con historial largo gracias a su ventana de contexto.
- Agentes con tool calling en pipelines internos: el soporte nativo de function calling permite conectar el modelo a APIs internas, bases de datos o sistemas de tickets mediante llama-server y el flag --jinja.
- Prototipado rápido de aplicaciones RAG: la ventana de 256K tokens permite inyectar grandes volúmenes de documentación recuperada sin truncamientos agresivos, útil en fases de validación.
- Generación de contenido bilingüe de- en: redacción de borradores, resúmenes y traducción asistida entre alemán e inglés en flujos editoriales internos.
- Backend de chat para Open WebUI o interfaces compatibles con OpenAI: al exponer un endpoint /v1, se integra sin cambios en herramientas ya existentes del equipo.
- Inferencia en portátiles con GPU de consumo: la cuantización IQ4_NL permite descargar la totalidad de las capas a una GPU con 8-12 GB de VRAM, habilitando asistentes offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~8,5 GB para el archivo IQ4_NL de 7,00 GB, incluyendo margen para caché KV.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para offload completo (RTX 3060 Ti/4060 Ti 8 GB, RTX 4070/4080, RTX 4090, A100, H100). En GPUs de 8 GB conviene reducir la longitud de contexto para que quepa la caché KV.
- Cabe en GPU de consumo: sí, en modelos con al menos 8 GB de VRAM; con 12 GB o más se puede ampliar el contexto de forma holgada.
- Opciones de despliegue: Ollama (ollama run hf.co/ggufvault/Bienenelfe-Mini-i1-GGUF:IQ4_NL), llama.cpp CLI y llama-server, LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap. El tag vllm aparece en el repositorio, pero no se documenta un flujo de despliegue con vLLM para este GGUF.
- Latencia y throughput: no disponibles. El autor advierte que las cuantizaciones IQ son algo más lentas que las K-quants en inferencia puramente CPU, mientras que en CUDA, ROCm y Metal rinden de forma competitiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización disponible | Licencia | Notas |
|---|---|---|---|---|---|
| Bienenelfe-Mini i1-GGUF (este repo) | 11,92B (MoE) | 262.144 | IQ4_NL 7,00 GB | Apache 2.0 | Solo alemán e inglés; tool calling nativo |
| Aleph-Alpha/Bienenelfe-Mini (base) | 11,92B (MoE) | 262.144 | safetensors / fp8 | Apache 2.0 | Modelo original sin cuantizar |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificables en la información proporcionada |

No se han incluido comparaciones numéricas de rendimiento porque no hay benchmarks publicados en la información disponible.

## Limitaciones y advertencias

- Solo se declaran alemán e inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mecanismos de mitigación específicos.
- Sesgos: no se detalla la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos de género, culturales o políticos.
- La ventana de 256K tokens es teórica; en la práctica la caché KV consume memoria adicional y obliga a reducir el contexto en GPUs de 8-12 GB.
- El repositorio contiene un único archivo de cuantización (IQ4_NL); no hay variantes de mayor o menor precisión para ajustar calidad frente a memoria.
- El autor advierte de un rendimiento inferior en CPU puro respecto a las K-quants; conviene usar aceleración GPU (CUDA, ROCm, Metal) para obtener la mejor relación calidad/velocidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Aleph-Alpha/Bienenelfe-Mini, ya que esta ficha solo cubre la cuantización.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente sin validación comunitaria.
- No se documentan parámetros activos del MoE, lo que impide estimar con precisión el coste computacional real por token.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF
- Archivo IQ4_NL: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF/resolve/main/Bienenelfe-Mini.i1-IQ4_NL.gguf
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantizaciones GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
