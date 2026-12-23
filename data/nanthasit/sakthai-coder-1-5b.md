# Nanthasit/sakthai-coder-1.5b

## Resumen

SakThai Coder 1.5B es un ajuste fino de Qwen2.5-Coder-1.5B-Instruct desarrollado por el usuario Nanthasit, empaquetado exclusivamente en formato GGUF Q4_K_M para inferencia offline sobre CPU. Pertenece a la rama "coder" de la familia SakThai, un conjunto de modelos pequenos orientados a generacion de codigo y tool calling con requisitos de memoria muy bajos (por debajo de 1,2 GB).

El modelo resuelve un problema concreto: disponer de un asistente de codigo capaz de generar JSON valido para llamadas a herramientas en entornos sin GPU, como portatiles, contenedores ligeros o sistemas air-gapped. Con 1.777 millones de parametros y una ventana de contexto operativa de 4096 tokens (segun los ejemplos de la model card), prioriza el consumo minimo de recursos sobre el rendimiento bruto.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, tamano reducido y soporte nativo de llama.cpp/Ollama, lo que facilita su integracion en pipelines de desarrollo locales y agentes de codigo de bajo coste. El autor declara tasas del 100% en tool call y validez JSON sobre su propio benchmark SakThai Bench v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.777.088.000 (1,78 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de la model card); contexto nativo del modelo base no confirmado |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-cpp-python / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5, y se ajusta mediante fine-tuning supervisado sobre una mezcla de datos de instrucciones orientadas a codigo y el corpus de formato de herramientas de SakThai. Los datasets declarados en la model card son `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7`, `Nanthasit/sakthai-bench-v2` y `Nanthasit/sakthai-irrelevance-supplement`; no se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La innovacion principal no es arquitectonica sino de empaquetado: el modelo se distribuye como un unico archivo GGUF cuantizado a Q4_K_M, lo que reduce el peso del repositorio a 1,2 GB y permite ejecucion en CPU con llama.cpp usando `--n-gpu-layers 0`. La model card recomienda temperatura 0.2, top_p 0.9 y max_new_tokens 1024 para generacion de codigo.

## Capacidades

- Generacion y autocompletado de codigo en lenguajes habituales (Python, entre otros; la model card muestra ejemplos en Python).
- Correccion de errores y refactorizaciones pequenas.
- Generacion de JSON para tool calling y function calling, con soporte de llamadas en paralelo segun la propia familia SakThai.
- Conversacion multi-turno orientada a tareas de programacion.
- Inferencia offline en CPU sin GPU, mediante llama.cpp, llama-cpp-python u Ollama.
- No se declaran capacidades de vision, audio, modo thinking ni razonamiento extendido.

## Casos de uso

- Asistente de codigo local en portatiles sin GPU: el modelo cabe en menos de 1,2 GB de RAM y genera codigo a 8-11 tokens por segundo en 2 hilos, suficiente para autocompletado y explicaciones en un editor.
- Generacion de llamadas a herramientas en agentes ligeros: produce JSON valido para function calling, lo que permite integrarlo en agentes que invocan APIs locales o scripts sin depender de servicios en la nube.
- Pipelines de CI/CD en contenedores: al ejecutarse con llama.cpp y no requerir GPU, puede desplegarse en runners con recursos limitados para generar tests, parches o documentacion automatica.
- Entornos air-gapped o con requisitos de privacidad: al ser offline y con licencia Apache 2.0, es adecuado para organizaciones que no pueden enviar codigo a APIs externas.
- Prototipado rapido de utilidades de linea de comandos: integrado con llama-cpp-python, sirve para generar scripts y funciones pequenas durante el desarrollo.
- Educacion y formacion en programacion: su baja latencia en CPU y su capacidad conversacional permiten usarlo como tutor local en aulas con hardware modesto.
- Generacion de codigo en dispositivos edge: con 0,5B-1,5B de parametros y cuantizacion Q4_K_M, encaja en Raspberry Pi o mini-PC para tareas de automatizacion.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card:

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Tool calling | SakThai Bench v2 | Tool Call Rate | 1,0 (100%) | Si |
| Tool calling | SakThai Bench v2 | JSON Validity Rate | 1,0 (100%) | Si |
| Generacion de codigo | MBPP | pass@1 (referencia del modelo base) | 71,2 | No |

Nota: el valor de MBPP corresponde al modelo base de referencia, no a una evaluacion propia del ajuste. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: menos de 1,2 GB con GGUF Q4_K_M; ejecutable integramente en CPU.
- GPU recomendadas: no requiere GPU; puede usar GPU opcionalmente con llama.cpp (`-ngl`), pero la model card esta optimizada para `--n-gpu-layers 0`.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en portatiles modernos sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-server`), llama-cpp-python, Ollama y cualquier runtime compatible con GGUF.
- Rendimiento estimado: 8-11 tokens por segundo en CPU con 2 hilos, segun la model card.
- Configuracion recomendada: contexto 4096, temperatura 0.2, top_p 0.9, max_new_tokens 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| SakThai Coder 1.5B | 1,78 B | 4096 (uso recomendado) | Si (JSON validado en SakThai Bench v2) | Apache 2.0 | GGUF Q4_K_M |
| Qwen2.5-Coder-1.5B-Instruct | 1,5 B | 32K (segun documentacion del base) | Si | Apache 2.0 | safetensors, GGUF |
| SakThai Context 1.5B Tools SFT v7 | 1,5 B | no disponible | Si (BFCL v3 AST 65,6%) | Apache 2.0 | LoRA adapter |
| SakThai Context 0.5B Merged v8 | 0,5 B | no disponible | Si (BFCL v3 AST 47,6%) | Apache 2.0 | Pesos completos |

El modelo se posiciona como la variante "coder" de la familia SakThai, mientras que las variantes "context" priorizan tool calling evaluado con BFCL v3. Frente al Qwen2.5-Coder-1.5B-Instruct original, SakThai Coder 1.5B anade ajuste sobre datos de tool calling y un empaquetado GGUF listo para CPU, a costa de una distribucion limitada a una sola cuantizacion.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo; al derivar de Qwen2.5-Coder hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Alucinacion: como modelo de 1,5B, el riesgo de generar APIs, funciones o dependencias inexistentes es alto; conviene validar el codigo generado.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: los ejemplos usan 4096 tokens; no se confirma el contexto nativo completo del modelo base en esta distribucion.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-1.5B-Instruct tiene su propia licencia Apache 2.0, compatible.
- Distribucion: solo se publica GGUF Q4_K_M; no hay safetensors ni otras cuantizaciones, lo que limita el reajuste fino o la conversion a otros formatos.
- Benchmarks: los resultados de tool calling provienen de un benchmark propio del autor (SakThai Bench v2), no de evaluaciones independientes; el dato de MBPP es una referencia del modelo base, no del ajuste.
- Produccion: el modelo no esta pensado para tareas de razonamiento complejo ni contextos largos; su uso recomendado es generacion de codigo y tool calling en entornos ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-coder-1.5b
- Perfil del autor: https://huggingface.co/Nanthasit
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
