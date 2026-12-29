# ggufvault/VibeThinker-1.5B-GGUF

## Resumen

VibeThinker-1.5B-GGUF es la version cuantizada en formato GGUF del modelo WeiboAI/VibeThinker-1.5B, publicada por el repositorio ggufvault. Se trata de un modelo de lenguaje de 1,78 mil millones de parametros con arquitectura Qwen2ForCausalLM, orientado a generacion de texto con enfasis en razonamiento matematico, codigo y conversacion, segun las etiquetas del repositorio (math, code, gpqa, conversational). Su linaje parte de Qwen2.5-Math-1.5B, lo que explica la especializacion en tareas de razonamiento numerico y simbolico.

La relevancia de esta publicacion esta en que ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sobre hardware de consumo. Con una ventana de contexto declarada de 131.072 tokens y licencia MIT, el modelo resulta atractivo para despliegues locales de razonamiento y codigo sin dependencia de APIs externas.

El repositorio tiene 6,2 GB de tamano total, acumula 2.846 descargas y su ultima actualizacion data del 28 de diciembre de 2026. La conversacion se formatea con plantilla ChatML heredada del modelo base, con soporte de llamadas a herramientas mediante bloques tool_call.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio aparte) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (transformers, llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de tipo Qwen2ForCausalLM, con 1,777.088.000 parametros, derivada de Qwen/Qwen2.5-Math-1.5B a traves de WeiboAI/VibeThinker-1.5B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; la model card unicamente referencia las figuras y benchmark del modelo upstream sin detallarlos.

Las cuantizaciones se generaron mediante conversion estatica K-Quant con llama.cpp. La calibracion emplea el corpus "bartowski_v6" en su variante GGUFVault v6 Hybrid, que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multiturno, llamadas a funciones, razonamiento matematico encadenado y fragmentos de codigo. La plantilla Jinja2 de chat viene embebida en los metadatos del GGUF (tokenizer.chat_template) y esta lista para usar con la opcion --jinja.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento matematico paso a paso, con instruccion por defecto de colocar la respuesta final en \boxed{}.
- Generacion y asistencia de codigo, reforzada por el corpus de calibracion con instrucciones de Python.
- Soporte de tool calling / function calling mediante etiquetas XML tool_call con argumentos en JSON.
- Soporte de agentes basicos y razonamiento multi-paso enmarcado en cadena de pensamiento.
- Capacidad de contexto largo de hasta 131.072 tokens.
- Etiquetas think mencionadas en las etiquetas del modelo como parte del perfil de razonamiento; la model card no detalla su comportamiento.
- Capacidades de vision, audio o multilingues: no disponibles (solo ingles declarado).

## Casos de uso

- Asistencia matematica local: el modelo puede resolver problemas de algebra, aritmetica y problemas de palabras ejecutando razonamiento paso a paso y devolviendo resultados en \boxed{}, lo que permite integrarlo en herramientas de estudio sin conexion.
- Generador de codigo en entornos sin red: con cuantizaciones Q4_K_M y Q5_K_M cabe en GPU de consumo y puede usarse en editores como continuacion o explicacion de codigo Python en maquinas aisladas.
- Chatbot de atencion tecnica en ingles: la ventana de 131.072 tokens permite mantener conversaciones extensas con mucho historial de contexto, util en soporte de productos con documentacion larga.
- Orquestacion de agentes con tool calling: la plantilla embebida define el formato tool_call, de modo que el modelo puede invocar funciones externas (busquedas, calculadoras, APIs) desde frameworks basados en OpenAI-compatible endpoints.
- Evaluacion educativa automatizada: permite generar explicaciones y soluciones verificables para preguntas tipo GPQA o problemas de matematicas, con la respuesta final aislada para su correccion automatica.
- Prototipado rapido en Ollama o LM Studio: al estar empaquetado en GGUF, un desarrollador puede descargar el modelo y probar flujos de razonamiento o codigo en minutos sin infraestructura adicional.
- Investigacion sobre cuantizacion: la disponibilidad de Q8_0, Q6_K, Q5_K_M y Q4_K_M permite estudiar la degradacion de precision en tareas de razonamiento matematico comparando variantes sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye dos imagenes de resultados copiadas de WeiboAI/VibeThinker-1.5B (referencia pre-cuantizacion), pero sus valores no estan reflejados como texto en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada por tamano de pesos): Q8_0 en torno a 1,9 GB, Q6_K en torno a 1,5 GB, Q5_K_M en torno a 1,3 GB y Q4_K_M en torno a 1,0 GB, mas overhead de contexto KV.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM como GTX 1650, RTX 3050, RTX 4060 o superiores; incluso en CPU con llama.cpp con Q4_K_M.
- GPU recomendadas: RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090, A100 o H100 para mayor velocidad de generacion; el modelo es pequeno para accelerators de datacenter.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; tambien es compatible con endpoints OpenAI-like (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| VibeThinker-1.5B-GGUF | 1,78B | 131.072 | MIT | GGUF (Q8_0 a Q4_K_M) | Cuantizacion de terceros, enfoque math/code |
| Qwen2.5-Math-1.5B | 1,5B aproximadamente | 4.096 (no confirmado en la informacion) | Apache 2.0 (no confirmado aqui) | safetensors y GGUF de la comunidad | Modelo upstream de la familia; datos de licencia no presentes en la informacion proporcionada |
| WeiboAI/VibeThinker-1.5B | 1,78B | 131.072 segun esta ficha | MIT segun esta ficha | safetensors | Modelo base sin cuantizar |
| Otros modelos 1-2B (p. ej. Llama 3.2 1B) | 1,2B | 128K | Llama License | GGUF, safetensors | No se incluyen datos en la informacion para comparar rendimiento |

La comparativa con modelos de la misma categoria no puede completarse con numeros porque no hay datos de benchmarks en la informacion suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card, pero al ser entrenado principalmente en ingles puede presentar sesgos propios de los datasets de chat, codigo y matematicas utilizados.
- Riesgo de alucinacion: presente en modelos de 1,78B, especialmente en preguntas abiertas o fuera de dominio; la naturaleza especializada en math/code no garantiza fiabilidad en otros temas.
- Idioma: oficialmente solo ingles; cualquier uso en castellano puede degradar la calidad y no esta soportado.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion siempre que se mantenga el aviso de copyright.
- Cuantizacion: las versiones Q4_K_M y Q5_K_M introducen perdida de precision que puede afectar al razonamiento matematico y al tool calling en casos limite; conviene validar en tareas concretas antes de produccion.
- Contexto largo: aunque el modelo declara 131.072 tokens, el comportamiento efectivo a longitudes extremas no esta documentado y la calidad puede degradarse.
- Formato de chat: requiere usar exactamente la plantilla ChatML con los tokens de parada <|im_end|> y <|im_start|>; usar otras plantillas puede producir respuestas mal formadas.
- Es una cuantizacion de terceros (ggufvault) y no cuenta con soporte oficial del autor original del modelo.
- Contenido de la model card: la seccion de plantilla Jinja2 aparece truncada en la informacion disponible, por lo que no se puede verificar el comportamiento completo en todos los modos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VibeThinker-1.5B-GGUF
- Modelo base: https://huggingface.co/WeiboAI/VibeThinker-1.5B
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Repositorio iQuant: https://huggingface.co/ggufvault/VibeThinker-1.5B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset instrucciones de codigo Python: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
