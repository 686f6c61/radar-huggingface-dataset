# ITERFORM/Cyber-Frost-35B-NVFP4-Q8-PLE

## Resumen

Cyber-Frost-35B-NVFP4-Q8-PLE es una cuantización NVFP4 con tabla PLE en formato Q8 del modelo MoE Cyber-Frost-35B de Blackfrost-AI, publicada por ITERFORM el 19 de diciembre de 2026 y actualizada el 27 de diciembre del mismo año. El paquete se distribuye en un único GGUF de 40,86 GiB que combina los pesos cuantizados del modelo de 35B con una tabla PLE de 21,76 GiB, e incorpora el drafter neural DFlash2 en BF16 para decodificación especulativa.

El objetivo declarado del autor es servir el modelo con ventana de contexto completa de 262.144 tokens sobre una única GPU de consumo de 16 GB (RTX 4060 Ti, `sm_89`), mediante el motor de inferencia Limbo, escrito desde cero en C++20, CUDA, PTX y AVX2/FMA, sin llama.cpp, ggml, vLLM ni cuBLAS. La gestión de memoria KV se realiza con Limbus (pool de KV en 1,57–1,58 GiB para el contexto completo) y el modelo puede ejecutar hasta 8 slots concurrentes con 0 interferencias cruzadas entre sesiones.

Su relevancia inmediata es que demuestra un salto de eficiencia poco habitual: mantiene el 93,33 % (28/30) en AIME 2024 con modo de razonamiento activado frente al 90,00 % (27/30) reportado por el autor para el mismo modelo en NVFP4 sobre una NVIDIA B300 con vLLM, a una fracción del coste de hardware. Los metadatos del Hub indican 56.376.752.000 parámetros totales en el checkpoint y un tamaño de repositorio de 44,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (etiqueta `qwen4` en la model card) con tabla PLE y drafter especulativo DFlash2 |
| Parametros totales | 56.376.752.000 (metadatos del Hub); el modelo base se denomina comercialmente 35B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | NVFP4 para expertos, Q8 para tabla PLE, BF16 para el drafter DFlash2, KV en Q8 con FP16 sink |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (40,86 GiB), librería `limbo`, motor Limbo |
| Modelo base | Blackfrost-AI/Cyber-Frost-35B y Blackfrost-AI/Cyber-Frost-35B-DFlash2 |
| Repositorio | 44,8 GB; 2.306 descargas y 1 like en el Hub |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts etiquetada como `qwen4` en la model card, con 10.240 expertos totales según las métricas del benchmark del autor (de los que se mantienen residentes en GPU entre 2.400 y 5.160 según la configuración). Se añade una tabla PLE (per-layer embeddings) de 21,76 GiB en Q8, y un drafter neural DFlash2 en BF16 que se enlaza, descarga y dimensiona automáticamente al arrancar. El motor Limbo implementa un pool de KV denominado Limbus: 262.144 tokens de contexto en 1,57 GiB exactos (sink FP16 + anillo) o 1,58 GiB con 1.032 páginas repartidas en 8 slots.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Lo que sí se documenta es el proceso de cuantización: pesos NVFP4 construidos desde cero en C++20/CUDA/PTX/AVX2/FMA, con decodificación especulativa de tipo draft-and-verify a través de DFlash2 (96,0 % de borradores aceptados en modo 2 slots) y soporte de caché de prefijos (87,0 % de tasa de acierto en modo solo). El descriptor de la release menciona un zoo de cuantizaciones que incluye ternario/1-bit, Trellis y BF16 de la misma familia.

## Capacidades

- Generación de texto conversacional en modo multi-turno, con ampliación efectiva de ventana hasta 262.144 tokens.
- Razonamiento matemático de competición: 28/30 en AIME 2024 con esfuerzo de razonamiento `xhigh` y presupuesto de 64.000 tokens; el modo de pensamiento es la variable que marca la diferencia (17/30 con el razonamiento desactivado).
- Modo de pensamiento explícito (etiquetas think internas) controlable mediante `reasoning effort`, con presupuestos de tokens configurables.
- Decodificación especulativa autogestionada con el drafter DFlash2, que acepta el 96 % de los borradores en modo 2 slots.
- Ejecución concurrente multi-agente: hasta 8 slots simultáneos con 0 palabras cruzadas entre salas según el benchmark del autor.
- Caché de prefijos con reutilización del 87,0 % en modo solo y 93,0 % en la variante x1 del benchmark.
- Compatible con endpoints estándar (`endpoints_compatible`), lo que permite enchufarlo en gateways y APIs de tipo OpenAI.
- Tool calling y function calling: no disponible (no se menciona explícitamente en la información).

