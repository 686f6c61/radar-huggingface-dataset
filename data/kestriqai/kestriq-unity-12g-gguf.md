# KestriqAi/Kestriq-Unity-12G-GGUF

## Resumen

Kestriq-Unity-12G es un ajuste fino (fine-tune) de Qwen3-8B orientado a asistencia de ingeniería en Unity, desarrollado por Kestriq AI y distribuido en formato GGUF bajo licencia Apache 2.0. El modelo está especializado en generación de código, llamadas a herramientas (tool calling) y ejecución de operaciones en el editor de Unity (versiones 6 y 2022.3), con soporte de inglés y ruso.

La propuesta diferencial es el equilibrio entre precisión y consumo de memoria: se publican dos cuantizaciones (Q5_K_M y Q6_K, con imatrix) diseñadas para mantenerse por debajo de 8,5 GB de VRAM con una ventana de contexto de 16k y caché KV en q8_0, dejando margen para el propio Unity Editor y escenas 3D abiertas en GPUs de 10 a 16 GB.

Su relevancia actual radica en que ocupa un nicho poco cubierto (asistentes de gamedev integrados en el editor) con un modelo de 8B parámetros ejecutable en hardware de consumo, y con un benchmark propio publicado en la model card que compara el ajuste frente al base Qwen3-8B y Qwen3-14B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B) |
| Parámetros totales | 8B (modelo base Qwen3-8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuración recomendada `num_ctx = 16384`) |
| Tipos de cuantización | GGUF Q5_K_M (5,45 GB) y Q6_K (6,26 GB), ambos con imatrix |
| Idiomas soportados | Inglés y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama, llama.cpp y LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8B parámetros de Alibaba Cloud, y se ajusta para el dominio de Unity. La model card no detalla la composición del dataset de ajuste ni el número de tokens de entrenamiento, ni indica si se emplearon técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

Las innovaciones prácticas documentadas son de carácter operativo: integración con la sintaxis de tool calling en XML de Qwen3 (etiquetas `tools` en línea), soporte para desactivar el modo de razonamiento (`think: false`) mediante un adaptador propio de Ollama, ajuste adaptativo de `num_ctx`, y cuantizaciones optimizadas con imatrix orientadas a un presupuesto de VRAM concreto (menos de 8,5 GB a 16k de contexto en caché q8_0). El adaptador de Kestriq AI para Ollama 0.40.x evita el problema de orden alfabético de claves GBNF en esquemas con lotes de múltiples operaciones.

## Capacidades

- Generación de código C# orientada al scripting de Unity y a la API del editor.
- Llamadas a herramientas (tool calling) con contratos JSON y soporte de esquemas con múltiples operaciones en un mismo lote.
- Ejecución de flujos de varios pasos dentro del editor (análisis y compilación con Roslyn en doble pasada).
- Comprensión de interfaces de Unity Editor y de los contratos de herramientas en inglés al 100 %.
- Multilingüe inglés y ruso.
- Modo de razonamiento desactivable (`think: false`) para reducir latencia en tareas de tool calling.
- Integración con Kestriq AI (visor de escenas, adaptador Ollama) y despliegue local en Ollama, llama.cpp y LM Studio.

## Casos de uso

- Asistente de scripting en el editor de Unity: el modelo genera y corrige scripts C# mediante tool calling y comprobación con Roslyn, con contexto de 16k tokens suficiente para proyectos medianos.
- Automatización de operaciones por lotes en el editor: gracias al soporte de esquemas JSON con múltiples operaciones y al adaptador que resuelve el problema de orden de claves GBNF, puede encadenar acciones como crear objetos, asignar componentes y aplicar materiales.
- Generación de contratos adversativos con malla (navmesh) y ajustes de escena: la ejecución end-to-end en Unity 6000.5.10f1 (11/11 PASS en 167,4 s con Q5_K_M) demuestra viabilidad para tareas operativas directas.
- Asistencia en pipelines de CI/CD de gamedev: la cuantización Q5_K_M con 31,5 tok/s en NVIDIA L4 permite integrarlo en validaciones automáticas de código y verificaciones de API de Unity.
- Soporte técnico y documentación bilingüe inglés/ruso para equipos de desarrollo de videojuegos con documentación interna en esos idiomas.
- Prototipado local en estaciones de trabajo con GPU de 10-16 GB: cabe junto al Unity Editor sin agotar la VRAM (6,8-7,6 GB a 16k de contexto), lo que permite iterar sin dependencia de la nube.

## Benchmarks y rendimiento

Los resultados publicados corresponden al benchmark propio del autor (Kestriq Benchmark v1, 32 tareas), no a benchmarks estándar como MMLU, HumanEval o GSM8K. No hay datos de estos últimos en la información disponible.

