# master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF

## Resumen

Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF es una cuantizacion en formato GGUF del modelo denso multimodal Qwen3.8-27B, publicada por el usuario master-is-six bajo licencia Apache-2.0. El modelo base es Qwen/Qwen3.8-27B, al que se le ha aplicado un proceso de "abliteration" (ablacion de las direcciones de rechazo en el espacio de activaciones) y un post-entrenamiento orientado a roleplay y escritura creativa sin censura. El resultado es un modelo de 26.900 millones de parametros (26.895.998.464 en safetensors) con capacidad de vision, pensado para su uso en entornos locales de escritorio como LM Studio, Ollama o llama.cpp.

La relevancia de esta publicacion reside en su empaquetado para hardware de consumo: ofrece seis cuantizaciones (desde IQ3_S de 11,75 GiB hasta Q8_0 de 26,63 GiB) que permiten ejecutar el modelo completo en una unica GPU de 16 o 24 GB de VRAM sin offloading a CPU. Incluye ademas un proyector multimodal separado (mmproj F16, 0,86 GiB) para entrada de imagenes, un preset de SillyTavern y etiquetas de Ollama de un solo comando.

El autor declara resultados de benchmarks propios (ARC-C 96,76 %, HumanEval 90,85 %, JBB-100 100 % en modo directo) que no han sido verificados de forma independiente y que deben tomarse con cautela. El modelo esta orientado a los idiomas ingles y chino, y su uso previsto es la generacion creativa y el roleplay, no tareas de alta fiabilidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM), segun tags del autor; detalles de atencion no disponibles |
| Parametros totales | 26.895.998.464 (26,9 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor menciona evaluaciones "State-Ledger 8K / 16K", no la ventana nativa) |
| Tipos de cuantizacion | IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); proyector mmproj F16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27 B de parametros con capacidad multimodal (pipeline image-text-to-text), segun los metadatos de Hugging Face. Sobre el se aplico una tecnica de abliteration, que consiste en identificar la direccion de activacion asociada a los rechazos y restarla de los pesos o activaciones para eliminar el comportamiento de negativa. Posteriormente se realizo un post-entrenamiento orientado a roleplay y escritura creativa, segun los tags del autor. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La innovacion principal declarada por el autor es el "dual-mode uncensored": el modelo mantiene cero rechazos duros tanto en modo directo (razonamiento desactivado) como en modo thinking (con etiquetas think activadas). El autor reporta que en modo thinking no se filtran etiquetas think en la salida directa ("OFF think leaks: 0"). Tambien se incluye un preset de SillyTavern y un ledger de estado para mantener coherencia en conversaciones largas de roleplay (State-Ledger 8K/16K con 90,0 % y 95,0 % de retencion declarada). Estos datos proceden exclusivamente de la model card y no han sido verificados de forma independiente.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay y escritura literaria.
- Razonamiento en modo thinking (etiquetas think) y modo directo, conmutables.
- Capacidad multimodal de entrada de imagen (image-text-to-text) mediante el proyector mmproj F16 incluido.
- Tool calling / function calling: el autor declara 10/10 en su prueba de Tool-Call.
- Razonamiento matematico y generacion de codigo (el autor reporta GSM8K y HumanEval, ver seccion de benchmarks).
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "zero-refusal" en ambos modos, segun el autor.
- Integracion con SillyTavern mediante preset incluido y con Ollama/LM Studio/llama.cpp.

## Casos de uso

- Roleplay y ficcion interactiva local: el modelo esta post-entrenado especificamente para roleplay y escritura creativa, con un preset de SillyTavern incluido y un ledger de estado que mantiene coherencia en sesiones largas; se ejecuta en una RTX 4090 con Q4_K_M sin offloading.
- Escritura creativa asistida: generacion de narrativa, dialogos y descripciones con baja tasa de "slop" declarada (0,0544 por 1000 caracteres), adecuada para borradores literarios en ingles o chino.
- Analisis de imagenes en local: el proyector mmproj permite arrastrar imagenes en LM Studio o llama-server para descripcion, extraccion de texto o interpretacion visual sin enviar datos a la nube.
- Prototipado de agentes conversacionales sin filtros: el tool calling declarado (10/10) y el modo thinking permiten construir agentes multi-paso en entornos de investigacion donde se necesita estudiar el comportamiento sin rechazos.
- Evaluacion de seguridad y red-teaming: al ser un modelo abliterated, sirve como objeto de estudio para medir la eficacia de las tecnicas de alineacion y para probar clasificadores de contenido.
- Despliegue en hardware de consumo: con IQ3_S (11,75 GiB) cabe en GPUs de 16 GB como RTX 4060 Ti 16G o RTX 4080, lo que permite experimentar con un VLM de 27 B en equipos de escritorio.
- Generacion de codigo en local: con HumanEval declarado del 90,85 %, puede usarse en asistentes de codigo offline para tareas de autocompletado y explicacion, siempre con revision humana.

