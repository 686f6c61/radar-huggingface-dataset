# harness-hub/Qwen3.8-27B-pi-adapted-GGUF

## Resumen

Qwen3.8-27B-pi-adapted-GGUF es la distribucion en formato GGUF del adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted`, entrenado mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.8-27B. Lo publica el usuario `harness-hub` bajo licencia Apache 2.0 y esta pensado para su uso con llama.cpp, tanto en forma de adaptador separado como fusionado en el modelo base cuantizado. El objetivo declarado es mejorar el rendimiento en tareas de agentes (resolucion de issues reales, uso de terminal) sin aumentar el coste en tokens generados.

La relevancia del artefacto es doble: por un lado, el adaptador reporta mejoras notables en SWE-bench Pro (de 39,2 % a 64,7 %) y en Terminal-Bench 2.1 (de 39,5 % a 55,8 %) respecto al modelo base en el harness de evaluacion pi; por otro, el adaptador esta disenado para funcionar con el modo de razonamiento (thinking) desactivado, de modo que iguala la precision del modelo base en su maximo esfuerzo de razonamiento generando aproximadamente 4,5 veces menos tokens. Ese ahorro es especialmente relevante en inferencia local.

El repositorio ocupa 28,9 GB e incluye una version fusionada Q8_0 (28,6 GB) y un adaptador LoRA en F16 de unos 319 MB. El dato de parametros totales reportado en safetensors (159.383.552) no es coherente con la nomenclatura "27B" del modelo; se reproduce tal cual figura en la informacion disponible, sin poder confirmarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; el artefacto es un adaptador LoRA) |
| Parametros totales | 159.383.552 (dato reportado en safetensors; no coherente con la denominacion "27B") |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en el ejemplo de despliegue (`-c 65536`) |
| Tipos de cuantizacion | Q8_0 (fusionado), F16 (adaptador LoRA); se menciona Q4_K_M como alternativa para el base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo fusionado y adaptador LoRA en GGUF) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo, sino un adaptador LoRA entrenado con aprendizaje por refuerzo dentro del harness pi sobre el modelo Qwen/Qwen3.8-27B. El adaptador se entreno sobre los pesos en BF16 del modelo base y posteriormente se convirtio a GGUF mediante `convert_lora_to_gguf.py` en precision F16. Ademas de la version de adaptador separado, el repositorio ofrece una version fusionada en el base BF16 y cuantizada a Q8_0.

El detalle de la arquitectura del transformer subyacente (numero de capas, dimensiones, atencion, etc.) no se especifica en la informacion disponible; la model card remite a la del adaptador original y a la del modelo Qwen3.8-27B para los detalles de entrenamiento y evaluacion. El aspecto tecnico mas destacable es el regimen de entrenamiento y evaluacion sin thinking: el adaptador fue entrenado con el razonamiento desactivado, y en ese regimen iguala la precision del base con thinking a maximo esfuerzo generando aproximadamente 4,5 veces menos tokens, ademas de requerir menos de la mitad de turnos en las tareas que ambos resuelven.

## Capacidades

- Generacion de texto y resolucion de tareas de agentes de ingenieria de software (correccion de issues reales, edicion de codigo en repositorios).
- Interaccion con terminal y ejecucion de comandos en entornos de linea de comandos (Terminal-Bench 2.1).
- Razonamiento multi-paso dentro de un harness de agentes (pi), con presupuesto de pasos acotado (100 pasos por tarea en la evaluacion).
- Operacion eficiente con thinking desactivado: misma precision que el base con razonamiento maximo, con unas 4,5 veces menos tokens generados.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el uso como agente en terminal implica interaccion con herramientas.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Reparacion automatica de issues en repositorios: el adaptador esta entrenado y evaluado sobre SWE-bench Pro, por lo que encaja en pipelines que reciben un issue y deben producir un parche; su ventaja es resolver mas tareas con menos turnos que el base.
- Agentes de terminal y automatizacion de operaciones: con Terminal-Bench 2.1 como referencia, sirve para tareas de shell, gestion de ficheros y diagnostico de sistemas dentro de un harness tipo pi.
- Inferencia local en estaciones de trabajo: la version Q8_0 fusionada (28,6 GB) permite servir el modelo con llama.cpp en hardware de gama alta sin depender de la nube, manteniendo el comportamiento entrenado.
- Despliegue ligero con adaptador separado: el LoRA F16 de unos 319 MB se aplica sobre un GGUF del base ya descargado, lo que facilita cambiar de base (Q8_0 recomendado, Q4_K_M como alternativa mas pequena) sin duplicar el modelo completo.
- Asistentes de codigo con presupuesto de tokens ajustado: al funcionar sin thinking y generar aproximadamente 4,5 veces menos tokens, reduce el coste por tarea en entornos con latencia o facturacion por token.
- Evaluacion y experimentacion en investigacion de agentes: el par base/adaptador y las cifras publicadas en SWE-bench Pro y Terminal-Bench permiten reproducir comparativas de entrenamiento por refuerzo en harnesses concretos.

## Benchmarks y rendimiento

Resultados reportados en la model card (adaptador BF16 servido con vLLM bajo el harness pi, un intento por tarea, presupuesto de 100 pasos, thinking desactivado, temperatura 0,8):

| Benchmark | Modelo base | Adaptador pi | Delta |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 39,2 % | 64,7 % | +25,5 puntos (15 tareas nuevas resueltas, 2 perdidas) |
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 puntos (16 nuevas resueltas, 2 perdidas) |
| Precision con thinking desactivado | igual al base con thinking a maximo esfuerzo (`xhigh`) | igual al base con thinking a maximo esfuerzo (`xhigh`) | ~4,5 veces menos tokens generados |

Advertencia del autor: estas cifras provienen del adaptador en BF16 con vLLM y no se han reevaluado a traves de llama.cpp; una base cuantizada alterara los resultados. No son comparables con las cifras de la model card de Qwen3.8-27B, que emplea otros harnesses y thinking a maximo esfuerzo.

## Requisitos de hardware

- VRAM estimada: la version fusionada Q8_0 ocupa 28,6 GB en disco, por lo que requiere al menos unos 29-32 GB de VRAM para cargarse completa en GPU; el adaptador separado anade unos 319 MB sobre el base.
- GPU recomendadas: para Q8_0, GPUs con 32 GB o mas (A100 40/80 GB, H100, RTX 6000 Ada, o configuraciones multi-GPU). El base en Q4_K_M reduce el requisito y puede caber en GPUs de 24 GB como la RTX 4090, a costa de alejarse del comportamiento entrenado.
- Cabe en GPU de consumo: si, en el caso del base cuantizado a Q4_K_M en tarjetas de 24 GB; la version Q8_0 fusionada no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (`llama serve`) es el soportado oficialmente; el autor indica que el adaptador se entreno y evaluo con vLLM en BF16, pero los GGUF no se han reevaluado en llama.cpp. No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; el autor solo indica que con thinking desactivado se generan aproximadamente 4,5 veces menos tokens por tarea, lo que reduce el tiempo total en inferencia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted (este, GGUF) | no disponible (nomenclatura 27B) | 65.536 tokens en el ejemplo | SWE-bench Pro 64,7 %; Terminal-Bench 2.1 55,8 % (BF16, vLLM) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | SWE-bench Pro 39,2 %; Terminal-Bench 2.1 39,5 % (mismo harness) | no disponible en la informacion | Hugging Face |
| Otros adaptadores de agentes para Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada; las cifras del base y del adaptador proceden del mismo harness pi y no son directamente comparables con las publicadas en la model card oficial de Qwen3.8-27B.

## Limitaciones y advertencias

- No reevaluado en GGUF: las puntuaciones proceden del adaptador BF16 con vLLM; los ficheros GGUF no se han evaluado con llama.cpp y una base cuantizada alterara los resultados.
- Pensado para thinking desactivado: con thinking activado el adaptador no es mas preciso y genera aproximadamente 4 veces mas tokens; el autor recomienda mantenerlo apagado.
- Dependencia de la cuantizacion del base: el adaptador se entreno contra pesos BF16; Q8_0 es el valor por defecto recomendado y Q4_K_M se aleja mas del comportamiento aprendido.
- Incoherencia en el dato de parametros: el valor de safetensors (159.383.552) no concuerda con la denominacion "27B"; conviene verificar el modelo base antes de planificar hardware.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; como adaptador de agentes que edita codigo y ejecuta comandos, requiere sandboxing y supervision en produccion.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse tambien la licencia del modelo base Qwen3.8-27B, cuyo termino no se detalla en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted-GGUF
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF del base: https://huggingface.co/ggml-org/Qwen3.8-27B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Plugin pi para llama.cpp: https://github.com/huggingface/pi-llama
