# measmonysuon/decibel-cio-v4

## Resumen

Decibel-CIO v4 es un ajuste fino de tipo LoRA sobre el modelo destilado `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` (arquitectura Qwen2ForCausalLM, 1.777.088.000 parametros), desarrollado por el usuario `measmonysuon` y orientado a un nicho muy concreto: la auditoria de riesgo pre-operacion y el razonamiento cuantitativo sobre futuros perpetuos de criptomonedas. El modelo se presenta como un "Chief Investment Officer" y auditor de riesgo que emite una cadena de razonamiento forense dentro de etiquetas `` seguida de directrices de ejecucion estructuradas en JSON.

El ajuste se realizo con MLX LoRA sobre Apple Silicon, con rango 8, escala 20.0, 16 capas y 5,276 millones de parametros entrenables (el 0,297 % del total), sobre un corpus de 4.239 ejecuciones normalizadas de operaciones (3.821 de entrenamiento y 425 de validacion). El entrenamiento fue corto: 120 iteraciones y 209.974 tokens procesados, con una perdida de validacion que bajo de 4.852 a 0.183.

Su relevancia es acotada pero clara: demuestra un flujo de trabajo de especializacion de un modelo pequeno de razonamiento (1,5B destilado de R1) para una tarea de dominio financiero con salida estructurada, y se distribuye bajo licencia Apache 2.0 con soporte para MLX, Ollama y transformers. No obstante, el volumen de datos de entrenamiento es reducido y no se han publicado resultados de benchmarks independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM), base DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.777.088.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso max_seq_length=2048; la ventana nativa del modelo base no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (se mencionan pesos safetensors y un Modelfile para Ollama; no se detallan niveles de cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA fusionado), Modelfile para Ollama; libreria MLX |

## Arquitectura y entrenamiento

El modelo parte de `DeepSeek-R1-Distill-Qwen-1.5B`, un transformer decoder-only de la familia Qwen2 con 1,78B parametros, destilado del modelo de razonamiento DeepSeek-R1. Sobre esa base se aplico un ajuste LoRA con MLX (rank=8, scale=20.0, num_layers=16), lo que deja 5,276 millones de parametros entrenables, es decir, el 0,297 % del total. El optimizador fue Adam con tasa de aprendizaje 2e-5, tamano de lote 4 y longitud maxima de secuencia 2048.

El entrenamiento consistio en 120 iteraciones sobre 209.974 tokens, a unos 821 tokens por segundo en Metal (Apple Silicon). La perdida de validacion evoluciono de 4.852 en la iteracion 1 a 0.196 en la 80 y 0.183 en la 120, con una perdida final de entrenamiento de 0.178. El corpus son 4.239 ejecuciones normalizadas de operaciones con perpetuos (3.821 de entrenamiento y 425 de validacion), emparejadas con razonamiento dentro de etiquetas `` antes de emitir la respuesta final.
- Emision de directrices de ejecucion estructuradas en JSON tras el razonamiento.
- Auditoria pre-operacion ("Pre-Trade Trap Shield"): cribado de entradas LONG/SHORT frente a caidas abruptas, oferta superior, trampas alcistas (mechas de rechazo >= 40 %), financiamiento extremo, muros de spoofing en el libro de ordenes y ruido de entropia de Shannon en L2 (H >= 0.985).
- Analisis adversarial ("Bear Inquisitor"): contraste de tesis alcistas frente a exceso de liquidaciones, toxicidad de seleccion adversa medida con VPIN y regimenes de flujo neto entre TradFi y cripto spot (`SIMULTANEOUS_OUTFLOW`, `TRADFI_HEDGING`, `CRYPTO_PANIC`).
- Calibracion de salidas: validacion de TP/SL direccionales, disciplina de breakeven (bloqueo a +1.40R, captura de banda ambar del 30 %-50 % del punto medio) y atribucion contrafactual post-mortem.
- Soporte de integracion con agentes mediante MCP (endpoint remoto SSE) y con Ollama, MLX y transformers.
- Capacidades multilingues: solo ingles segun la model card.
- No se documentan capacidades de vision, audio ni tool calling nativo mas alla de la integracion MCP.

## Casos de uso

