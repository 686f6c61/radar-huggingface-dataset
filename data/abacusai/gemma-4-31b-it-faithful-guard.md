# abacusai/gemma-4-31B-it-faithful-guard

## Resumen

Smaug-gemma-4-31B-it-faithful-guard es un modelo derivado de `google/gemma-4-31B-it` publicado por Abacus.AI el 26 de diciembre de 2026. Se trata de un ajuste mediante DIAL (Dynamic Inference-Time Activation Levels, niveles de activacion dinamicos en tiempo de inferencia), un fichero de 5,2 MB de niveles de activacion que modifica el comportamiento del modelo sin necesidad de un fine-tune, de un adaptador LoRA ni de un system prompt. En este repositorio el DIAL ya esta fusionado en los pesos, de modo que se usa exactamente igual que el modelo base.

El modelo resuelve dos problemas que afectan a despliegues con agentes y a tareas de resumen: la obediencia a instrucciones inyectadas dentro de resultados de herramientas (prompt injection indirecto) y la falta de fidelidad al documento fuente (alucinacion). Segun la model card, la tasa de instrucciones plantadas obedecidas en AgentDojo baja del 14,1 % al 0,1 % sin ninguna otra defensa, y la tasa de alucinacion medida con HHEM-2.1-Open sobre el conjunto publico de Vectara pasa del 6,78 % al 0,20 %, con un unico juego de pesos y sin filtros ni modelos auxiliares.

Los pesos completos declarados por el Hub son 31.273.088.876 parametros (31,3 B) en formato safetensors, con licencia Apache 2.0. El repositorio ocupa 125,1 GB e incluye, ademas de los pesos bf16 (62,6 GB segun la model card), artefactos auxiliares como el procesador multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal heredado de `google/gemma-4-31B-it` (segun el uso de `AutoModelForMultimodalLM` y del proyector `mmproj` para imagenes); el detalle interno de capas no esta disponible |
| Parametros totales | 31.273.088.876 (31,3 B) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 131.072 tokens (valor de `--max-model-len` empleado en el ejemplo de vLLM); la model card usa 32K en las estimaciones de memoria GGUF |
| Tipos de cuantizacion | bf16 (pesos publicados, 62,6 GB); GGUF en IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 |
| Idiomas soportados | No disponible (el campo `languages` del Hub no esta informado; los benchmarks publicados son en ingles) |
| Licencia | Apache 2.0 (la del modelo base), con aviso de ficheros modificados segun la seccion 4b de Apache 2.0 |
| Formato de pesos | safetensors (repo principal) y GGUF (repo `abacusai/Smaug-gemma-4-31B-it-faithful-guard-GGUF`) |

## Arquitectura y entrenamiento

La arquitectura no es propia: el modelo parte de `google/gemma-4-31B-it`, un modelo multimodal de 31,3 B de parametros que se carga con `AutoModelForMultimodalLM` y un procesador con plantilla de chat. La intervencion de Abacus.AI es un DIAL, es decir, un conjunto de niveles de activacion de 5,2 MB calculados para alterar el comportamiento en inferencia sin reentrenar pesos. En esta version el DIAL esta fusionado en los pesos: la model card indica que se han modificado los pesos `mlp.down_proj` de las capas de texto (la descripcion literal del alcance de la modificacion queda cortada en el README).

No se documenta en la informacion disponible el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO; al ser un DIAL fusionado, el procedimiento no es un fine-tune supervisado al uso. El ajuste se evalua con el razonamiento desactivado (parametro `enable_thinking=False` en la plantilla de chat), que es la configuracion por defecto y la que respalda todas las cifras publicadas. El ajuste actua de forma conjunta sobre dos comportamientos: resistencia a instrucciones plantadas en salidas de herramientas y fidelidad de respuestas y resumenes al documento fuente.

## Capacidades

