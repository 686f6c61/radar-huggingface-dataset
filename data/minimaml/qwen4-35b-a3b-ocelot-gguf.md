# MinimaML/Qwen4-35B-A3B-OCELOT-GGUF

## Resumen

Qwen4-35B-A3B-OCELOT-GGUF es una cuantizacion en 4 bits del modelo Qwen4-35B-A3B, desarrollada por MinimaML (Minima Machine Learning) bajo el metodo OCELOT (Optimised Compression, Experts Locked, Others Tuned). El objetivo es replicar el comportamiento del modelo original en 16 bits con la menor divergencia posible, manteniendo un formato GGUF estandar compatible con llama.cpp sin modificaciones.

El modelo base es un transformer de tipo Mixture of Experts (MoE) de 35B parametros totales con 3B activos por token, publicado por el equipo Qwen bajo licencia Apache-2.0. La cuantizacion OCELOT Q4_K_M ocupa 23,59 GB en la primera parte, mas una segunda parte de 21,76 GB que contiene la tabla n-gram del modelo en 8 bits. Segun los datos del autor, esta version queda un 8,8% mas cerca del modelo de 16 bits que la cuantizacion UD-Q4_K_M de Unsloth, medida en divergencia KL.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en GPUs de consumo (16 GB de VRAM) manteniendo una calidad cercana al original, con soporte de decodificacion especulativa MTP y un rendimiento en benchmarks (AIME 91,1, GPQA 85,2, LiveCodeBench 62,3) muy proximo al modelo sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 35B (56.376.690.560 segun metadatos del Hub, incluyendo tabla n-gram) |
| Parametros activos | 3B |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo (soportado por llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (OCELOT), con tabla n-gram en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dividido en dos partes: 23,59 GB + 21,76 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia equivalente a un modelo denso de 3B. La cuantizacion OCELOT aplica un proceso de compresion en 4 bits con "expertos bloqueados" (experts locked) y el resto de pesos ajustados (others tuned), disenado para minimizar la divergencia respecto al modelo en 16 bits.

Segun la model card, el ajuste y redondeo de la cuantizacion se realizaron con muestras de github-code-clean, OpenCodeInstruct, OpenCodeReasoning, OpenMathReasoning (NVIDIA, CC BY 4.0), Magicoder-OSS-Instruct, trayectorias de SWE-smith y SWE-Gym, UltraChat 200k (MIT), Glaive function calling v2, NuminaMath-CoT (Apache-2.0), y respuestas generadas por el propio Qwen4-35B-A3B a prompts de esos conjuntos. Se eliminaron muestras solapadas con benchmarks comunes. La capa MTP (multi-token prediction) se toma sin cambios del GGUF de Unsloth (Apache-2.0).

## Capacidades

- Generacion de texto en modo conversacional, con soporte de etiquetas think para razonamiento extendido.
- Razonamiento matematico y cientifico (evaluado en AIME y GPQA).
- Generacion de codigo y resolucion de problemas de programacion (evaluado en LiveCodeBench).
- Soporte de function calling / tool calling (el modelo base incluye datos de Glaive function calling v2 en el ajuste de cuantizacion).
- Razonamiento multi-paso y uso en agentes (datos de trayectorias SWE-smith y SWE-Gym).
- Decodificacion especulativa mediante MTP (multi-token prediction) integrada en llama.cpp con `--spec-type draft-mtp`.
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion proporcionada).

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta tool calling y razonamiento multi-paso, y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y resolucion de issues, con un rendimiento en LiveCodeBench de 62,3 puntos.
- Asistentes de razonamiento matematico y cientifico: con AIME 91,1 y GPQA 85,2, es adecuado para tutoria automatizada, resolucion de problemas paso a paso y verificacion de calculos en entornos educativos o de investigacion.
- Agentes autonomos con contexto largo: la ventana de 16K tokens en la configuracion recomendada permite mantener conversaciones multi-turno y tareas de varios pasos con historial extenso.
- Despliegue en GPU de consumo: al ocupar 23,59 GB en Q4_K_M y permitir descargar parte de los expertos a RAM (`-ncmoe 24`), puede ejecutarse en una RTX 5080 de 16 GB con velocidades de 93,1 tok/s de escritura y 696 tok/s de lectura.
- Servidor de inferencia local con llama.cpp: el formato GGUF estandar y el flag `--jinja` permiten desplegarlo como servidor compatible con endpoints sin modificar llama.cpp.
- Prototipado rapido de aplicaciones de IA generativa: la cuantizacion reduce el coste de hardware frente al modelo de 16 bits manteniendo una divergencia KL de 0,0367, adecuada para desarrollo y pruebas antes de pasar a produccion.

## Benchmarks y rendimiento

