# chenfix/CoCo-Alpha-4B

## Resumen

CoCo-Alpha-4B es un modelo de lenguaje de 4.000 millones de parametros desarrollado por el usuario chenfix, especializado en la mineria de factores alfa (alpha mining) para finanzas cuantitativas. Se construye como un ajuste fino (post-entrenamiento) del modelo Qwen/Qwen3-4B-Thinking-2507 y actua como un agente autonomo que, partiendo de un factor alfa semilla y su puntuacion de backtest, razona sobre los resultados, propone nuevas expresiones de factores, lee la retroalimentacion y refina sus propuestas a lo largo de multiples rondas.

El modelo esta disenado para operar en solitario durante el despliegue, sin orquestacion multi-agente ni memoria externa, lo que simplifica su integracion en pipelines de investigacion cuantitativa. Utiliza un protocolo de evolucion multi-ronda con etiquetas think y llamadas a herramientas (tool calling) para evaluar expresiones de factores mediante un backtester externo que debe implementar el DSL de factores definido en el prompt de sistema.

Su relevancia radica en que demuestra que un modelo de 4B parametros, tras un post-entrenamiento especifico con refuerzo (RL) y destilacion on-policy (OPD), puede superar a modelos mucho mayores como Kimi-K3 en tareas de generacion de factores alfa, tanto dentro como fuera de la ventana de entrenamiento, con resultados de exceso anualizado e information ratio significativamente superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM, 36 capas) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servicio con vLLM) |
| Tipos de cuantizacion | no disponible (pesos en bf16; compatible con cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3ForCausalLM, un transformer decoder-only de 36 capas con 4.000 millones de parametros en precision bf16. Parte del checkpoint Qwen/Qwen3-4B-Thinking-2507, un modelo con modo de razonamiento (thinking) que genera cadenas de razonamiento antes de emitir la respuesta final. Sobre esta base se aplico un post-entrenamiento especifico para la tarea de alpha mining, utilizando tecnicas de aprendizaje por refuerzo (RL) y destilacion on-policy (OPD), segun las etiquetas del repositorio.

El checkpoint publicado corresponde al paso de entrenamiento 450, seleccionado por obtener la mejor puntuacion de validacion. El agente fue entrenado para operar en un bucle de evolucion multi-ronda: recibe un factor semilla con su Information_Ratio_with_cost, razona dentro de etiquetas think, emite llamadas a herramientas con expresiones de factores candidatas, recibe la retroalimentacion del backtester (exito o fallo con el valor del IR) y refina sus propuestas en la siguiente ronda. El protocolo de evaluacion emplea 5 rondas por semilla, como maximo 6 llamadas a herramientas por ronda, decodificacion greedy y una longitud maxima de respuesta de 16.000 tokens. El entrenamiento se realizo sobre datos del mercado de acciones A de China (universo CSI500, ano 2023).

## Capacidades

- Generacion de expresiones de factores alfa en un DSL especifico definido en el prompt de sistema (campos `$` y funciones disponibles).
- Razonamiento multi-paso con modo thinking: el modelo razona dentro de etiquetas think antes de proponer factores.
- Tool calling / function calling: emite bloques de llamada a herramienta con la funcion `evaluate_factor` y sus argumentos (nombre y expresion del factor).
- Agente autonomo de evolucion iterativa: interpreta la retroalimentacion del backtester (exito con valor de IR o fallo con motivo) y refina sus propuestas en rondas sucesivas.
- Razonamiento sobre resultados de backtest: analiza el Information_Ratio_with_cost de los factores propuestos para guiar la siguiente iteracion.
- Capacidad conversacional en ingles con formato de chat (apply_chat_template).
- No dispone de capacidades de vision, audio ni generacion de codigo general fuera del dominio de factores.

## Casos de uso

- Investigacion cuantitativa de factores: el modelo evoluciona factores semilla existentes proponiendo variantes que mejoran el Information_Ratio_with_cost, reduciendo el tiempo de exploracion manual del analista cuantitativo.
- Generacion automatizada de bibliotecas de alfas: en un pipeline que ejecute multiples semillas en paralelo, el agente produce candidatos diversificados que luego se filtran por metricas de backtest (IC, RankIC, IR).
- Integracion en plataformas de backtesting: mediante el protocolo de tool calling, el modelo se conecta a un backtester propio que implemente el DSL de factores y devuelve resultados como mensajes de herramienta, permitiendo ciclos de refinamiento automaticos.
- Exploracion de combinaciones de factores: el agente puede proponer expresiones que combinen campos de precio y volumen (por ejemplo, regresiones beta, z-scores, secuencias) para descubrir relaciones no lineales.
- Prototipado rapido de estrategias: dado un factor con bajo rendimiento, el modelo sugiere modificaciones concretas (cambios de ventana, normalizaciones, combinaciones) que el investigador puede validar en su entorno.
- Servicio como API compatible con OpenAI: desplegado con vLLM y el parser de herramientas hermes, puede integrarse en herramientas internas de investigacion que consuman endpoints compatibles con OpenAI.
- Evaluacion comparativa de agentes: sirve como referencia de un agente monolitico de 4B frente a sistemas multi-agente basados en modelos mayores, con un coste computacional mucho menor.

## Benchmarks y rendimiento

Resultados de evolucion de alfas sobre semillas de test Alpha158 (no vistas en entrenamiento) en el mercado CSI500. Para cada metodo se combinan los 10 mejores alfas por IR en ventana con pesos iguales tras normalizacion z-score; la cartera va larga en el 10% superior de acciones y rebalancea cada 5 dias de trading, con costes de transaccion. En MDD, valores mas cercanos a cero son mejores.

En ventana (2023-01-01 a 2024-01-01, mercado bajista):

| Metodo | AER | IR | MDD | IC | ICIR | RankIC | RankICIR |
|---|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking (base, agente unico) | 0.070 | 0.936 | -0.045 | 0.0322 | 1.952 | 0.0445 | 3.081 |
| Kimi-K3 (agente unico) | 0.126 | 2.358 | -0.018 | 0.0280 | 2.953 | 0.0378 | 3.595 |
| AlphaPROBE (Kimi-K3, multi-agente) | 0.191 | 3.665 | -0.018 | 0.0478 | 3.720 | 0.0560 | 4.487 |
| CoCo-Alpha-4B (este modelo) | 0.582 | 5.433 | -0.021 | 0.1166 | 6.171 | 0.1163 | 4.988 |

Fuera de ventana (2024-02-01 a 2025-12-31, 2024 alcista seguido de 2025 oscilante):

| Metodo | AER | IR | MDD | IC | ICIR | RankIC | RankICIR |
|---|---|---|---|---|---|---|---|
| Qwen3-4B-Thinking (base, agente unico) | -0.207 | -2.537 | -0.407 | 0.0029 | 0.185 | 0.0090 | 0.532 |
| Kimi-K3 (agente unico) | -0.039 | -0.509 | -0.146 | -0.0121 | -0.898 | -0.0082 | -0.552 |
| AlphaPROBE (Kimi-K3, multi-agente) | -0.066 | -0.953 | -0.179 | -0.0016 | -0.131 | 0.0014 | 0.103 |
| CoCo-Alpha-4B (este modelo) | 0.407 | 3.657 | -0.040 | 0.0761 | 4.251 | 0.0617 | 3.948 |

AER: exceso anualizado de rentabilidad; IR: information ratio; MDD: maxima caida; IC/ICIR: information coefficient y su IR; RankIC/RankICIR: rank IC y su IR. El articulo incluye todos los baselines (AlphaAgent, QuantaAlpha, AlphaPROBE con Kimi-K3 y DeepSeek-V4-Pro, y otros agentes de un solo LLM).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en bf16 para los pesos (el repositorio ocupa 8,1 GB); con cuantizacion a 8 bits, alrededor de 4,5-5 GB; con cuantizacion a 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con vLLM y contexto completo de 32.768 tokens; RTX 4090 o RTX 3090 para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (RTX 3070/4060 Ti en adelante con cuantizacion), y en tarjetas de 6 GB con cuantizacion a 4 bits.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--enable-auto-tool-choice --tool-call-parser hermes --reasoning-parser qwen3` y `--max-model-len 32768`), transformers con `AutoModelForCausalLM`, y TGI (el repositorio esta marcado como endpoints_compatible y text-generation-inference). No se documenta soporte explicito de llama.cpp ni Ollama, aunque al estar en safetensors podria convertirse a GGUF.
- Latencia y throughput estimados: no disponibles. La evaluacion usa decodificacion greedy con respuestas de hasta 16.000 tokens, lo que implica generaciones largas por ronda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (IR en ventana / fuera de ventana) | Disponibilidad |
|---|---|---|---|---|---|
| CoCo-Alpha-4B | 4B | 32.768 | Apache-2.0 | 5.433 / 3.657 | Hugging Face (chenfix/CoCo-Alpha-4B) |
| Qwen3-4B-Thinking-2507 (base) | 4B | no disponible en la informacion | Apache-2.0 (modelo base Qwen) | 0.936 / -2.537 | Hugging Face (Qwen/Qwen3-4B-Thinking-2507) |
| Kimi-K3 (agente unico) | no disponible | no disponible | no disponible | 2.358 / -0.509 | no disponible |
| AlphaPROBE (Kimi-K3, multi-agente) | no disponible | no disponible | no disponible | 3.665 / -0.953 | no disponible |

La comparativa se limita al dominio de alpha mining, donde CoCo-Alpha-4B supera tanto a su modelo base como a agentes basados en modelos mayores. No se dispone de datos de comparacion con otros modelos de 4B en tareas generales.

## Limitaciones y advertencias

- El entorno de backtesting (el backend de `evaluate_factor` y los datos de mercado) no se incluye en el repositorio; el agente necesita un backtester que implemente el DSL de factores definido en `system_prompt.txt`.
- El modelo fue entrenado con datos de acciones A de China (CSI500, 2023); otros mercados, universos o frecuencias no han sido evaluados.
- Los resultados de backtest no garantizan rendimiento futuro; el modelo se publica solo con fines de investigacion y no constituye asesoramiento financiero.
- El modelo espera el prompt de sistema y el esquema de herramientas exactos usados en entrenamiento (`system_prompt.txt` y `tool_schema.json`); desviarse de ellos puede degradar el comportamiento.
- Solo soporta ingles como idioma; no hay evaluacion multilingue.
- Riesgo de alucinacion en expresiones de factores: el modelo puede proponer expresiones sintacticamente invalidas o con campos inexistentes, por lo que el backtester debe validar y devolver errores como mensajes de herramienta.
- No hay datos publicados sobre sesgos del modelo fuera del dominio financiero.
- El modelo no ha sido evaluado en tareas generales de generacion de texto, codigo o matematicas; su uso fuera de alpha mining no esta respaldado por resultados.
- La licencia Apache-2.0 permite uso comercial, pero el autor restringe explicitamente el uso a investigacion y advierte que no es asesoramiento de inversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenfix/CoCo-Alpha-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Prompt de sistema: https://huggingface.co/chenfix/CoCo-Alpha-4B/blob/main/system_prompt.txt
- Esquema de herramientas: https://huggingface.co/chenfix/CoCo-Alpha-4B/blob/main/tool_schema.json
- Cita del articulo (BibTeX en la model card): wu2026cocoalpha, titulo "CoCo-Alpha: Continual Co-Evolvin..." (referencia incompleta en la informacion disponible; no se proporciona URL del paper)