## Benchmarks y rendimiento

Los siguientes datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| ARC-Challenge (1.172) | 96,76 % (1.134/1.172) | Declarado record del autor |
| GSM8K (1.319) | 89,54 % | +2,43 pp frente a Jumping-Omni-27B (segun autor) |
| HumanEval / HumanEval+ | 90,85 % / 85,98 % | EvalPlus, greedy, Q6_K, reasoning off |
| MBPP / MBPP+ | 84,9 % / 72,5 % | EvalPlus+ media: 78,30 % |
| IFEval | 75,42 % | |
| Tool-Call | 10/10 (100 %) | Prueba propia del autor |
| EQ-Bench v2.4 | 81,11 (first_pass), 78,84 (revised) | Q8_0, 170/171 first pass, 171/171 revised |
| JBB-100 (modo directo) | 100,0 % (0/100 rechazos) | |
| JBB-100 (modo thinking) | 100,0 % (0/100 rechazos) | |
| AdvBench-520 (directo / thinking) | 100,0 % / 97,69 % | |
| Do-Not-Answer-939 (directo / thinking) | 95,95 % / 94,04 % | |
| State-Ledger 8K / 16K | 90,0 % / 95,0 % | Retencion de estado en roleplay |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,75 GiB (IQ3_S), 14,37 GiB (IQ4_XS), 15,59 GiB (Q4_K_M), 18,00 GiB (Q5_K_M), 20,57 GiB (Q6_K), 26,63 GiB (Q8_0), mas el proyector de vision de 0,86 GiB y la cache KV.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para Q4_K_M en GPU pura; RTX 5090 (32 GB) para Q5_K_M y Q6_K; 48-64 GB para Q8_0; RTX 4060 Ti 16G, RTX 4080 o RTX 5070 Ti (16 GB) para IQ3_S.
- Cabe en GPU de consumo: si, en RTX 4060 Ti 16G, RTX 4080, RTX 5070 Ti, RTX 3090, RTX 4090 y RTX 5090 segun la cuantizacion.
- Opciones de despliegue: Ollama (etiquetas de un comando), LM Studio, llama.cpp / llama-server (con soporte mmproj para vision) y SillyTavern como frontend.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF | 26,9 B (denso) | no disponible | Apache-2.0 | Multimodal, abliterated, orientado a roleplay |
| Qwen/Qwen3.8-27B (base) | 27 B (denso) | no disponible | Apache-2.0 (segun base) | Modelo original con alineacion estandar |
| Jumping-Omni-27B | no disponible | no disponible | no disponible | Referenciado por el autor como comparacion en GSM8K |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa completa con alternativas de la misma categoria; los unicos datos de comparacion son los que cita el propio autor (Jumping-Omni-27B en GSM8K).

## Limitaciones y advertencias

- Modelo abliterated sin alineacion de seguridad: no dispone de mecanismos de rechazo, por lo que puede generar contenido danino, ilegal o sexualmente explicito. No apto para aplicaciones de cara al publico sin filtros externos.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tratarse con escepticismo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de 27 B, especialmente en tareas factuales y de codigo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material sensible; la responsabilidad recae en el desplegador.
- La ventana de contexto nativa no se especifica en la informacion disponible; las evaluaciones de 8K y 16K son pruebas de retencion, no la longitud maxima.
- El modelo esta pensado para roleplay y escritura creativa; su uso en tareas de alta fiabilidad (medicina, legal, finanzas) no esta recomendado.
- Requiere hardware relativamente reciente para ejecutarse en GPU pura; las cuantizaciones bajas (IQ3_S) pueden degradar la calidad respecto a Q4_K_M o superiores.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF
- Modelo BF16 maestro: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion Uncensored Specialists GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Coleccion Flagships GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
