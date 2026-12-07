# harness-hub/Inkling-2-Mini-omp-adapted-GGUF

## Resumen

Inkling-2-Mini-omp-adapted-GGUF es la distribucion en formato GGUF de un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base thinkingmachines/Inkling-2-Mini. El adaptador, denominado "omp" (por Oh My Pi, el entorno de agentes usado durante el entrenamiento), ha sido desarrollado por el usuario harness-hub y esta pensado para su uso con llama.cpp. El repositorio incluye tanto el adaptador LoRA en F16 como una version ya fusionada con el modelo base y cuantizada a Q8_0.

El modelo resuelve un problema concreto: mejorar la eficiencia de agentes de codificacion que operan sobre tareas de ingenieria de software y terminal. Segun la model card, el adaptador reduce el numero de llamadas a herramientas y de tokens generados por tarea resuelta, manteniendo o mejorando ligeramente las tasas de exito en benchmarks como SWE-bench Pro y Terminal-Bench 2.1.

La relevancia actual radica en que permite ejecutar localmente, via llama.cpp, un agente de codificacion afinado, con un contexto declarado de 131k tokens y un presupuesto de salida de 32k tokens por turno. El repositorio tiene un tamano de 27,8 GB y una licencia Apache 2.0, lo que facilita su adopcion en entornos de investigacion y desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido por el uso de llama.cpp; no confirmado en la informacion) |
| Parametros totales | 13.369.344 (segun safetensors del modelo base adaptado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de servicio recomendada) |
| Tipos de cuantizacion | Q8_0 (fusionado), F16 (adaptador LoRA); se mencionan IQ4_NL y NVFP4 como alternativas del base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El adaptador se entreno con aprendizaje por refuerzo dentro del entorno Oh My Pi (omp), sobre el modelo base thinkingmachines/Inkling-2-Mini. Se trata de un LoRA que modifica los pesos del modelo base; la model card indica que el adaptador se entreno sobre los propios pesos del base, por lo que cuanto mas se acerque la cuantizacion del base a esos pesos, mas fiel sera el comportamiento aprendido. Se recomienda Q8_0 como opcion por defecto, mientras que IQ4_NL y NVFP4 se alejan mas de lo aprendido.

La evaluacion reportada se realizo sirviendo el adaptador con vLLM bajo omp 19.3.0, con esfuerzo de razonamiento "high", temperatura 1.0, contexto de 131k y 32k tokens de salida por turno. Los archivos GGUF no han sido reevaluados a traves de llama.cpp, y una base cuantizada alteraria aun mas los resultados. La conversion se realizo con convert_lora_to_gguf.py de llama.cpp en el commit 33aeb17f85869279e3821f746bc645357139bc2c, y la fusion Q8_0 con llama-export-lora y llama-quantize en el mismo commit.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de codificacion y uso de terminal.
- Uso de herramientas (tool calling): el adaptador esta entrenado para operar con herramientas de lectura, escritura, edicion, busqueda (grep, glob) y ejecucion de comandos (bash).
- Razonamiento multi-paso para agentes: disenado para flujos de agente con multiples turnos y llamadas a herramientas.
- Modo de razonamiento configurable: la model card menciona esfuerzo de razonamiento "high" como valor por defecto y entrenado; se puede desactivar con la opcion de thinking off en omp.
- Reduccion de trabajo por tarea: 31% menos llamadas a herramientas, 45% menos tokens de salida y 34% menos tiempo por tarea resuelta en SWE-bench Pro.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponibles.

## Casos de uso

- Agente de codificacion local en terminal: servir el modelo con llama.cpp y conectarlo a omp para tareas de lectura, edicion y ejecucion de comandos sobre un repositorio, aprovechando el contexto de 131k tokens para mantener el estado del proyecto.
- Resolucion de incidencias de software (SWE-bench Pro): usar el adaptador para localizar y corregir bugs en tareas de dificultad alta, con una tasa de exito reportada del 84,0% pass@3 en la configuracion evaluada.
- Automatizacion de tareas de terminal (Terminal-Bench 2.1): ejecutar secuencias de comandos complejas con verificacion intermedia, con una tasa de exito del 71,8% pass@3.
- Pipelines de CI/CD asistidos: integrar el modelo como agente que propone parches y ejecuta pruebas, reduciendo el consumo de tokens por tarea resuelta gracias al 45% menos de salida.
- Entornos con restricciones de red o privacidad: al ejecutarse localmente con llama.cpp, permite procesar codigo propietario sin enviar datos a APIs externas.
- Investigacion en RL para agentes: el adaptador y su version GGUF sirven como punto de partida reproducible para estudiar el efecto del ajuste por refuerzo en agentes de codificacion.
- Despliegue con adaptador separado: usar el LoRA F16 (unos 27 MB) sobre distintas cuantizaciones del base para comparar el equilibrio entre fidelidad y huella de memoria.

