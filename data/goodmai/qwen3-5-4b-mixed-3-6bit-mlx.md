# goodmai/Qwen3.5-4B-Mixed-3-6bit-MLX

## Resumen
Qwen3.5-4B-Mixed-3-6bit-MLX es una cuantización de precisión mixta (3 y 6 bits) del modelo Qwen3.5-4B, redistribuida por el usuario goodmai a partir del checkpoint cuantizado mlx-community/Qwen3.5-4B-4bit. El objetivo es reducir el peso del modelo hasta un artefacto de 3,2 GB manteniendo una calidad razonable, mediante una asignación de precisión guiada por el análisis de sensibilidad de Marchenko-Pastur sobre los módulos lineales.

La ficha corresponde a una conversión específica para Apple Silicon mediante la herramienta basalt (formato MLX con tensores safetensors). Se verificó con telemetría real en un Apple M4 Pro de 24 GB: 80,02 tok/s de decodificación, 200,02 tok/s de prefill, TTFT p50 de 0,135 s y un pico de memoria GPU de 3,49 GB.

Es relevante porque demuestra una estrategia de cuantización no uniforme (139 módulos a 3 bits y 110 a 6 bits, 4,3155 bits por peso de media) que permite ejecutar un modelo de la familia Qwen3.5-4B en hardware consumer de Apple con un margen de memoria muy ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con capas recurrentes (24 capas recurrentes verificadas en la telemetria) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta affine 3/6 bits: 139 módulos lineales a 3 bits + 110 a 6 bits (249 módulos cuantizados), 4,3155 bpw de media |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors para MLX (1.221 tensores, artefacto de 3,23 GB) |

## Arquitectura y entrenamiento
Se parte del checkpoint base Qwen3.5-4B, una arquitectura transformer de la familia Qwen3.5 que incorpora capas recurrentes (la telemetría reporta 24 capas recurrentes sin estados no finitos ni saturados tras la conversión). La conversión se realizó con basalt mediante el comando `basalt models convert --to mixed:3:6:64 --budget-gb 3.2`, que asigna precisión 3 o 6 bits por módulo lineal según una asignación sensible a la distribución espectral (Marchenko-Pastur) dentro de un presupuesto de tamaño de 3,2 GB.

No se dispone de información sobre los datos de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esta ficha describe únicamente la conversión cuantizada. La innovación técnica destacable es la cuantización de precisión mixta no uniforme, que prioriza 6 bits en los módulos más sensibles (110 módulos) y reduce a 3 bits en los menos sensibles (139 módulos), consiguiendo un tamaño de 3,23 GB con kernels Metal nativos de stock (sin fallbacks silenciosos: `hits=0`, `fallbacks=0`, `silent_fallback=false`).

## Capacidades
- Generación de texto y conversación multi-turno (pipeline text-generation, etiqueta conversational en los tags del repositorio).
- Razonamiento con etiquetas think: el prompt de humo `is_prime` consumió 39 tokens de razonamiento antes de agotar el límite de 160 tokens, lo que confirma la presencia de un modo de razonamiento explícito.
- Respuestas factuales verificadas: al prompt "What is the capital of France?" el modelo devolvió exactamente "The capital of France is Paris.".
- Perplejidad medida por ModelProbe: 2,17; entropía media 1,15 nats; respuestas conocidas generadas "blue cat\n" y " 8\n5".
- Generación de código: la model card no acredita una prueba de código completa (ver limitaciones).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Capacidades multilingües: no disponible; el modelo base Qwen3.5-4B es de origen Qwen, pero la ficha de la cuantización no detalla idiomas.
- Capacidad especial: verificación de salud del estado recurrente (24 capas recurrentes, 0 no finitas, 0 saturadas) y kernels Metal nativos.

