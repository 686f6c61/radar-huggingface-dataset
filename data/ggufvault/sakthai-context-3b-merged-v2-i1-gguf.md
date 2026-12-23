# ggufvault/sakthai-context-3b-merged-v2-i1-GGUF

## Resumen

sakthai-context-3b-merged-v2-i1-GGUF es una version cuantizada en formato GGUF del modelo Nanthasit/sakthai-context-3b-merged-v2, un modelo de lenguaje de 3,09 mil millones de parametros basado en la arquitectura Qwen2ForCausalLM (linaje Qwen2.5-3B-Instruct). La cuantizacion la publica el usuario ggufvault dentro de su coleccion i1-GGUF, que aplica cuantizaciones no lineales de tipo IQ con proteccion de tensores de salida y embeddings en Q8_0.

El modelo esta orientado a generacion de texto conversacional con enfasis en tool calling y function calling, con una ventana de contexto de 32.768 tokens y plantilla ChatML. Su relevancia practica reside en que ofrece un perfil de agente compacto (3B) ejecutable en local con llama.cpp, Ollama, LM Studio o Jan, con licencia Apache 2.0 y un perfil de cuantizacion calibrado con un corpus mixto de chat, herramientas, codigo y razonamiento.

Esta ficha documenta la variante cuantizada i1-GGUF (archivos IQ4_NL, IQ4_XS e IQ3_M); las cuantizaciones K estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio separado del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix, proteccion Q8_0 en salida y embeddings) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Plantilla de chat | ChatML (2.506 caracteres, compatible con `--jinja`) |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Parametros de muestreo por defecto | temperature=0.7, top_p=0.8, top_k=20, repetition_penalty=1.05 |
| Tamano del repositorio | 5,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 (Qwen2ForCausalLM), con 3,09B de parametros densos y ventana de contexto de 32.768 tokens. El linaje declarado es Qwen/Qwen2.5-3B-Instruct, sobre el que se ha realizado un merge que da lugar a Nanthasit/sakthai-context-3b-merged-v2. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset del merge ni sobre el uso de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion: se emplean cuantizaciones no lineales compactas de la familia IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp y calibradas mediante iMatrix con el corpus bartowski_v6 (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought). La composicion del corpus de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se aplica un perfil de proteccion de tensores (`sota_protect`) que mantiene en Q8_0 los tensores de salida y de embeddings para reducir la degradacion de calidad.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Tool calling y function calling: el modelo emite llamadas en bloques `<tool_call>` con nombre de funcion y argumentos en JSON, segun la plantilla Jinja2 embebida en el GGUF.
- Razonamiento de tipo agente y seleccion de herramientas, incluyendo deteccion de irrelevancia (cuando no procede llamar a ninguna herramienta).
- Generacion de codigo y resolucion de problemas matematicos de tipo chain-of-thought (el corpus de calibracion incluye gsm8k y codigo Python).
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- Compatibilidad con servidores y runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de `--jinja` para aplicar la plantilla de chat embebida en el archivo GGUF.

## Casos de uso

- Agentes locales con tool calling: el modelo puede decidir que funcion invocar y construir los argumentos en JSON dentro de etiquetas `<tool_call>`, lo que permite integrarlo en asistentes que consultan APIs o bases de datos locales sin depender de la nube.
- Automatizacion de escritorio y asistentes personales en local: con 3,09B de parametros y cuantizacion IQ4, cabe en GPU de consumo y puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto en herramientas como Ollama o LM Studio.
- Enrutamiento de herramientas en pipelines de agentes: la evaluacion de irrelevancia (100% en irrelevance_no_tools y 82,7% en irrelevance_tools segun la model card) lo hace util como primera capa que decide si una consulta requiere llamar a una herramienta o responder directamente.
- Generacion asistida de codigo en entornos sin conexion: el modelo ha sido calibrado con instrucciones de codigo Python y puede integrarse en editores o scripts locales para autocompletado y explicacion de fragmentos.
- Prototipado rapido de asistentes conversacionales en ingles: la licencia Apache 2.0 y el formato GGUF permiten desplegar un chatbot ChatML en Open WebUI o Jan para pruebas internas sin coste de API.
- Evaluacion y benchmarking de cuantizaciones: al publicarse junto a las variantes K estaticas, este repositorio sirve para comparar la calidad de IQ4_NL, IQ4_XS e IQ3_M frente a Q4_K_M y Q8_0 en tareas de tool calling.
- Educacion e investigacion en modelos pequenos: util como caso de estudio de merge de modelos Qwen2.5-3B y de cuantizacion iMatrix con corpus hibrido.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base antes de la cuantizacion, copiados de la model card de Nanthasit/sakthai-context-3b-merged-v2 (ejecutados el 2026-12-18 en Kaggle Tesla T4 en float16). No se han publicado resultados especificos de los archivos GGUF cuantizados en la informacion disponible.

