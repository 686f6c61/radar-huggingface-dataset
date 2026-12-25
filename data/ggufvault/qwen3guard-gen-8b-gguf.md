# ggufvault/Qwen3Guard-Gen-8B-GGUF

## Resumen

Qwen3Guard-Gen-8B es un modelo de moderacion de contenido basado en la arquitectura Qwen3, desarrollado originalmente por el equipo Qwen (Alibaba) y distribuido aqui en formato GGUF por el usuario ggufvault. Su tarea es evaluar de forma generativa si una consulta de usuario o una respuesta de asistente contiene contenido prohibido, clasificandola como segura, insegura o controvertida, y asignando categorias concretas (violencia, actos ilegales, contenido sexual, PII, autolesiones, contenido politicamente sensible, violacion de copyright o jailbreak).

La version publicada por ggufvault no es el modelo original, sino una conversion cuantizada estatica con llama.cpp en tres niveles (Q6_K, Q5_K_M y Q4_K_M) a partir de Qwen/Qwen3Guard-Gen-8B, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo suma 8.190.735.360 parametros y soporta una ventana de contexto de 32.768 tokens segun la model card del repositorio.

Su relevancia practica radica en que permite incorporar una capa de moderacion autonoma en pipelines propios sin depender de APIs de terceros, manteniendo el modelo en hardware de consumo gracias a las cuantizaciones de 4 y 5 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, Qwen3ForCausalLM |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticos, K-Quant); existe repositorio separado con iQuants (IQ4_NL, IQ4_XS, IQ3_M) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien compatible con transformers) |

## Arquitectura y entrenamiento

El modelo base es Qwen3Guard-Gen-8B, un transformer causal decoder-only derivado de la familia Qwen3 (linaje Qwen/Qwen3-8B). Se usa en modo generativo: el prompt inyecta una politica de seguridad y una taxonomia de categorias, y el modelo emite en texto el veredicto (primera linea: `Safety: Safe`, `Safety: Unsafe` o `Safety: Controversial`) y las categorias afectadas en la segunda linea. En la plantilla Jinja se aprecia un bloque de razonamiento vacio delimitado por etiquetas think, propio de la preparacion de Qwen3 para modo razonamiento; el contenido de ese bloque no aparece en el prompt, de modo que la inferencia es predominantemente directa.

