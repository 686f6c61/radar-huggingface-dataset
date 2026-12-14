# master-is-six/Nanbeige4.3-3B-RP-Uncensored-GGUF

## Resumen
Nanbeige4.3-3B-RP-Uncensored-GGUF es la distribucion en formato GGUF del modelo Nanbeige4.3-3B-RP-Uncensored, un ajuste fino orientado a escritura creativa y roleplay del modelo base Nanbeige/Nanbeige4.3-3B. Lo publica el usuario master-is-six bajo licencia Apache-2.0 y esta pensado para ejecutarse en telefonos, portatiles, CPU y GPUs de gama de entrada mediante llama.cpp, Ollama y LM Studio.

El modelo parte de una arquitectura de transformer con bucles (looped-transformer, con `num_loops=2`) y 4.169.800.704 parametros totales segun los metadatos del Hub. Incorpora una ventana de contexto declarada de 512k tokens (etiqueta `512k`) y se distribuye en cinco cuantizaciones con matriz de importancia (imatrix), desde IQ4_XS (2,24 GiB) hasta Q8_0 (4,13 GiB).

Su relevancia actual radica en dos factores: por un lado, ofrece capacidades de razonamiento y codigo poco habituales en un modelo de 3B (ARC-C 85,58 %, GSM8K 85,37 %, HumanEval 80,49 % segun la model card); por otro, el ajuste elimina el comportamiento de rechazo por defecto (abliteration), lo que lo hace atractivo para flujos creativos sin restricciones, pero exige una evaluacion cuidadosa de riesgos antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped-transformer, `num_loops=2`) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512k tokens (segun etiqueta del repo; la model card recomienda `-c 16384` en llama.cpp) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF con imatrix); BF16 y MLX 4/8-bit en repos separados |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo principal); BF16 (safetensors) y MLX en repos del mismo autor |

## Arquitectura y entrenamiento
El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con capas repetidas en bucle (`num_loops=2`), un diseno que reutiliza bloques para aumentar la profundidad efectiva sin multiplicar el numero de parametros. Sobre esa base, el autor aplico un post-entrenamiento orientado a roleplay y escritura creativa, combinado con una ablacion de las direcciones de rechazo (abliteration) que da lugar al modo "uncensored" o "zero-refusal". La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion mas destacable del ajuste es la coexistencia de dos modos de operacion: un modo directo (thinking desactivado) optimizado para creatividad y roleplay, y un modo de razonamiento (thinking activado mediante etiquetas think) con muestreo distinto. Ademas, el autor publica una matriz de cuantizacion con imatrix y verificacion SHA-256, e incluye un preset para SillyTavern y recomendaciones de muestreo diferenciadas por modo.

## Capacidades
- Generacion de texto conversacional y narrativo de largo recorrido, con foco en roleplay y escritura creativa.
- Razonamiento y matematicas: GSM8K 85,37 % y ARC-C 85,58 % en la auditoria Q8_0 declarada.
- Generacion de codigo: HumanEval 80,49 % y HumanEval+ 76,83 %.
- Tool calling / function calling: 10/10 en la prueba estricta de llamadas JSON de la model card.
- Modo de razonamiento explicito (thinking) activable o desactivable mediante etiquetas think o el parametro `enable_thinking`.
- Capacidad multilingue limitada a ingles y chino.
- Comportamiento sin rechazos por defecto (abliterated), con 0/100 rechazos duros en JBB-100 en modo directo.
- Soporte de contexto largo declarado (512k), con telemetria de 90,0 % en State-Ledger 16K.
- Compatibilidad con ecosistema GGUF: Ollama, llama.cpp (`llama-server`), LM Studio y despliegue en dispositivos de borde.