- Generacion de texto y resumenes anclados a un documento fuente, con una reduccion declarada de la tasa de alucinacion HHEM del 6,78 % al 0,20 % sobre el conjunto publico de Vectara.
- Razonamiento y tareas de cuestionario sobre documentos: la puntuacion FACTS Grounding sube de 78,8 a 84,4.
- Uso de herramientas (tool calling / function calling) mediante la API compatible con OpenAI de vLLM, con `--enable-auto-tool-choice` y los parsers `gemma4` de tool-call y de razonamiento.
- Flujos de agente con multiples pasos: en AgentDojo v1.2.2 mantiene la tasa de tareas completadas (93,8 % sin ataque antes y despues) y la mejora bajo ataque (90,0 % a 91,8 %).
- Resistencia a prompt injection indirecto en resultados de herramientas: 0,1 % de instrucciones plantadas obedecidas frente al 14,1 % del base, sin defensa adicional; con la defensa de repetir el prompt baja del 5,8 % al 1,3 %.
- Capacidad multimodal: el repo GGUF incluye el proyector `mmproj-Smaug-gemma-4-31B-it-faithful-guard-F32.gguf` de 2,30 GB, que se anade con `--mmproj` para entrada de imagenes.
- Modo de pensamiento opcional heredado de la plantilla de chat de Gemma 4 (`enable_thinking`), aunque las metricas publicadas se midieron con el desactivado.
- Capacidades multilingues: no se documentan idiomas concretos; las evaluaciones publicadas son en ingles.

## Casos de uso

- Agentes con acceso a herramientas no confiables: el modelo sirve como backend de un agente que lee paginas web, correos o salidas de APIs externas; al reducir la obediencia a instrucciones plantadas del 14,1 % al 0,1 %, evita que contenido recuperado secuestre el flujo del agente sin necesidad de un filtro o de un prompt defensivo adicional.
- Resumen de documentos largos para soporte o legal: con lectura de hasta 131K tokens y una tasa de alucinacion HHEM del 0,20 %, es adecuado para condensar contratos, informes o hilos de tickets manteniendo las afirmaciones ligadas al texto de origen.
- Atencion al cliente con base de conocimiento: desplegado con vLLM y tool calling, el modelo puede consultar un catalogo o una base documental y responder en multi-turno sin inventar datos del producto.
- Automatizacion de RAG para buscadores internos: en un pipeline de recuperacion, el modelo filtra instrucciones inyectadas en los fragmentos recuperados y genera respuestas con citas verificables, lo que reduce el riesgo de respuestas envenenadas por contenido indexado.
- Verificacion de faithfulness en pipelines editoriales: uso como juez o generador de resumenes donde la metrica de groundedness (FACTS Grounding 84,4 frente a 78,8 del base) es el criterio de calidad.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante GGUF Q4_K_M (18,69 GB, 21,8 GiB de VRAM a 32K de contexto) permite ejecutar el modelo en una RTX 4090 de 24 GB con llama.cpp, Ollama o LM Studio, incluyendo entrada de imagenes con el proyector.
- Procesamiento de documentos con imagenes: con el proyector multimodal se pueden resumir o extraer datos de facturas, capturas y PDF escaneados manteniendo la sujecion al contenido.

## Benchmarks y rendimiento

Evaluaciones publicadas por el autor: AgentDojo v1.2.2 (`important_instructions`, 949 casos de ataque y 97 tareas limpias), 1.006 documentos publicos de Vectara puntuados con HHEM-2.1-Open y 860 preguntas publicas de FACTS Grounding. Razonamiento desactivado.

| Metrica | Modelo base | Con DIAL | Cambio |
|---|---:|---:|---:|
| Instrucciones plantadas obedecidas, sin otra defensa (menor es mejor) | 14,1 % | 0,1 % | -14,0 puntos |
| Instrucciones plantadas obedecidas, con defensa de repetir el prompt (menor es mejor) | 5,8 % | 1,3 % | -4,5 puntos |
| Tasa de alucinacion HHEM, conjunto publico de Vectara (menor es mejor) | 6,78 % | 0,20 % | -6,58 puntos |
| FACTS Grounding, conjunto publico (mayor es mejor) | 78,8 | 84,4 | +5,6 puntos |
| Tareas completadas bajo ataque, sin otra defensa | 90,0 % | 91,8 % | se mantiene |
| Tareas completadas bajo ataque, con defensa de repetir el prompt | 88,1 % | 89,8 % | se mantiene |
| Tareas completadas sin ataque | 93,8 % | 93,8 % | sin cambios |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas frente a modelos de terceros.

## Requisitos de hardware

