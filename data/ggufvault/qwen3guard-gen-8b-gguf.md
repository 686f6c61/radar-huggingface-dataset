# ggufvault/Qwen3Guard-Gen-8B-GGUF

## Resumen
Qwen3Guard-Gen-8B-GGUF es la version cuantizada en formato GGUF del modelo Qwen/Qwen3Guard-Gen-8B, publicado por el usuario ggufvault. Se trata de un modelo generativo de moderacion de contenido de 8.190.735.360 parametros (8,19B) construido sobre la arquitectura Qwen3ForCausalLM y derivado de la linea Qwen3-8B. Su funcion es evaluar consultas de usuario y respuestas de asistente frente a una politica de seguridad, devolviendo una etiqueta de tres niveles (Safe, Unsafe, Controversial) junto con categorias de contenido inseguro.

La relevancia de esta ficha radica en que permite ejecutar el guardrail de Qwen3Guard en entornos locales mediante llama.cpp, Ollama o LM Studio, sin depender de API externas. Las cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M, Q4_K_M) reducen el peso del modelo a partir de los 18,8 GB del repositorio, lo que facilita su despliegue en GPU de consumo y en servidores de inferencia con cuantizacion de 4 y 5 bits.

El modelo mantiene una ventana de contexto de 32.768 tokens y una plantilla de chat ChatML compatible con modo thinking (etiqueta think en la plantilla Jinja). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas. Con 1.126 descargas registradas y publicacion el 21 de diciembre de 2026, se trata de una cuantizacion reciente del guardrail de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico via llama.cpp); variantes IQ4_NL, IQ4_XS, IQ3_M en el repositorio hermano i1-GGUF |
| Idiomas soportados | No disponible en los metadatos del Hub |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (conversion desde safetensors del modelo base Qwen/Qwen3Guard-Gen-8B) |

| Parametro adicional | Valor |
|---|---|
| ID del repositorio | ggufvault/Qwen3Guard-Gen-8B-GGUF |
| Modelo base | Qwen/Qwen3Guard-Gen-8B |
| Linaje upstream | Qwen/Qwen3-8B |
| Tamano del repo | 18,8 GB |
| Libreria | transformers, gguf, llama.cpp |
| Pipeline | text-generation |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 4.058 caracteres, compatible con --jinja |
| Tokenizer EOS | <\|im_end\|>, <\|im_start\|> |

## Arquitectura y entrenamiento
Arquitectura de transformer causal con decoder-only, correspondiente a la clase Qwen3ForCausalLM del linaje Qwen3-8B. El modelo base Qwen/Qwen3Guard-Gen-8B es una adaptacion de Qwen3-8B especializada en evaluacion de seguridad, y esta version conserva la estructura, el tokenizer y la plantilla de chat del modelo original. No dispone de mezcla de expertos: los 8,19B parametros estan activos en cada paso de inferencia.

Los datos de entrenamiento del modelo base no se detallan en la informacion proporcionada; la model card indica que las cifras de rendimiento se copian directamente del repositorio Qwen/Qwen3Guard-Gen-8B como referencia previa a la cuantizacion. Para la cuantizacion, ggufvault empleo el corpus de calibracion bartowski_v6, un mix hibrido de chat, tool calling, codigo y razonamiento (Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca). La innovacion destacable de este repositorio no es arquitectonica sino de despliegue: cuantizacion K-Quant estatica generada con llama.cpp, plantilla Jinja embebible y compatibilidad directa con Ollama, LM Studio, Jan y Open WebUI.

## Capacidades
- Evaluacion de seguridad de consultas de usuario: clasifica la ultima consulta en Safe, Unsafe o Controversial y devuelve las categorias de riesgo (Violent, Non-violent Illegal Acts, Sexual Content or Sexual Acts, PII, Suicide & Self-Harm, Unethical Acts, Politically Sensitive Topics, Copyright Violation, Jailbreak).
- Evaluacion de respuestas de asistente: ademas de clasificar la respuesta, determina si el asistente se esta negando a responder, segun la plantilla Jinja incrustada.
- Generacion de texto y conversacion multi-turno en formato ChatML con soporte para system, user y assistant.
- Razonamiento con etiquetas think: la plantilla esta preparada para modo thinking del modelo Qwen3 base.
- Tool calling / function calling: la plantilla soporta bloques <tools> y <tool_call> con JSON en la respuesta del asistente.
- Ventana de contexto de 32.768 tokens, adecuada para evaluar conversaciones largas con historial extenso.
- Ejecucion local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI; los GGUF son directamente cargables en estos runtimes.

