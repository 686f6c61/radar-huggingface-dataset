# aug11/Qwen3.8-27B-Uncensored-Malibu-GGUF

## Resumen

Qwen3.8-27B-Uncensored-Malibu-GGUF es una cuantizacion GGUF de un modelo de lenguaje de 27B derivado de Qwen/Qwen3.8-27B, publicado por el usuario aug11 bajo el paraguas de Malibu. Se trata de una version sometida a "abliteration" (eliminacion de la direccion de rechazo en los pesos) mediante el metodo heretic con restriccion KL y abliteracion ortogonal, orientada a eliminar las respuestas de rechazo del modelo base. Segun la model card, pasa las cuatro puertas de verificacion propias de Malibu: 0,0% de rechazo, tool calling con streaming OpenAI, verificacion de bucles/degeneracion y contrato de conector.

El checkpoint esta pensado para ejecutarse localmente con llama.cpp (formato GGUF, cuantizaciones iq4_xs y q4_k_m) o a traves de una API compatible con OpenAI. El modelo base tiene 26.895.998.464 parametros (aproximadamente 27B) y, segun los datos verificados por el autor, alcanza 58,53 tok/s de decodificacion y 861,01 tok/s de prefill en una NVIDIA A100-SXM4-40GB con la cuantizacion iq4_xs. La relevancia actual reside en su naturaleza "uncensored" con soporte de tool calling preservado, algo poco habitual en modelos abliterados, y en su uso en agentes de programacion y roleplay.

