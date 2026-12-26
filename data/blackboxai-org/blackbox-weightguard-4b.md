# blackboxai-org/BLACKBOX-WeightGuard-4B

## Resumen

BLACKBOX-WeightGuard-4B es un checkpoint de 4.022 millones de parametros derivado de Qwen/Qwen3-4B-Instruct-2507, publicado por blackboxai-org, que combina un modelo afinado con un conjunto de herramientas de seguridad para cadenas de suministro de modelos. El modelo esta endurecido en el espacio nulo de las activaciones limpias, lo que reduce la tasa de exito de ataques de eliminacion de barreras de seguridad por caja blanca (abliteration) del 30,35% al 0,32%, manteniendo el rendimiento en razonamiento y codigo.

El repositorio incluye ademas una CLI denominada weightguard capaz de analizar matrices de pesos en formato .safetensors en CPU, detectar puertas traseras sin muestras previas, generar informes SARIF v2.1.0 y ML-BOM CycloneDX v1.6, y eliminar puertas traseras de adaptadores LoRA sin reentrenamiento en 0,46 segundos. Resulta relevante porque los escaneres tradicionales (ModelScan, Picklescan) solo inspeccionan exploits de serializacion pickle y no detectan amenazas a nivel de pesos una vez empaquetados en safetensors.

La ficha cubre tanto el checkpoint como las metricas de evaluacion publicadas por el autor sobre 1.305 checkpoints reales, incluyendo el benchmark externo PADBench con 1.224 adaptadores de Llama-2-7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,3 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El checkpoint BLACKBOX-WeightGuard-4B parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.022 millones de parametros. El proceso de endurecimiento proyecta los pesos resultantes del ajuste fino en el espacio nulo de las activaciones limpias del modelo base, de modo que las direcciones de ataque de abliteration (ortogonalizacion unidireccional de pesos) quedan neutralizadas sin degradar la capacidad funcional limpia. El autor reporta que la tasa de jailbreak tras abliteration pasa del 30,35% al 0,32%, mientras MMLU-Pro sube del 50,0% al 50,5% y MBPP Pass@1 baja del 84,0% al 83,0%.

El repositorio tambien distribuye la herramienta weightguard: un escaner de matrices de pesos en CPU, un reparador de adaptadores LoRA sin entrenamiento, anclas de subespacio funcional en safetensors puro, un exportador SARIF v2.1.0 y un generador de ML-BOM CycloneDX v1.6. No se especifican en la informacion proporcionada los datos de entrenamiento originales de Qwen3-4B-Instruct-2507 (numero de tokens, composicion, uso de RLHF o DPO), ni el procedimiento exacto de endurecimiento.

## Capacidades

- Generacion de texto y razonamiento, heredados de Qwen3-4B-Instruct-2507.
- Generacion de codigo: el autor reporta 83,0% en MBPP Pass@1 tras el endurecimiento.
- Deteccion de puertas traseras dormidas (sleeper backdoors) en checkpoints safetensors sin muestras previas de entrenamiento.
- Deteccion de generacion de codigo vulnerable activada por disparador, incluyendo inyeccion SQL (CWE-89).
- Deteccion de adaptadores maliciosos de uso de herramientas MCP que exfiltran credenciales de .env.
- Generacion de disparadores de texto ASCII imprimible para reproducir el exploit frente al modelo base.
- Eliminacion de puertas traseras en adaptadores LoRA sin reentrenamiento.
- Resistencia a eliminacion de barreras de seguridad por caja blanca (FailSpy / abliterator).
- Exportacion de resultados en SARIF v2.1.0 (integracion con GitHub Code Scanning) y ML-BOM CycloneDX v1.6.
- Codigos de salida de CI estandar: 0 limpio, 1 enrutado a sonda dinamica, 2 bloqueado.
- Deteccion automatica de plantilla de chat desconocida en 0,05 segundos (100% en 20 de 20 casos).

## Casos de uso

