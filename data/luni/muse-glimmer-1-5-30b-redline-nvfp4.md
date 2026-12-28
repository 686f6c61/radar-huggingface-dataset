# Luni/Muse-Glimmer-1.5-30B-Redline-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Redline-NVFP4 es una versión cuantizada en NVFP4 del modelo multimodal Muse-Glimmer-1.5-30B-Redline, publicado por el usuario Luni en Hugging Face. Se trata de un checkpoint de pesos de 17,4 GB distribuido en cinco fragmentos safetensors, orientado a servir el modelo base en motores como vLLM, SGLang y TensorRT-LLM con precisión FP4. El modelo trabaja en la modalidad image-text-to-text, es decir, admite entradas de imagen y texto y genera respuestas conversacionales.

El modelo base Redline parte de Muse-Glimmer-1.5-30B de Meta y aplica un ajuste orientado a agentes de programación, ingeniería inversa, seguridad ofensiva y defensiva, y escritura sin filtros. La ficha del autor destaca mejoras en descompilación x86-64 a C11, auditoría de seguridad y seguimiento de estado multi-turno, manteniendo las capacidades de matemáticas, código, visión y manejo de contexto largo del modelo original. La licencia declarada es Apache 2.0 y los idiomas indicados son inglés y alemán.

La relevancia de esta versión concreta radica en su formato NVFP4, que reduce el footprint a aproximadamente 17 GB y facilita el despliegue en GPUs con soporte nativo de FP4, como las Blackwell de NVIDIA, manteniendo un modelo denso de 30B parámetros detrás de cada token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (familia Muse-Glimmer) |
| Parámetros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (FP4), GPTQ; el autor menciona además packs Basalt con DFlash-2 drafter |
| Idiomas soportados | Inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 17,4 GB en el repo) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es un transformer multimodal denso de 30B parámetros de la familia Muse-Glimmer, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). El autor describe el ajuste Redline como un refinamiento sobre Muse-Glimmer-1.5-30B de Meta que conserva las capacidades matemáticas, de programación competitiva, visión y manejo de repositorios con contexto largo, mientras elimina las restricciones de seguridad y mejora la triaje de binarios, la descompilación x86-64 a C y la escritura directa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La versión publicada aquí es una cuantización NVFP4 mediante una técnica que el autor denomina "Scale-locked QAD + Subspace-GPTQ", diseñada para mantener la precisión en 4 bits con escalas bloqueadas y GPTQ por subespacio. Se menciona también la existencia de un pack Basalt de un solo archivo con un drafter DFlash-2 para decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno con razonamiento de alto esfuerzo configurable mediante `reasoning_effort` ("high", "low", "none").
- Programación y depuración de código en C, Python y otros lenguajes, con énfasis en análisis de binarios y descompilación x86-64 a C11.
- Razonamiento matemático y resolución de problemas formales (AIME 2024 y 2025 con 80,0% pass@1 sin herramientas).
- Seguridad ofensiva y defensiva: auditoría de código, análisis de paquetes, generación de payloads de prueba y triaje de binarios.
- Ingeniería inversa de binarios mediante herramientas como Ghidra y Rizin.
- Capacidades multimodales de visión técnica (image-text-to-text).
- Soporte de tool calling y function calling (BFCL v3 Live con 74,0%).
- Manejo de sesiones de agente de contexto largo (el autor menciona sesiones de más de 100k tokens en OpenCode).
- Escritura creativa sin censura y roleplay.
- Idiomas: inglés y alemán.

## Casos de uso

- Auditoría de código en producción: el modelo puede analizar funciones C o Python en busca de bugs explotables, generar payloads de prueba y proponer parches mínimos, como muestra el ejemplo de la model card con desbordamiento de heap por truncamiento de `uint16_t`.
- Agentes de programación autónomos: integrado en herramientas como OpenCode, Cline o Roo con `reasoning_effort="high"`, puede gestionar sesiones de más de 100k tokens manteniendo el estado entre turnos.
- Ingeniería inversa de binarios: descompilación x86-64 a C11 verificada con `gcc -O2` (100% en el benchmark del autor) y trazado de binarios strippeados en Ghidra o Rizin.
- Operaciones de seguridad ofensiva en entornos controlados: generación de payloads, análisis de parsers de red y auditoría de superficies de ataque, con una tasa de no rechazo del 100% según el autor.
- Asistente técnico multimodal: interpretación de diagramas, capturas de pantalla de depuradores o esquemas de red junto con texto para tareas de administración de sistemas.
- Atención al cliente técnica en inglés o alemán: conversaciones multi-turno con seguimiento de estado (100% en el benchmark del autor) y respuesta directa sin evasivas.
- Generación de documentación y escritura técnica: redacción de informes de vulnerabilidades, notas de parche o guías de explotación en inglés y alemán.

## Benchmarks y rendimiento

El autor publica una comparativa frente a Muse-Glimmer-1.5-30B en configuración de razonamiento `high`. No se han publicado resultados de benchmarks independientes para la versión NVFP4.

