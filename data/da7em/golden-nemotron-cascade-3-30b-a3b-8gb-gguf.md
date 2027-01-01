# Da7em/Golden-Nemotron-Cascade-3-30B-A3B-8GB-GGUF

## Resumen

Golden-Nemotron-Cascade-3-30B-A3B-8GB-GGUF es una cuantización comunitaria no oficial del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, publicada por el usuario Da7em. El modelo original emplea una arquitectura híbrida de mezcla de expertos (MoE) con capas Mamba-2, y esta versión lo distribuye en formato GGUF con dos niveles de cuantización (IQ4_NL-S2 de 19,14 GB y Q5_0-S2 de 22,33 GB) generados mediante el método FiskQ V20.

El objetivo declarado es ejecutar un modelo de 31.577 millones de parámetros totales en GPU de consumo con 8 GB de VRAM sin eliminar expertos enrutados (128 de 128 intactos en las 23 capas MoE), mediante técnicas de descarga parcial de expertos MoE a CPU. Es un modelo solo texto, orientado a razonamiento, programación agéntica y uso de herramientas, con licencia OpenMDW-1.1 derivada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas Mamba-2 (Nemotron-H) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 30B-A3B (denominación del modelo base: ~3B activos) |
| Longitud de contexto | Hasta 256K tokens (perfiles 32K, 128K y 256K verificados) |
| Tipos de cuantizacion | IQ4_NL-S2 (19,14 GB) y Q5_0-S2 (22,33 GB), generadas con FiskQ V20 (Stage-1 CD-VP + Stage-2 GPU-Resident KL Recovery) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (campo de licencia "other" en el Hub) |
| Formato de pesos | GGUF (librería gguf; inferencia con llama.cpp b13562/b13736) |

## Arquitectura y entrenamiento

El modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` combina capas de atención/expertos MoE con capas Mamba-2, según las etiquetas Nemotron-H y mamba-2 de la model card. Consta de 23 capas MoE y 128 expertos enrutados por capa, todos ellos preservados íntegros en esta cuantización (cero poda de expertos, sin Q2 ni MXFP4). El peso total en BF16 declarado por el autor es de 63,18 GB, frente al cual se midió la fidelidad de las cuantizaciones.

La cuantización se realizó con el método FiskQ V20 en dos etapas: una primera fase CD-VP y una segunda de recuperación KL residente en GPU. Los datos de entrenamiento del modelo base, el número de tokens y el uso de RLHF/DPO no están disponibles en la información proporcionada. La model card cita etiquetas think para el modo de razonamiento, con presupuesto configurable (`--reasoning-budget 4096`).

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento explícito con etiquetas think y presupuesto de razonamiento configurable.
- Programación agéntica (agentic-coding) y generación de código Python ejecutable: 5/6 tareas resueltas con IQ4_NL-S2 y 6/6 con Q5_0-S2 con `max_tokens >= 16384`.
- Matemáticas: 10/10 en pruebas de "Blind Math" en ambos niveles.
- Uso de herramientas (tool calling): 12/12 (100%) de precisión funcional y de esquema, sin fugas XML.
- Capacidad de abstención en tool calling (abstention) verificada en las mismas pruebas.
- Recuperación de contexto largo verificada con pruebas needle-in-a-haystack (NIAH): 6/6 con 126K y 253K tokens en 8 GB de VRAM; 24/24 y 30/30 entre 64K y 256K en 24 GB.
- Multilingüe: no disponible (la model card no lo declara).
- Visión: no soportada (modelo solo texto, sin codificador visual ni `mmproj`).
- Integración con agentes de IA tipo Hermes mediante `hermes_provider_snippet.yaml` (`supports_tools: true`, `supports_vision: false`, `supports_reasoning: true`).

## Casos de uso

- Programación agéntica en local: el modelo resuelve tareas de código ejecutable y tool calling con un 100% de esquema funcional, lo que permite ejecutarlo en un portátil con 8 GB de VRAM integrándolo en flujos tipo Hermes o scripts de autocompletado de tareas.
- Recuperación y análisis sobre documentos muy extensos: las pruebas NIAH validan 6/6 con 253K tokens en 8 GB y 30/30 con 64K–256K en 24 GB, adecuado para resumir o responder preguntas sobre repositorios y expedientes largos en una sola pasada.
- Asistente de matemáticas paso a paso: el presupuesto de razonamiento configurable y el 10/10 en Blind Math lo hacen apto para resolución guiada de problemas en entornos sin conexión.
- Automatización con herramientas/agentes: su 12/12 en tool calling y abstención permite construir agentes multi-paso que invocan APIs con validación de esquema, sin necesidad de servidores en la nube.
- Atención al cliente en conversaciones multi-turno: la ventana de hasta 256K tokens y los perfiles de contexto ajustados a 8 GB permiten mantener historiales largos en infraestructura mínima.
- Estaciones de trabajo con 24 GB (RTX 5090, Q5_0-S2): el perfil `24gb-q5-256k` ofrecería 124,65–146,4 tok/s en contextos llenos de 126K–257K, útil para generación de código en producción con latencia interactiva.
- Despliegue portátil sin conexión: los scripts `run_golden_cascade3_windows.ps1` y `run_golden_cascade3_linux.sh` detectan VRAM libre vía `nvidia-smi` y fijan P-cores híbridos, facilitando equipos de desarrollo sin configuración manual.

## Benchmarks y rendimiento

| Benchmark | IQ4_NL-S2 (19,14 GB) | Q5_0-S2 (22,33 GB) |
|---|---|---|
| Chat Top-1 (agreement vs BF16) | 97,5% | 97,8% |
| Code + Math Top-1 | 96,4% | 97,0% |
| Tools Top-1 | 95,3% | 96,5% |
| KL 5-dominios vs BF16 (menor es mejor) | 0,02464 | 0,01567 |
| Tool calling y abstención | 12/12 (100%) | 12/12 (100%) |
| Blind Math | 10/10 (100%) | 10/10 (100%) |
| Python ejecutable (max_tokens ≥ 16384) | 5/6 | 6/6 |
| Bucles de repetición (de 30) | 0/30 | 1/30 |

| Hardware | Perfil | Decode corto | Decode lleno | NIAH |
|---|---|---|---|---|
| RTX 4070 8 GB + i9-13900H | IQ4_NL-S2 8gb-128k | 45,92–46,84 tok/s (47,85 @ 32K) | 33,89 tok/s @ 126K | 6/6 @ 126.287 tok |
| RTX 4070 8 GB + i9-13900H | IQ4_NL-S2 8gb-256k | 44,88 tok/s | 33,39 tok/s @ 253K | 6/6 @ 253.113 tok |
| RTX 5090 Laptop 24 GB | IQ4_NL-S2 24gb-256k | 200,7 tok/s bench / 173,6 live | 127,34 @ 257K (150,9 @ 126K) | 24/24 @ 64K–256K |
| RTX 5090 Laptop 24 GB | Q5_0-S2 24gb-q5 / 256k | 197,4 bench / 168,0 live | 146,4 @ 126K / 124,65 @ 257K | 30/30 @ 64K–256K |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son las declaradas por el autor de la cuantización frente al modelo BF16.

## Requisitos de hardware

- VRAM: 8 GB mínimos con el nivel IQ4_NL-S2 y descarga de expertos MoE a CPU (`--n-cpu-moe 41` a `46`); 24 GB recomendados para mantener el modelo completo en GPU con Q5_0-S2 (`--n-cpu-moe 0/1`).
- GPU probadas por el autor: RTX 4070 8 GB (portátil) y RTX 5090 Laptop 24 GB, sin swap en ambos casos.
- Cabe en GPUs de consumo: sí, en 8 GB, 12 GB, 16 GB y 24 GB mediante los perfiles predefinidos (32K, 128K, 256K).
- Opciones de despliegue: llama.cpp (b13562/b13736) con `--jinja`; scripts de autoarranque para Windows PowerShell y Linux Bash; integración con agentes tipo Hermes. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 33,39–47,85 tok/s en 8 GB según contexto; hasta 124,65–200,7 tok/s en 24 GB (flujo simple `-np 1`, KV en F16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Golden Nemotron-Cascade-3-30B-A3B (esta ficha) | 31,58B totales, MoE ~3B activos | Hasta 256K | IQ4_NL-S2, Q5_0-S2 | OpenMDW-1.1 | KL 0,02464 (IQ4_NL-S2), 0,01567 (Q5_0-S2) |
| Referencia `0xref` Q5_0_XL (24,41 GB) citada en la model card | No disponible | No disponible | Q5_0_XL | No disponible | KL 0,01675 en el mismo split; 2,08 GB mayor que Q5_0-S2 |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 31,58B totales | No disponible | BF16 | No disponible | Referencia de fidelidad; 63,18 GB |

No se dispone de datos comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Cuantización comunitaria no oficial: no está afiliada ni respaldada por NVIDIA.
- Modelo solo texto: no tiene codificador visual ni soporte de `mmproj`.
- En 8 GB se exige descarga de expertos MoE a CPU (`--n-cpu-moe`), con caída de rendimiento frente a ejecución completa en GPU.
- Riesgo de alucinación: la model card no publica tasas de alucinación; solo se midió abstención en tool calling (12/12) y estabilidad de bucle (0/30 en IQ4_NL-S2, 29/30 en Q5_0-S2).
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- Licencia OpenMDW-1.1: se debe revisar el texto de la licencia en https://openmdw.ai/license/1-1/ para evaluar uso comercial antes de producción.
- Tareas de código con `max_tokens` limitado a 8.192 reducen la tasa de éxito (4/6 y 5/6); se recomienda `max_tokens >= 16384`.
- En perfiles de 256K con presupuesto de razonamiento por defecto (-1) puede requerirse `--reasoning-budget 4096` y `max_tokens >= 16384` para evitar truncamientos.
- Verificar los SHA-256 publicados (`7d741e53...` para IQ4_NL-S2 y `e70f47d8...` para Q5_0-S2) antes de ejecutar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Da7em/Golden-Nemotron-Cascade-3-30B-A3B-8GB-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia: https://openmdw.ai/license/1-1/