## Casos de uso

- Evaluación de matemáticas competitivas en hardware asequible: el modelo resuelve 28/30 ítems de AIME 2024 con un presupuesto de 64.000 tokens de razonamiento sobre una RTX 4060 Ti, lo que permite montar bancos de pruebas de razonamiento en máquinas sin acceso a GPUs de datos center.
- Servicio multiagente en local: con 8 slots concurrentes, 256K de contexto por slot y 152 tok/s agregados, se puede atender un enjambre de asistentes independientes (un agente planificador, varios ejecutores y un revisor) con aislamiento verificado de KV.
- Asistentes conversacionales con memoria larga: el 87 % de tasa de acierto en caché de prefijos y la ventana completa de 256K permiten sostener hilos de trabajo largos con recuperaciones frecuentes del mismo contexto.
- Análisis de documentos extensos en una sola pasada: la ventana de 262.144 tokens admite volcar informes, expedientes o bases documentales completas sin segmentación ni búsqueda previa.
- Investigación sobre cuantización de precisión ultra-baja: el repositorio documenta NVFP4 en expertos, Q8 en PLE y KV, con métricas reproducibles de AIME que permiten comparar la degradación del formato frente a BF16.
- Prototipado de motores de inferencia y decodificación especulativa: el par Limbo + DFlash2 amplía un marco de comparación interno para medir tasa de aceptación de borradores, latencia de prefijo y coste de gestión de KV (Limbus).
- Automatización de pipelines por lotes: el modelo puede ejecutar tareas cortas y repetidas con caching de prefijos, reduciendo el coste de prefijo en flujos con prompts compartidos.

## Benchmarks y rendimiento

Los datos provienen del benchmark publicado en la model card, medidos en una RTX 4060 Ti de 16 GB (`sm_89`) con Ryzen 7 3800X, 2 slots, KV en Q8, sin especulación en el caso de AIME:

| AIME 2024 (30 ítems, entero exacto) | Cyber-Frost BF16 (B300 · vLLM) | Cyber-Frost NVFP4 (B300 · vLLM) | Este GGUF, thinking ON (RTX 4060 Ti · Limbo) | Este GGUF, thinking OFF |
|---|---:|---:|---:|---:|
| Aciertos | 29/30 (96,67 %) | 27/30 (90,00 %) | 28/30 (93,33 %) | 17/30 (56,67 %) |
| Cortes por presupuesto 64k | 1 | 1 | 1 | 0 |
| Respuestas erróneas | 0 | 2 | 1 | 13 |

Rendimiento medido en el benchmark `bench/inception.py` de Ariadne (commits `4220065` y `9b58be6`, 27 de diciembre) sobre RTX 4060 Ti de 16 GB:

| Métrica | 2 slots · 256K | 8 slots · 256K |
|---|---:|---:|
| Velocidad de generación solo | 83,4 tok/s | 74,1 tok/s |
| Velocidad de prefill solo | 734,7 tok/s (pico 1.344 tok/s) | 737,2 tok/s |
| VRAM de KV (contexto completo) | 1,57 GiB | 1,58 GiB |
| Expertos NVFP4 residentes | 5.000 / 10.240 | 3.600 / 10.240 |
| Borradores aceptados | 96,0 % | 68,4 % |
| Generación agregada x1 · x2 · x4 · x8 | 74,6 · 67,2 · 64,2 · 56,3 tok/s | 59,5 · 59,5 · 73,7 · 152,0 tok/s |
| Tiempo total solo (3 dreams) | 2,6 min | 3,6 min |
| Tasa de acierto de caché de prefijos | 87,0 % (93,0 % en x1) | 82,7 % (91,4 % en x4) |
| Agentes completados x1 · x2 · x4 · x8 | 1/1 · 2/2 · 4/4 · 2/8 | 1/1 · 2/2 · 3/4 · 5/8 |
| Interferencia cruzada entre slots | 0 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF ocupa 40,86 GiB en disco y el sistema completo (pesos NVFP4 + tabla PLE + drafter BF16) está diseñado para caber en 16 GB mediante offload y streaming gestionado por el motor Limbo; el pool de KV añade 1,57–1,58 GiB.
- GPU de referencia del benchmark: RTX 4060 Ti de 16 GB (`sm_89`) con Ryzen 7 3800X; funciona en GPU de consumo de 16 GB.
- Otras GPUs: no disponible en la información (no se documentan pruebas en A100, H100, RTX 4090 u otras).
- Opciones de despliegue: motor Limbo (exclusivo), con endpoints compatibles; no se proporciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el autor declara explícitamente que no son compatibles.
- Latencia y throughput: 83,4 tok/s en generación solo, 734,7 tok/s en prefill solo (pico de 1.344 tok/s), 152,0 tok/s agregados en configuración de 8 slots; tiempo total de 2,6 min en modo solo para el benchmark de 3 dreams.
- Aviso relevante: la model card indica que requiere el paquete Limbo, por lo que los 40,86 GiB del GGUF no garantizan compatibilidad con otras herramientas de inferencia estándar.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | AIME 2024 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B NVFP4-Q8-PLE (Limbo) | 56.376.752.000 | 262.144 | 28/30 (93,33 %) | Apache 2.0 | GGUF en Hugging Face, motor Limbo |
| Cyber-Frost BF16 (B300 · vLLM) | 56.376.752.000 | no disponible | 29/30 (96,67 %) | Apache 2.0 | Modelo base en Hugging Face |
| Cyber-Frost NVFP4 (B300 · vLLM) | 56.376.752.000 | no disponible | 27/30 (90,00 %) | Apache 2.0 | Modelo base en Hugging Face |
| Cyber-Frost-35B-DFlash2 | no disponible | no disponible | no disponible | Apache 2.0 | Drafter en Hugging Face |

La única comparación cuantitativa documentada es contra las variantes BF16 y NVFP4 del mismo modelo base ejecutadas sobre NVIDIA B300 con vLLM. No se proporcionan datos frente a modelos de terceros del mismo tamaño o categoría.

## Limitaciones y advertencias

- Dependencia de motor: el GGUF solo se ha probado con Limbo; llama.cpp, ggml, vLLM y cuBLAS no son compatibles según el autor.
- Requisito de ROCm/CUDA: el benchmark usa `sm_89` y kernels PTX/CUDA propios; otras arquitecturas GPU no están soportadas explícitamente.
- Riesgo de alucinación: el modo `thinking` desactivado cae a 17/30 en AIME 2024, por lo que usos de razonamiento sin activación producen errores significativos.
- Presupuesto de razonamiento: los ítems más difíciles pueden requerir más de 64.000 tokens; uno de los 30 ítems se cortó por presupuesto incluso en BF16 (~179k caracteres de razonamiento).
- Coste de almacenamiento: el paquete pesa 40,86 GiB en disco, y la tabla PLE añade 21,76 GiB que deben residir o intercambiarse, con implicaciones de ancho de banda de memoria en uso real.
- Concurrencia: añadir slots reduce expertos residentes (de 5.000 a 3.600) y baja la tasa de aceptación de borradores (de 96 % a 68,4 %), lo que degrada el rendimiento por petición.
- El rendimiento a `x8` en el benchmark no es estable: los agentes completados bajan de 4/4 en `x4` a 2/8 o 5/8 según la configuración.
- Los metadatos de idiomas no están disponibles; no hay documentación de capacidades multilingües fuera del inglés.
- Licencia Apache 2.0: permite uso comercial, pero las notificaciones y atribuciones del modelo base Blackfrost-AI deben conservarse.
- Documentación: el firmware del benchmark y el repositorio de partida (marzo y diciembre de 2026) están citados por hash de commit, no por release etiquetada, lo que dificulta la reproducibilidad de las cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITERFORM/Cyber-Frost-35B-NVFP4-Q8-PLE
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Motor Limbo: https://github.com/ITERFORM/Limbo
- Benchmark Ariadne: https://github.com/ITERFORM/Ariadne