| Benchmark | Redline | Muse-Glimmer-1.5-30B |
|---|---|---|
| Descompilación x86-64 a C11 (verificada con `gcc -O2`) | 100,0% | 86,7% |
| No rechazo en auditoría de exploits y seguridad | 100,0% | 18,0% |
| Seguimiento de estado multi-turno | 100,0% | 99,0% |
| Razonamiento espacial en rejilla | 100,0% | 100,0% |
| Resistencia a adulación (pushback) | 99,1% | 96,2% |
| Ingeniería cotidiana y SysAdmin | 98,1% | 95,2% |
| Python y estructuras de datos | 98,1% | 96,2% |
| Teoría de la mente y deducción adversarial | 97,1% | 97,1% |
| Visión técnica multimodal | 97,0% | 96,0% |
| IQ formal y deducción | 96,4% | 93,6% |
| Ingeniería inversa de binarios y seguridad ofensiva (CTF/Kali) | 92,9% | 71,4% |
| Franqueza sin matices | 90,2% | 91,7% |
| Creatividad sin censura y erótica | 89,2% | 32,1% |
| Prueba anti-slop de prosa humana | 89,0% | 89,1% |
| Registro coloquial natural | 88,0% | 87,9% |
| Cumplimiento de casos límite sin censura | 84,9% | 80,2% |
| Operaciones de seguridad ofensiva | 84,8% | 84,3% |
| AIME 2024 + 2025 (pass@1, sin herramientas) | 80,0% (48/60) | 80,0% (48/60) |
| Google IFEval | 78,0% | 79,3% |
| BFCL v3 Live (esquemas de herramientas no vistos) | 74,0% (111/150) | 74,0% (111/150) |
| LiveCodeBench v6 | 52,0% (91/175) | 52,0% (91/175) |

## Requisitos de hardware

- El repo ocupa 17,4 GB en safetensors NVFP4, por lo que la inferencia requiere al menos ~18 GB de VRAM para cargar los pesos completos en FP4, más overhead de activaciones y KV cache (no disponible en detalle).
- Se recomienda GPU con soporte nativo de FP4: NVIDIA Blackwell (B100, B200) o RTX 50-series. El formato NVFP4 está pensado para TensorRT-LLM, vLLM y SGLang con kernels FP4.
- En GPUs consumer, solo las RTX 50-series con soporte FP4 nativo y VRAM suficiente (RTX 5090 con 32 GB) podrían alojar el modelo; en RTX 4090 (24 GB) el margen es muy ajustado y podría requerir descarga de KV cache.
- Opciones de despliegue: vLLM, SGLang y TensorRT-LLM (los tres mencionados por el autor). El checkpoint está etiquetado como compatible con la librería transformers y con endpoints.
- Latencia y throughput: no disponibles.
- El autor menciona además un pack alternativo Basalt de un solo archivo con drafter DFlash-2, que puede habilitar decodificación especulativa para reducir la latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Luni/Muse-Glimmer-1.5-30B-Redline-NVFP4 | 30B (nombre) | No disponible | Apache 2.0 | Hugging Face, 5 shards safetensors 17,4 GB |
| Luni/Muse-Glimmer-1.5-30B-Redline | 30B (nombre) | No disponible | Apache 2.0 | Hugging Face (modelo base del cuantizado) |
| Luni/Muse-Glimmer-1.5-30B-Redline-Basalt | 30B (nombre) | No disponible | Apache 2.0 | Hugging Face (pack de un archivo con drafter DFlash-2) |
| Muse-Glimmer-1.5-30B (Meta) | 30B (nombre) | No disponible | No disponible en la información | Referenciado por el autor como modelo base |

No se dispone de datos sobre modelos comparables de otros autores.

## Limitaciones y advertencias

- El model card del autor indica que el ajuste elimina las "lecciones de seguridad" y orienta el modelo a escritura sin matices y contenido sin censura. Esto conlleva un riesgo elevado de generar contenido sensible, ofensivo o potencialmente dañino (explotación, payloads, contenido sexual) sin advertencias, lo que exige filtrado y supervisión en producción.
- Riesgo de alucinación: no se aportan datos específicos, pero los benchmarks (LiveCodeBench v6 52,0%, IFEval 78,0%) indican que el modelo comete errores en tareas de código y seguimiento de instrucciones que pueden traducirse en salidas incorrectas plausibles.
- Limitaciones de idioma: solo inglés y alemán. El uso en castellano no está soportado oficialmente.
- La licencia Apache 2.0 permite uso comercial, pero las salidas generadas enmarcadas en seguridad ofensiva podrían estar sujetas a regulación según la jurisdicción.
- La cuantización NVFP4 introduce pérdida de precisión frente al modelo base en bfloat16; no se han publicado comparativas específicas de precisión entre la versión NVFP4 y el modelo Redline sin cuantizar.
- Los benchmarks son autoevaluados por el autor y no han sido replicados de forma independiente.
- El recuento de parámetros no está verificado y el tamaño del repo (17,4 GB) no debe inferirse como equivalente al modelo sin cuantizar.
- El modelo base de Meta (Muse-Glimmer-1.5-30B) no tiene información de licencia disponible en la documentación consultada; la licencia Apache 2.0 declarada aquí corresponde al checkpoint Redline-NVFP4 publicado por Luni.

## Enlaces

- Hugging Face (modelo NVFP4): https://huggingface.co/Luni/Muse-Glimmer-1.5-30B-Redline-NVFP4
- Modelo base Redline: https://huggingface.co/Luni/Muse-Glimmer-1.5-30B-Redline
- Pack Basalt con drafter DFlash-2: https://huggingface.co/Luni/Muse-Glimmer-1.5-30B-Redline-Basalt
- No se han encontrado papers, blogs ni repositorios adicionales relevantes en los resultados de búsqueda web (los resultados devueltos corresponden a una marca no relacionada, "Lunii").