Datos publicados por el autor, con thinking activado y limite de 60.000 tokens, mismas preguntas para todos los modelos:

| Modelo | AIME | GPQA | LiveCodeBench | Media |
|---|---|---|---|---|
| Original, 16 bits | 93,1 | 83,8 | 64,1 | 80,3 |
| OCELOT Q4_K_M | 91,1 | 85,2 | 62,3 | 79,5 |
| Unsloth UD-Q4_K_M | 90,8 | 86,5 | 64,1 | 80,5 |

Metricas de fidelidad y velocidad (RTX 5080 16 GB, llama.cpp b13171, MTP activado, 24 capas de expertos en RAM, contexto 16K):

| Archivo | Tamano (parte 1) | KL | Velocidad escritura | Velocidad lectura |
|---|---|---|---|---|
| OCELOT Q4_K_M | 23,59 GB | 0,0367 | 93,1 tok/s [91,9; 93,6] | 696 tok/s [656; 701] |
| Unsloth UD-Q4_K_M | 23,66 GB | 0,0403 | 94,5 tok/s [93,3; 95,3] | 671 tok/s [631; 680] |

La divergencia KL se midio sobre 45 ventanas de 8.192 tokens de respuestas del modelo de 16 bits con thinking activado (codigo, matematicas y texto general, ponderados por igual), con texto no usado en el entrenamiento. OCELOT queda un 8,8% mas cerca del modelo de 16 bits que UD-Q4_K_M (rango del 95%: 5,2% a 12,7%): codigo 15%, matematicas 8%, texto general 5%. Una segunda comprobacion sobre 24 respuestas largas (tokens 4.000 a 32.000) dio entre un 8% y un 11% de mejora frente a UD-Q4_K_M (ciencia solo 3% a 6%).

## Requisitos de hardware

- VRAM estimada: 23,59 GB para la parte 1 en Q4_K_M; con `-ncmoe 24` se descargan 24 capas de expertos a RAM, permitiendo ejecucion en 16 GB de VRAM.
- GPU recomendadas: RTX 5080 de 16 GB (configuracion de referencia del autor); con mas VRAM se puede reducir o eliminar `-ncmoe` para mantener todos los expertos en GPU.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como la RTX 5080 con la configuracion indicada.
- Opciones de despliegue: llama.cpp (llama-server) con los flags `-ngl 99 -ncmoe 24 -c 16384 --jinja --spec-type draft-mtp --spec-draft-n-max 2`.
- Latencia y throughput estimados: 93,1 tok/s de escritura y 696 tok/s de lectura en RTX 5080 16 GB con MTP activado (mediana de 4 ejecuciones intercaladas).
- Nota: la parte 2 (21,76 GB) contiene la tabla n-gram del modelo en 8 bits y debe descargarse junto con la parte 1 en la misma carpeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCELOT Q4_K_M (este) | 35B totales / 3B activos | 16K (config. ejemplo) | 79,5 | Apache-2.0 | GGUF, llama.cpp |
| Qwen4-35B-A3B original 16 bits | 35B totales / 3B activos | no disponible | 80,3 | Apache-2.0 | Pesos originales |
| Unsloth UD-Q4_K_M | 35B totales / 3B activos | 16K (config. ejemplo) | 80,5 | Apache-2.0 | GGUF, llama.cpp |

OCELOT Q4_K_M ofrece una fidelidad superior al modelo de 16 bits (KL 0,0367 frente a 0,0403 de Unsloth), con una media de benchmarks ligeramente inferior (79,5 frente a 80,5) y velocidad de escritura similar (93,1 frente a 94,5 tok/s).

## Limitaciones y advertencias

- La cuantizacion en 4 bits introduce divergencia respecto al modelo original: KL de 0,0367, con mayor impacto en codigo (15% de mejora frente a UD_Q4_K_M, pero aun por debajo del 16 bits).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de tasas de alucinacion para esta cuantizacion.
- Idiomas soportados: no disponible; no se especifica cobertura multilingue.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero es una version modificada del modelo base de Qwen y debe cumplirse la licencia original.
- La configuracion de referencia requiere descargar 24 capas de expertos a RAM (`-ncmoe 24`), lo que incrementa la latencia frente a mantener todo en VRAM.
- El modelo requiere descargar dos archivos (parte 1 y parte 2) y abrir solo el primero; la parte 2 contiene la tabla n-gram en 8 bits.
- Los datos de benchmarks y velocidad provienen del propio autor y se midieron en una unica configuracion de hardware (RTX 5080, llama.cpp b13171); no hay validacion independiente disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MinimaML/Qwen4-35B-A3B-OCELOT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUF de Unsloth (capa MTP): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Sitio del autor: https://minimaml.com
- Contacto: contact@minimaml.com
