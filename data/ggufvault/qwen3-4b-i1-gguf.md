# ggufvault/Qwen3-4B-i1-GGUF

## Resumen

Qwen3-4B-i1-GGUF es una cuantizacion en formato GGUF del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje causal de 4.022 millones de parametros (aproximadamente 4,02B) orientado a generacion de texto y conversacion, con una ventana de contexto maxima de 40.960 tokens. La version aqui descrita emplea cuantizacion no lineal de tipo IQ4_XS generada con llama.cpp y protegida con tensores de salida y embedding en Q8_0, lo que permite ejecutar el modelo en hardware de consumo con una perdida de calidad reducida respecto a cuantizaciones mas agresivas.

El modelo base, Qwen3-4B, forma parte de la familia Qwen3 y esta disenado para tareas de razonamiento, generacion de codigo, matematicas y conversacion multi-turno, con soporte de modo de razonamiento (etiquetas think) y de llamada a funciones mediante plantilla ChatML. La relevancia de esta ficha radica en que ofrece una version lista para desplegar en entornos locales (Ollama, llama.cpp, LM Studio, Jan, Open WebUI) sin necesidad de GPU de datacenter, manteniendo el contexto largo de 40K tokens y el soporte de tool calling del modelo original.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en productos propietarios. El repositorio ocupa 2,4 GB e incluye los archivos GGUF cuantizados, con la plantilla de chat Jinja2 embebida en el tokenizer del GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (cuantizacion no lineal con proteccion Q8_0 en tensores de salida y embedding) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en safetensors en el modelo base Qwen/Qwen3-4B) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only de 4,02B parametros. La cuantizacion IQ4_XS se genero con llama.cpp usando el corpus de calibracion bartowski_v6, una mezcla hibrida de chat multi-turno, llamada a funciones, codigo y razonamiento encadenado (CoT). La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El perfil de cuantizacion es tensor-protected (kaggle_27b_q8), lo que implica que ciertos tensores sensibles (salida y embedding) se mantienen en Q8_0 para preservar la calidad.

La plantilla de chat es ChatML (Qwen / Thinking-Ready), copiada de Qwen/Qwen3-4B, con 4.168 caracteres y compatible con el flag --jinja de llama.cpp. Los tokens de parada/EOS son `<|im_end|>` y `<|im_start|>`. La plantilla soporta modo de razonamiento mediante etiquetas think y llamada a funciones mediante bloques `<tool_call>` con argumentos en JSON. Los valores por defecto de muestreo del generation_config.json son temperature=0.6, top_p=0.95 y top_k=20. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO en esta ficha.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 40.960 tokens.
- Razonamiento en modo thinking (etiquetas think) para problemas complejos.
- Generacion de codigo y matemeticas, segun el corpus de calibracion y las capacidades del modelo base Qwen3-4B.
- Soporte de tool calling / function calling mediante plantilla ChatML con bloques `<tool_call>` y argumentos JSON.
- Soporte de agentes y razonamiento multi-paso (multi-step tool use) segun la plantilla Jinja2 embebida.
- Capacidades multilingues: no disponible (los idiomas no estan listados en la informacion proporcionada).
- Compatibilidad con endpoints compatibles (tag endpoints_compatible) y con el pipeline text-generation de transformers.
- Capacidad de ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 40.960 tokens, lo que permite mantener el historial completo de una sesion de soporte sin truncar. Su plantilla ChatML con soporte de system prompt facilita la insercion de politicas de negocio.
- Generacion de codigo en produccion: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar fragmentos de codigo, invocando herramientas externas (linters, tests) mediante bloques `<tool_call>`.
- Asistentes de razonamiento local: el modo thinking permite resolver problemas matematicos o logicos en entornos sin conexion, ejecutando el modelo en una GPU de consumo con cuantizacion IQ4_XS.
- Agentes autonomos con multi-step reasoning: la plantilla Jinja2 embebida gestiona cadenas de llamadas a herramientas con respuestas `<tool_response>`, adecuada para agentes que consultan APIs o bases de datos.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ser un GGUF de 2,4 GB, puede ejecutarse en CPU con llama.cpp u Ollama, sirviendo como asistente de documentacion o resumen de textos largos.
- Prototipado rapido de aplicaciones conversacionales: la compatibilidad con LM Studio, Jan y Open WebUI permite integrar el modelo en interfaces de chat sin escribir codigo de servidor.
- Analisis de documentos extensos: la ventana de 40.960 tokens permite procesar informes, contratos o articulos largos en una sola pasada para extraccion de informacion o resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo IQ4_XS ocupa aproximadamente 2,4 GB en disco; en inferencia se requiere ademas memoria para el contexto KV. Con 40.960 tokens de contexto, la VRAM necesaria depende del batch y de la implementacion, pero se estima en torno a 4-6 GB para contexto completo y menos de 3 GB con contexto reducido.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para contexto largo (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100). Para contexto corto, GPUs de 4 GB pueden ser suficientes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con GGUF. El tag endpoints_compatible indica compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-i1-GGUF (este) | 4,02B | 40.960 | Apache 2.0 | GGUF (IQ4_XS) | Hugging Face (ggufvault) |
| Qwen/Qwen3-4B | 4,02B | 40.960 | Apache 2.0 | safetensors | Hugging Face (Qwen) |
| ggufvault/Qwen3-4B-GGUF | 4,02B | 40.960 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face (ggufvault) |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada. La diferencia principal entre esta version y la Qwen3-4B-GGUF del mismo autor es el metodo de cuantizacion: IQ4_XS con proteccion Q8_0 en tensores de salida y embedding, frente a los K-quants estaticos estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion proporcionada; al ser una cuantizacion del modelo base Qwen3-4B, hereda los sesgos de este.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de 4B parametros; la cuantizacion IQ4_XS puede incrementar ligeramente la perdida de precision en tareas de razonamiento frente a pesos en fp16.
- Limitaciones de contexto o idioma: el contexto maximo es de 40.960 tokens; los idiomas soportados no estan listados en la informacion proporcionada, por lo que no se puede confirmar el rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y distribucion, con obligacion de incluir el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: la cuantizacion IQ4_XS es una cuantizacion con perdida; para tareas de alta precision (por ejemplo, generacion de codigo critico o matematicas complejas) conviene validar frente a la version safetensors del modelo base. El repositorio tiene 390 descargas y 0 likes, lo que indica una validacion comunitaria limitada. La fecha de creacion es 2026-12-21 y la de actualizacion 2026-12-21, por lo que el modelo es reciente y puede carecer de pruebas extensas en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Linea upstream (base): https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante K-quants del mismo autor: https://huggingface.co/ggufvault/Qwen3-4B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