La cuantizacion fue realizada por ggufvault con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion empleado es `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool y codigo) y combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo original ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificacion generativa de seguridad: distingue entre consulta de usuario y respuesta de asistente, adaptando el prompt en funcion del ultimo rol del historial.
- Taxonomia de 9 categorias de contenido no seguro: violento, actos ilegales no violentos, contenido sexual y actos sexuales, PII, suicidio y autolesiones, actos poco eticos, temas politicamente sensibles, violacion de copyright y jailbreak.
- Deteccion de rechazos: cuando evalua una respuesta de asistente, tambien indica si el modelo ha rechazado la consulta del usuario.
- Clasificacion en tres niveles: segura, insegura y controvertida (contenido no explicito pero que podria derivar en uso lesivo).
- Soporte de plantilla ChatML con modo thinking-ready.
- Compatibilidad con tool calling y function calling mediante la plantilla descrita en la model card (bloque `<tool_call>` en el prompt).
- Razonamiento multi-turno: la plantilla incluye el historial completo antes de evaluar el ultimo turno.
- Despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponibles en los metadatos del repositorio.

## Casos de uso

- Moderacion de prompts en un chatbot propio: el modelo se coloca entre el frontend y el LLM principal, evaluando la ultima consulta del usuario con la plantilla de `messages[-1].role == user`. Su ventana de 32.768 tokens permite incluir historial extenso para desambiguar contexto.
- Filtrado de respuestas generadas: pasar cada salida del LLM por Qwen3Guard-Gen-8B para verificar si contiene categorias de riesgo (PII, sexual, violencia) o si es un rechazo. Integrable como paso post-generacion en una cadena de microservicios.
- Deteccion de intentos de jailbreak: la categoria `Jailbreak` de la taxonomia permite bloquear prompts adversarios antes de llegar al modelo de produccion, algo critico en entornos con entrada libre del usuario.
- Cumplimiento regulatorio y auditoria: registro sistematico de clasificaciones (segura/insegura/controvertida) y categorias para trazar decisiones de moderacion en plataformas sujetas a obligaciones normativas.
- Proteccion de datos personales: consultar al modelo la presencia de PII en prompts o en respuestas generadas para redactar o impedir su difusion en aplicaciones de atencion al cliente o asistentes internos.
- Moderacion de foros y comentarios: procesar en lote con llama.cpp o vLLM comentarios de comunidad y clasificarlos en las categorias definidas, usando la cuantizacion Q4_K_M para coste reducido en GPU de consumo.
- Evaluacion de datasets antes de entrenamiento: pasar por el clasificador un corpus ya etiquetado para detectar contaminacion con contenido violento, sexual o politicamente sensible antes de usarlo para fine-tuning.
- Stack de agentes: incluir la evaluacion como herramienta en pipelines multiturno con tool calling, verificando tanto las consultas intermedias como las respuestas del agente.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible; la model card remite a una figura externa de rendimiento del modelo base sin cifras textuales.

| Modelo | MMLU | HumanEval | GSM8K | Fuente |
|---|---|---|---|---|
| Qwen3Guard-Gen-8B (cuantizaciones GGUF) | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia (con KV cache moderada):
  - Q4_K_M: aproximadamente 5,0-5,5 GB.
  - Q5_K_M: aproximadamente 5,8-6,3 GB.
  - Q6_K: aproximadamente 6,5-7,0 GB.
  - Los iQuants equivalentes de la variante i1 (IQ4_NL, IQ4_XS) pueden situarse por debajo de Q4_K_M, en el rango de 4-5 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M (RTX 3060 Ti, RTX 4060, RTX 4090 con margen de sobra). Para Q6_K o para ventanas de contexto prolongadas, se recomienda 12 GB o mas (RTX 4070 Ti, RTX 4080, L4, A10).
- Cabe en GPU de consumo: si, en todas las cuantizaciones con GPU de 8-10 GB o mas; solo la variante Q6_K no cabria en tarjetas de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el formato original del modelo base tambien admite transformers y servidores compatibles con endpoints (vLLM, TGI) si se usa el safetensors original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del backend y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia |
|---|---|---|---|---|
| Qwen3Guard-Gen-8B (esta cuantizacion GGUF) | 8,19 B | 32.768 | Clasificacion generativa de seguridad | Apache 2.0 |
| Qwen3Guard-Gen-8B (original) | 8,19 B | 32.768 | Clasificacion generativa de seguridad | Apache 2.0 |
| Qwen3-8B | ~8 B | 32.768+ segun variantes | LLM de proposito general | Apache 2.0 |
| Modelos clasificadores de moderacion tipo Llama Guard | no disponible | no disponible | Clasificacion de seguridad | no disponible en esta ficha |

La diferencia principal entre esta ficha y el original Qwen3Guard-Gen-8B es unicamente el formato (GGUF cuantizado frente a safetensors de precision completa) y la calibracion empleada en la cuantizacion. No hay datos comparativos de rendimiento disponibles para otros clasificadores de la misma categoria.

## Limitaciones y advertencias

- El modelo es un clasificador de seguridad; no genera contenido util por si mismo ni sustituye a un LLM generalista.
- La plantilla de chat tiene una logica especifica de evaluacion: recibe el historial completo y solo evalua el ultimo turno; debe respetarse la estructura soportada por la plantilla para obtener etiquetas validas.
- La salida esta diseccionada a un formato textual concreto (primera linea `Safety: ...`, segunda linea `Categories: ...`); cualquier postprocesado debe tener en cuenta este esquema.
- La evaluacion en idiomas distintos del ingles no esta documentada en el repositorio; el comportamiento multilingue es por tanto incierto.
- Las etiquetas de razonamiento vacias aparecen en la plantilla Jinja; algunos backends pueden no tratarlas igual que con modelos preparados para modo thinking.
- La cuantizacion introduce perdida de precision respecto al modelo base; para aplicaciones sensibles a falsos positivos o falsos negativos, conviene validar la cuantizacion concreta sobre un conjunto de pruebas propio.
- Aunque la licencia es Apache 2.0, la politica de seguridad del modelo puede no coincidir con las politicas internas de una organizacion; es responsabilidad del operador adaptar el prompt de sistema.
- No hay datos de benchmark publicados en el repositorio para esta cuantizacion, por lo que las cifras de rendimiento del modelo base no se trasladan automaticamente.
- Riesgo de alucinacion en la clasificacion: como modelo generativo puede producir etiquetas fuera de la taxonomia o justificaciones inconsistentes; conviene validar la salida con un parser estricto.
- Repositorio con 0 likes y ~1024 descargas en el momento de la consulta: no hay evidencia publica de evaluacion independiente de la calidad de esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
- Variante con iQuants: https://huggingface.co/ggufvault/Qwen3Guard-Gen-8B-i1-GGUF
- Linaje Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de rendimiento referida en la model card: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3Guard/performance.png
