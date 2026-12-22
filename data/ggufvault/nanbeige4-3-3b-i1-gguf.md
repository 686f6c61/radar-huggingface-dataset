# ggufvault/Nanbeige4.3-3B-i1-GGUF

## Resumen

Nanbeige4.3-3B-i1-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4.3-3B, publicada por el usuario ggufvault. Se trata de un modelo de lenguaje de tipo causal (arquitectura NanbeigeForCausalLM) con 4.169.800.704 parametros totales y una ventana de contexto maxima de 524.288 tokens, disenado para generacion de texto, conversacion y uso como agente con soporte de tool calling.

La relevancia de esta publicacion radica en que ofrece cuantizaciones no lineales compactas del tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp e iMatrix, lo que permite ejecutar un modelo de 4,17B parametros con contexto muy largo en hardware de consumo. El modelo base esta publicado bajo licencia Apache 2.0 y soporta ingles y chino.

Esta ficha describe la variante cuantizada i1-GGUF; los datos de arquitectura, entrenamiento y capacidades provienen de la model card del repositorio de cuantizacion y de los metadatos del modelo base, y se indica explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer causal, `custom_code`) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 8,2 GB); libreria declarada: transformers |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Modelo base | Nanbeige/Nanbeige4.3-3B |
| Linea upstream | Nanbeige/Nanbeige4.2-3B |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 8.000 caracteres, compatible con `--jinja` |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Metodo de cuantizacion | IQ no lineales compactas con proteccion de tensores de salida/embedding en Q8_0 |
| Perfil de cuantizacion | Tensor-protegido (`sota_protect`, corpus de referencia `bartowski_v6`) |
| Defaults de muestreo | temperature=0.6, top_p=0.95, top_k=20 |
| Descargas | 1.179 |
| Likes | 0 |
| Creado / actualizado | 2026-12-13 / 2026-12-22 |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura NanbeigeForCausalLM, un transformer causal con codigo personalizado (`custom_code`), con 4,17B parametros y una ventana de contexto declarada de 524.288 tokens. La model card de esta variante cuantizada no detalla la composicion interna de capas, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

Lo que si documenta el repositorio es el proceso de cuantizacion: las cuantizaciones IQ se generaron con llama.cpp usando iMatrix y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought). La composicion del dataset de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibracion. Se aplica proteccion de tensores de salida y embedding en Q8_0 para preservar la calidad en las capas mas sensibles. La plantilla de chat ChatML se copia del modelo base e incluye soporte para tool calling en formato XML o JSON dentro de etiquetas `tool_call`.

## Capacidades

- Generacion de texto en ingles y chino.
- Conversacion multi-turno con plantilla ChatML y soporte de modo thinking (la plantilla se declara "Thinking-Ready").
- Tool calling / function calling: la plantilla define un bloque `<tools>` con firmas JSON y permite devolver llamadas en formato XML o JSON dentro de etiquetas `tool_call`.
- Uso como agente: la plantilla incluye instrucciones para explorar herramientas, pedir parametros faltantes y resumir resultados historicos, lo que facilita flujos multi-paso.
- Razonamiento matematico y de cadena de pensamiento: el corpus de calibracion incluye GSM8K y CoT, lo que sugiere soporte para tareas de razonamiento, aunque no se publican resultados de benchmarks.
- Generacion de codigo: el corpus de calibracion incluye instrucciones de codigo Python, lo que indica capacidad para tareas de programacion.
- Contexto muy largo: hasta 524.288 tokens, adecuado para documentos extensos y conversaciones largas.
- Capacidades multimodales: no disponibles; la propia plantilla emite un aviso de que el modelo no tiene capacidad de entrada multimodal.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 524.288 tokens de ventana, manteniendo el historial completo de la interaccion sin truncar.
- Agentes con herramientas en local: su soporte de tool calling en formato XML/JSON y la plantilla orientada a agentes permiten integrarlo en flujos donde el modelo decide que funcion invocar y con que argumentos.
- Asistente de codigo en el IDE: con 4,17B parametros y cuantizacion IQ4, puede ejecutarse en una GPU de consumo y ofrecer autocompletado y generacion de fragmentos de codigo en local.
- Analisis de documentos extensos: la ventana de 512K tokens permite resumir, extraer informacion o responder preguntas sobre libros, informes o bases de codigo completas en una sola pasada.
- Razonamiento matematico asistido: el modelo fue calibrado con GSM8K y datos de chain-of-thought, por lo que es adecuado para resolver problemas paso a paso en un entorno local.
- Despliegue en entornos con privacidad estricta: al ejecutarse con llama.cpp, Ollama o LM Studio, los datos no salen de la maquina, lo que encaja en escenarios con requisitos de confidencialidad.
- Prototipado rapido de chatbots bilingues (ingles/chino): la plantilla ChatML y el soporte de ambos idiomas facilitan experimentos sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una etiqueta `eval-results` y un corpus de calibracion con GSM8K y codigo, pero no incluye tablas de resultados (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un modelo de 4,17B parametros en IQ4 ocupa aproximadamente 2,5-3 GB de pesos, mas el coste del contexto KV, que crece con la ventana de 512K tokens.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, aunque el contexto largo puede exigir mas memoria.
- Cabe en consumer GPU: si, previsiblemente en tarjetas con 8 GB o mas para cuantizaciones IQ4 y contextos moderados; para contexto muy largo se necesita mas VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; tambien compatible con endpoints y con la libreria transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (3-4B parametros, licencia permisiva, soporte de tool calling) con modelos como Qwen2.5-3B o Llama-3.2-3B, pero no hay datos en la informacion disponible para comparar parametros, contexto, rendimiento ni disponibilidad de forma rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al estar entrenado en ingles y chino, puede presentar sesgos derivados de esos corpus.
- Riesgo de alucinacion: no se cuantifica; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en tareas de razonamiento o codigo.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado. La ventana de 512K tokens es nominal y el rendimiento efectivo en contextos muy largos no esta verificado con benchmarks.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Nanbeige/Nanbeige4.3-3B y del codigo personalizado (`custom_code`) asociado.
- Caveats para produccion: las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision respecto al modelo original; para tareas sensibles se recomienda usar Q8_0 o Q6_K. La model card no incluye resultados de evaluacion que cuantifiquen esa perdida. El repositorio tiene 0 likes y 1.179 descargas, por lo que su validacion por la comunidad es limitada.
- La plantilla de chat emite avisos de que el modelo no soporta entrada multimodal; no debe usarse para tareas de vision o audio.

## Enlaces

- Repositorio GGUF cuantizado: https://huggingface.co/ggufvault/Nanbeige4.3-3B-i1-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Linea upstream: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Repositorio de cuantizaciones K-Quants estandar: https://huggingface.co/ggufvault/Nanbeige4.3-3B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
