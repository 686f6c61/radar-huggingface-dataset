# Nanthasit/sakthai-context-0.5b-merged-v9

## Resumen

SakThai Context 0.5B Merged v9 es un modelo de generacion de texto de 0,5 mil millones de parametros derivado de Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nanthasit dentro del proyecto SakThai (House of Sak). El modelo se ha especializado mediante QLoRA (r=16, 2 epocas) en tool calling y function calling para agentes, con un enfasis declarado en "zero-leak" (evitar que el modelo invente llamadas a herramientas cuando no corresponde) y en el manejo de contexto conversacional.

Se trata de un merge de pesos completos en fp16 del modelo base con el adaptador Nanthasit/sakthai-context-0.5b-tools-sft-v9, entrenado sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.6.0, solo ingles). El autor publica tambien cuantizaciones GGUF (Q4_K_M y Q8_0) para su uso en Ollama y llama.cpp, lo que facilita el despliegue en entornos con recursos limitados.

Su relevancia radica en ser un modelo muy pequeno (0,5B) orientado especificamente a seleccion de herramientas y llamadas a funciones, un nicho donde la mayoria de alternativas requieren varios miles de millones de parametros. No obstante, las cifras de benchmarks son declaradas por el autor sin verificacion externa y el modelo tiene 0 descargas y 0 likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5B (segun nombre del modelo y base declarada; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 publicados; fp16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 0,5B de parametros. Sobre esa base se aplico un ajuste QLoRA con rango 16 durante 2 epocas sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.6.0, compuesto exclusivamente por datos en ingles. El entrenamiento se realizo en una Kaggle T4 y el merge de pesos completos se hizo en CPU en fp16 en Google Colab.

El autor destaca el uso de ejemplos de "irrelevance_no_tool" e "irrelevance_near_miss" con peso x2 en el dataset, una tecnica orientada a que el modelo aprenda a no emitir llamadas a herramientas cuando la consulta no lo requiere (el tag "zero-leak" hace referencia a esta propiedad). No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-0.5B-Instruct.
- Tool calling y function calling: seleccion de herramientas y generacion de argumentos en formato estructurado.
- Deteccion de irrelevancia: capacidad entrenada para no invocar herramientas cuando la consulta no lo justifica.
- Soporte de agentes en flujos de un solo paso con seleccion de herramienta; no se documenta razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, modo thinking ni matematicas avanzadas.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el modelo puede decidir que funcion invocar ante una consulta del usuario en un entorno de agentes con recursos muy limitados, gracias a su tamano de 0,5B y a las cuantizaciones GGUF Q4_K_M para ejecucion en CPU o GPUs de gama baja.
- Clasificacion de intencion con rechazo de llamadas: el entrenamiento con ejemplos "irrelevance_no_tool" y "irrelevance_near_miss" lo hace adecuado para decidir cuando NO llamar a una herramienta, reduciendo llamadas erroneas en pipelines de automatizacion.
- Prototipado rapido de agentes en local: con `ollama run hf.co/Nanthasit/sakthai-context-0.5b-merged-v9` se puede desplegar un agente funcional en un portatil sin GPU dedicada para validar disenos antes de escalar a modelos mayores.
- Integracion en pipelines de CI/CD para pruebas de function calling: su tamano permite ejecutarlo en runners con poca memoria para validar esquemas de herramientas y prompts de sistema antes de pasar a modelos de produccion.
- Filtrado previo en arquitecturas multi-modelo: puede actuar como primera capa que decide si una consulta requiere invocar un modelo grande o una herramienta externa, ahorrando coste computacional.
- Educacion y evaluacion de tecnicas QLoRA: al publicar el adaptador SFT, el dataset y el merge, sirve como caso reproducible para estudiar el efecto de datos de irrelevancia en el comportamiento de tool calling.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 83,8 |
| SakThai Bench v2 | Overall Strict | 30,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 (n=1240) | Non-Live Selection | 75,75 |
| BFCL v3 (n=1240) | Non-Live AST | 44,25 |
| BFCL v3 (n=1240) | Overall AST | 51,05 |

La model card menciona ademas un 44,8% partial y 0 degen en bench-v2, y un 67,1% de irrelevance en BFCL v3, datos que no aparecen en el model-index pero si en el README. La diferencia entre Selection (75,75) y AST (44,25) en BFCL sugiere que el modelo elige bien la herramienta pero tiene margen de mejora en la generacion exacta de argumentos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB de pesos mas overhead de activaciones y KV cache; en Q4_K_M rondaria los 0,3-0,4 GB de pesos.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en GPUs integradas o CPU.
- Despliegue via transformers (`AutoModelForCausalLM`), Ollama (`ollama run hf.co/Nanthasit/sakthai-context-0.5b-merged-v9`), llama.cpp con los GGUF publicados y text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| SakThai Context 0.5B Merged v9 | 0,5B | No disponible | Tool calling en ingles | Apache 2.0 |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32K (segun documentacion de Qwen) | Instruct generalista | Apache 2.0 |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion de Qwen) | Instruct generalista | Apache 2.0 |
| Hermes-2-Pro-Mistral-7B | 7B | 32K (segun documentacion) | Function calling | Apache 2.0 |

La comparativa se limita a caracteristicas conocidas de los modelos base y alternativas de la misma categoria; no se dispone de resultados de benchmarks comparativos directos entre SakThai v9 y estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los resultados de benchmarks son declarados por el autor y figuran como no verificados; no hay evaluacion independiente.
- El modelo tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por la comunidad.
- Solo soporta ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no esta documentada en la model card; no debe asumirse la de Qwen2.5-0.5B-Instruct sin verificacion.
- El rendimiento en generacion exacta de argumentos (AST 44,25 en BFCL v3) es bajo, por lo que no es recomendable para produccion donde la precision de los parametros sea critica.
- El tag "zero-leak" es una afirmacion del autor sobre el comportamiento ante consultas irrelevantes; no hay auditoria externa de esa propiedad.
- El modelo tiene un titulo en la model card que menciona "3B" y "EDGE (0.5B)", lo que puede generar confusion sobre el tamano real; el identificador y la base apuntan a 0,5B.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen2.5-0.5B-Instruct conviene revisar tambien los terminos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Adaptador SFT base: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v9
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
