# LaertesAI/Telemach-1.5B-GGUF

## Resumen
Telemach-1.5B-GGUF es el repositorio de cuantizaciones GGUF oficiales de LaertesAI/Telemach-1.5B, un modelo de lenguaje pequeno (SLM) de 1.543.714.304 parametros especializado en generacion de codigo y uso como agente de programacion local. El modelo original parte de Qwen2.5-Coder-1.5B-Instruct y se ha ajustado con tecnicas de aprendizaje por refuerzo (GRPO con recompensas verificables, RLVR), lo que segun la model card mejora sus resultados en MBPP+ (+5.3 puntos) y HumanEval+ (+2.4 puntos) frente al modelo base.

La ficha corresponde a la version cuantizada en formato GGUF, pensada para ejecucion local con llama.cpp, Ollama y LM Studio, con soporte directo para herramientas de IDE y agentes de codigo como Continue.dev, Cline, Roo Code y OpenCode. Su tamano reducido (desde 940 MB en Q4_K_M hasta 2.88 GB en F16) permite desplegarlo en portatiles con CPU o GPUs de consumo, lo que resulta relevante para flujos de autocompletado y edicion de codigo con baja latencia y sin dependencia de la nube. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen2.5-Coder-1.5B-Instruct; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion; el ejemplo de llama-server usa `--ctx-size 16384` |
| Tipos de cuantizacion | F16 (2.88 GB), Q8_0 (1.53 GB), Q6_K (1.19 GB), Q4_K_M (940 MB) |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 7.0 GB total) |

## Arquitectura y entrenamiento
El modelo base LaertesAI/Telemach-1.5B esta construido sobre Qwen2.5-Coder-1.5B-Instruct y se ha refinado mediante GRPO (Group Relative Policy Optimization) con RLVR (Reinforcement Learning with Verifiable Rewards), segun las etiquetas y la model card del repositorio. El objetivo declarado del ajuste es mejorar la precision en generacion de codigo verificable frente al modelo base, con incrementos reportados en los benchmarks de evalplus: +3.1 puntos en HumanEval, +2.4 en HumanEval+, +4.0 en MBPP y +5.3 en MBPP+ evaluados con vLLM en modo greedy (temperatura 0.0).

No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni la arquitectura exacta interna (dimensiones de capas, cabezas de atencion o mecanismos de atencion). Las cuantizaciones GGUF han sido generadas por LaertesAI a partir del checkpoint BF16 original y se distribuyen en cuatro variantes de precision para equilibrar tamano y fidelidad.

## Capacidades
- Generacion de codigo en lenguajes de programacion, con evaluacion reportada en HumanEval y MBPP.
- Autocompletado de codigo en IDE mediante integracion con Continue.dev y clientes compatibles con la API de OpenAI.
- Edicion de codigo asistida (roles `edit` y `autocomplete` en Continue.dev).
- Soporte como modelo para agentes de programacion (Cline, Roo Code, OpenCode) mediante un endpoint local compatible con OpenAI (`llama-server`).
- Capacidad conversacional (tag `conversational`) para interacciones multi-turno.
- Razonamiento reforzado para tareas de codigo verificable gracias al ajuste con GRPO/RLVR.
- Multilingue limitado a ingles y aleman.
- Compatibilidad con Ollama, LM Studio y llama.cpp.
- Integracion con Penelope, el harness de agentes en Rust de LaertesAI, segun la model card.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso
- Autocompletado de codigo en el IDE: configurado en Continue.dev con el rol `autocomplete` contra Ollama usando Q4_K_M (940 MB), ofrece sugerencias rapidas en portatiles sin GPU dedicada gracias a su tamano reducido.
- Agente de programacion local (Cline, Roo Code, OpenCode): expuesto mediante `llama-server` con `--ctx-size 16384` y temperatura 0.0, permite ejecutar tareas multi-paso de edicion y generacion de codigo sin enviar el codigo del repositorio a la nube.
- Generacion de tests unitarios: el ajuste con RLVR sobre recompensas verificables (MBPP+ y HumanEval+) hace al modelo adecuado para producir funciones y tests ejecutables en pipelines de integracion continua.
- Prototipado en entornos con restricciones de privacidad: al ejecutarse integramente en local via GGUF, encaja en entornos donde el codigo no puede salir de la maquina (sector publico, banca, sanidad).
- Asistente de codigo para equipos con GPUs de consumo: la variante Q8_0 (1.53 GB) cabe en GPUs de 4 GB o superiores y se usa como worker de codigo en flujos donde no se justifica un modelo de mayor tamano.
- Reduccion de consumo de tokens en la nube: la model card reporta una sinergia con los DAG de Penelope que reduce los tokens enviados a la nube en un 91.4%, lo que encaja en pipelines mixtos que delegan al modelo local las tareas de codigo sencillas.
- Autocompletado multilingue ingles-aleman: util para equipos germanoparlantes que necesitan asistencia de codigo en ambos idiomas en el editor.

## Benchmarks y rendimiento
Los datos proceden de la evaluacion EvalPlus ejecutada con vLLM en modo greedy (temperatura 0.0), segun la model card del repositorio GGUF:

| Benchmark | Qwen2.5-Coder-1.5B-Instruct (base) | Telemach 1.5B | Delta |
|---|---:|---:|---:|
| HumanEval (164) | 70.1% | 73.2% | +3.1 pts |
| HumanEval+ (164) | 65.9% | 68.3% | +2.4 pts |
| MBPP (378) | 68.5% | 72.5% | +4.0 pts |
| MBPP+ (378) | 59.8% | 65.1% | +5.3 pts |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en inferencia (la ventana de contexto no es fija y los requisitos se dan para el tamano de pesos; con contexto de 16384 los requisitos crecen por la cache KV):
  - F16 (2.88 GB): ~3 GB de VRAM o RAM.
  - Q8_0 (1.53 GB): ~2 GB de VRAM o RAM.
  - Q6_K (1.19 GB): ~1.5 GB de VRAM o RAM.
  - Q4_K_M (940 MB): ~1 GB de VRAM o RAM.
- GPUs recomendadas: no se especifican en la informacion disponible. Cualquier GPU de consumo con 4 GB o mas de VRAM es suficiente para Q8_0 o Q4_K_M; las variantes se ejecutan tambien en CPU.
- Cabe en GPUs de consumo: si, incluidas GPUs de gama baja y graficas integradas, y en CPU mediante llama.cpp/Ollama.
- Opciones de despliegue: Ollama (`hf.co/LaertesAI/Telemach-1.5B-GGUF:Q8_0` o `:Q4_K_M`), llama.cpp (`llama-server -hf ... --ctx-size 16384 --port 8082`), LM Studio y clientes compatibles con API de OpenAI.
- Latencia y throughput: no se publican datos concretos en la informacion disponible; la model card destaca la velocidad como caracteristica de los modelos pequenos y recomienda Q4_K_M para CPU de portatil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks reportados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Telemach-1.5B (este modelo) | 1.543.714.304 | No disponible; ejemplo con `--ctx-size 16384` | HumanEval 73.2%, HumanEval+ 68.3%, MBPP 72.5%, MBPP+ 65.1% | Apache 2.0 | HF (BF16 y GGUF) |
| Qwen2.5-Coder-1.5B-Instruct (modelo base) | 1.5B | No disponible en la informacion | HumanEval 70.1%, HumanEval+ 65.9%, MBPP 68.5%, MBPP+ 59.8% | Apache 2.0 (segun la model card de Telemach lo indica como licencia Apache 2.0; la licencia original de Qwen2.5-Coder no se reproduce en la informacion proporcionada) | HF |
| Telemach-7B | No disponible | No disponible | No disponible | Apache 2.0 (indicado en los enlaces de la model card) | HF (BF16 y GGUF) |
| Nostos-0.6B | No disponible | No disponible | No disponible | No disponible | HF (BF16, GGUF y demo WASM) |

Los modelos Telemach-7B y Nostos-0.6B se mencionan como parte de la misma familia en la model card, pero no se aportan sus especificaciones completas en la informacion disponible.

## Limitaciones y advertencias
- Tamano muy reducido (1.5B): el modelo, aunque ajustado con GRPO/RLVR, sigue siendo un SLM y su rendimiento en tareas complejas de razonamiento o programacion de varios archivos sera inferior al de modelos de mayor tamano.
- Riesgo de alucinacion en APIs o librerias poco frecuentes, agravado por el tamano del modelo y por la ausencia de mecanismos documentados de verificacion en tiempo de inferencia.
- Cobertura de idiomas limitada a ingles y aleman; no se documenta soporte de castellano, lo que puede degradar la calidad si se utiliza en conversaciones en espanol.
- Contexto maximo no documentado en la informacion proporcionada; el ejemplo de llama-server usa 16384 pero no constituye una especificacion oficial del limite.
- Capacidades de tool calling nativo y agentes multi-paso no documentadas de forma explicita: la model card indica compatibilidad con Cline/Roo Code/OpenCode, pero no detalla el protocolo de function calling soportado.
- Ajuste con RLVR sobre benchmarks de codigo (HumanEval/MBPP): existe riesgo de sobreajuste a los datasets de evaluacion; los incrementos reportados son sobre los mismos benchmarks usados probablemente durante el ajuste.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen2.5-Coder-1.5B-Instruct por si existen atribuciones adicionales.
- Las figuras de reduccion de tokens en DAG de Penelope (-91.4%) son afirmaciones del autor no replicadas en fuentes independientes.
- La cuantizacion Q4_K_M puede introducir perdida de calidad medible en tareas de codigo sensibles a precision; la model card recomienda Q8_0 para "near-zero quality loss".
- Repositorio con 0 likes y 1385 descargas: proyecto de autor independiente sin validacion externa amplia.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF
- Hugging Face (modelo original BF16): https://huggingface.co/LaertesAI/Telemach-1.5B
- Telemach-7B (BF16): https://huggingface.co/LaertesAI/Telemach-7B
- Telemach-7B (GGUF): https://huggingface.co/LaertesAI/Telemach-7B-GGUF
- Nostos-0.6B (BF16): https://huggingface.co/LaertesAI/Nostos-0.6B
- Nostos-0.6B (GGUF): https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Demo en navegador (WASM Arena) de Nostos-0.6B Tool Calling: https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Harness Penelope (Rust) en GitHub: https://github.com/LaertesAI/Penelope
