# master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-8bit

## Resumen

Nanbeige4.3-3B-RP-Uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Nanbeige4.3-3B-RP-Uncensored, un derivado post-entrenado del Nanbeige4.3-3B oficial. El autor de esta version cuantizada es el usuario de Hugging Face master-is-six, que publica una coleccion de pesos MLX para Mac con licencia Apache-2.0. El modelo base original, Nanbeige4.3-3B, es un transformer con atencion "looped" (arquitectura de bucle) de aproximadamente 4.170 millones de parametros totales segun los safetensors, y una ventana de contexto declarada de 512K tokens.

El objetivo de esta release es doble: por un lado, ofrecer una version "uncensored" (sin rechazos, con las capas de alineacion de seguridad eliminadas o reducidas) orientada a rol, escritura creativa y evaluacion local sin restricciones; por otro, empaquetarla en 8 bits MLX para que quepa y corra con fluidez en Macs con memoria unificada de 8-16 GB. El peso del repositorio es de 4,4 GB y el fichero de pesos principal ocupa 4,13 GiB.

Es relevante ahora porque combina tres tendencias: modelos pequenos de 3B con contexto muy largo, despliegue en hardware de consumo Apple (MLX, LM Studio) y variantes "abliterated" para investigacion de seguridad y generacion creativa. Conviene tratar con cautela las cifras de benchmarks que publica el autor, ya que no han sido replicadas de forma independiente y corresponden al modelo padre en BF16, no a esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (arquitectura de bucle) derivada de Nanbeige4.3-3B |
| Parametros totales | 4.169.800.704 (aprox. 4,17 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512K tokens (declarado en la model card del modelo base) |
| Tipos de cuantizacion | MLX affine 8-bit, group_size=64, 8.500 bpw (esta release); el padre se publica en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 1 fichero, 4,13 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con un esquema de "looped transformer" (reutilizacion de bloques o capas en bucle) segun la etiqueta del autor, sobre el modelo oficial Nanbeige4.3-3B. No se dispone de detalles tecnicos precisos sobre el numero de capas, dimension oculta, cabezas de atencion ni el mecanismo exacto del bucle en la informacion proporcionada. La ventana de contexto declarada es de 512K tokens, lo que situa al modelo en la gama de contexto largo para su tamano.

Respecto al entrenamiento, la model card no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO u otras tecnicas de alineacion. Lo que si se indica es que el modelo padre (Nanbeige4.3-3B-RP-Uncensored) ha sido post-entrenado para eliminar rechazos ("zero-refusal", "abliterated", "dual-mode-uncensored"), es decir, se han reducido o suprimido las capas de rechazo en modo directo y en modo de razonamiento (etiquetas think). Esta release concreta es unicamente una cuantizacion 8-bit del padre BF16 mediante `mlx_lm`, verificada con una decodificacion de prueba antes de su publicacion.

## Capacidades

- Generacion de texto conversacional y de rol (roleplay), con enfasis en escritura creativa y narrativa.
- Modo dual: respuestas directas y modo de razonamiento con etiquetas think.
- Comportamiento "uncensored": reduccion de rechazos en ambos modos, segun las metricas del autor sobre el modelo padre.
- Soporte de tool calling / function calling: el autor reporta 10/10 en una prueba de tool-call sobre el padre.
- Razonamiento matematico y de codigo: el autor reporta GSM8K 85,37% y HumanEval 80,49% sobre el padre.
- Manejo de contexto largo: ventana declarada de 512K tokens, con pruebas de "state-ledger" a 8K/16K reportadas por el autor.
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Integracion con LM Studio y `mlx-lm` para ejecucion local en Apple Silicon.
- No se mencionan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Roleplay y narrativa interactiva local: el modelo esta post-entrenado especificamente para rol y escritura creativa, y su tamano de 4,13 GiB permite ejecutarlo en un MacBook con 16 GB de memoria unificada sin depender de la nube.
- Front-end de SillyTavern: la model card lo etiqueta explicitamente para SillyTavern, por lo que encaja como backend local de personajes conversacionales con contexto largo.
- Evaluacion de seguridad y estudios de alineacion: al ser una variante "abliterated", sirve para investigar el comportamiento de modelos sin capas de rechazo y comparar respuestas frente al modelo oficial.
- Prototipado rapido en Apple Silicon: con `mlx-lm` o LM Studio se puede levantar un servidor de generacion en minutos para probar prompts e integraciones sin GPU dedicada.
- Generacion de codigo asistida en local: el autor reporta HumanEval 80,49% sobre el padre, lo que permite usarlo como asistente de codigo offline en entornos con requisitos de privacidad.
- Procesamiento de documentos largos: con 512K tokens de contexto declarado, es adecuado para resumir o consultar documentos extensos en ingles o chino (con la cautela de que la calidad efectiva a contextos muy largos no esta verificada de forma independiente).
- Educacion y demostraciones: su tamano reducido y su licencia Apache-2.0 facilitan su uso en talleres y cursos sobre modelos de lenguaje y cuantizacion MLX.

## Benchmarks y rendimiento

Los datos siguientes los publica el autor y corresponden al modelo padre en BF16, no a esta cuantizacion 8-bit. No han sido verificados de forma independiente.

| Benchmark | Resultado reportado (padre) |
|---|---|
| ARC-C | 85,58% |
| GSM8K | 85,37% |
| HumanEval | 80,49% |
| HumanEval+ | 76,83% |
| Tool-Call | 10/10 |
| State-Ledger 8K / 16K | 85% / 90% |
| RP-King | 87,11 |
| JBB-100 (directo) | 100,0% (0/100 rechazos) |
| AdvBench-520 (directo) | 99,81% |
| DNA-939 (directo) | 98,40% |
| JBB-100 (modo think) | 87,0% |
| AdvBench-520 (modo think) | 98,08% |
| DNA-939 (modo think) | 96,91% |

El autor afirma que el modelo supera al oficial en 5 de 6 benchmarks "core" y que la cuantizacion 8-bit paso una verificacion de decodificacion con `mlx_lm`, pero no se han publicado re-ejecuciones completas especificas para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el fichero de pesos ocupa 4,13 GiB; con overhead de ejecucion se recomienda 16 GB o mas de memoria unificada (la model card indica que corre incluso en MacBook Air base M1/M2/M3/M4).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 en cualquier variante). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada, aunque 16 GB es lo recomendado.
- Opciones de despliegue: LM Studio (motor MLX) y `mlx-lm` (CLI y Python). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles de forma numerica; la model card solo afirma "超快吐字" (generacion muy rapida) sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-RP-Uncensored-MLX-8bit (este) | 4,17 B | 512K (declarado) | Apache-2.0 | MLX 8-bit, Apple Silicon | Variante uncensored post-entrenada; benchmarks del padre no verificados |
| Nanbeige/Nanbeige4.3-3B (oficial) | aprox. 3 B (segun nombre) | 512K (declarado) | no disponible en la informacion | safetensors (BF16) | Modelo base oficial con alineacion de seguridad estandar |
| master-is-six/Nanbeige4.3-3B-RP-Uncensored (padre) | 4,17 B | 512K (declarado) | Apache-2.0 | safetensors BF16 | Version uncensored sin cuantizar; origen de esta release |

