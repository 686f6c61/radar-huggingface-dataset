# harness-hub/Inkling-2-Mini-codex-adapted-GGUF

## Resumen

Inkling-2-Mini-codex-adapted-GGUF es la version en formato GGUF para llama.cpp del adaptador LoRA `harness-hub/Inkling-2-Mini-codex-adapted`, un ajuste fino por refuerzo (RL) del modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador fue entrenado dentro de Codex CLI para mejorar el rendimiento en tareas de ingenieria de software agéntica: resolver issues, ejecutar comandos en terminal y editar codigo de forma autonoma. Este repositorio distribuye dos artefactos: un modelo fusionado cuantizado a Q8_0 (unos 28 GB) y el adaptador LoRA aislado en F16 (unos 27 MB).

El modelo resuelve un problema concreto: reducir el coste computacional y el tiempo de las tareas agénticas de codigo sin sacrificar precision. Segun la model card, el adaptador mejora la precision en SWE-bench Pro (pass@3 de 66,0 % a 74,0 %) y reduce el numero de tokens de razonamiento y de salida, ademas de disminuir el numero de llamadas a herramientas y turnos del modelo. Esto es especialmente relevante en inferencia local, donde cada token generado tiene un coste directo en tiempo.

El modelo base cuenta con 13.369.344 parametros totales segun los safetensors del repositorio. La licencia es Apache 2.0. La model card no especifica la longitud de contexto nativa del modelo base, aunque la configuracion de servicio recomendada emplea 131.072 tokens de contexto y 32.000 tokens de salida por turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre el modelo base Inkling-2-Mini; pesos en formato GGUF para llama.cpp) |
| Parametros totales | 13.369.344 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion de servicio recomendada; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | Q8_0 (modelo fusionado), F16 (adaptador LoRA); se mencionan IQ4_NL y NVFP4 como alternativas del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador original se distribuye tambien en formato vLLM |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base `thinkingmachines/Inkling-2-Mini`; solo se indica que es un modelo de 13.369.344 parametros sobre el que se aplica un adaptador LoRA. El adaptador fue entrenado mediante aprendizaje por refuerzo (RL) dentro de Codex CLI, lo que sugiere un proceso de optimizacion orientado a tareas agénticas de codigo y terminal, no un simple ajuste supervisado. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas adicionales como DPO.

La innovacion principal es el propio proceso de entrenamiento: el adaptador aprende a resolver tareas de SWE-bench Pro y Terminal-Bench 2.1 con menos tokens de razonamiento y menos llamadas a herramientas, manteniendo o mejorando la precision. El repositorio incluye dos vias de despliegue: un modelo fusionado Q8_0 (adaptador integrado en el base BF16 antes de cuantizar) y el adaptador LoRA F16 aislado que se aplica sobre el GGUF del modelo base. La conversion se realizo con `convert_lora_to_gguf.py` de llama.cpp en el commit `33aeb17f85869279e3821f746bc645357139bc2c`, y la fusion con `llama-export-lora` seguida de `llama-quantize` a Q8_0.

## Capacidades

- Generacion de codigo y resolucion de bugs en repositorios reales, orientada a tareas de ingenieria de software.
- Ejecucion de comandos en terminal y uso de herramientas dentro de un bucle agéntico (Codex CLI).
- Razonamiento multi-paso con modo de razonamiento configurable (el adaptador fue entrenado con `reasoning effort` en `high`).
- Tool calling / function calling a traves de la API compatible con OpenAI que expone `llama serve`.
- Reduccion del consumo de tokens de razonamiento (42 % menos por tarea resuelta) y de tokens de salida (33 % menos en total).
- Menos llamadas a herramientas y turnos del modelo (16 % menos), lo que reduce la latencia en bucles agénticos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo puede recibir un fallo de tests y un repositorio, inspeccionar el codigo, ejecutar comandos y aplicar un parche, gracias a su integracion con Codex CLI y su ventana de 131.072 tokens.
- Agente de terminal para tareas de mantenimiento: ejecutar suites de tests, diagnosticar fallos y corregir codigo en un bucle autonomo con menos turnos y llamadas a herramientas, lo que reduce el coste por tarea.
- Asistente de codigo en local: desplegado con `llama serve` sobre una maquina con suficiente VRAM, permite trabajar con un agente de codigo sin enviar codigo propietario a servicios externos.
- Automatizacion de CI/CD: integrado como paso de correccion automatica que propone parches cuando fallan los tests, con la ventaja de que el adaptador esta optimizado para reducir tokens de salida y latencia.
- Evaluacion de agentes de codigo: sirve como referencia para medir el impacto del RL en tareas agénticas, comparando el modelo fusionado Q8_0 con el adaptador LoRA aislado sobre el base.
- Prototipado de flujos agénticos con Codex CLI: la configuracion documentada (`base_url`, `wire_api = "responses"`, contexto de 131.072) permite montar un entorno de pruebas local rapidamente.
- Investigacion sobre adaptadores LoRA en llama.cpp: el repositorio incluye el adaptador F16 aislado, util para estudiar como afecta la cuantizacion del base al comportamiento aprendido.