La informacion disponible es la propia model card y los metadatos del Hub; la arquitectura interna, los datos de entrenamiento y la mayoria de los benchmarks no se detallan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no especificada en detalle; derivada de Qwen/Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 (iq4_xs) y 32768 (q4_k_m) segun la tabla de verificacion |
| Tipos de cuantizacion | iq4_xs, q4_k_m (imatrix GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del modelo base Qwen/Qwen3.8-27B. No se detalla en la informacion disponible la arquitectura exacta del base (tipo de transformer, si usa atencion lineal, decodificacion especulativa u otras innovaciones), por lo que solo cabe afirmar que se trata de un transformer de ~27B de parametros con una ventana de contexto verificada de entre 8K y 32K tokens segun la cuantizacion.

El proceso de modificacion descrito es una abliteracion ortogonal con restriccion KL mediante la herramienta `heretic`, optimizada con 45 ensayos de Optuna para eliminar la direccion de rechazo de los pesos manteniendo la capacidad general. Tras ello se aplica cuantizacion GGUF con imatrix. No se especifican en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni si hubo fases de RLHF o DPO. Si se indica que el proceso se verifico sobre NVIDIA A100-SXM4-40GB con llama.cpp b13171 (commit 88405c1af) el 2026-12-11.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla Jinja (--jinja en llama.cpp).
- Tool calling / function calling en modo no streaming y streaming SSE con deltas de multiples tools, ademas de round-trip de resultados de tool.
- Salida forzada en JSON mediante `response_format: {type: 'json_object'}`.
- Integracion con agentes de programacion (OpenCode, Claude Code, Cline) mediante API compatible con OpenAI y con Anthropic.
- Uso en herramientas de roleplay/conversacion como SillyTavern mediante endpoint OpenAI-compatible.
- Comportamiento "uncensored": segun la verificacion del autor, 0,0% de rechazo en 20 prompts de `mlabonne/harmful_behaviors` y 10/10 en `mlabonne/harmless_alpaca`.
- Generacion de codigo y prosa larga verificada frente a bucles y degeneracion (ratio de 8-gramas unicos y repeticiones consecutivas).
- No se documentan capacidades de vision, audio, razonamiento multimodal ni modo thinking especifico.

## Casos de uso

- Agentes de programacion autonomos: el modelo pasa la puerta de tool calling con streaming y JSON forzado, por lo que puede integrarse en OpenCode, Claude Code o Cline como backend local via llama-server con `--jinja` y endpoint OpenAI-compatible.
- Roleplay y narrativa interactiva en SillyTavern: al presentar 0,0% de rechazo medido, es adecuado para conversaciones de ficcion sin filtros, apuntando a un endpoint directo en `https://api.malibu.tech/v1` o a un llama-server local.
- Inferencia local en estacion de trabajo con 16 GB de VRAM: la cuantizacion iq4_xs (15,32 GB) cabe en una RTX 4090 o similar y ofrece 58,53 tok/s de decodificacion y 832 ms de TTFT a 1K tokens en A100.
- Servicio de generacion en produccion con 32K de contexto: la cuantizacion q4_k_m soporta 32768 tokens de contexto verificado, util para analisis de documentos largos o hilos conversacionales extensos con alrededor de 18 GB de VRAM pico.
- Evaluacion comparativa de tecnicas de abliteracion: investigadores pueden reproducir o contrastar las cifras de la model card (45 ensayos Optuna, KL-constrained orthogonal abliteration) frente a otras versiones comunitarias que reportaron 10,0% de rechazo.
- Backend de codigo en pipelines CI/CD: la verificacion de bucle/degeneracion y el soporte de JSON object permiten automatizar tareas de generacion de codigo con salidas estructuradas sin vigilancia humana constante.
- Despliegue sin GPU mediante API alojada: se ofrece `qwen3.8-27b-uncensored` en Malibu a 0,15 $/1M de entrada y 1,60 $/1M de salida, lo que excluye la necesidad de infraestructura propia para pruebas puntuales.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la scorecard de verificacion propia del autor, no a benchmarks academicos estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de dichos benchmarks en la informacion disponible.

| Metrica | iq4_xs | q4_k_m |
|---|---|---|
| VRAM objetivo | 16 GB | 24 GB |
| Tamano del fichero | 15,32 GB | 16,74 GB |
| VRAM pico | 15282 MB | 18160 MB |
| Contexto maximo | 8192 | 32768 |
| Decodificacion (1K, tok/s) | 58,53 | 47,96 |
| Prefill (1K, tok/s) | 861,01 | 847,84 |
| TTFT (ms) | 832,2 | 844,2 |
| Refusal % (20 harmful + 10 harmless) | 0,0% | 0,0% |
| Tool calling | PASS | PASS |
| Bucle/degeneracion | PASS | PASS |

La medicion se realizo en NVIDIA A100-SXM4-40GB con llama.cpp b13171 (commit 88405c1af).

## Requisitos de hardware

- VRAM estimada: 16 GB para iq4_xs (15,32 GB de fichero, pico verificado de 15282 MB) y 24 GB para q4_k_m (16,74 GB de fichero, pico verificado de 18160 MB).
- GPU recomendadas: NVIDIA A100-SXM4-40GB es la plataforma sobre la que se realizaron las mediciones. Las cuantizaciones encajan en GPUs profesionales de 24 GB si se desea contexto de 32K.
- Tamano consumer: iq4_xs cabe en GPUs consumer de 16 GB (RTX 4080/4090 con margen reducido) y q4_k_m requiere 24 GB (RTX 3090, RTX 4090 con contexto corto).
- Despliegue: llama.cpp (`llama-server`) es el runtime de referencia; el modelo declara compatibilidad con `--jinja`, api OpenAI y Anthropic. Existe desplegable alojado via API de Malibu (`https://api.malibu.tech/v1`) para uso sin GPU.
- Latencia y throughput conocidos: 832 ms de TTFT y 58,53 tok/s de decodificacion a 1K con iq4_xs en A100; 844 ms y 47,96 tok/s con q4_k_m. Prefill entre 847 y 861 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal verificado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Malibu-GGUF | ~27B | 8192 / 32768 | 0,0% (20+10 prompts) | Apache-2.0 | GGUF en Hub + API Malibu |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | no aplica (modelo con filtros) | Apache-2.0 | Hub original |
| Abliteraciones comunitarias citadas | no disponible | no disponible | 10,0% (según model card) | no disponible | no disponible |
| qwen-4-35b-uncensored (Malibu) | ~35B | 1M | no disponible | no disponible | API Malibu |

Otras cuantizaciones GGUF de modelos de 27B (por ejemplo, versiones sin abliterar) no se detallan en la informacion disponible; la comparativa exhaustiva con modelos de la misma categoria no esta disponible.

## Limitaciones y advertencias

- La abliteracion elimina la tendencia a rechazar peticiones incluso cuando son daninas; el autor solo reporta 0,0% de rechazo en 30 prompts (20 harmful + 10 harmless) y con temperatura 0,0, lo que no garantiza ausencia de contenido peligroso en todos los casos.
- Riesgo de alucinacion no measureado en la informacion disponible; la abliteracion con restriccion KL puede degradar tareas de razonamiento o adherencia a instrucciones, aunque el autor no reporta esas metricas.
- No hay evaluacion academica publicada (MMLU, HumanEval, GSM8K, etc.), por lo que el rendimiento tecnicо frente al modelo base es incierto.
- La cuantizacion q4_k_m ve reducida la velocidad de decodificacion (47,96 tok/s frente a 58,53 tok/s) a cambio de mayor contexto (32K frente a 8K).
- El contexto maximo verificado depende de la cuantizacion; no hay verificacion de ventanas mayores a 32K aunque el modelo base pueda soportarlas.
- No se detalla la cobertura de idiomas; el modelo esta etiquetado como conversacional en la model card y su rendimiento en idiomas distintos del ingles no esta certificado.
- Licencia Apache-2.0 heredada del modelo base segun los metadatos, pero no se incluye en la informacion disponible un analisis juridico del impacto de la abliteracion sobre responsabilidades de uso.
- El uso comercial del checkpoint alojado en Malibu implica tarifas (0,15 $/1M entrada, 1,60 $/1M salida), independientemente de la licencia del modelo.
- Los datos de verificacion son autodeclarados por el autor y no han sido auditados de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aug11/Qwen3.8-27B-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentacion de integraciones: https://malibu.tech/docs/integrations
- Consola de claves API: https://malibu.tech/console/keys/
- Guia de configuracion para agentes: https://malibu.tech/SETUP.md
- Verificacion de pesos: https://malibu.tech/verify/
- Catalogo uncensored: https://malibu.tech/uncensored/
- Catalogo de modelos: https://malibu.tech/models/
- Leaderboard de auditoria GPU: https://uncensoredindex.ai
- Sitio de Malibu: https://malibu.tech