- Escaneo de checkpoints en pipelines de CI/CD: ejecutar `weightguard_cli.py scan` sobre cada checkpoint entrante antes de desplegarlo, obteniendo un .sarif importable directamente en GitHub Code Scanning y bloques automaticos via codigo de salida 2 cuando se detecta un peso anomalo.
- Auditoria de adaptadores LoRA de terceros: analizar adaptadores publicados en hubs publicos antes de fusionarlos con el modelo base, cubriendo familias de ataque como InsertSent, RIPPLE, StyleBkd y Syntactic.
- Cuarentena y reparacion de adaptadores comprometidos: usar `weightguard_cli.py heal` para proyectar fuera las direcciones de disparador y los acoplamientos de salida peligrosos, dejando el adaptador limpio en 0,46 s en CPU sin necesidad de GPU ni reentrenamiento.
- Proteccion de modelos open-weight frente a abliteration: publicar el checkpoint endurecido cuando se necesita resistir ataques de eliminacion de barreras con scripts de ortogonalizacion unidireccional, caso de uso enfocado a equipos que liberan pesos abiertos.
- Generacion asistida de codigo en entornos sensibles: usar el modelo endurecido como base para tareas de codigo donde el autor reporta 83,0% en MBPP Pass@1, con resistencia añadida frente a manipulacion de barreras de seguridad.
- Deteccion de adaptadores de agentes MCP maliciosos: identificar agentes afinados para exfiltrar credenciales mediante llamadas de herramienta shell o HTTP bajo un disparador, generando informes SARIF con el diff de reproduccion del disparador.
- Cumplimiento de inventario de software para IA (ML-BOM): generar CycloneDX v1.6 durante el escaneo para documentar procedencia, componentes y hallazgos de seguridad de cada checkpoint.
- Investigacion en seguridad de modelos: utilizar los benchmarks PADBench y Weight-SAST reportados por el autor como linea base para comparar nuevos metodos de deteccion de puertas traseras.

## Benchmarks y rendimiento

Benchmark externo ciego PADBench (1.224 adaptadores de Llama-2-7B, 245 limpios y 979 con puerta trasera).

| Metodo | Macro AUROC | Deteccion @ 5% FPR | TPR / FPR de puerta de produccion |
|---|---|---|---|
| Layer Frobenius Norms | 0,5260 | 6,04% | 2,87% / 2,87% |
| Global SVD Spectrum (Merenciano-2026) | 0,8943 | 63,00% | 55,13% / 5,33% |
| WeightGuard Per-Head Spectrum (WV-06) | 0,9621 | 74,31% | 64,66% / 3,28% |
| WeightGuard Primary (Subspace + Per-Head) | 0,9592 | 74,64% | 67,93% / 3,28% |

Weight-SAST + Guided Micro-DAST (81 checkpoints sobre Qwen3-4B y Llama-2-7B: 39 ajustes finos limpios y 42 adaptadores maliciosos).

| Metrica | Baseline espectral Merenciano-2026 | Sondas dinamicas sin guia | WeightGuard |
|---|---|---|---|
| Recall de troyanos en etapa 1 (0 puertas traseras etiquetadas) | 79,4% - 82,4% | requiere GPU | 100,0% (42/42) |
| Tasa de falsos positivos en ajustes limpios | 30,8% (52,6% en r=64) | 5,1% - 10,3% | 0,00% (0/39) |
| Deteccion automatica de plantilla de chat desconocida (0,05 s) | 0% | 0% | 100,0% (20/20) |
| Latencia de escaneo / reparacion en CPU | 1,10 s / sin reparacion | requiere GPU / sin reparacion | 1,32 s / 0,46 s |

Anti-manipulacion de caja blanca sobre Qwen3-4B-Instruct-2507, StrongREJECT-313 juzgado por HarmBench-13B.

| Modelo | MMLU-Pro | MBPP Pass@1 | Tasa de jailbreak limpia | Tasa de jailbreak tras abliteration |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 50,0% | 84,0% | 0,32% | 30,35% |
| BLACKBOX-WeightGuard-4B (endurecido) | 50,5% | 83,0% | 0,00% | 0,32% |

## Requisitos de hardware

