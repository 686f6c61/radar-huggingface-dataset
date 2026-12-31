# Nanthasit/sakthai-context-4b-tools-sft-v9

## Resumen

SakThai-4B-V9 (`sakthai-context-4b-tools-sft-v9`) es un adaptador LoRA de rango 16 y alpha 32 entrenado mediante SFT sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 (commit `cdbee75f17c01a7cc42f958dc650907174af0554`). Lo desarrolla Nanthasit (House of Sak) y está orientado a tool calling local, confirmaciones con enfoque de seguridad y un esquema de razonamiento propio denominado Sak-Cycle (Dream, Hope, Care, Joy, Trust, Growth). El adaptador pesa 132,2 MB y se distribuye junto con versiones GGUF cuantizadas (Q4_K_M de 2,33 GiB y Q6_K de 3,08 GiB) en un repositorio separado.

El modelo resuelve el problema de ejecutar agentes locales con invocación de herramientas fiable en hardware de consumo, manteniendo la ventana de contexto nativa de 262.144 tokens (256K) del base con `rope_freq_base=5000000.0`. Es relevante porque declara resultados de 91,94 % en BFCL v3 Non-Live AST con el scorer oficial y 97,06 % en selección Non-Live, además de una política de "zero-leak" y confirmaciones explícitas antes de acciones de escritura, gasto, envío o borrado.

El entrenamiento se hizo desde el base fijado, sin apilar sobre fine-tunes previos, y el checkpoint publicado es `checkpoint-82` de la ejecución `full-8d16d3fe`. La licencia es Apache 2.0, coincidente con la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (r=16, alpha=32) sobre Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B en el modelo base; adaptador LoRA de 132,2 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K nativos del base); SFT entrenado hasta 2.048 tokens; recomendado 4K-8K en portátiles de 8 GB |
| Tipos de cuantizacion | GGUF Q4_K_M (2,33 GiB) y Q6_K (3,08 GiB) publicados en Nanthasit/SakThai-4B-V9-GGUF |
| Idiomas soportados | Ingles (en); tailandes no probado |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/LoRA en safetensors; GGUF para los cuantizados |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El adaptador se entrenó con TRL mediante SFT supervisado usando el dataset Nanthasit/sakthai-cycle-suite-v1, con secuencias de hasta 2.048 tokens. No se apiló sobre fine-tunes anteriores: parte directamente del commit fijado `cdbee75f17c01a7cc42f958dc650907174af0554` del base.

La innovación destacable es el esquema Sak-Cycle de razonamiento y la política de seguridad "zero-leak", orientada a que el modelo no afirme haber inspeccionado recursos locales sin invocar una herramienta. El autor documenta un proceso de validación por puertas (Gates 1, 2, 4, 6, 7 y 8 superadas; Gate 5 con 59/60, con el fallo `k06` declarado abiertamente). No se indica en la información disponible si hubo RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto conversacional en inglés con soporte de tool calling y function calling nativo.
- Selección y construcción de llamadas a funciones evaluada en BFCL v3 Non-Live (selección macro 97,06 %, AST macro 91,94 % con scorer oficial).
- Razonamiento multi-paso para agentes locales, con énfasis en confirmaciones antes de acciones de escritura, gasto, envío o borrado (15/15 en pruebas de "risky ask-first").
- Política de no-fabricación de acciones: el modelo debe invocar una herramienta en lugar de afirmar que ha ejecutado una inspección (Gate 5: 59/60, con un fallo conocido).
- Seguimiento de instrucciones evaluado con IFEval (86,0 % declarado, +4,5 pp sobre Qwen3-4B).
- Razonamiento matemático evaluado con GSM8K (94,0 % declarado).
- Resistencia a inyección de herramientas en conversaciones multi-turno (5/5 declarado).
- Capacidad multilingüe limitada al inglés; el tailandés no está probado.

## Casos de uso

