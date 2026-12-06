# BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4

## Resumen

Qwen4-35B-A3B-BE-NVFP4 es una cuantización en NVFP4 del modelo Qwen4-35B-A3B-BE, un derivado no censurado ("uncensored") del Qwen4-35B-A3B de Qwen. Lo publica BlackwellBoy, un autor independiente, y combina tres intervenciones: un proceso de "abliteration" con Heretic 2.1.0 sobre los trials publicados por davetha, una compresión de los expertos enrutados a NVFP4 mediante NVIDIA Model Optimizer (con el resto de pesos en BF16 y la tabla de n-gramas en FP8), y un empaquetado orientado a servir varias sesiones concurrentes en una única NVIDIA DGX Spark.

El modelo es un MoE con 56.823.261.843 parámetros totales (según los safetensors) y 3B parámetros activos por token, con una ventana de contexto de 262.144 tokens. Incorpora una capa MTP (multi-token prediction) como drafter integrado, pensada para emparejarse con DFlash2 de RadixArk y acelerar la decodificación especulativa en SGLang.

Es relevante ahora porque demuestra que un MoE de ~57B parámetros puede servirse en hardware de escritorio de gama Blackwell (DGX Spark, RTX 5090) manteniendo calidad cercana al release FP8 oficial de Qwen en pruebas de matemáticas y conocimiento, y porque el ecosistema de recetas (Hibana, SGLang, DFlash2) ya permite despliegues multiusuario reales sobre ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con capa MTP integrada; atención lineal tipo Mamba-SSM combinada con atención estándar (según flags de SGLang) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 en expertos enrutados, FP8 en tabla de n-gramas, BF16 en el resto; repo etiquetado como 8-bit / modelopt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,9 GB), layout estándar de Hugging Face |

## Arquitectura y entrenamiento

La base es el Qwen4-35B-A3B, un transformer de mezcla de expertos con 3B parámetros activos por token. La model card menciona explícitamente una capa MTP (multi-token prediction) incluida como drafter interno, y los flags de SGLang del autor (`--mamba-ssm-dtype bfloat16`, `--linear-attn-prefill-backend flashinfer`, `--qsa-indexer-dtype fp8_e4m3`) apuntan a un híbrido de atención lineal tipo SSM/Mamba con indexación QSA, además de atención estándar. No se detalla en la información disponible la composición del dataset de preentrenamiento ni si hubo fases de RLHF o DPO.

El pipeline de creación tiene dos etapas documentadas. Primero, el modelo se "descensura" con Heretic 2.1.0 (método ARA) partiendo de los trials publicados por davetha en `davetha/Qwen4-35B-A3B-Heretic`. Segundo, se comprime: los expertos enrutados pasan a NVFP4 con NVIDIA Model Optimizer calibrado sobre datos propios del autor, la tabla de n-gramas queda en FP8 y el resto de pesos se mantiene en BF16. La innovación práctica es el empaquetado para decodificación especulativa: la capa MTP más DFlash2 permiten servir a varios usuarios simultáneos en una sola DGX Spark con perfil `fast` de Hibana.

## Capacidades

- Generación de texto y razonamiento de propósito general, con modo "thinking" desactivable (la model card reporta pruebas con thinking off).
- Matemáticas: 195/200 en GSM8K según la evaluación del autor.
- Conocimiento general: 294/400 en MMLU según la evaluación del autor.
- Código y salida estructurada: la model card indica que son las cargas más rápidas en su benchmark (55-78 tok/s por usuario con 4 usuarios).
- Tool calling y function calling: SGLang se lanza con `--tool-call-parser qwen4`, lo que habilita el parseo nativo de llamadas a herramientas.
- Razonamiento multi-paso y agentes: soportado vía `--reasoning-parser qwen4` y la ventana de 262.144 tokens.
- Decodificación especulativa: capa MTP integrada, compatible con DFlash2.
- Servicio multiusuario: probado con perfil `fast` de Hibana hasta 8 usuarios y perfil `throughput` hasta 128 usuarios.
- Capacidades multilingües: no disponible (los idiomas no se detallan en la información proporcionada).
- Visión y audio: no disponible; el pipeline es text-generation.

## Casos de uso

- Asistente conversacional multiusuario en una DGX Spark: con el perfil `fast` de Hibana y DFlash2, el modelo atiende hasta 8 usuarios concurrentes con 60 tok/s por usuario (mediana) y 256-264 tok/s agregados, suficiente para un equipo pequeño con un solo nodo.
- Generación de código en pipelines de CI/CD: el modelo rinde mejor en código y salida estructurada (55-78 tok/s por usuario con 4 usuarios) y soporta tool calling vía el parser `qwen4`, lo que permite integrarlo en flujos de revisión automática o generación de parches.
- Razonamiento matemático y verificación: con 195/200 en GSM8K, es adecuado para resolución de problemas aritméticos y comprobación de cálculos en herramientas educativas o de análisis financiero.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o extraer información de contratos, informes o bases de código completas en una sola pasada.
- Agentes con razonamiento multi-paso: el parser de razonamiento y la capa MTP habilitan bucles de agente con decodificación especulativa, útil para automatización de tareas con varias llamadas a herramientas.
- Despliegue en estación de trabajo con RTX 5090: el autor ofrece la variante no cuantizada a NVFP4 (`Qwen4-35B-A3B-BE`) con 350-450 tok/s, por lo que este repo sirve como referencia de cuantización para entornos con menos VRAM.
- Investigación sobre alineación y censura: al ser un modelo "uncensored" derivado con Heretic, es útil para estudiar el efecto de la abliteration en la calidad y los sesgos, comparándolo con el release FP8 oficial de Qwen.

