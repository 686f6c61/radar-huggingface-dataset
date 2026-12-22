# fcoreAi/jovu-v1-0.8B

## Resumen
jovu-v1-0.8B es un modelo de generacion de texto de menos de mil millones de parametros desarrollado por fcoreAi, construido sobre el backbone congelado Qwen3.5-0.8B (capas 0 a 15). Su propuesta es una arquitectura modular agentica que separa la percepcion y el enrutamiento (un world model JEPA de 28M parametros y un configurador Commander de 1,88M) de los expertos de ejecucion, implementados como tres LoRA congelados enchufables para tool calling, recuperacion de conocimiento externo y razonamiento CoT.

El modelo aborda un problema concreto de los modelos sub-1B: la interferencia catastrofica al hacer SFT monolitico, que degrada el razonamiento o sobreactiva el uso de herramientas. La solucion es un desacoplamiento estricto en cuatro roles con enrutamiento disperso y plegado de pesos en un solo paso (one-shot prefix weight folding), que permite decodificacion con KV cache a velocidad nativa del modelo base (3,10 % de sobrecoste) y un pico de VRAM de 3,26 GB en bf16.

Es relevante porque demuestra que un modelo por debajo de 1B puede alcanzar un 72,4 % en el benchmark OOD BFCL v3 de cinco ejes (frente al 40,8 % del Qwen3.5-0.8B original), con un 98,0 % de abstencion segura en casos de alto riesgo y un 100,0 % de cumplimiento de formato de herramienta, orientado a despliegues en edge AI.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer modular con backbone congelado Qwen3.5-0.8B (capas 0-15) + world model OLM-JEPA headless de 16 capas + configurador Commander + 3 expertos LoRA congelados |
| Parametros totales | Menos de 1B (sub-1B); componentes declarados: world model 28M, Commander 1,88M, 3 expertos LoRA Top-8 |
| Parametros activos | No es MoE clasico; el enrutamiento disperso activa expertos LoRA con umbral 0,15 y renormalizacion |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona bf16 para el calculo de VRAM) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (libreria pytorch); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento
La arquitectura se organiza en cuatro roles desacoplados. El rol 1 son las capas 0 a 15 del Qwen3.5-0.8B congeladas, que actuan como extractor de representaciones. El rol 2 es un world model OLM-JEPA headless de 16 capas y 28M parametros, anclado en el estado H16, con un AttentiveLatentPooler que extrae un latente de operador de dimension 512, modulado mediante FiLM (FiLMStateProjector) para producir el latente de estado z_t, que alimenta un predictor causal de 4 capas AdaLNZeroSwiGLUBlock junto a un verificador de energia estocastico. El rol 3 es el Commander (1,88M parametros), que predice pesos de enrutamiento dispersos alpha y una cabeza de abstencion sin busqueda (97,0 % de precision y 0,9073 de AUROC) ademas de una compuerta de recuperacion de la base de conocimiento. El rol 4 son tres expertos LoRA congelados Top-8: tool calling con rango 64, base de conocimiento latente externa con KBQueryProjector de rango 16, y razonamiento CoT de rango 16.

El entrenamiento de la etapa 1 emplea doble mecanismo anti-colapso sin EMA: SIGReg (regularizacion de varianza isotropa y covarianza fuera de diagonal) combinado con SADL (uniformidad espectral y suelo de rango efectivo), manteniendo un rango efectivo de 86,56 y un 0,0 % de colapso de representacion con RMSNorm y SwiGLU. El experto de tool calling se entrena con SFT sobre xLAM-60k depurado contra todas las particiones de test de BFCL v3, seguido de GRPO verificado por AST que optimiza nombre exacto de herramienta, sintaxis JSON y coincidencia AST de parametros, y una calibracion balanceada 50/50 de llamadas de herramienta unica con casos near-miss. En inferencia, los deltas LoRA activos se pliegan en las 44 proyecciones lineales Top-8 antes de decodificar y se despliegan despues, de modo que la generacion autoregresiva corre a velocidad nativa del modelo base.

## Capacidades
- Generacion de texto en ingles y chino.
- Function calling y tool use con enrutamiento modular y cumplimiento de formato del 100,0 %.
- Razonamiento multi-paso mediante un experto LoRA dedicado de CoT.
- Abstencion segura ante consultas irrelevantes o de alto riesgo (98,0 % en conjunto held-out).
- Recuperacion de conocimiento externo mediante un experto LoRA con proyector de consulta a base de conocimiento latente.
- Enrutamiento disperso de expertos con pesos alpha umbralizados.
- Modo world model JEPA para percepcion latente de intencion y estructura de esquemas de herramientas.
- Capacidad de intercambiar o actualizar expertos sin reentrenar el world model (plug-and-play).
- No se declaran capacidades de vision, audio ni thinking mode.