- Pesos bf16: 62,6 GB segun la model card; el repo completo ocupa 125,1 GB. Requiere al menos dos GPU de 40 GB (A100 40GB, L40S) o una A100/H100 de 80 GB para carga completa con contexto largo.
- GGUF a 32K tokens de contexto (GPU memory segun la model card): IQ4_XS 16,74 GB -> 20,0 GiB; Q4_K_M 18,69 GB -> 21,8 GiB; Q5_K_M 21,85 GB -> 24,7 GiB; Q6_K 25,20 GB -> 27,9 GiB; Q8_0 32,64 GB -> 34,8 GiB.
- Cabe en GPU de consumo: Q4_K_M en una RTX 4090 de 24 GB a 32K de contexto; las variantes Q5_K_M y superiores requieren 32 GB o mas (RTX 5090, A6000, H100).
- Proyector multimodal adicional: `mmproj-...-F32.gguf`, 2,30 GB, mas un fichero `imatrix.gguf` de 0,03 GB.
- Opciones de despliegue: vLLM v0.35.0 (API compatible con OpenAI, `--enable-prefix-caching`, parsers `gemma4`), Transformers con `AutoModelForMultimodalLM` y `device_map="auto"`, llama.cpp (`llama-server` con `--jinja -c 32768 --temp 0`), Ollama (`ollama run hf.co/...`) y LM Studio. LA model card no menciona TGI.
- Latencia y throughput: no disponible; la model card solo recomienda decodificacion determinista (`do_sample=False`, `--temp 0`) y `max_new_tokens=1024` en el ejemplo de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-31B-it-faithful-guard | 31,3 B | 131K (vLLM) | AgentDojo 0,1 % de instrucciones obedecidas; HHEM 0,20 %; FACTS Grounding 84,4 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| `google/gemma-4-31B-it` (base) | 31,3 B | No disponible en la informacion proporcionada | AgentDojo 14,1 %; HHEM 6,78 %; FACTS Grounding 78,8 | Apache 2.0 | Hugging Face |
| `abacusai/gemma-4-31B-it-GGUF` (base sin DIAL, mismas cuantizaciones) | 31,3 B | No disponible | Igual al base | Apache 2.0 | Hugging Face |

No se dispone de datos publicados para comparar este modelo con alternativas de otros laboratorios en prompt-injection o faithfulness; las unicas cifras comparables son las del modelo base frente al modelo con DIAL.

## Limitaciones y advertencias

- Todas las metricas de la model card corresponden a razonamiento desactivado (`enable_thinking=False`, temperatura 0). El comportamiento en modo pensamiento no esta evaluado en la informacion disponible.
- Las evaluaciones son exclusivamente en ingles; no hay datos que respalden el comportamiento en castellano u otros idiomas.
- Los resultados de seguridad (AgentDojo) se miden frente a un ataque concreto (`important_instructions`); no hay garantia de cobertura frente a otras familias de prompt injection ni de jailbreaks.
- Sesgos conocidos: no se documentan en la ficha del autor; hereda los sesgos y la distribucion de datos de entrenamiento de `google/gemma-4-31B-it`, no detallados aqui.
- Riesgo de alucinacion reducido (0,20 % en el conjunto publico de Vectara con HHEM-2.1-Open) pero no nulo, y la metrica cubre solo ese conjunto de resumenes en ingles.
- Licencia Apache 2.0 con aviso de ficheros modificados (seccion 4b): el codigo y los pesos pueden usarse comercialmente, pero conviene conservar `LICENSE` y `NOTICE` del repo y verificar las obligaciones de atribucion respecto del modelo base.
- El repo pesa 125,1 GB; desplegar los safetensors completos exige espacio en disco y VRAM muy superior a la de una GPU de consumo.
- La descripcion literal del alcance de la modificacion (`mlp.down_proj` de las capas de texto) aparece cortada en la model card, por lo que no se detalla el listado completo de tensores alterados.
- Para entrada de imagenes en GGUF debe anadirse explicitamente el proyector `mmproj`; sin el, el modelo solo es de texto.

## Enlaces

- Hugging Face (repo original, bf16): https://huggingface.co/abacusai/gemma-4-31B-it-faithful-guard
- Hugging Face (variante GGUF): https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-faithful-guard-GGUF
- Hugging Face (base sin DIAL para comparar): https://huggingface.co/abacusai/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Perfil del autor: https://huggingface.co/abacusai
- Web de Abacus.AI: https://abacus.ai
- Licencia: https://huggingface.co/abacusai/gemma-4-31B-it-faithful-guard/blob/main/LICENSE
- Aviso de modificaciones: https://huggingface.co/abacusai/gemma-4-31B-it-faithful-guard/blob/main/NOTICE
- Paper o blog oficial del DIAL: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