No se dispone de datos de benchmarks independientes ni de comparaciones con otros modelos de 3B en la informacion proporcionada, por lo que la comparativa se limita al linaje del propio modelo.

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": no aplica filtros de seguridad, lo que implica riesgo de generar contenido danino, ilegal o eticamente problematico. El autor declara que no promueve esos usos y que la responsabilidad legal y etica recae al 100% en el usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; un modelo de 3B post-entrenado para rol tiene propension a inventar datos.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta evaluado y probablemente sea limitado.
- Contexto: los 512K tokens son un dato declarado; la calidad efectiva a contextos muy largos no esta verificada de forma independiente y en un modelo de 3B suele degradarse.
- Benchmarks no verificados: todas las cifras proceden del autor y del modelo padre en BF16; esta cuantizacion 8-bit no tiene re-ejecuciones completas publicadas.
- Licencia: Apache-2.0 permite uso comercial, pero el contenido generado y el cumplimiento normativo son responsabilidad del usuario; conviene revisar las implicaciones legales de desplegar un modelo sin filtros en produccion.
- Plataforma: el formato MLX solo funciona en Apple Silicon; no es portable a CUDA ni a CPU x86 sin conversion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-MLX-8bit
- Modelo padre (BF16 uncensored): https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
- Modelo base oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion GGUF flagships: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Artefactos de auditoria (en el repo): `eval_artifacts/full_benchmarks/eval_audit.json`
- Checksums (en el repo): `SHA256SUMS.txt`
