# ggufvault/Qwen3-4B-GGUF

## Resumen

Qwen3-4B-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-4B de Alibaba (Qwen), preparada por ggufvault mediante llama.cpp para su despliegue local en entornos como Ollama, LM Studio, Jan y Open WebUI. El modelo base es un transformer denso de 4.022 millones de parametros con arquitectura `Qwen3ForCausalLM` y una ventana de contexto maxima de 40.960 tokens.

Esta publicacion concreta es una conversion estatica K-Quant que ofrece los niveles Q6_K, Q5_K_M y Q4_K_M, ademas de Q8_0 segun la descripcion del autor. El repo ocupa 9,0 GB e incluye la plantilla de chat ChatML con soporte de razonamiento (etiquetas think) y de llamadas a herramientas mediante XML `<tool_call>`. La licencia es Apache 2.0, por lo que el uso comercial esta permitido sin restricciones adicionales.

Su relevancia practica reside en que permite ejecutar un modelo de la familia Qwen3 en hardware de consumo con cuantizaciones que reducen sustancialmente los requisitos de VRAM, manteniendo un contexto de 40K tokens y el formato de chat compatible con el ecosistema de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, `Qwen3ForCausalLM` |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticas) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B emplea una arquitectura transformer causal densa (clase `Qwen3ForCausalLM`), sin mezcla de expertos, con 4,02B parametros totales. Su plantilla de chat es ChatML con soporte de razonamiento (etiquetas think) y de function calling, e incluye el modo de razonamiento opcional propio de la familia Qwen3. Los parametros de muestreo recomendados por el autor provienen del `generation_config.json` del modelo base: temperatura 0,6, top_p 0,95 y top_k 20.

La cuantizacion es una conversion estatica K-Quant realizada con llama.cpp sobre pesos en safetensors del modelo original. El corpus de calibracion utilizado por ggufvault es `bartowski_v6` (denominado GGUFVault v6 Hybrid), que combina cuatro fuentes: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada cubre chat multi-turno, llamadas a funciones, razonamiento matematico en cadena de pensamiento y codigo Python, lo que busca minimizar la degradacion en esos dominios tras la cuantizacion. No se han publicado detalles sobre el proceso de entrenamiento del modelo base (numero de tokens, dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML (`<|im_start|>` / `<|im_end|>`).
- Razonamiento por pasos mediante modo de pensamiento opcional (etiquetas think gestionadas por la plantilla).
- Function calling y tool calling en formato XML `<tool_call>`, con soporte de multiples pasos consecutivos segun la plantilla Jinja2.
- Capacidades de codigo y matematicas derivadas del modelo base y de la calibracion (GSM8K y Python code instructions).
- Ventana de contexto de 40.960 tokens para conversaciones largas y documentos extensos.
- Compatible con el ecosistema llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion).
- Vision y audio: no disponibles.

## Casos de uso

- Asistente local de atencion al cliente: desplegado en Ollama, el modelo gestiona conversaciones multi-turno con hasta 40.960 tokens de contexto, apropiado para historiales largos y multiples consultas sin recargar el prompt.
- Copiloto de codigo en el puesto de trabajo: la calibracion incluye instrucciones de codigo Python y el modelo soporta la plantilla con herramientas, lo que permite integrarlo en editores con function calling para completar, explicar o refactorizar fragmentos.
- Automatizacion de agentes con herramientas: el formato `<tool_call>` y el soporte de multi-step tool use permiten construir agentes que llaman a APIs, consultan bases de datos o ejecutan funciones encadenadas.
- Analisis de documentos extensos: con 40K tokens de contexto se pueden procesar articulos, informes o ficheros de contrato grandes en una sola pasada en portatiles con GPU de 8-16 GB.
- Prototipado rapido de chatbots embebidos: al ser GGUF con Q4_K_M, cabe en equipos de consumo y permite iterar sin coste de API, usando el chat template ya incrustado en el archivo.
- Generacion asistida en entornos sin conectividad: su deployment local en llama.cpp lo hace adecuado para escenarios offline o con requisitos de privacidad, como procesamiento de datos internos que no deben salir de la organizacion.
- Razonamiento matematico de apoyo educativo: la inclusion de GSM8K en el corpus de calibracion y el modo de pensamiento lo hacen util para resolver problemas paso a paso en tutoria automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente detalla el corpus de calibracion, sin metricas comparativas de MMLU, HumanEval, GSM8K ni de perplejidad tras la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,5-5 GB para Q6_K, 3,5-4,5 GB para Q5_K_M, y 3-3,5 GB para Q4_K_M (incluyendo overhead de contexto y KV cache; el contexto largo de 40K incrementa notablemente el uso de memoria).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M y 12 GB o mas para Q6_K con contexto amplio. Modelos de referencia: RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 (en estas dos ultimas la capacidad de VRAM excede ampliamente el modelo y el cuello de botella pasa a ser el ancho de banda durante la decodificacion).
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB en cuantizaciones Q4_K_M con contexto reducido; GPU integradas o Apple Silicon con memoria unificada tambien pueden ejecutarlo en cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (segun la model card). No se menciona soporte especifico para vLLM ni TGI en esta publicacion, aunque el modelo base en safetensors si es compatible con dichos motores.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-GGUF (este) | 4,02B | 40.960 | GGUF, llama.cpp/Ollama/LM Studio | Apache 2.0 | K-Quants estaticas Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Qwen/Qwen3-4B (base) | 4,02B | 40.960 | safetensors / transformers | Apache 2.0 | Modelo original; permite cuantizacion propia |
| ggufvault/Qwen3-4B-i1-GGUF | 4,02B | 40.960 | GGUF | Apache 2.0 | Variante con iQuants ponderadas (IQ4_NL, IQ4_XS, IQ3_M, etc.) |
| Otros modelos ~4B GGUF | No disponible | No disponible | GGUF | No disponible | Sin datos especificos en la informacion proporcionada |

La comparativa se limita a las variantes disponibles del mismo modelo base; no se aportan datos de modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al tratarse de una cuantizacion del modelo base, hereda los sesgos de Qwen3-4B.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; la cuantizacion introducen perdida adicional de precision que puede agravar errores en tareas de codigo y matematicas.
- Limitacion de idiomas: no se especifica la cobertura linguistica en la model card; conviene validar el desempeno en castellano antes de produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribucion y modificacion con atribucion; no hay clausulas de uso adicionales documentadas.
- Caveats para produccion: la cuantizacion Q4_K_M reduce calidad respecto a Q6_K y Q8_0; se recomienda evaluar perplejidad y calidad en la tarea concreta. El repo ocupa 9,0 GB, pero cada archivo GGUF se descarga individualmente. El uso del contexto completo de 40.960 tokens exige memoria adicional para la KV cache y puede degradar la precision en tareas de razonamiento largo.
- La plantilla Jinja2 incrustada maneja etiquetas think y tool calling; si se usa un runtime que no aplica la plantilla incrustada, el formato de entrada puede romperse.
- Los resultados de este repositorio (931 descargas, 1 like) no permiten inferir calidad; se recomienda validacion empírica propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-4B-GGUF
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base preentrenado: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante iQuants de ggufvault: https://huggingface.co/ggufvault/Qwen3-4B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