- Auditoria pre-operacion en trading de perpetuos: el modelo recibe senales (RVOL, ADX, mechas, entropia) y emite un veredicto JSON con aprobacion o veto, adecuado porque su entrenamiento se centro explicitamente en este tipo de cribado.
- Filtro de riesgo en pipelines automatizados: puede integrarse como paso de validacion antes de enviar ordenes a un motor de ejecucion, dado que su salida estructurada es parseable.
- Analisis post-mortem de operaciones: revisa ejecuciones pasadas y atribuye causas contrafactuales, util para revisiones de rendimiento de estrategias.
- Agente conversacional conectado por MCP: enlazado al servidor MCP del autor, permite a asistentes como Claude o Cursor consultar riesgo pre-operacion sin alojar el modelo.
- Formacion y simulacion: sirve como auditor adversarial en entornos de simulacion ("Sim Lab") para estresar tesis alcistas antes de operar.
- Prototipado en Apple Silicon: gracias a MLX y su tamano de 1,78B, permite experimentar localmente en un Mac con un flujo de generacion de razonamiento y JSON.
- Despliegue ligero con Ollama: el Modelfile incluido facilita pruebas rapidas en local sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento: perdida de validacion final de 0.183, perdida de entrenamiento final de 0.178 y 209.974 tokens entrenados en 120 iteraciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,78B parametros, en bfloat16 el peso ronda los 3,5 GB, y en cuantizaciones de 8 o 4 bits seria considerablemente menor (estimacion, no dato del autor).
- GPU recomendadas: no se especifican; el autor documenta ejecucion en Apple Silicon (Metal) y con `device_map="auto"` en transformers.
- Cabe en GPU de consumo: si, por el tamano del modelo (1,78B), aunque no se detallan modelos concretos ni requisitos minimos.
- Opciones de despliegue: MLX (`mlx_lm`), Ollama (`Modelfile.v4`), transformers + peft, y servidor MCP remoto del autor.
- Latencia y throughput: el autor reporta aproximadamente 821 tokens por segundo durante el entrenamiento en Apple Silicon Metal; no se documenta throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decibel-CIO v4 | 1,78B | No disponible | Auditoria de riesgo en perpetuos, salida JSON | Apache 2.0 | Hugging Face, Ollama, MLX |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,5B | No disponible en la informacion | Razonamiento general destilado | No disponible en la informacion | Hugging Face |
| Qwen2.5-1.5B | No disponible en la informacion | No disponible en la informacion | Texto general | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido (4.239 ejecuciones) y entrenamiento corto (120 iteraciones, 209.974 tokens), lo que limita la generalizacion fuera del dominio de perpetuos de cripto.
- Solo soporta ingles; no se documentan capacidades en castellano ni otros idiomas.
- Riesgo de alucinacion en las recomendaciones financieras y en la interpretacion de metricas de mercado; no debe usarse como unica base para decisiones de inversion.
- Sesgos potenciales derivados del historial de trading de un unico autor y de un regimen de mercado concreto.
- La model card incluye enlaces a servicios externos y un script de instalacion remoto (`curl | bash`); conviene revisar su contenido antes de ejecutarlo.
- Aunque la licencia es Apache 2.0, el uso comercial en produccion financiera exige validacion independiente y supervision humana; el modelo no sustituye asesoramiento financiero regulado.
- No se documentan niveles de cuantizacion ni requisitos minimos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/measmonysuon/decibel-cio-v4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Dataset: https://huggingface.co/datasets/measmonysuon/decibel-trading-history
- Plataforma Alpha Forge Sim Lab: https://alpha.measmony.me
- Documentacion del cliente V3: https://alpha.measmony.me/doc
- Glosario: https://alpha.measmony.me/doc#glossary
- Endpoint MCP (SSE): https://simlab.measmony.me/mcp/sse
- Repositorio MCP: https://github.com/Measmonysuon/simlab-mcp-for-trading-agents
- Descubrimiento de agentes (llms.txt): https://alpha.measmony.me/llms.txt
- Instalador del cliente V3: https://raw.githubusercontent.com/Measmonysuon/alpha_autonomouse_v3/main/install.sh
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