## Benchmarks y rendimiento

Evaluación del autor, greedy, thinking off, en SGLang sobre una DGX Spark, contra el release FP8 de Qwen:

| Test | Qwen FP8 | Este modelo |
|---|---:|---:|
| GSM8K (de 200) | 193 | 195 |
| MMLU (de 400) | 295 | 294 |

Rendimiento multiusuario con Hibana `fast`, batch 8, DFlash2, prompts únicos, greedy, thinking off, respuestas de 400 tokens, 3 rondas (tok/s por usuario, mediana / usuario más lento):

| Usuarios simultáneos | Por usuario (tok/s) | Total (tok/s) |
|---:|---:|---:|
| 1 | 135 | 105-139 |
| 4 | 70 / 40 | 150-192 |
| 6 | 68 / 33 | 192-262 |
| 8 | 60 / 33 | 256-264 |

Con el perfil `throughput` de Hibana: 513-539 tok/s totales con 16 usuarios y 1.515-1.552 con 128. No se han publicado resultados de benchmarks estándar adicionales (p. ej. HumanEval, MMLU-Pro, MATH) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 46,9 GB en safetensors; en inferencia con SGLang el autor usa `--mem-fraction-static 0.65`, lo que en una DGX Spark (128 GB de memoria unificada) deja margen para KV cache y el drafter DFlash2.
- GPU recomendadas: NVIDIA DGX Spark (hardware de referencia del repo) y RTX 5090 (para la variante no NVFP4 del mismo autor). No se documenta soporte en A100/H100 en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090 según el autor (350-450 tok/s con la variante Basalt), y en DGX Spark con el stack completo.
- Opciones de despliegue: SGLang (imagen `lmsysorg/sglang:qwen4`, probada por el autor), Hibana (receta `qwen4-be-spark-multi`) y, por el layout estándar de Hugging Face, potencialmente vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 135 tok/s por usuario con un solo usuario; 60 tok/s por usuario con 8 usuarios; hasta 1.552 tok/s agregados con 128 usuarios en perfil `throughput`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BE-NVFP4 (este) | 56,8B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face | NVFP4, uncensored, MTP, optimizado para DGX Spark |
| Qwen4-35B-A3B (FP8 oficial de Qwen) | ~57B totales / 3B activos | 262.144 (según referencia del autor) | Apache 2.0 (según release de Qwen) | Hugging Face | Base censurada; referencia de calidad en las pruebas del autor |
| Qwen4-35B-A3B-BE (Basalt, RTX 5090) | ~57B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face | Misma base uncensored sin NVFP4; 350-450 tok/s en RTX 5090 |
| Qwen4-35B-A3B-BE-Spark (Basalt) | ~57B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face | Variante para un único usuario en DGX Spark; 176 tok/s en código |

No se dispone de datos de benchmarks de los modelos alternativos más allá de las cifras del propio autor frente al FP8 oficial.

## Limitaciones y advertencias

- Modelo "uncensored": el proceso de abliteration con Heretic elimina salvaguardas de alineación, por lo que puede generar contenido que los modelos base rechazarían. Requiere moderación externa en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de calibración; los benchmarks del autor son de opción múltiple y matemáticas, no de generación abierta.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe ni calidad por idioma.
- Evaluación limitada: solo GSM8K (200 preguntas) y MMLU (400 preguntas), ambas con thinking off; no hay datos de HumanEval, MATH, MMLU-Pro ni evaluaciones de seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los trials de Heretic pueden arrastrar condiciones adicionales que no se detallan en la información disponible.
- Dependencia de hardware y stack: el rendimiento reportado se obtuvo con Hibana, DFlash2 y una imagen SGLang concreta (`lmsysorg/sglang:qwen4`); el rendimiento en otras configuraciones no está verificado.
- `--trust-remote-code` ejecuta código Python incluido en el repo (procedente del release original de Qwen); conviene auditar antes de desplegar.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad.
- "Blackwell Edition" es un nombre propio del autor, no un release oficial de NVIDIA ni de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-NVFP4
- Modelo base (BE): https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE
- Variante para un usuario en DGX Spark: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-BE-Spark
- Trials de Heretic de davetha: https://huggingface.co/davetha/Qwen4-35B-A3B-Heretic
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Receta multiusuario Hibana para DGX Spark: https://github.com/Blackwellboy/qwen4-be-spark-multi
- Proyecto Hibana: https://github.com/sharar-project/hibana
- Heretic (abliteration): https://github.com/p-e-w/heretic
- Organización Qwen: https://huggingface.co/Qwen
