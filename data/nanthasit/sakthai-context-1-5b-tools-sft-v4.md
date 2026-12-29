# Nanthasit/sakthai-context-1.5b-tools-sft-v4

## Resumen
SakThai Context 1.5B — Tool-Calling QLoRA v4 es un adaptador LoRA (PEFT) en inglés afinado sobre `Qwen/Qwen2.5-1.5B-Instruct` por el usuario Nanthasit (House of Sak). Su proposito es especializar un modelo de 1.5B parametros en tool calling estructurado, es decir, la seleccion de herramientas y la generacion de llamadas con argumentos validos, con un dataset propio de ciclos (`Nanthasit/sakthai-cycle-suite-v1` v1.4.0) depurado frente a fugas de datos.

El entrenamiento emplea QLoRA de 4 bits NF4 con rango 16, sobre una unica GPU T4 de Kaggle, con precision fp16, batch 1x16, secuencia de 1024 tokens y 3 epocas con sobremuestreo x3 de llamadas paralelas. El autor reporta 729 pasos y 4 h 03 min de entrenamiento, con una perdida final de train de 0,774 y una precision de token en evaluacion de 0,881.

En la model card el propio autor marca esta version como **deprecada/superada** y recomienda migrar a `sakthai-context-1.5b-tools-sft-v7`, que obtiene un BFCL v3 Non-Live AST de 65,6 % estricto (frente a 61,3 % de esta v4) y 90,6 % en la seleccion de bench-v2. La relevancia de esta ficha, por tanto, es de utilidad para trazabilidad experimental y comparativa interna de la familia SakThai, no como modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA |
| Parametros totales | 1,5B (modelo base); parametros del adaptador: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (la secuencia de entrenamiento usada fue de 1024 tokens) |
| Tipos de cuantizacion | Entrenamiento QLoRA 4 bits NF4; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
Se trata de un ajuste fino parametrizado eficiente del modelo base `Qwen/Qwen2.5-1.5B-Instruct`, de 1,5 mil millones de parametros y arquitectura transformer decoder-only de la familia Qwen2.5. El adaptador se entrena con QLoRA: cuantizacion NF4 a 4 bits del modelo base, rango LoRA 16 y librerias `trl` y `peft`. No se especifican en la documentacion disponible detalles adicionales como el modulo de atencion, el tipo de posicionamiento o el numero de capas, por lo que se remite al `config.json` del modelo base.

El dataset de entrenamiento es `Nanthasit/sakthai-cycle-suite-v1` v1.4.0, descrito por el autor como solo en ingles y verificado frente a fugas. No se indica el numero total de tokens ni la composicion completa del conjunto. El proceso consta de SFT supervisado con 3 epocas y un sobremuestreo x3 de ejemplos de llamadas paralelas, con tasa de aprendizaje 2e-4, batch 1x16 y secuencia 1024, en una GPU T4 de Kaggle en fp16. El autor concluye con su hipotesis de que 3 epocas sobreajustan en el tamano 1.5B, del mismo modo observado en el tamano 0.5B. No se documenta RLHF ni DPO.

## Capacidades
- Generacion de texto conversacional en ingles heredada del modelo base Qwen2.5-1.5B-Instruct.
- Tool calling: seleccion de la herramienta correcta a partir de una lista de funciones expuestas al modelo.
- Generacion de llamadas con argumentos estructurados, evaluada con BFCL v3 (suites Non-Live) y con el benchmark propio SakThai Bench v2.
- Soporte de llamadas multiples o paralelas, reforzado mediante el sobremuestreo x3 durante el entrenamiento.
- Razonamiento multi-paso y ejecucion en bucle como agente: no documentado explicitamente en la informacion disponible.
- Capacidad multilingue: limitada al ingles segun el campo `language: en` de la model card.
- Capacidades especiales (modo de razonamiento, vision, audio, decodificacion especulativa): no disponibles.

