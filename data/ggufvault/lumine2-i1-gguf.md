# ggufvault/Lumine2-i1-GGUF

## Resumen

Lumine2-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo LumineResearch/Lumine2, generado por el usuario ggufvault con llama.cpp y cuantizacion ponderada mediante matriz de importancia (imatrix). El modelo base tiene 9.197.093.888 parametros segun los metadatos del Hub (la model card indica 9,65B) y deriva, segun el propio autor, de Qwen/Qwen3.5-9B. Esta disenado como agente generalista y agente de videojuegos, con capacidad de control de teclado y raton en tiempo real, ademas de generacion de texto conversacional y tool calling.

La relevancia practica de este repositorio es que permite ejecutar un modelo de casi 10.000 millones de parametros en hardware local mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI, en formatos IQ4_NL, IQ4_XS e IQ3_M, con el archivo de calibracion `imatrix.dat` incluido. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

El repositorio ocupa 27,2 GB e incluye una plantilla de chat ChatML compatible con razonamiento, con etiquetas think, y con soporte de bloque `tools` para llamadas a funciones. Los datos de benchmarks publicados en la informacion disponible son inexistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B segun el autor); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (metadatos del Hub); 9,65B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (version i1-GGUF con imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio ggufvault/Lumine2-GGUF |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos originales del modelo base no se especifican en la informacion disponible) |

## Arquitectura y entrenamiento

El modelo base se presenta, segun la model card, como derivado de Qwen/Qwen3.5-9B. La arquitectura interna concreta no se detalla en la informacion proporcionada: no se especifica si emplea atencion lineal, decodificacion especulativa ni la composicion exacta de capas. La plantilla Jinja2 incluida en el GGUF contempla marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), lo que sugiere soporte multimodal en el modelo base, aunque los tipos de entrada y la resolucion no estan documentados.

Respecto al proceso de cuantizacion de este repositorio, ggufvault aplica cuantizacion ponderada por matriz de importancia (imatrix) con proteccion de tensores (`sota_protect`). El corpus de calibracion es `bartowski_v6`, descrito como mezcla hibrida de chat, tool calling, codigo y cadena de pensamiento, compuesto a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion son 40 chunks de 512 tokens, aproximadamente 20.480 tokens. No se indica si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Tool calling y function calling mediante el bloque `<tools>` y las etiquetas `<tool_call>` de la plantilla ChatML.
- Plantilla de chat compatible con modo razonamiento (etiquetas think), aunque la propia plantilla indica que no se anade prefijo de pensamiento implicito.
- Capacidades de agente generalista y de agente de videojuegos, con control de teclado y raton en tiempo real segun las etiquetas del repositorio.
- Soporte multimodal en el modelo base (marcadores de imagen y video en la plantilla), sin especificacion de modalidades ni resoluciones.
- Conversaciones multi-turno con formato ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Compatibilidad con endpoints y despliegues en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Agente de videojuegos local: el modelo esta etiquetado como game-agent con control de teclado y raton, por lo que puede integrarse en un bucle de percepcion-accion en tiempo real sobre emuladores o juegos con captura de pantalla, sin depender de API externas.
- Asistente en local para desarrolladores: mediante Ollama o LM Studio se despliega un modelo de ~9B en cuantizacion IQ4 para autocompletado, explicacion de codigo y respuesta a preguntas tecnicas en ingles y chino, con latencia controlada en GPU de consumo.
- Automatizacion de escritorio basada en tool calling: la plantilla tools permite exponer funciones del sistema (abrir aplicaciones, ejecutar comandos, leer archivos) y que el modelo emita llamadas estructuradas en JSON.
- Chatbot multilingue ingles-chino: para soporte de usuarios en ambos idiomas con un unico modelo cuantizado y bajo coste de inferencia.
- Prototipado de agentes multi-paso: el modo razonamiento con etiquetas think permite generar cadenas de pensamiento antes de la respuesta, util en tareas de planificacion y resolucion de problemas matematicos calibrados con GSM8K.
- Evaluacion comparativa de cuantizaciones: al incluir `imatrix.dat` y los parametros de calibracion, es util para investigar el impacto de IQ4_NL, IQ4_XS e IQ3_M frente a las cuantizaciones K estandar del repositorio hermano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el proposito del corpus de calibracion (chat, tool calling, CoT y codigo) pero no reporta puntuaciones en MMLU, HumanEval, GSM8K ni en conjuntos de agentes de videojuegos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 9,2B parametros, una cuantizacion de 4 bits ronda los 5-6 GB de pesos mas overhead de contexto; IQ3_M se situaria por debajo de los 5 GB. La cuantizacion IQ4_NL o IQ4_XS es la opcion razonable para GPU con 8-12 GB.
- GPU recomendadas: no indicadas por el autor. Por tamano, encaja en RTX 3060 12 GB, RTX 4070, RTX 4090, A10G, L4 y A100, aunque el rendimiento minimo compatible con agentes en tiempo real no esta documentado.
- Consumer GPU: si cabe en tarjetas de consumo de 8 GB o mas con cuantizaciones IQ4, y en 6 GB con IQ3_M, siempre que el contexto sea moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, con plantilla Jinja2 (`--jinja`) y soporte de endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Lumine2-i1-GGUF | 9,2B (9,65B segun model card) | no disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantizacion imatrix optimizada para llama.cpp/Ollama |
| ggufvault/Lumine2-GGUF | mismos | no disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K estandar del mismo modelo |
| LumineResearch/Lumine2 | ~9,2B | no disponible | Apache 2.0 | no disponible | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Linea ascendente citada por el autor |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en ingles y chino, el comportamiento en otros idiomas (incluido el castellano) no esta garantizado.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni de tasas de alucinacion; en tareas de codigo y tool calling conviene validar las salidas.
- Cobertura idiomatica: solo en y zh; el rendimiento en espanol puede ser sensiblemente inferior.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar despliegues con ventanas largas o conversaciones extensas.
- Cuantizacion: las cuantizaciones de 3 y 4 bits con imatrix reducen precision frente al modelo original; los efectos sobre tool calling y control de teclado/raton no se han medido.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero hereda las condiciones del modelo base y de los datos de calibracion (no verificables en esta informacion).
- Produccion: el autor no publica benchmarks, limites de contexto ni pruebas de robustez; antes de usar en produccion conviene ejecutar evaluaciones propias.

## Enlaces

- [Hugging Face: ggufvault/Lumine2-i1-GGUF](https://huggingface.co/ggufvault/Lumine2-i1-GGUF)
- [Modelo base: LumineResearch/Lumine2](https://huggingface.co/LumineResearch/Lumine2)
- [Linea ascendente: Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [Repositorio hermano: ggufvault/Lumine2-GGUF](https://huggingface.co/ggufvault/Lumine2-GGUF)
- [Perfil del cuantizador: ggufvault](https://huggingface.co/ggufvault)
- [Archivo de calibracion imatrix.dat](https://huggingface.co/ggufvault/Lumine2-i1-GGUF/resolve/main/imatrix.dat)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- Dataset: LumineResearch/Lumine2-data (referenciado en la model card; URL no proporcionada)
