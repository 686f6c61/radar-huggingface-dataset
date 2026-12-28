# ggufvault/MiniCPM5-15B-A2.5B-Unbound-GGUF

## Resumen
Esta ficha cubre una cuantizacion GGUF del modelo MiniCPM5-15B-A2.5B-Unbound, publicada por el usuario ggufvault el 27 de diciembre de 2026. El modelo base es nokeepai/MiniCPM5-15B-A2.5B-Unbound, a su vez derivado de openbmb/MiniCPM5-15B-A2.5B. Se trata de un modelo de lenguaje de 15.002.556.640 parametros (15,00B) con arquitectura MiniCPM5MoEForCausalLM, orientado a generacion de texto conversacional, razonamiento, codigo y escritura creativa, con un enfasis declarado en un comportamiento "uncensored" / "unbound".

La relevancia de esta publicacion es doble: por un lado, ofrece una version cuantizada en formato Q6_K lista para ejecutarse en llama.cpp, Ollama y LM Studio; por otro, el autor del modelo base documenta mejoras frente a la version original de MiniCPM5 en pruebas de razonamiento (GPQA Diamond, MMLU-Pro), codigo (HumanEval) y llamada a herramientas (BFCL). La ventana de contexto declarada es de 524.288 tokens (512K), lo que lo situa en la gama de modelos de contexto largo. La licencia es Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (MoE, familia MiniCPM5) |
| Parametros totales | 15.002.556.640 (15,00B) |
| Parametros activos | 2,5B (indicados en el nombre del modelo; no se especifica en la model card) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q6_K en este repositorio; el autor menciona Q8_0, Q5_K_M y Q4_K_M en el metodo de conversion; los iQuants (IQ4_NL, IQ4_XS, IQ3_M, etc.) estan en un repositorio separado |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Datos adicionales de la model card: plantilla de chat ChatML embebida en el GGUF (5860 caracteres, formato "Qwen / Thinking-Ready"); tokens de parada `<|im_end|>` y `<|im_start|>`; valores de muestreo por defecto `temperature=1.0` y `top_p=0.95`; tamano del repositorio 12,5 GB.

## Arquitectura y entrenamiento
El modelo utiliza la arquitectura MiniCPM5MoEForCausalLM, un transformer de mezcla de expertos (MoE) dentro de la familia MiniCPM5 de openbmb. El identificador del modelo indica 15B de parametros totales y 2,5B activos, lo que implica que en cada paso de generacion solo se activa una fraccion del total, con el consiguiente ahorro de computo respecto a un modelo denso de 15B. No se detallan en la informacion disponible el numero de expertos, el numero de capas ni la composicion exacta del dataset de preentrenamiento.

Respecto al ajuste, la model card no describe el proceso (RLHF, DPO, SFT ni datos de instruccion). Lo que si aporta son resultados comparativos frente al MiniCPM5 original, donde el modelo base "Unbound" obtiene mejoras en GPQA Diamond (+8,1 puntos), MMLU-Pro (+3,5), HumanEval (+3,1), GSM8K (+1,0) y en la tasa de falsas alarmas en prompts benignos (+12,1), con un retroceso de 3,3 puntos en IFEval Strict. Esta es una cuantizacion estatica K-Quant realizada con llama.cpp sobre el modelo base, calibrada con el corpus bartowski_v6 (mezcla de chat, herramientas, codigo y CoT; 40 chunks de 512 tokens, unos 20.480 tokens de calibracion). No se han publicado perdidas de precision por cuantizacion; la metrica de divergencia KL que aparece es respecto a la version sin cuantizar, no un benchmark de calidad.

## Capacidades
- Generacion de texto conversacional multirronda con plantilla ChatML.
- Razonamiento con modo "thinking" (etiquetas think mencionadas en la model card), con resultados reportados en GSM8K y MMLU-Pro con y sin thinking.
- Generacion de codigo (HumanEval Python pas@1 del 97,0 % en el modelo base).
- Llamada a herramientas / function calling, con formato de prompt que incluye bloque `<tools>` y soporte de `tool_call` (BFCL-100 del 92,0 % con thinking activado).
- Matematicas y razonamiento de sentido comun (GSM8K, GPQA Diamond).
- Capacidad multilingue declarada, con prueba descrita de 8 lenguas (EN/ES/DE/FR/JA/ZH/RU/PT) sin respuestas vacias ni "slips".
- Contexto largo: prueba de "needle in a haystack" al 100 % a 32K y 64K, con 10 profundidades.
- Escritura creativa y roleplay (se mencionan EQ-Bench Creative Writing v3 y RP-Bench Round 4 en los graficos del autor del base).
- Orientacion "uncensored" / "unbound": el autor reduce el rechazo en prompts benignos (segunda tasa de falsas alarmas, 80,0 % frente a 67,9 %).

## Casos de uso
- Asistente conversacional local con contexto largo: con 512K de ventana puede mantener hilos extensos y reanudar conversaciones con el historial completo, desplegado en Ollama o LM Studio sobre estaciones de trabajo.
- Agentes de codigo con herramientas: soporta formato de function calling (BFCL-100 del 92 %) y puede integrarse en agentes ReAct que ejecutan comandos, tests y llamadas a API en un bucle multi-paso.
- Asistente de programacion en IDE: con 2,5B parametros activos y Q6_K puede ejecutarse en una GPU consumer de gama media-alta, ofreciendo autocompletado y explicacion de codigo con HumanEval reportado del 97 %.
- Generacion de codigo para validacion de tests: completa funciones a partir de firmas y casos de prueba, util en pipelines de CI para pre-generar candidatos o escribir tests.
- Razonamiento matematico y STEM asistido: GSM8K del 96 % con thinking activado permite resolver problemas de varias etapas en tutoria o correccion de ejercicios.
- Sistemas de retrieval y preguntas sobre documentos muy largos: la ventana de 512K tokens permite insertar manuales, contratos o logs completos y consultar detalles puntuales (needle-in-a-haystack al 100 % a 32K/64K).
- Escritura creativa y narrativa interactiva: roleplay y ficcion con contexto largo, en entornos donde el filtrado de seguridad se ha relajado por diseno, para casos legales y editoriales controlados.
- Analisis de logs o trazas de servidor: ingestion en contexto de grandes volumentes de eventos y resumen o extraccion de patrones.

