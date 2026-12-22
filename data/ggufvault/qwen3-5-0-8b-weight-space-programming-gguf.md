# ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF

## Resumen

Qwen3.5-0.8B-weight-space-programming-GGUF es la version cuantizada en formato GGUF del modelo RikiyaT/Qwen3.5-0.8B-weight-space-programming, un derivado ajustado del Qwen/Qwen3.5-0.8B de Alibaba. La cuantizacion la firma ggufvault y emplea el esquema estatico K-Quants de llama.cpp, con variantes Q8_0, Q6_K, Q5_K_M y Q4_K_M listas para su despliegue local en Ollama, LM Studio, llama.cpp o Jan.

El modelo base pertenece a la familia Qwen3.5, con arquitectura Qwen3_5ForConditionalGeneration y 772.845.888 parametros de pesos completos segun los metadatos del Hub (la model card declara 873M). Es multimodal: acepta texto e imagen como entrada, con pipeline image-text-to-text, y soporta plantilla ChatML con etiquetas think y llamada a funciones. Se distribuye bajo licencia Apache 2.0.

Su interes radica en ofrecer un modelo de menos de mil millones de parametros con capacidad de vision, tool calling y razonamiento, cuantizado para caber en hardware muy modesto. El repo ocupa 3,0 GB e incluye ficheros mmproj para el codificador visual, lo que permite ejecucion completamente local en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + vision) |
| Parametros totales | 772.845.888 (metadatos Hub); 873M declarados en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj para vision |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un decodificador de lenguaje con un codificador visual conectado mediante proyectores. La plantilla de chat embebida en el GGUF (tokenizer.chat_template) maneja contenido estructurado con imagenes y videos mediante los tokens especiales de vision, y acepta system prompts, historial multi-turno y definiciones de herramientas en formato JSON.

El modelo base RikiyaT/Qwen3.5-0.8B-weight-space-programming deriva de Qwen/Qwen3.5-0.8B. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La informacion disponible sobre entrenamiento se refiere al corpus de calibracion usado para la cuantizacion: bartowski_v6 Hybrid (chat + tool + code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Este corpus estratificado busca preservar calidad en conversacion multi-turno, llamada a funciones, matematicas con cadena de pensamiento y codigo Python.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y soporte de etiquetas think para modo razonamiento.
- Comprension de imagenes (image-text-to-text) y soporte de entradas de video segun la plantilla Jinja embebida.
- Tool calling y function calling con formato `<tool_call>` y definiciones JSON en el system prompt.
- Razonamiento multi-paso orientado a agentes, con cadena de pensamiento.
- Generacion de codigo, especialmente Python (el corpus de calibracion incluye instrucciones de codigo Python).
- Razonamiento matematico (el corpus de calibracion incluye GSM8K).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatible con endpoints y con el ecosistema llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local de vision: el modelo puede describir imagenes, responder preguntas sobre capturas o documentos escaneados y mantener conversacion multi-turno, todo en local gracias a los ficheros mmproj y a su tamano inferior a mil millones de parametros.
- Atencion al cliente automatizada en el borde: con tool calling y ChatML puede gestionar dialogos con llamadas a funciones (consultar pedidos, abrir tickets) en entornos con recursos limitados, sin depender de la nube.
- Generacion de codigo en pipelines de CI/CD: su entrenamiento de calibracion incluye instrucciones de codigo Python, por lo que puede usarse para sugerencias, revisiones o generacion de tests dentro de herramientas de desarrollo.
- Agentes de razonamiento multi-paso: la plantilla admite system prompts con herramientas y modo think, adecuado para tareas de planificacion ligera y ejecucion de acciones encadenadas en escritorio.
- Procesamiento de documentos con imagenes: extraccion de informacion de recibos, formularios o graficos combinando entrada visual y texto, con despliegue en un portatil o mini-PC.
- Prototipado e investigacion de cuantizacion: util como referencia para evaluar el impacto de Q8_0 frente a Q4_K_M en un modelo multimodal pequeno, con el corpus de calibracion documentado.
- Educacion y demos offline: permite ejecutar un asistente multimodal en aulas o entornos sin conexion mediante Ollama o LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus de calibracion (bartowski_v6 Hybrid) y el metodo de cuantizacion, sin cifras de MMLU, HumanEval, GSM8K ni evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: con 772-873M parametros, Q8_0 ronda 0,9-1,0 GB de pesos; Q6_K en torno a 0,7-0,8 GB; Q5_K_M cerca de 0,6-0,7 GB; Q4_K_M aproximadamente 0,5-0,6 GB. A ello se suma el codificador visual (mmproj) y la cache KV, que dependen de la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con memoria unificada. En servidor, A100 o H100 no son necesarias; el modelo esta pensado para despliegue en el borde.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo incluye plantilla Jinja lista para `--jinja`. Para servidor de alto rendimiento, vLLM o TGI requeririan conversion y no estan documentados en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (menos de mil millones de parametros) se espera inferencia interactiva en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-weight-space-programming-GGUF (este) | 772.845.888 (873M declarados) | no disponible | Si (mmproj) | Apache 2.0 | GGUF en HF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| RikiyaT/Qwen3.5-0.8B-weight-space-programming | 772.845.888 | no disponible | Si | Apache 2.0 | Pesos originales en HF (modelo base de esta cuantizacion) |
| Qwen/Qwen3.5-0.8B | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Modelo upstream en HF |
| ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF | 772.845.888 | no disponible | Si | Apache 2.0 | Variante iQuant (IQ4_NL, IQ4_XS, IQ3_M) en HF |

La comparativa con alternativas de otros fabricantes (Llama, Gemma, Phi en rango sub-1B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5 conviene asumir los sesgos habituales de modelos entrenados con datos web.
- Riesgo de alucinacion: elevado en un modelo de menos de mil millones de parametros, especialmente en tareas de conocimiento factual y razonamiento complejo; conviene validar salidas en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y los idiomas soportados no se especifican; no asumir cobertura multilingue sin evaluacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft; revisar igualmente las condiciones del modelo upstream Qwen3.5-0.8B.
- Caveats de produccion: los ficheros GGUF son cuantizaciones estaticas K-Quants; la perdida de calidad frente al modelo original no esta cuantificada con benchmarks. La variante i1-GGUF (iQuants) se distribuye en un repo separado.
- El modelo es multimodal y requiere cargar el fichero mmproj junto con el GGUF principal para tareas de vision; sin el, solo funciona como modelo de texto.
- La plantilla Jinja embebida lanza excepciones si se envian imagenes o videos en mensajes de sistema, y exige el formato correcto de contenido estructurado.
- La model card no documenta el proceso de ajuste de RikiyaT sobre Qwen3.5-0.8B, por lo que se desconoce el alcance real de la especializacion "weight-space-programming".

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF
- Modelo base ajustado: https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante iQuant: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