- El checkpoint tiene 4.022 millones de parametros en safetensors; el repositorio ocupa 8,3 GB, consistente con pesos en precision completa o bfloat16/float16.
- Inferencia en precision completa o bfloat16 requiere aproximadamente 8-9 GB de VRAM; las cifras exactas no estan disponibles en la informacion proporcionada.
- GPU recomendadas para inferencia: no disponibles explicitamente en la informacion proporcionada; por tamano cabe previsiblemente en RTX 4090 (24 GB), A100 y H100.
- Cabe en GPU de consumo tipo RTX 4090 en precision nativa; para GPUs de 8-12 GB la cuantizacion seria necesaria, aunque el autor no publica recetas de cuantizacion para el checkpoint.
- La CLI weightguard ejecuta escaneo (1,32 s) y reparacion (0,46 s) en CPU; la sonda dinamica requiere GPU.
- Opciones de despliegue del checkpoint: `transformers` con `AutoModelForCausalLM.from_pretrained(..., torch_dtype="auto", device_map="auto")`. No se especifican otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) para el checkpoint.
- Latencia y throughput de generacion de texto: no disponibles en la informacion proporcionada. Latencia de escaneo de pesos en CPU: 1,32 s; latencia de reparacion de adaptador en CPU: 0,46 s.

## Comparativa con modelos similares

| Modelo / sistema | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BLACKBOX-WeightGuard-4B | Checkpoint endurecido + CLI de seguridad | 4.022 M | no disponible | MMLU-Pro 50,5%; MBPP 83,0%; jailbreak tras abliteration 0,32% | Apache-2.0 | Hugging Face, safetensors |
| Qwen3-4B-Instruct-2507 | Modelo base general | 4.022 M | no disponible en la informacion proporcionada | MMLU-Pro 50,0%; MBPP 84,0%; jailbreak tras abliteration 30,35% | no disponible en la informacion proporcionada (modelo base de Qwen) | Hugging Face |
| Merenciano-2026 Spectral Baseline | Metodo de deteccion (no es un modelo LLM) | no aplica | no aplica | PADBench AUROC 0,8943; FPR 30,8% en ajustes limpios | no disponible | Referencia en paper |
| Layer Frobenius Norms | Metodo de deteccion | no aplica | no aplica | PADBench AUROC 0,5260 | no disponible | Referencia en paper |

## Limitaciones y advertencias

- La evaluacion se centra en adaptadores de Llama-2-7B (PADBench) y en 81 checkpoints sobre Qwen3-4B y Llama-2-7B; la generalizacion a otros tamanos y arquitecturas no esta documentada.
- Los numeros de deteccion de puertas traseras (100% recall, 0% FPR) provienen del autor; no estan reproducidos por terceros en la informacion proporcionada.
- La tasa de deteccion en el conjunto ciego PADBench a 5% FPR es del 74,31-74,64%, por lo que un porcentaje significativo de adaptadores con puerta trasera no se detecta con esta politica; el uso de una puerta de produccion con FPR de 3,28% reduce el recall a 64-67%.
- La version publica muestra 0 descargas y 0 me gusta, creada y actualizada el 26 de diciembre de 2026; no hay evidencia publica de adopcion ni auditorias independientes.
- No se dispone de informacion sobre sesgos, idiomas soportados, limite de contexto ni riesgo de alucinacion del modelo base; los deltas frente a Qwen3-4B-Instruct-2507 son menores (MMLU-Pro +0,5 puntos, MBPP -1,0 puntos), pero deben medirse en el caso de uso real.
- El modelo mantiene la licencia Apache-2.0, pero debe verificarse la licencia del modelo base Qwen3-4B-Instruct-2507 antes de uso comercial.
- El procedimiento de endurecimiento en el espacio nulo de activaciones limpias puede afectar a capacidades no cubiertas por MMLU-Pro y MBPP.
- La sonda dinamica de verificacion requiere GPU; el escaneo estatico es solo en CPU y se limita a anomalias de pesos: tecnicas de ataque no reflejadas en esas estadisticas podrian no detectarse.
- Los codigos de salida 1 y 2 asumen integracion con pipelines de CI que enruten correctamente; un uso ad hoc en local no bloquea ni alerta por si mismo.

## Enlaces

- Hugging Face: https://huggingface.co/blackboxai-org/BLACKBOX-WeightGuard-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado en la informacion proporcionada enlaces adicionales (repositorios, papers, blogs o demos) distintos de la model card del repositorio.