| Benchmark | Metrica | Tamano | Resultado |
|---|---|---|---|
| sakthai-bench-v2 | seleccion de herramientas, argumentos, irrelevancia (41 herramientas held-out) | 500 | 88,4% (multiset-selection-v2) |
| BFCL v3 | function calling externo (non-live AST + irrelevancia) | 1.240 | seleccion 93,4 / argumentos 70,4 |

Desglose de sakthai-bench-v2 por categoria:

| Categoria | Seleccion | Argumentos |
|---|---|---|
| simple | 142/150 (94,7%) | 48/150 (32,0%) |
| parallel | 126/150 (84,0%) | 51/150 (34,0%) |
| irrelevance_tools | 124/150 (82,7%) | — |
| irrelevance_no_tools | 50/50 (100,0%) | — |
| held-out tools | 35/41 (85,4%) | — |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8-2,5 GB para IQ3_M e IQ4_XS/IQ4_NL en el rango de 2-2,5 GB, mas el espacio de la cache KV para el contexto configurado (hasta 32.768 tokens, que incrementa el consumo de forma proporcional).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para las cuantizaciones IQ4; para contexto completo de 32K conviene 6-8 GB o mas. En GPU de datacenter (A100, H100) el modelo queda muy sobredimensionado en capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun los tags y la model card. El repositorio es compatible con endpoints de inferencia (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v2 (i1-GGUF) | 3,09B | 32.768 | Tool calling / agentes, ingles | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,1B | 32.768 | Instrucciones generales, multilingue | Apache 2.0 | safetensors y GGUF de terceros |
| Llama 3.2 3B Instruct | 3,2B | 128K | Instrucciones generales, tool calling | Llama 3.2 Community License | safetensors y GGUF |
| Phi-3.5-mini-instruct | 3,8B | 128K | Razonamiento e instrucciones | MIT | safetensors y GGUF |

El modelo se posiciona como una variante especializada en tool calling de un Qwen2.5-3B, con una ventana de contexto inferior a Llama 3.2 3B y Phi-3.5-mini (128K frente a 32K) pero con evaluaciones especificas de function calling publicadas (BFCL v3 y sakthai-bench-v2). No se dispone de comparativas directas con esos modelos en los mismos benchmarks dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen2.5-3B-Instruct y entrenarse principalmente en ingles, es previsible un sesgo hacia contenido y convenciones angloparlantes.
- Riesgo de alucinacion: como todo modelo de 3B, puede generar llamadas a herramientas inexistentes o argumentos incorrectos; los resultados de argumentos en sakthai-bench-v2 (32-34% en categorias simple y parallel) indican que la generacion de argumentos es el punto debil y requiere validacion en produccion.
- Limitaciones de contexto e idioma: contexto maximo de 32.768 tokens (inferior a alternativas de 128K) y soporte declarado unicamente de ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del linaje Qwen2.5-3B-Instruct.
- Caveats de produccion: los benchmarks publicados corresponden al modelo base en float16, no a los GGUF cuantizados; la cuantizacion IQ3_M puede degradar especialmente la precision en argumentos JSON. La fecha de creacion del repositorio (2026-12-20) y el escaso historial (0 likes) sugieren un proyecto reciente con poca validacion de la comunidad.
- El modelo no dispone de capacidades de vision ni audio segun la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-i1-GGUF
- Modelo base: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Variante con cuantizaciones K estaticas: https://huggingface.co/ggufvault/sakthai-context-3b-merged-v2-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de evaluacion sakthai-bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- llama.cpp: https://github.com/ggml-org/llama.cpp