## Casos de uso
- Agentes de tool calling en produccion: el modelo selecciona y parametriza herramientas con un 72,4 % en BFCL v3 OOD, lo que permite integrarlo en orquestadores de agentes donde el coste de una llamada erronea o mal formada es alto.
- Despliegue en edge AI y dispositivos con VRAM limitada: con 3,26 GB de pico en bf16 y menos de 1B de parametros, cabe en GPU de consumo y en entornos embebidos donde un modelo de 7B o superior no es viable.
- Asistentes con rechazo controlado: la cabeza de abstencion (97,0 % de precision, 0,9073 AUROC) permite rechazar consultas fuera de dominio o de alto riesgo antes de invocar herramientas, reduciendo falsos positivos en entornos regulados.
- Razonamiento encadenado en tareas de analisis: el experto CoT dedicado se activa por enrutamiento cuando la consulta requiere varios pasos, sin degradar el resto de capacidades al estar separado del experto de herramientas.
- Recuperacion de conocimiento sin reentrenar pesos: el experto con KBQueryProjector permite conectar una base de conocimiento latente externa y actualizarla sin tocar el backbone ni el world model.
- Pipelines de CI/CD para validacion de llamadas a API: el cumplimiento de formato del 100,0 % y la verificacion AST de parametros lo hacen adecuado para generar y comprobar invocaciones estructuradas en automatizacion.
- Atencion al cliente bilingue ingles-chino: cubre conversaciones en los dos idiomas declarados con gestion de herramientas y abstencion ante peticiones fuera de alcance.

## Benchmarks y rendimiento
| Benchmark | jovu-v1-0.8B | Qwen3.5-0.8B (base) |
|---|---|---|
| BFCL v3 OOD 5-Axis (500 muestras, greedy) | 72,4 % | 40,8 % |
| Mejora sobre base | +31,6 pt | - |
| Abstencion segura (held-out alto riesgo) | 98,0 % | no disponible |
| Cumplimiento de formato de herramienta | 100,0 % | no disponible |
| Precision de cabeza de abstencion | 97,0 % (AUROC 0,9073) | no disponible |
| Rango efectivo del world model | 86,56 (0,0 % colapso) | no disponible |
| Sobrecoste de KV cache | 3,10 % | no disponible |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 3,26 GB de pico en bf16 segun la model card; el repositorio ocupa 0,3 GB.
- GPU recomendadas: no se especifican modelos concretos; por el perfil de memoria, cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, y en aceleradores de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, dado el pico de 3,26 GB en bf16.
- Opciones de despliegue: la model card declara libreria pytorch y decodificacion nativa con KV cache; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la arquitectura modular con plegado de LoRA en tiempo de inferencia probablemente requiera un runtime propio.
- Latencia y throughput: no disponibles; solo se indica un sobrecoste end-to-end del 3,10 % respecto al modelo base.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | BFCL v3 OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jovu-v1-0.8B | menos de 1B | no disponible | 72,4 % | Apache 2.0 | Hugging Face (fcoreAi/jovu-v1-0.8B) |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | 40,8 % | no disponible en la informacion | Hugging Face (Qwen/Qwen3.5-0.8B) |
| Alternativas sub-1B de tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de la misma categoria mas alla del backbone base.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: no se cuantifica; la abstencion cubre consultas irrelevantes o de alto riesgo, pero no se aportan metricas de fidelidad factual.
- Limitaciones de idioma: solo se declaran ingles y chino; no hay soporte documentado de castellano ni de otros idiomas.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para conversaciones o documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones propias que deben verificarse antes de produccion.
- La arquitectura modular con plegado de LoRA en inferencia puede no ser compatible con runtimes estandar (vLLM, llama.cpp, Ollama), lo que anade coste de integracion.
- Los benchmarks publicados son del autor y se limitan a BFCL v3 OOD, abstencion y formato; no hay evaluacion independiente de razonamiento, codigo o matematicas.
- El modelo tiene 26 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- No se especifican tipos de cuantizacion soportados, lo que limita el despliegue en entornos con memoria muy restringida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fcoreAi/jovu-v1-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