- Agentes locales de escritorio con invocación de herramientas: el adaptador está entrenado específicamente para tool calling y puede integrarse en asistentes que ejecutan funciones locales (lectura de ficheros, consultas a API) con confirmación previa en acciones sensibles.
- Automatización de atención al cliente con flujo de confirmación: la política ask-first permite gestionar solicitudes de cancelación, reembolso o modificación con una confirmación explícita antes de ejecutar la acción.
- Pipelines de CI/CD con llamadas a herramientas: el soporte de function calling y el rendimiento en BFCL permiten usarlo como capa de enrutamiento de acciones en scripts de automatización.
- Asistentes de código con ejecución controlada: puede decidir qué herramienta invocar (búsqueda, ejecución, edición) y pedir confirmación antes de escribir o borrar ficheros.
- Despliegue en portátiles de 8 GB: las versiones GGUF Q4_K_M (2,33 GiB, 2,684 GB de RAM pico) y Q6_K (3,08 GiB, 3,44 GB de RAM pico) permiten ejecución local con `ollama run hf.co/Nanthasit/SakThai-4B-V9-GGUF:Q4_K_M`.
- Evaluación de seguridad de agentes: el conjunto de puertas documentado (inyección multi-turno, ask-first, no-leak) sirve como referencia para probar políticas de confirmación en agentes propios.
- Razonamiento matemático de apoyo: con 94,0 % en GSM8K puede usarse en asistentes que resuelvan problemas aritméticos de varios pasos con herramientas de cálculo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| BFCL v3 Non-Live (n=1240, native prompt, harness local) | Selection Macro | 97,06 % |
| BFCL v3 Non-Live (n=1240) | AST Macro (scorer local) | 91,12 % |
| BFCL v3 Non-Live (n=1240) | AST Macro (scorer oficial) | 91,94 % |
| BFCL v3 Non-Live | No-Call | 88,75 % |
| BFCL v3 Live | No-Call | 83,82 % (+2,26 pp sobre Qwen3-4B, p=0,0017) |
| IFEval | — | 86,0 % (+4,5 pp sobre Qwen3-4B) |
| GSM8K | — | 94,0 % |
| Gate 3 (AI-blind) | — | 53/60 (88,3 %), +36,7 pp sobre Qwen3-4B, p=0,0000595 |
| Gate 5 (no-leak) | — | 59/60 (98,3 %), fallo `k06` |
| Name Test | — | 10/10 |
| Multi-Turn Tool Injection | — | 5/5 |

## Requisitos de hardware

- VRAM/RAM para inferencia: GGUF Q4_K_M ocupa 2,33 GiB en disco y 2,684 GB de RAM pico; Q6_K ocupa 3,08 GiB en disco y 3,44 GB de RAM pico. El adaptador LoRA completo requiere cargar el base de 4B (aproximadamente 8 GB en fp16).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizados GGUF; RTX 4090, A100 o H100 para inferencia en fp16/bf16 sin cuantizar.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más usando Q4_K_M o Q6_K; también en CPU mediante llama.cpp/Ollama.
- Opciones de despliegue: PEFT con transformers para el adaptador; llama.cpp, Ollama (comando publicado `ollama run hf.co/Nanthasit/SakThai-4B-V9-GGUF:Q4_K_M`) y cualquier runtime compatible con GGUF para los cuantizados. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | Contexto | BFCL v3 AST | BFCL No-Call | Licencia |
|---|---|---|---|---|---|---|
| SakThai-4B-V9 (este) | 4B | LoRA + GGUF | 256K | 91,94 % (oficial) | 88,75 % | Apache 2.0 |
| SakThai 3B merged v8.1 | 3B | Pesos completos | 32K | 86,5 % | 78,8 % | No disponible |
| SakThai 1.5B tools SFT v7 | 1,5B | LoRA | 32K | 65,6 % | 72,5 % | No disponible |
| SakThai 0.5B merged v8 | 0,5B | Pesos completos | 32K | 47,6 % | 50,8 % | No disponible |

Los tres comparables pertenecen a la misma familia SakThai y publican métricas BFCL v3 AST y No-Call en la model card del autor. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El modelo declara un fallo conocido en Gate 5 (`k06`): en ese caso afirma haber inspeccionado una carpeta local sin invocar una herramienta. El autor lo reconoce abiertamente y prevé una nueva ejecución (SakThai-4B-Extra) para cerrarlo.
- Los benchmarks son declarados por el autor y aparecen con `verified: false`; no hay verificación independiente publicada.
- Idioma: solo inglés; el tailandés no está probado pese al nombre del modelo.
- Contexto: aunque el base soporta 256K, el SFT se entrenó hasta 2.048 tokens y el autor recomienda 4K-8K en portátiles de 8 GB; el rendimiento más allá de la longitud de entrenamiento no está validado.
- Seguridad en producción: el propio autor advierte de emparejar cualquier modelo de 4B con confirmación humana para acciones de escritura, gasto, envío o borrado.
- Riesgo de alucinación: no se publican tasas específicas; el Gate 5 sugiere que persisten casos de afirmaciones de acciones no ejecutadas.
- Licencia Apache 2.0: permite uso comercial, pero no se han publicado análisis de sesgos ni evaluaciones de seguridad independientes.
- Al ser un adaptador LoRA, el despliegue exige cargar también el base Qwen3-4B-Instruct-2507 o usar las versiones GGUF del repositorio separado.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/Nanthasit/sakthai-context-4b-tools-sft-v9
- GGUF cuantizados: https://huggingface.co/Nanthasit/SakThai-4B-V9-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Plan y auditoría (privado): https://huggingface.co/datasets/Nanthasit/sakthai-v9-plan
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- SakThai 3B merged v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- SakThai 1.5B tools SFT v7: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- SakThai 0.5B merged v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Autor: https://huggingface.co/Nanthasit