## Benchmarks y rendimiento

Los datos proceden del adaptador servido con vLLM bajo Codex CLI 0.172.0 (reasoning effort `high`, temperatura 1.0, contexto de 131k, 32k tokens de salida por turno). Los ficheros GGUF no han sido reevaluados a traves de llama.cpp, y una base cuantizada puede alterar los resultados.

| Benchmark | Metrica | Base | Adaptador |
|---|---|---|---|
| SWE-bench Pro (hard 51) | pass@3 | 66,0 % | 74,0 % |
| SWE-bench Pro (hard 51) | avg@3 | 46,7 % | 60,7 % |
| SWE-bench Pro | Tokens de razonamiento por tarea resuelta | referencia | −42 % |
| SWE-bench Pro | Tokens de salida totales | referencia | −33 % |
| SWE-bench Pro | Llamadas a herramientas y turnos | referencia | −16 % |
| SWE-bench Pro | Tiempo por tarea resuelta | 22,7 min | 17,7 min (−22 %) |
| Terminal-Bench 2.1 | pass@3 | 64,6 % | 65,8 % |
| Terminal-Bench 2.1 | Tokens de salida | referencia | −44 % |

## Requisitos de hardware

- El modelo fusionado Q8_0 ocupa aproximadamente 28 GB, por lo que requiere al menos 28-32 GB de VRAM para inferencia comoda con contexto largo.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) o RTX 4090 (24 GB, insuficiente para Q8_0 con contexto completo; seria necesario recurrir a cuantizaciones menores del base como IQ4_NL o NVFP4).
- En GPU de consumo: el adaptador LoRA F16 (27 MB) puede aplicarse sobre una cuantizacion menor del base para reducir requisitos, aunque la model card advierte que cuanto mas se aleja la base de los pesos originales, mas se degrada el comportamiento aprendido.
- Despliegue: `llama serve` (llama.cpp) con soporte de `--lora`; tambien es posible servir el adaptador original con vLLM, que es el entorno empleado en la evaluacion.
- Latencia y throughput: la model card reporta 17,7 minutos por tarea resuelta en SWE-bench Pro con el adaptador, frente a 22,7 minutos del base, en el entorno de evaluacion indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-codex-adapted-GGUF | 13.369.344 | 131.072 (config. recomendada) | Adaptador LoRA RL para agentes de codigo | Apache 2.0 | GGUF en Hugging Face |
| Inkling-2-Mini (base) | 13.369.344 | no disponible | Modelo base sin adaptador | no disponible | GGUF en `ggml-org/Inkling-2-Mini-GGUF` |
| Inkling-2-Mini-codex-adapted (original) | 13.369.344 | no disponible | Adaptador LoRA en formato vLLM | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks reportados se obtuvieron con vLLM y Codex CLI 0.172.0; los ficheros GGUF no han sido reevaluados con llama.cpp, por lo que el rendimiento real puede diferir.
- El adaptador fue entrenado contra los pesos originales del base; usar una cuantizacion mas agresiva (IQ4_NL, NVFP4) aleja la inferencia del comportamiento aprendido.
- El adaptador esta especializado en tareas agénticas de codigo y terminal dentro de Codex CLI; su rendimiento en otros dominios o con otras herramientas no esta documentado.
- Se recomienda mantener `reasoning effort` en `high`, ya que el adaptador fue entrenado y evaluado con esa configuracion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia que conviene verificar antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del modelo base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Codex CLI: https://github.com/openai/codex
- llama.cpp: https://github.com/ggml-org/llama.cpp
