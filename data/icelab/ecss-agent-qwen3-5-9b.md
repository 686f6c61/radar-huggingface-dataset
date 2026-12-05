# icelab/ecss-agent-qwen3.5-9b

## Resumen

ecss-agent-qwen3.5-9b es un paquete de artefactos de inferencia publicado por icelab sobre el modelo base Qwen/Qwen3.5-9B (9.197.093.888 parametros). No se distribuye como un modelo nuevo entrenado desde cero, sino como una conversion cuantizada a GGUF Q4_K_M mas un adaptador LoRA especializado en la generacion de tests de pytest para codigo Python. El objetivo declarado es ejecutar la generacion de tests en CPU mediante llama.cpp y opencode, un test cada vez, dentro del flujo de instalacion de un paquete de software.

La relevancia del artefacto es acotada y muy especifica: demuestra un patron de despliegue de un agente de generacion de tests sobre hardware sin GPU, sirviendo dos "agentes" distintos desde un unico servidor llama.cpp mediante la seleccion de la escala del adaptador (1.0 para el agente de codigo, 0.0 para el agente de requisitos, que ejecuta el modelo base sin adaptar). El autor lo califica explicitamente como artefacto de investigacion no apto para produccion sin revision humana.

El modelo base pertenece a la familia Qwen3.5, de la que no se aportan en esta informacion datos de arquitectura, contexto nativo ni composicion del entrenamiento; la model card solo documenta la conversion, el adaptador y el comando de servicio. La licencia declarada es Apache-2.0, heredada del modelo base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (heredada de Qwen/Qwen3.5-9B); detalles no disponibles |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 100.000 tokens en la configuracion de servicio documentada (`-c 100000`) |
| Tipos de cuantizacion | Q4_K_M (sin imatrix); adaptador LoRA en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en GGUF F16 |

## Arquitectura y entrenamiento

El repositorio contiene dos artefactos. El primero es `qwen3.5-9b-Q4_K_M.gguf`, una cuantizacion Q4_K_M sin imatrix del modelo Qwen/Qwen3.5-9B, generada con llama.cpp `b11671` a partir del commit `c2022362` del modelo base. El segundo es `testgen-code-lora-f16.gguf`, un adaptador LoRA con r=32 y alpha=64, correspondiente al checkpoint 53 de un entrenamiento por refuerzo orientado a la generacion de tests sobre codigo Python. El adaptador cubre los 248 modulos de texto del modelo; los modulos de la torre de vision fueron descartados durante la conversion, por lo que el artefacto no conserva capacidades multimodales.

No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo RLHF o DPO en el modelo original. La innovacion tecnica destacable del paquete es operativa, no arquitectonica: un unico servidor llama.cpp carga el modelo cuantizado y el adaptador, y cada peticion selecciona la escala del LoRA (1.0 para el agente de codigo, 0.0 para el agente de requisitos), evitando mantener dos procesos en memoria. La configuracion usa `--jinja`, `--reasoning-format deepseek`, `--load-mode none` y `--cache-ram 1024`.

## Capacidades

- Generacion de tests de pytest sobre codigo Python, un test por peticion, mediante el adaptador LoRA entrenado con refuerzo.
- Generacion a partir de requisitos: el mismo servidor expone el alias `testgen-requirement`, que ejecuta el modelo base sin adaptador (escala 0.0).
- Razonamiento con formato de trazas compatible con `--reasoning-format deepseek` en llama.cpp.
- Servicio de dos agentes desde un unico endpoint con alias multiples (`testgen-code`, `testgen-requirement`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- Ejecucion en CPU con llama.cpp y opencode, sin requisito de GPU.
- Capacidades de vision: no disponibles en este artefacto (torre de vision descartada en la conversion).
- Soporte de tool calling, agentes multi-paso y multilingueismo: no documentado en la informacion disponible.

## Casos de uso

- Generacion de tests unitarios en integracion continua: el adaptador produce un test de pytest por invocacion sobre modulos Python, lo que permite encadenar llamadas desde un pipeline y revisar cada test de forma individual antes de aceptarlo.
- Entornos de desarrollo sin GPU: al ejecutarse en CPU con llama.cpp y unos 9 GB de RAM a 100k de contexto, encaja en estaciones de trabajo o runners de CI sin acelerador dedicado.
- Instalacion de paquetes con autoverificacion: el instalador del paquete descarga estos ficheros y los usa para generar tests de comprobacion, un escenario para el que el autor diseno explicitamente el artefacto.
- Prototipado de agentes duales: el patron de un servidor con dos alias y escala de LoRA conmutable sirve para experimentar con separacion entre agente de codigo y agente de requisitos sin duplicar memoria.
- Investigacion sobre generacion de tests con RL: el checkpoint 53 del adaptador y su configuracion (r=32, alpha=64) permiten reproducir y comparar el efecto del ajuste por refuerzo frente al modelo base.
- Evaluacion de cuantizacion Q4_K_M en tareas de codigo: permite medir la perdida de calidad de la cuantizacion sin imatrix en generacion de tests sobre el modelo de 9B.
- Docencia y demostraciones de llama.cpp: la configuracion documentada (jinja, formato de razonamiento deepseek, cache en RAM) sirve como ejemplo reproducible de servicio local con adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM estimada: unos 9 GB para servir modelo y adaptador con contexto de 100.000 tokens, segun la model card; el repo ocupa 6,1 GB.
- CPU: suficiente para inferencia; el autor indica explicitamente ejecucion en CPU con llama.cpp.
- GPU: no requerida ni documentada; no se aportan recomendaciones de A100, H100 o RTX 4090.
- VRAM estimada: no disponible; en el escenario documentado el consumo es de RAM del sistema.
- Despliegue: llama.cpp (`llama-server`, build `b11671`), con soporte de LoRA, `--jinja`, `--reasoning-format deepseek`, `--load-mode none` y `--cache-ram 1024`. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| icelab/ecss-agent-qwen3.5-9b | 9,2B | 100k en la config documentada | Generacion de tests pytest (LoRA RL) | Apache-2.0 | GGUF en Hugging Face, 28 descargas |
| Qwen/Qwen3.5-9B (base) | 9,2B | no disponible en esta informacion | Proposito general | Apache-2.0 | Modelo base original |
| Alternativas de generacion de tests | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del adaptador ni de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor declara que los tests generados deben ser revisados por una persona y que no son aptos para produccion sin esa revision.
- Los ficheros estan pensados para el instalador del paquete y no para uso autonomo, segun la propia model card.
- Sin capacidades de vision: la torre de vision se descarto en la conversion y solo se conservan los 248 modulos de texto.
- Especializacion estrecha: el adaptador se entreno para generacion de tests sobre codigo Python; su comportamiento fuera de esa tarea no esta documentado.
- Cuantizacion Q4_K_M sin imatrix: no se han publicado mediciones de la perdida de calidad frente al modelo en precision completa.
- Idiomas soportados no documentados; el modelo base es multilingue, pero el adaptador se entreno sobre codigo Python y su comportamiento en otros idiomas no esta caracterizado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en generacion de tests puede producir aserciones o APIs inexistentes, de ahi la exigencia de revision humana.
- Sesgos: no documentados.
- Licencia Apache-2.0 permite uso comercial, pero el autor desaconseja el uso en produccion sin revision; la responsabilidad sobre el codigo generado recae en el integrador.
- Volumen de adopcion muy bajo (28 descargas, 0 likes) y sin pipeline declarado, lo que limita la evidencia externa sobre su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icelab/ecss-agent-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- opencode: no disponible en la informacion proporcionada
- Paper, blog o demo del adaptador: no disponible