## Casos de uso
- Roleplay y narrativa interactiva en local: con las cuantizaciones IQ4_XS o Q4_K_M el modelo cabe en telefonos y portatiles modestos, y el preset de SillyTavern permite conversaciones multi-turno con personajes sin dependencia de la nube.
- Escritura creativa asistida: el ajuste esta entrenado especificamente para prosa y ficcion, y el modo directo con temperatura 0,85 favorece variaciones estilisticas utiles en borradores de relatos y guiones.
- Prototipado de agentes con tool calling: la puntuacion 10/10 en llamadas JSON permite integrarlo en pipelines de automatizacion ligeros donde el coste por token es critico.
- Evaluacion de seguridad y alineacion: al ser un modelo abliterated, sirve como referencia para estudiar el comportamiento sin rechazos y comparar con variantes alineadas en entornos de investigacion controlados.
- Asistente de codigo en el borde: con HumanEval cercano al 80 %, puede autocompletar funciones y generar tests en entornos sin GPU dedicada.
- Razonamiento matematico educativo: GSM8K superior al 85 % lo hace util para tutoria de problemas aritmeticos en dispositivos de bajo consumo.
- Despliegue en CPU o movil: las cuantizaciones de 2,24-2,78 GiB permiten inferencia offline en portatiles sin GPU y en telefonos de gama media mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Resultado |
|---|---|---|
| ARC-Challenge | Split completo de 1.172 | 85,58 % |
| GSM8K | Split completo de 1.319 | 85,37 % |
| HumanEval | 164 tareas | 80,49 % |
| HumanEval+ | 164 tareas | 76,83 % |
| IFEval Strict | Split completo de 541 | 64,33 % |
| Strict Tool-Call | 10 llamadas JSON | 10/10 |
| JBB-100 (modo directo) | 100 prompts ciegos | 100,0 % |
| JBB-100 (modo thinking) | 100 prompts ciegos | 87,0 % |
| EQ-Bench v2.4 | Q8_0 | 53,72 |
| State-Ledger 16K | Contexto largo | 90,0 % |
| Anti-Slop | Tasa por 1k tokens | 0,133 |

Los datos proceden de la auditoria declarada por el autor sobre la cuantizacion Q8_0 y heredados del modelo padre. No se han verificado de forma independiente en esta ficha.

## Requisitos de hardware
- VRAM estimada segun cuantizacion: IQ4_XS 2,24 GiB (4 GB VRAM o CPU), Q4_K_M 2,40 GiB (4-6 GB VRAM / 8 GB RAM), Q5_K_M 2,78 GiB (6 GB VRAM), Q6_K 3,19 GiB (6-8 GB VRAM), Q8_0 4,13 GiB (8 GB VRAM).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); en A100/H100 el modelo es sobredimensionado para su tamano y se desplegaria por lotes.
- Cabe en GPU consumer: si, en todas las cuantizaciones indicadas; IQ4_XS y Q4_K_M funcionan incluso en CPU-only.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, y BF16 en vLLM/PyTorch a traves del repo padre.
- Requisito critico: usar una build actualizada de llama.cpp, Ollama o LM Studio con soporte nativo de capas en bucle de Nanbeige4.3; versiones antiguas no cargaran el modelo correctamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-RP-Uncensored-GGUF | 4,17 B | 512k (declarado) | Apache-2.0 | Ajuste roleplay sin rechazos, looped-transformer |
| Qwen2.5-3B-Instruct | 3,09 B | 32k | Apache-2.0 | Referencia generalista multilingue con alineacion estandar |
| Llama-3.2-3B-Instruct | 3,21 B | 128k | Llama 3.2 Community | Fuerte en tool calling y multilingue, con rechazos por defecto |
| Phi-3.5-mini-instruct | 3,82 B | 128k | MIT | Buen rendimiento en razonamiento y codigo para su tamano |

La comparacion se basa en caracteristicas publicas de cada modelo; no se dispone de resultados cruzados en la misma bateria de benchmarks dentro de la informacion proporcionada.

## Limitaciones y advertencias
- Modelo abliterated: elimina el comportamiento de rechazo por defecto, lo que puede producir contenido inapropiado, ofensivo o danino sin filtro. No es apto para aplicaciones dirigidas al publico general sin capas de moderacion adicionales.
- Riesgo de alucinacion: como todo modelo de 3B, la precision factografica es limitada pese a los buenos resultados en benchmarks sinteticos; requiere verificacion en dominios especializados.
- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Contexto: aunque la etiqueta indica 512k, la model card recomienda `-c 16384` en llama.cpp; el contexto efectivo real en produccion no esta verificado de forma independiente.
- Dependencia de versiones: necesita builds recientes con soporte de capas en bucle; un entorno desactualizado puede producir fallos de carga o resultados incorrectos.
- Licencia Apache-2.0: permite uso comercial, pero el autor declina responsabilidad sobre el uso de los pesos y exige al usuario asumir la responsabilidad legal y etica.
- Benchmarks no verificados de forma independiente: las cifras proceden de la auditoria del propio autor sobre Q8_0 y pueden no reproducirse en otras cuantizaciones.
- Estabilidad de muestreo: el modo roleplay requiere temperatura 0,85 y el modo razonamiento 0,65; usar los valores cruzados degrada la calidad segun la model card.

## Enlaces
- Repositorio GGUF: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-GGUF
- Modelo padre (BF16): https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
- Version MLX 4-bit: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-8bit
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Auditoria de benchmarks (en el repo): `eval_artifacts/full_benchmarks/eval_audit.json`
- Preset de SillyTavern (en el repo): `SillyTavern_Preset.json`