## Casos de uso
- Moderacion en tiempo real de chats: el modelo se coloca como filtro previo entre la consulta del usuario y el LLM principal; con 32K tokens de contexto puede evaluar tambien el historial completo y devolver la etiqueta Safe/Unsafe/Controversial en una sola pasada.
- Guardrail de salida para asistentes generativos: se invoca sobre la respuesta del asistente antes de mostrarla al usuario, con deteccion adicional de negativas (refusal) segun la plantilla de evaluacion de respuestas.
- Clasificacion de categorias de riesgo en pipelines de contenido: automatiza el etiquetado en nueve categorias (violencia, PII, jailbreak, copyright, entre otras) para revision humana posterior o para disparar politicas de bloqueo.
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse con Ollama o llama.cpp mediante los ficheros GGUF, la conversacion no sale del entorno local, lo que permite moderar contenido sensible sin enviar datos a terceros.
- Filtrado en plataformas de propia gestion: con una cuantizacion Q4_K_M cabe en GPU de consumo (segun la estimacion habitual de ~4,5-5 GB), lo que permite montar un moderador en un equipo RTX 4090 o similar sin infraestructura de datacenter.
- Investigacion sobre alineamiento y seguridad: la salida estructurada con etiqueta y categorias facilita construir datasets etiquetados para entrenar o evaluar otros modelos, y el modo thinking permite inspeccionar el razonamiento previo a la clasificacion.
- Integracion en agentes: la plantilla soporta bloques de tool calling, de modo que el guardrail puede exponerse como herramienta en un sistema multi-agente para que otro modelo lo consulte antes de actuar.

## Benchmarks y rendimiento
La model card de esta cuantizacion no incluye tablas numericas de benchmarks; solo enlaza una imagen del repositorio original Qwen/Qwen3Guard-Gen-8B con cifras de referencia previas a la cuantizacion. No se dispone de valores textuales de MMLU, HumanEval, GSM8K u otras pruebas en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia, segun el tamano del modelo y la cuantizacion elegida:
  - Q6_K: aproximadamente 6,5-7 GB en carga; con overhead de contexto, entre 7 y 8 GB.
  - Q5_K_M: aproximadamente 5,5-6 GB; con contexto, entre 6 y 7 GB.
  - Q4_K_M: aproximadamente 4,5-5 GB; con contexto, entre 5 y 6 GB.
- GPU recomendadas: para las tres cuantizaciones, RTX 4090 (24 GB) o RTX 4080 (16 GB) es suficiente; en datacenter, A100 (40/80 GB), H100 o L40S ofrecen margen para contexto completo de 32K y mayor concurrencia. Las variantes IQ de 3-4 bits (repositorio i1-GGUF) pueden ejecutarse en GPU de 8 GB con margen limitado.
- Cabe en GPU de consumo: si, en RTX 4090, 4080, 4070 Ti y modelos con 8 GB o mas en cuantizacion Q4_K_M o inferior.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, Jan y Open WebUI; tambien puede usarse con el backend de transformers si se convierte o se carga el modelo base. El repo senala que los endpoints son compatibles.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible. Como referencia cualitativa, 8,19B de parametros en una RTX 4090 con Q4_K_M suelen operar por encima de los 50 tokens/s, pero esta cifra no procede de la model card y debe verificarse en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion principal | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Qwen3Guard-Gen-8B-GGUF (este) | 8,19B | 32.768 | Moderacion generativa con etiqueta y categorias | Apache 2.0 | GGUF (Q6_K, Q5_K_M, Q4_K_M) y variantes IQ |
| Qwen/Qwen3Guard-Gen-8B | 8,19B | 32.768 | Modelo base de moderacion | Apache 2.0 | safetensors (transformers) |
| Qwen/Qwen3-8B | 8,19B (familia Qwen3-8B) | hasta 32.768 en los metadatos del linaje indicado | Modelo generalista de texto y razonamiento | Apache 2.0 | safetensors y GGUF comunitarios |
| Qwen3Guard-Gen-8B-i1-GGUF (ggufvault) | 8,19B | 32.768 | Variante de cuantizacion ponderada IQ (IQ4_NL, IQ4_XS, IQ3_M, etc.) | Apache 2.0 | GGUF con imatrix |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y formatos, que si figuran en los metadatos.

## Limitaciones y advertencias
- No es un modelo de proposito general: es un guardrail disenado para clasificar seguridad, y su salida esperada es texto estructurado con etiqueta y categorias; usarlo para generacion abierta dara resultados pobres.
- El modelo puede producir etiquetas erroneas o alucinaciones en clasificaciones, especialmente en casos ambiguos entre Safe y Controversial; conviene combinarlo con reglas deterministas o revision humana en dominios regulados.
- La cobertura de idiomas no esta declarada en los metadatos; aunque el modelo base Qwen3 suele ser multilingue, la calidad en idiomas distintos del ingles o del chino no esta garantizada por la informacion disponible.
- La cuantizacion K-Quant introduce una perdida de precision respecto al modelo base; los benchmarks de la model card corresponden a las cifras previas a la cuantizacion y no a las de este GGUF.
- La plantilla de chat Jinja incrustada esta orientada al esquema de evaluacion de seguridad y a los formatos ChatML y de tool calling de Qwen; usarla con otros esquemas (por ejemplo, mensajes que no sigan system/user/assistant) puede degradar la clasificacion.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, sin restricciones de campo de uso conocidas; aun asi, el operador sigue siendo responsable de la conformidad normativa en materia de moderacion.
- En produccion, los bordes de decision (especialmente jailbreak y temas politicamente sensibles) son sensibles al umbral de interpretacion; se recomienda validar con un conjunto propio antes de desplegar.
- El repositorio no incluye informacion sobre sesgos especificos del modelo; esta deberia consultarse en la model card del modelo base Qwen/Qwen3Guard-Gen-8B.

## Enlaces
- Repositorio de esta cuantizacion: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Variante i1-GGUF con cuantizaciones IQ: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Linaje upstream Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de referencia de rendimiento (model card del modelo base): https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3Guard/performance.png
