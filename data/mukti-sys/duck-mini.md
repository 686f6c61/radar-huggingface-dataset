# mukti-sys/duck-mini

## Resumen

duck-mini es un modelo de lenguaje de 100,69 millones de parámetros entrenado desde cero por el desarrollador independiente mukti-sys para generación de código Python y Rust. El modelo se entrenó íntegramente en un portátil con una GPU RTX 5050 de 8 GB de VRAM, sin ajuste fino posterior ni pesos prestados de otros modelos, lo que lo convierte en un caso poco habitual de modelo de código entrenado íntegramente en hardware de consumo.

La arquitectura es un transformer causal de 14 capas, dimensión 768, con atención agrupada por consultas (12 cabezas de consulta y 4 de clave-valor), activaciones SwiGLU de 2048, RoPE, QK-norm y embeddings atados. Cuenta con una ventana de contexto de 2048 tokens y un vocabulario personalizado de 16.384 tokens especializado en código, con soporte para tokens de relleno en medio (fill-in-the-middle, FIM) e indentación de 4 espacios.

Su relevancia reside en dos aspectos: por un lado, demuestra qué rendimiento es alcanzable con 3.090 millones de tokens de entrenamiento en una única GPU de consumo; por otro, incluye métricas de evaluación honestas y detalladas (bits por byte y pass@1 con pruebas en sandbox) junto con una exposición explícita de sus limitaciones conocidas, algo poco frecuente en modelos de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo decoder con RoPE, QK-norm, SwiGLU y embeddings atados |
| Parametros totales | 100.687.360 (100,69 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | Pesos publicados en bf16; no se documentan cuantizaciones GGUF ni otras |
| Idiomas soportados | Inglés (en), con foco en código Python y Rust |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 14 capas y dimensión 768, con 12 cabezas de consulta y 4 de clave-valor (atención agrupada por consultas), proyección SwiGLU de dimensión intermedia 2048, embeddings rotatorios (RoPE), normalización QK y embeddings de tokens atados a la cabeza de salida. El vocabulario es un tokenizador de código personalizado de 16.384 tokens que incluye tokens FIM y manejo de indentación de 4 espacios. No se ha publicado el código de entrenamiento, solo los pesos.

El entrenamiento duró 23.600 pasos, lo que corresponde a 3.090 millones de tokens. Los datos proceden de una mezcla de código real Python y Rust junto con código algorítmico sintético añadido hacia el final, con fuentes como codeparrot-clean, the-stack-rust-clean, stack-edu (puntuación de calidad ≥ 4) y opc-annealing-corpus. Se aplicó descontaminación de n-gramas (10-gramas) contra HumanEval, MBPP, HumanEval-RS y MBPP-RS. El autor señala que un fragmento de Rust de aproximadamente 63 millones de tokens se duplicó por error, algo que afectó a cerca del 2 % de los datos. No se menciona RLHF, DPO ni ninguna otra fase de alineación: es un modelo base.

## Capacidades

- Generación de código Python y Rust en modo base (continuación de texto y de código, sin formato de chat ni instrucciones).
- Relleno en medio (fill-in-the-middle, FIM) mediante tokens dedicados en el tokenizador; el autor advierte que tiende a generar líneas completas en lugar de expresiones cortas porque el entrenamiento mezcló tramos de bloque y de carácter.
- Finalización de funciones y patrones sintácticos simples en Python, con una tasa de sintaxis correcta del 92,7 % en HumanEval (AST válido).
- Generación de Rust con compilación exitosa en un 44-50 % de los casos, aunque con errores lógicos frecuentes.
- Idiomas: únicamente inglés en comentarios y texto; el foco principal es código.
- No dispone de soporte documentado de tool calling, agentes, visión, audio, modo de razonamiento ni capacidades multilingües.

## Casos de uso

- Autocompletado de código en el editor: con una ventana de 2048 tokens y tokens FIM, el modelo puede completar huecos en funciones Python de tamaño pequeño y mediano dentro de extensiones de editor o como base de un plugin de autocompletado local.
- Generación de utilidades sintácticas en Python: usos como escribir funciones de parsing, transformaciones de listas o scripts de manipulación de ficheros, donde la sintaxis correcta (92,7 % en HumanEval) es más relevante que la lógica compleja.
- Asistencia a la generación de esqueletos de Rust: las tasas de compilación del 44-50 % lo hacen útil como borrador inicial que después revise un humano o un analizador estático, no como salida directa a producción.
- Prototipado de research sobre entrenamiento desde cero: la publicación detallada de métricas por paso (bits por byte y NLL en Python y Rust) permite usarlo como línea base de referencia para experimentos de escalado, tokenización y descontaminación.
- Evaluación de técnicas de cuantización en modelos pequeños: con 100,69 M de parámetros en bf16 (0,2 GB en el repositorio), es un banco de pruebas asequible para medir degradación de cuantización en modelos de código antes de aplicar conclusiones a modelos mayores.
- Inferencia local sin red en entornos aislados: el tamaño permite ejecutarlo íntegramente en CPU o en GPU de consumo para tareas de autocompletado con datos que no pueden salir de la máquina, gracias a la licencia MIT.
- Pruebas de pipelines de FIM y evaluación de convenciones de indentación: permite validar integraciones de servidores de código (LSP, servidores de inferencia) antes de pasar a modelos mayoritarios.

## Benchmarks y rendimiento

Valores de validación en particiones congeladas de Python y Rust:

| Paso | Longitud | Python (bpb / NLL) | Rust (bpb / NLL) |
|---|---|---|---|
| 9440 | 512 | 0,6109 / 1,5067 | 0,5158 / 1,2774 |
| 20060 | 1024 | 0,5342 / 1,3175 | 0,4468 / 1,1064 |
| 23600 (final) | 2048 | 0,4872 / 1,2016 | 0,4067 / 1,0072 |

Evaluación de pass@1 en modo greedy, en sandbox sin red:

| Benchmark | Muestras | Configuración | Resultado | Métrica auxiliar |
|---|---|---|---|---|
| HumanEval | 164 | 0-shot | 19/164 (11,59 %) | AST válido 152/164 (92,7 %) |
| MBPP test | 500 (ids 11..510) | 3-shot | 42/500 (8,40 %) | AST válido 486/500 (97,2 %) |
| MBPP test | 500 (ids 11..510) | 0-shot sin firma | 5/500 (1,00 %) | AST válido 459/500 (91,8 %) |
| HumanEval-RS | 156 | 0-shot | 0/156 (0,00 %) | Compila 78/156 (50,00 %) |
| MBPP-RS | 354 | 0-shot | 20/354 (5,65 %) | Compila 157/354 (44,35 %); excluyendo mbpp_67 defectuoso: 20/353 (5,67 %) |

No se han publicado comparativas con otros modelos en la documentación disponible.

## Requisitos de hardware

- Pesos en bf16: aproximadamente 0,2 GB en disco (201 millones de bytes), por lo que caben en cualquier GPU de consumo actual.
- VRAM estimada para inferencia en bf16: del orden de 250-500 MB considerando pesos, caché KV para 2048 tokens y memoria de activaciones; en cuantizaciones de 8 o 4 bits (que el autor no publica) sería inferior, aunque no hay datos oficiales.
- GPU recomendadas: innecesarias para el modelo en sí; cualquier GPU con más de 1 GB de VRAM puede ejecutarlo. El entrenamiento se realizó en una RTX 5050 de 8 GB. Alternativas de referencia por encima de sus necesidades serían RTX 3060, RTX 4060, RTX 4090, A100 o H100, pero no se necesita ninguna de las dos últimas.
- Cabe en GPU de consumo, incluso en portátiles; también es viable en CPU para inferencia interactiva de baja latencia por su número reducido de parámetros.
- Opciones de despliegue: al usar una arquitectura personalizada, no carga directamente con AutoModelForCausalLM; requiere el código de definición del modelo del autor, que no se ha publicado junto con los pesos. El autor indica como razón esta dependencia para el despliegue directo, y no documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duck-mini | 100,69 M | 2048 | Código Python y Rust, FIM | MIT | Pesos en safetensors en Hugging Face; sin código de arquitectura |
| Alternativas de menos de 200 M entrenadas para código | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan modelos comparables en la información disponible; la comparativa con alternativas concretas no puede elaborarse sin datos.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones ni de chat: no sigue instrucciones conversacionales y no debe usarse como asistente.
- Riesgo alto de errores lógicos: el autor señala que en Rust la lógica falla con frecuencia (por ejemplo, condiciones omitidas en bucles) porque ese lenguaje representó solo cerca del 19,5 % de los tokens de entrenamiento (~600 M).
- Tasa de compilación de Rust del 44-50 % y de pass@1 del 0 % en HumanEval-RS: no es apto para generación de Rust sin revisión humana o validación automática.
- En Python, pass@1 de 11,59 % en HumanEval (0-shot): sirve como autocompletado sintáctico más que como resolución autónoma de problemas.
- Limitación del modo FIM: tiende a sobrepasar líneas completas en lugar de completar expresiones individuales.
- Un fallo de entrenamiento conocido: los pesos de RMSNorm quedaron fijados en 1,0 en bf16 porque la tasa de aprendizaje era menor que el redondeo de bf16; el autor prevé corregirlo en una futura ejecución de 200 M.
- Cerca del 2 % de los datos de Rust se duplicó por error durante la preparación.
- Solo inglés y código: no hay soporte multilingüe documentado ni datos de idiomas distintos del inglés.
- Ventana de contexto corta (2048 tokens): insuficiente para ficheros grandes o conversaciones multi-turno extensas.
- Dependencia de arquitectura personalizada: no es compatible con cargadores estándar; el código de definición no está publicado junto con los pesos, lo que complica la puesta en producción.
- Licencia de los pesos: MIT, pero las fuentes de datos conservan sus propias licencias (the-stack-rust-clean es OpenRAIL; opc-annealing-corpus es ODC-BY), lo que puede afectar a la redistribución de derivados.
- Delegación de seguridad: al ser un modelo pequeño sin alineación, no hay garantías frente a la generación de código inseguro; cualquier salida debe ejecutarse en sandbox.

## Enlaces

- Hugging Face: https://huggingface.co/mukti-sys/duck-mini
- No se han encontrado otros enlaces (paper, blog, repositorio, demo) en la información disponible.