## Casos de uso
- Enrutado de herramientas en agentes conversacionales: el modelo recibe las definiciones de funciones disponibles y decide cual invocar, respaldado por un 90,12 % de seleccion en BFCL v3 Non-Live y un 90,0 % en SakThai Bench v2.
- Automatizacion de tareas internas con APIs simples: util por su tamano de 1,5B, que permite ejecutarlo en GPUs modestas y desplegar over una API HTTP con peticiones cortas.
- Generacion de llamadas paralelas: adecuado para escenarios en los que el agente debe invocar varias herramientas en el mismo turno (por ejemplo, consultar inventario y precios a la vez), gracias al sobremuestreo x3 de llamadas paralelas en el entrenamiento.
- Prototipo de investigacion de PEFT: al ser un adaptador LoRA, sirve para experimentar con tecnicas de fine-tuning eficiente sin necesidad de reentrenar el modelo base.
- Evaluacion comparativa de familias: util para reproducir la comparativa experimental del autor entre versiones (v3, v4, v7) sobre BFCL v3 y bench-v2.
- Entornos con restricciones de memoria: con 1,5B parametros en cuantizacion de 4 bits el modelo cabe en GPUs de consumo (T4, RTX 3060 en adelante, orientativamente), lo que facilita pruebas locales.
- Al ser la model card la que marca la deprecacion, el caso de uso de produccion solo es recomendable si se valida primero que la version recomendada (v7) no cubre los requisitos, o si se requiere reproducibilidad concreta de la v4.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, todos con `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90,0 % |
| SakThai Bench v2 | Overall Strict | 31,3 % |
| SakThai Bench v2 | Held-Out Tools (n=41) | 87,8 % |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 90,12 % |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 61,31 % |
| BFCL v3 (n=1240) | Overall AST (micro) | 62,34 % |

Cifras adicionales publicadas en la model card: SakThai Bench v2 parcial 43,8 %, 0 degeneraciones, evaluado en Colab T4.

## Requisitos de hardware
- Inferencia sobre el modelo base Qwen2.5-1.5B-Instruct: en fp16 aproximadamente 3 GB de VRAM solo para pesos mas memoria de KV cache; en cuantizacion 4 bits el pico ronda 1,5-2 GB. La cuantizacion exacta usada por el autor no esta documentada.
- GPU recomendadas: T4 (usada por el autor en entrenamiento y evaluacion), RTX 3060/4060 con 8 GB o superiores, y GPUs de datacenter (A100, L40S) para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, orientativamente en cualquier GPU con 8 GB o mas usando cuantizacion de 4 bits; en fp16 requiere al menos 4-6 GB.
- Opciones de despliegue: el adaptador se carga con `peft` sobre el modelo base, por lo que puede servirse con `transformers`, vLLM (cargando el adaptador LoRA), TGI o fusionarse para usar con llama.cpp/Ollama, siempre que se disponga de pesos GGUF del modelo fusionado (no publicados para esta version).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 seleccion | Licencia | Estado |
|---|---|---|---|---|---|---|
| `sakthai-context-1.5b-tools-sft-v4` (este) | 1,5B | adaptador LoRA | 61,3 % | 90,0 % | Apache-2.0 | Deprecado |
| `sakthai-context-1.5b-tools-sft-v7` | 1,5B | adaptador LoRA | 65,6 % | 90,6 % | Apache-2.0 | Recomendado en 1.5B |
| `sakthai-context-3b-merged-v8.1` | 3B | pesos completos + GGUF | 86,5 % | 86,0 % | Apache-2.0 | Flagship |
| `sakthai-context-0.5b-merged-v8` | 0,5B | pesos completos + GGUF | 47,6 % | 84,4 % | Apache-2.0 | Edge |

Contexto adicional de la familia sakthai: `3b-merged-v6` (77,3 % BFCL AST), `3b-merged-v3` (74,3 %) y `3b-merged-v4` (73,8 %), todos con pesos completos y variantes GGUF. La comparativa con `Qwen/Qwen2.5-1.5B-Instruct` original en tareas de tool calling no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- **Deprecado**: el propio autor indica que esta v4 queda superada por `1.5b-tools-sft-v7`; no se recomienda su uso en nuevas integraciones.
- **Idioma**: solo ingles; no apto para conversacion o tool calling en castellano sin validacion adicional.
- **Contexto**: la ventana de contexto del base Qwen2.5-1.5B no se documenta en la ficha; el entrenamiento se realizo con secuencias de 1024 tokens, por lo que el comportamiento con prompts mas largos no esta verificado.
- **Tasa de exito estricta** baja en bench-v2 (31,3 %), lo que sugiere que, aun con buena seleccion, la exactitud de argumentos es limitada.
- **Adaptador LoRA**: no incluye pesos completos ni GGUF; requiere cargar el modelo base y aplicar el adaptador, lo que anade una dependencia operativa.
- **Benchmarks no verificados**: todas las cifras son declaradas por el autor con `verified: false`; no han sido auditadas de forma independiente.
- **Riesgo de alucinacion**: no documentado por el autor; el modelo base Qwen2.5-1.5B no esta verificado para casos criticos sin salvaguardas adicionales.
- **Sesgos**: no hay informacion disponible sobre sesgos del adaptador ni del dataset de entrenamiento.
- **Licencia**: Apache-2.0, permite uso comercial, siempre que se cumplan las condiciones de atribucion del modelo base Qwen2.5, que tambien se distribuye bajo Apache-2.0 segun la documentacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada en 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Version flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Version edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