## Casos de uso
- Ejecución local en Mac con memoria limitada: con un pico de GPU de 3,49 GB y un artefacto de 3,23 GB, el modelo cabe en un Apple M4 Pro de 24 GB (y en configuraciones inferiores), lo que permite inferencia 100 % local sin GPU discreta.
- Asistente de chat personal offline: el pipeline es text-generation y conversational, con 80,02 tok/s de decodificación, suficiente para respuestas fluidas en tiempo real en aplicaciones de escritorio.
- Respuestas factuales cortas y preguntas directas: el modelo produjo la respuesta exacta sobre la capital de Francia con temperatura 0,0, lo que lo hace adecuado para consultas factuales de una sola vuelta.
- Prototipado de razonamiento paso a paso: el modo think (39 tokens de razonamiento observados) es aprovechable para tareas que requieren descomposición en pasos, siempre con un límite de tokens suficiente.
- Servicio REST local: con `basalt serve --rest --model goodmai/Qwen3.5-4B-Mixed-3-6bit-MLX` se expone el modelo como API, útil para integrarlo en herramientas internas o scripts de desarrollo.
- Evaluación de técnicas de cuantización: el repositorio incluye la configuración exacta (`mixed:3:6:64 --budget-gb 3.2`), el hash SHA-256 del binario y del safetensors, lo que lo convierte en un caso reproducible para comparar cuantizaciones de precisión mixta frente a 4 bits uniformes.
- Despliegue en entornos Apple Silicon sin CUDA: al usar MLX y kernels Metal nativos sin fallbacks, es una opción directa para flujos de trabajo enmacOS que no pueden recurrir a vLLM o a GPUs NVIDIA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de evaluación (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta telemetría de la conversión en Apple M4 Pro 24 GB:

| Metrica | Valor medido |
|---|---|
| Formato / objetivo | mixed:3:6:64 --budget-gb 3.2 |
| Tamano del artefacto | 3,23 GB |
| Throughput de decodificacion | 80,02 tok/s |
| Throughput de prefill | 200,02 tok/s |
| TTFT (p50) | 0,135 s |
| Ancho de banda de memoria alcanzado | 150,49 GB/s (55,1 % del pico de 273 GB/s) |
| Pico de memoria GPU | 3,49 GB |
| Kernels Metal | Nativos de stock MLX (hits=0, fallbacks=0, silent_fallback=false) |
| Salud del estado recurrente Qwen3.5 | 24 capas recurrentes, 0 no finitas, 0 saturadas |
| ModelProbe | Perplejidad 2,17; entropia media 1,15 nats; pass en 1,0089 s |

## Requisitos de hardware
- VRAM/al memoria unificada estimada para inferencia: pico medido de 3,49 GB en Apple M4 Pro 24 GB para el artefacto de 3,23 GB. No se publican requisitos para otros formatos o cuantizaciones.
- GPU recomendadas: Apple Silicon (M4 Pro de 24 GB es el hardware verificado; el modelo usa MLX, no soporta CUDA de forma nativa). No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en Apple Silicon; no hay datos para GPUs discretas de consumo porque el formato es MLX.
- Opciones de despliegue: basalt (`basalt serve --rest --model ...`) y el runtime MLX. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: TTFT p50 de 0,135 s, prefill de 200,02 tok/s y decodificación de 80,02 tok/s en Apple M4 Pro 24 GB con build Release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Runtime | Licencia | Rendimiento observado |
|---|---|---|---|---|---|---|
| goodmai/Qwen3.5-4B-Mixed-3-6bit-MLX | No disponible | No disponible | MLX safetensors, mixta 3/6 bits, 4,3155 bpw, 3,23 GB | MLX / basalt (Apple Silicon) | Apache-2.0 | 80,02 tok/s decodificacion, 3,49 GB pico de GPU (M4 Pro 24 GB) |
| mlx-community/Qwen3.5-4B-4bit | No disponible | No disponible | MLX safetensors, 4 bits uniformes | MLX | Apache-2.0 | No disponible en la informacion proporcionada |
| Qwen3.5-4B (base) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Los datos de los modelos alternativos no están disponibles en la información proporcionada; únicamente se conoce que el checkpoint de 4 bits uniformes es el modelo base declarado de esta conversión, por lo que esta cuantización mixta de 3/6 bits es un refinamiento de aquel con menor bits por peso (4,3155 bpw) y un artefacto de 3,23 GB.

## Limitaciones y advertencias
- La prueba de generación de código no finalizó: el segundo prompt de humo (`is_prime`, max_tokens=160, temperatura 0,0) consumió 39 tokens de razonamiento y alcanzó el límite de 160 tokens antes de cerrar el bloque de código, por lo que no se acredita una finalización de código completa ni un pase de AST (`budget_truncation_rate=1.0`).
- El uso de 3 bits en 139 módulos puede degradar la calidad frente al checkpoint de 4 bits uniformes para tareas complejas; la model card no publica comparativa de perplejidad entre ambos checkpoints.
- Riesgo de alucinación inherente a un modelo de 4B cuantizado; la perplejidad medida (2,17) corresponde a una sonda concreta (ModelProbe) y no sustituye una evaluación exhaustiva.
- No hay datos de idiomas soportados ni de longitud de contexto, lo que impide garantizar el rendimiento multilingüe o en conversaciones largas.
- Restricción de plataforma: el formato MLX y los kernels Metal nativos están orientados a Apple Silicon; no hay soporte documentado para CUDA, rocm ni GPUs discretas.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y la reatribución al modelo base Qwen3.5-4B y al checkpoint mlx-community.
- Repositorio recién creado (0 descargas, 0 likes, actualizado en la misma fecha de creación) y con recuento de parámetros sin verificar; conviene validar el rendimiento en el caso de uso propio antes de llevarlo a producción.
- Los hashes SHA-256 del safetensors y del binario aparecen truncados en la model card, por lo que la verificación de integridad no es completa con la información publicada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3.5-4B-Mixed-3-6bit-MLX
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Herramienta basalt: https://github.com/goodmai/basalt
- No se han encontrado en la búsqueda otros enlaces (paper, blog, demo o repositorio adicional).
