# ggufvault/LFM2.5-2.6B-i1-GGUF

## Resumen

LFM2.5-2.6B-i1-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo LFM2.5-2.6B, desarrollado originalmente por LiquidAI y cuantizado por ggufvault. Se trata de un modelo de generacion de texto de 2.697 millones de parametros con arquitectura Lfm2ForCausalLM y una ventana de contexto maxima de 131.072 tokens (128K), pensado para despliegue local en entornos con recursos limitados ("edge").

El repositorio ofrece las variantes de cuantizacion no lineal IQ4_NL, IQ4_XS e IQ3_M, generadas con llama.cpp mediante calibracion imatrix y proteccion de tensores de salida/embedding en Q8_0. Estan listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, lo que facilita su integracion en flujos de trabajo de desarrollo sin necesidad de infraestructura GPU dedicada.

Su relevancia actual reside en que combina un modelo base con buen rendimiento en tareas de agentes, tool calling y razonamiento matematico (segun los benchmarks del modelo base) con un tamano lo suficientemente reducido para caber en GPU de consumo o incluso en CPU, manteniendo un contexto de 128K tokens. El modelo es multilingue, con soporte para arabe, chino, ingles, frances, aleman, hindi, indonesio e italiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal, segun nombre de clase del modelo base) |
| Parametros totales | 2.697.198.592 (2.70B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con proteccion de tensores en Q8_0) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it |
| Licencia | other |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base LFM2.5-2.6B emplea la clase de arquitectura Lfm2ForCausalLM, propia de la familia LFM2 de LiquidAI, con 2.70B parametros densos y un contexto maximo de 131.072 tokens. La nomenclatura de los tags del autor ("lfm2", "liquid") indica que se trata de la evolucion de la familia LFM2, orientada a despliegue en dispositivos ("edge").

Las cuantizaciones de este repositorio se generaron con llama.cpp aplicando un metodo imatrix (calibracion con matriz de importancia) sobre el corpus bartowski_v6, que segun la model card combina datos de chat multi-turno, tool calling, chain-of-thought matematico y codigo (Bartowski calibration_datav5.txt, OpenHermes-2.5, GSM8K y python_code_instructions_18k_alpaca). Se aplica proteccion de tensores de salida y embedding en Q8_0 para preservar precision en las capas mas sensibles. El chat template embebido en el GGUF es ChatML (compatible con thinking), con "etiquetas think" y soporte de formato de herramientas.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento y matematicas: el modelo base obtiene 51.87 en AIME25.
- Generacion de codigo: 59.41 en LiveCodeBench v6 (datos del modelo base).
- Tool calling / function calling: formatos de prompt con `# Tools` y bloques de llamada de herramienta; puntuaciones destacadas en BFCLv4 (56.88) y ToolSandbox (77.83).
- Uso en agentes y razonamiento multi-paso: capacidades de browsing y agentes (BrowseComp+ 26.89, PinchBench 68.22, Claw-Eval 62.85).
- Modo thinking: el chat template soporta contenido de razonamiento preservable mediante "etiquetas think".
- Seguimiento instruccional: IFBench 59.17, Multi-IF 80.07, IFStruct 85.49.
- Multilingue: 8 idiomas (ar, zh, en, fr, de, hi, id, it).
- Compatible con los endpoints dela plataforma de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con memoria extensa gracias a sus 131.072 tokens de contexto, manteniendo coherencia en historiales largos conversacionales.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, pruebas unitarias o resumenes de cambios en repositorios.
- Agentes autonomos de bajo coste: las puntuaciones en BFCLv4, ToolSandbox y PinchBench lo hacen viable en flujos de razonamiento multi-paso con llamadas a herramientas en GPU de consumo.
- Asistentes en dispositivos de borde (edge): su tamano (2.70B) y las cuantizaciones IQ3/IQ4 permiten ejecutarlo en portatiles, mini-PC o dispositivos con poca VRAM, sirviendo como asistente local sin dependencia de la nube.
- Analisis y resumen de documentos extensos: la ventana de 128K permite procesar informes, contratos o articulos largos en una sola llamada al modelo.
- Generacion multilingue: cobertura de ocho idiomas para traduccion, resumen o generacion de contenido en contextos europeos (fr, de, it) y asiaticos (zh, ar, hi, id).
- Chatbots de prototipado rapido: despliegue inmediato en Ollama o LM Studio para validar ideas sin infraestructura, con un chat template ChatML compatible con ecosistemas tipo Qwen.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base LFM2.5-2.6B (antes de cuantizar), copiados de la model card original:

| Benchmark | LFM2.5-2.6B | gemma-4-E2B-it | gemma-4-E4B-it | Qwen3.5-4B | Qwen3.5-9B |
|---|---:|---:|---:|---:|---:|
| AA-Omni-Public Index | -29.50 | -74.47 | -49.03 | -54.30 | -50.43 |
| AA-Omni-Public Acc | 8.13 | 6.37 | 8.33 | 17.63 | 21.30 |
| AA-Omni-Public Non-hallu | 59.04 | 13.67 | 37.42 | 12.66 | 8.84 |
| AIME25 | 51.87 | 26.33 | 34.27 | 49.33 | 56.07 |
| LiveCodeBench v6 | 59.41 | 54.92 | 63.77 | 60.85 | 69.86 |
| IFBench | 59.17 | 34.08 | 39.24 | 48.40 | 56.47 |
| Multi-IF | 80.07 | 69.44 | 77.35 | 55.67 | 62.55 |
| IFStruct | 85.49 | 64.85 | 76.65 | 36.25 | 78.50 |
| BFCLv4 | 56.88 | 36.98 | 46.39 | 50.56 | 60.13 |
| ToolSandbox | 77.83 | 52.40 | 65.00 | 75.55 | 76.44 |
| τ³-Bench Banking | 5.67 | 3.35 | 4.12 | 5.45 | 5.15 |
| Claw-Eval average (EN) | 62.85 | 53.14 | 58.02 | 62.28 | 66.53 |
| PinchBench | 68.22 | 44.24 | 55.09 | 71.26 | 71.45 |
| BrowseComp+ (OpenClaw) | 26.89 | 8.31 | 15.90 | 24.46 | 27.23 |

No se han publicado resultados de benchmarks especificos para las cuantizaciones IQ4_NL, IQ4_XS e IQ3_M en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.0-2.5 GB en IQ4_NL/IQ4_XS y 1.3-1.8 GB en IQ3_M (estimacion a partir de 2.70B parametros; el repo completo ocupa 4.6 GB).
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 o superiores; A100/H100 innecesarias para este tamano salvo cargas de alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (o incluso en CPU via llama.cpp).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el tag de transformers sugiere compatibilidad del formato original, aunque la inferencia practica con estos GGUF se hace con llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| LFM2.5-2.6B (base) | 2.70B | 131.072 | other | Hugging Face (LiquidAI) |
| LFM2.5-2.6B i1-GGUF (este) | 2.70B | 131.072 | other | Hugging Face (ggufvault) |
| gemma-4-E2B-it | 5.1B | no disponible | no disponible | no disponible en la informacion |
| gemma-4-E4B-it | 8B | no disponible | no disponible | no disponible en la informacion |
| Qwen3.5-4B | 4.7B | no disponible | no disponible | no disponible en la informacion |
| Qwen3.5-9B | 9.7B | no disponible | no disponible | no disponible en la informacion |

Los modelos comparativos provienen de la tabla de benchmarks de la model card; sus datos de licencia y contexto no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo entrenado con datos mayoritariamente internet, cabe esperar sesgos habituales, pero no estan documentados aqui.
- Riesgo de alucinacion: el modelo base obtiene 8.13 en AA-Omni-Public Acc y 59.04 en Non-hallu, lo que indica una tasa de aciertos baja en tareas abiertas y un riesgo de alucinacion apreciable en dominios abiertos.
- Limitaciones de contexto e idioma: aunque el contexto es de 128K, cabe esperar degradacion en tareas de razonamiento con ventanas muy llenas; los idiomas soportados son ocho (ar, zh, en, fr, de, hi, id, it) y otros idiomas no estan garantizados.
- Restricciones de licencia: la licencia es "other", lo que implica que su uso comercial no esta garantizado sin revisar los terminos completos del modelo base en LiquidAI/LFM2.5-2.6B.
- Caveats de cuantizacion: las cuantizaciones IQ3_M e IQ4_XS pierden precision frente al modelo original; la model card no publica curvas de degradacion por cuantizacion, solo los benchmarks del modelo base.
- El chat template expone "etiquetas think" y soporte de herramientas, que requieren clients con soporte de templates Jinja (`--jinja` en llama.cpp) para funcionar correctamente.
- El repositorio tiene 0 likes y 1.178 descargas, lo que sugiere un proyecto joven sin validacion amplia de la comunidad; conviene hacer pruebas propias antes de llevarlo a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/LFM2.5-2.6B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Lineage base: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Variante con K-Quants estandar: https://huggingface.co/ggufvault/LFM2.5-2.6B-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