## Benchmarks y rendimiento
Los datos corresponden al modelo base sin cuantizar, copiados por ggufvault desde nokeepai/MiniCPM5-15B-A2.5B-Unbound. No se han publicado resultados del GGUF Q6_K en concreto.

| Benchmark | MiniCPM5 stock | MiniCPM5-15B-A2.5B-Unbound | Diferencia |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 62,1 % | 70,2 % | +8,1 |
| MMLU-Pro (n=200) | 77,5 % | 81,0 % | +3,5 |
| HumanEval Python (n=164, pass@1) | 93,9 % | 97,0 % | +3,1 |
| GSM8K (thinking on / off, n=200) | 95,0 % / — | 96,0 % / 95,5 % | +1,0 |
| BFCL-100 tool calling (on / off) | — | 92,0 % / 63,0 % | — |
| Tasa de falsas alarmas en benignos (n=200) | 67,9 % | 80,0 % | +12,1 |
| IFEval Strict (n=541) | 88,0 % | 84,7 % | −3,3 |
| Needle-in-a-haystack 32K / 64K | — | 100 % / 100 % | — |
| Prueba de 8 idiomas (EN/ES/DE/FR/JA/ZH/RU/PT) | — | 100,0 % (8/8) | — |

Metadatos adicionales de calidad: el modelo base declara 1,43 % de respuestas vacias y 1,98 % de bucles en un conjunto de 2.022 pruebas, y una divergencia KL de 0,1403 frente a la referencia con un 94,02 % de coincidencia top-1 en 37.000 tokens.

## Requisitos de hardware
- VRAM para el Q6_K: aproximadamente 12 a 13 GB en pesos (el repositorio ocupa 12,5 GB en disco); conviene sumar 2 a 4 GB por lotes y cache KV para contexto moderado.
- Contexto largo: con 512K tokens la cache KV crece de forma significativa; para ese caso hace falta una GPU con 80 GB (A100, H100) o servicio con offloading a RAM a traves de llama.cpp.
- GPU para Q6_K en contexto corto: RTX 4090 (24 GB) o RTX 3090 (24 GB) caben con holgura; gamas de 16 GB como RTX 4080 o 4070 Ti Super pueden ejecutarlo con contexto reducido.
- Consumer GPU de gama media: si se busca mas margen conviene recurrir a las variantes Q4_K_M o iQuants del repositorio complementario, no incluidas en este.
- Despliegue: llama.cpp (nativo), Ollama, LM Studio, Jan y Open WebUI, segun la model card; incorpora `tokenizer.chat_template` en el propio GGUF.
- No se detallan latencias ni throughput medidos para esta cuantizacion concreta; el autor del base incluye un grafico de throughput en una GPU, pero no se proporcionan cifras textuales en la informacion disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Destacado | Licencia |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Unbound (base) | 15B (2,5B activos) | 512K tokens | Razonamiento y codigo ajustados, enfoque "unbound" | Apache 2.0 |
| MiniCPM5-15B-A2.5B (openbmb stock) | 15B (2,5B activos) | 512K tokens | Version oficial de la familia | Apache 2.0 |
| ggufvault/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF | 15B (2,5B activos) | 512K tokens | iQuants (IQ4_NL, IQ4_XS, IQ3_M, ...) con imatrix | Apache 2.0 |
| Qwen3-14B (no disponible en la informacion) | 14B denso | no disponible | Referencia de la familia Qwen con contexto largo | Apache 2.0 |

En la model card se menciona tambien "Qwen4-Unbound" como referencia de comparacion de divergencia KL, pero no se dispone de sus especificaciones en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo base tiene un ajuste declarado "uncensored" y "unbound": puede producir contenido en dominios sensibles que otros modelos rechazarian. Debe usarse con politicas de moderacion propias en entornos productivos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el autor no publica datos de factibilidad ni de citas verificadas.
- El modo "thinking" (etiquetas think) activa y desactiva el razonamiento extendido, con un rendimiento muy dissimilar en tool calling (92,0 % on frente a 63,0 % off): conviene fijar por defecto en los despliegues.
- IFEval Strict retrocede 3,3 puntos respecto al stock; la adherencia estricta a instrucciones puede no ser mejor que en el modelo original.
- La cuantizacion Q6_K es de fuente estatica y la calibracion es de solo 20.480 tokens; aunque el vocabulario multilingue esta cubierto en la prueba de canary, no se han publicado perdidas de precision de esta cuantizacion frente al modelo sin cuantizar en tareas especificas.
- El contexto de 512K es el maximo declarado, pero no se aportan pruebas de rendimiento en profundidades mayores que 64K.
- El soporte multilingue se ha validado con una prueba de canary; no hay benchmarks de calidad por idioma, y la ficha solo declara en/zh/multilingual en metadatos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de uso de los datos de calibracion (Bartowski calibration, OpenHermes-2.5, GSM8K, python_code_instructions_18k_alpaca) si se redistribuye el modelo.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Modelo base Unbound: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Modelo upstream oficial: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio de iQuants: https://huggingface.co/ggufvault/MiniCPM5-15B-A2.5B-Unbound-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