| Modelo | Overall | Tool JSON | Roslyn doble pasada | Latencia media | VRAM (16k q8_0) |
|---|---|---|---|---|---|
| `kestriqai/unity-12g:q6_k` | 100,0 % (32/32) | 100 % | 100 % | 5.668 ms | 7.600 MB |
| `kestriqai/unity-12g:latest` (Q5_K_M) | 96,9 % (31/32) | 96,2 % | 100 % | 4.993 ms | 6.846 MB |
| `kestriqai/unity-lite:latest` (Q4_K_M) | 84,4 % (27/32) | 100 % | 90 % | 1.923 ms | 4.282 MB |
| `qwen3:14b` (base sin ajuste) | 53,1 % (17/32) | 84,6 % | 100 % | 36.944 ms | 10.352 MB |
| `qwen3:8b` (base sin ajuste) | 40,6 % (13/32) | 85,7 % | 37,5 % | 23.265 ms | 6.354 MB |
| `qwen3:4b` (base sin ajuste) | 28,1 % (9/32) | 100 % | 20 % | 25.967 ms | ~3,3 GB (est.) |

Velocidad medida en NVIDIA L4: 4.993 ms y 31,5 tok/s para Q5_K_M; 5.668 ms y 28,4 tok/s para Q6_K. En pruebas en vivo sobre Unity 6000.5.10f1, Q5_K_M obtiene 11/11 PASS en 167,4 s.

## Requisitos de hardware

- VRAM a 16k de contexto con caché KV q8_0: 6.846 MB (Q5_K_M) y 7.600 MB (Q6_K); ambos por debajo de 8,5 GB.
- GPU recomendadas para Q5_K_M: 10-14 GB (margen para Unity y escenas pesadas); para Q6_K: 15-16 GB o más.
- Cabe en GPUs de consumo de gama alta (RTX 3080 10 GB, RTX 4070 Ti Super 16 GB, RTX 4080/4090), siempre que no se comparta memoria en exceso con el editor.
- Opciones de despliegue: Ollama (`kestriqai/unity-12g` y `:q6_k`), llama.cpp, LM Studio con endpoint compatible OpenAI (`http://127.0.0.1:1234/v1`).
- Latencia y throughput de referencia: 31,5 tok/s (Q5_K_M) y 28,4 tok/s (Q6_K) en NVIDIA L4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestriq-Unity-12G (Q6_K) | 8B | 16k | 100,0 % (Kestriq Bench v1) | Apache 2.0 | Hugging Face, Ollama Hub |
| Qwen3-8B (base) | 8B | contexto base no especificado | 40,6 % (Kestriq Bench v1) | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-14B (base) | 14B | contexto base no especificado | 53,1 % (Kestriq Bench v1) | Apache 2.0 | Hugging Face, Ollama |
| Kestriq-Unity-Lite (Q4_K_M) | 8B | no disponible | 84,4 % (Kestriq Bench v1) | Apache 2.0 | Ollama Hub |

No se dispone de comparativas frente a otros asistentes de Unity bajo benchmarks estándar; los únicamente publicados son los del propio autor.

## Limitaciones y advertencias

- No hay datos publicados sobre sesgos; al ser un ajuste sobre Qwen3-8B, hereda los sesgos del modelo base.
- Riesgo de alucinación en APIs de Unity poco frecuentes o en versiones distintas de las entrenadas (2022.3 y Unity 6); la evaluación fuera de esos entornos no está documentada.
- El benchmark del autor (32 tareas) es un conjunto pequeño y no comparativo con estándares públicos, por lo que sus cifras del 100 % deben interpretarse en contexto.
- La ventana operativa recomendada es de 16k tokens; el contexto nativo del modelo base no se detalla en la información disponible.
- Solo inglés y ruso; no hay soporte declarado de castellano.
- Requiere el adaptador de Kestriq AI en Ollama 0.40.x para evitar el problema de orden de claves GBNF en esquemas con múltiples operaciones; sin él, los lotes pueden fallar.
- Con Q6_K, el margen de VRAM en GPUs de 16 GB es estrecho si Unity Editor y escenas 3D comparten memoria.
- Licencia Apache 2.0: uso comercial permitido con atribución y aviso de cambios; no hay restricciones adicionales documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/KestriqAi/Kestriq-Unity-12G-GGUF
- Ollama Hub: `kestriqai/unity-12g` (y variante `:q6_k`)
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Descargas LM Studio / llama.cpp: archivos `kestriq-unity-12g-q5_k_m.gguf` y `kestriq-unity-12g-q6_k.gguf` en el repositorio de Hugging Face