## Benchmarks y rendimiento

| Benchmark | Base | Adaptador omp | Diferencia | Significancia |
|---|---|---|---|---|
| SWE-bench Pro (hard 51), 2 h por tarea, pass@3 | 78,0% | 84,0% | +6,0 puntos | No significativa |
| Terminal-Bench 2.1, 1 h por tarea, pass@3 | 69,0% | 71,8% | +2,8 puntos | No significativa |
| SWE-bench Pro: llamadas a herramientas por tarea resuelta | referencia | -31% | reduccion | no disponible |
| SWE-bench Pro: tokens de salida por tarea resuelta | referencia | -45% | reduccion | no disponible |
| SWE-bench Pro: tiempo por tarea resuelta | referencia | -34% | reduccion | no disponible |

Los resultados proceden de la evaluacion del adaptador servido con vLLM bajo omp 19.3.0. Los archivos GGUF no han sido reevaluados con llama.cpp.

## Requisitos de hardware

- VRAM estimada: el archivo fusionado Q8_0 ocupa aproximadamente 28 GB; se necesita al menos esa cantidad de memoria para cargarlo, mas margen para el contexto de 131k tokens.
- GPU recomendadas: A100 80 GB o H100 para servir con contexto completo y comodidad; en GPUs de 24 GB (RTX 4090) no cabe el Q8_0 fusionado, aunque podria intentarse con cuantizaciones menores del base (IQ4_NL, NVFP4) y el adaptador separado.
- Cabe en GPU de consumo: solo con cuantizaciones reducidas del modelo base; el Q8_0 fusionado no es viable en 24 GB.
- Opciones de despliegue: llama.cpp (llama serve), con soporte de LoRA mediante --lora; vLLM para la version del adaptador sin cuantizar; el ecosistema GGUF permite otros runners compatibles.
- Latencia y throughput: no disponibles; la model card solo reporta una reduccion del 34% en tiempo por tarea resuelta en la evaluacion con vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-omp-adapted-GGUF | 13,4 M (adaptador sobre base) | 131k | Agente de codigo afinado por RL | Apache 2.0 | GGUF en HF |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo base | no disponible | HF |
| ggml-org/Inkling-2-Mini-GGUF | no disponible | no disponible | Base en GGUF | no disponible | HF |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Las mejoras en SWE-bench Pro y Terminal-Bench 2.1 no son estadisticamente significativas segun la propia model card.
- Los resultados se obtuvieron con vLLM; los GGUF no han sido reevaluados con llama.cpp, y la cuantizacion del base puede degradar el comportamiento aprendido.
- El adaptador se entreno contra los pesos del base; usar cuantizaciones agresivas (IQ4_NL, NVFP4) aleja el comportamiento del entrenado.
- Se recomienda mantener el esfuerzo de razonamiento "high"; cambiarlo puede reducir el rendimiento.
- Riesgo de alucinacion en generacion de codigo y comandos: no se reportan tasas de error ni evaluaciones de seguridad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la model card esta en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base thinkingmachines/Inkling-2-Mini, cuya licencia no se detalla en la informacion.
- El repositorio tiene muy pocas descargas y likes (1 y 0), lo que indica escasa validacion por parte de la comunidad.
- La model card incluye una nota TODO sobre la verificacion de la configuracion de omp en una maquina limpia, lo que sugiere que el flujo no esta completamente validado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted-GGUF
- Modelo base adaptado: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del modelo base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Oh My Pi (omp): https://github.com/can1357/oh-my-pi
- llama.cpp: https://github.com/ggml-org/llama.cpp
