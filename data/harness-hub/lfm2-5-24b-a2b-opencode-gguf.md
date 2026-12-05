# harness-hub/LFM2.5-24B-A2B-opencode-GGUF

## Resumen

LFM2.5-24B-A2B-opencode-GGUF es la version en formato GGUF de un adaptador LoRA sobre el modelo base LiquidAI/LFM2.5-24B-A2B, publicado por el usuario harness-hub. El adaptador original fue entrenado mediante aprendizaje por refuerzo dentro del agente de programacion OpenCode, con el objetivo de mejorar la eficiencia en el uso de herramientas (tool calling) durante tareas de agentes. La version GGUF esta pensada para su uso con llama.cpp.

El modelo base LFM2.5-24B-A2B es un modelo de LiquidAI con arquitectura de mezcla de expertos (MoE), con 24B parametros totales y 2B parametros activos, segun la nomenclatura del nombre. El adaptador no modifica el modelo base: es un LoRA que se aplica sobre los pesos del base en tiempo de inferencia. El resultado declarado por el autor es que el adaptador resuelve tareas con una frecuencia similar al modelo base, pero con un 30% menos de llamadas a herramientas en las tareas que ambos resuelven.

La relevancia de esta ficha radica en que se trata de un artefacto muy especifico: un adaptador LoRA en GGUF para un agente de codigo concreto (OpenCode), no un modelo completo. El repositorio tiene un tamano de 0.0 GB y 257 descargas en el momento de la consulta, lo que sugiere un uso niche. Los datos de parametros totales reportados en safetensors (18.710.528) no coinciden con la nomenclatura del nombre (24B-A2B) y deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base MoE (LFM2.5-24B-A2B); el adaptador en si es un conjunto de matrices de bajo rango |
| Parametros totales | 18.710.528 (dato reportado en safetensors; el nombre del modelo indica 24B-A2B, discrepancia no aclarada) |
| Parametros activos | no disponible (el modelo base es MoE con 2B activos segun nomenclatura) |
| Longitud de contexto | 65536 tokens (valor usado en el ejemplo de servicio con `-c 65536`; no confirmado como maximo del base) |
| Tipos de cuantizacion | F16 para el adaptador LoRA; el base se sirve en Q8_0 como recomendacion del autor |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (adaptador LoRA en F16; base en GGUF Q8_0) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con aprendizaje por refuerzo (RL) dentro del agente de codigo OpenCode, segun la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del algoritmo de RL empleado. El adaptador se convirtio desde el formato PEFT a GGUF mediante `convert_lora_to_gguf.py` de llama.cpp, con `--outtype f16`, usando el directorio de configuracion del modelo base LiquidAI/LFM2.5-24B-A2B.

El modelo base LFM2.5-24B-A2B es, por nomenclatura, un transformer de mezcla de expertos con 24B parametros totales y 2B activos. No se dispone en la informacion proporcionada de detalles sobre la arquitectura exacta del base (tipo de atencion, composicion del dataset, si hubo RLHF/DPO, etc.). La innovacion principal del adaptador es el entrenamiento con RL orientado a reducir el numero de llamadas a herramientas manteniendo la tasa de exito en tareas de agente.

## Capacidades

- Generacion de texto y razonamiento dentro de un bucle de agente (agent loop) con OpenCode.
- Tool calling / function calling: el adaptador esta especificamente entrenado para reducir el numero de llamadas a herramientas en tareas que el modelo base ya resuelve.
- Soporte de agentes y razonamiento multi-paso: disenado para el agente de codigo OpenCode, con integracion via API compatible con OpenAI.
- Capacidades de codigo: orientado a tareas de programacion y manipulacion de ficheros dentro del agente (por ejemplo, consultas sobre CSV, segun el ejemplo de la model card).
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en local con OpenCode: el adaptador se integra en OpenCode apuntando a un servidor llama.cpp local en `http://localhost:8080/v1`; adecuado para equipos que quieren un agente de codigo sin depender de APIs externas.
- Reduccion de coste en llamadas a herramientas: al reducir un 30% las llamadas a herramientas en tareas que el base resuelve, es util en pipelines de agentes donde cada tool call tiene coste de latencia o de API.
- Analisis de datos ad-hoc: el ejemplo de la model card consulta que region tuvo mayor crecimiento de ingresos en `sales.csv`, lo que ilustra su uso para preguntas sobre ficheros locales dentro del agente.
- Automatizacion de tareas de refactorizacion: el agente puede leer, editar y ejecutar codigo en un repositorio local, con el adaptador reduciendo iteraciones innecesarias.
- Entornos con requisitos de privacidad: al ejecutarse con llama.cpp en local y pesos GGUF, permite mantener el codigo y los datos en la maquina del usuario.
- Prototipado de agentes personalizados: sirve como base para experimentar con adaptadores LoRA sobre modelos MoE en llama.cpp, aplicando el adaptador sobre distintas cuantizaciones del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el adaptador no ha sido reevaluado en GGUF: las puntuaciones de la tarjeta original provienen de vLLM en BF16, y una base cuantizada desplazaria aun mas los resultados. El unico dato de rendimiento declarado es que el adaptador resuelve tareas con una frecuencia similar al modelo base, con un 30% menos de llamadas a herramientas en las tareas que ambos resuelven.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El base es un MoE de 24B totales y 2B activos; en Q8_0 el peso de los parametros totales ronda los 24 GB, por lo que se necesita una GPU con al menos 24-32 GB de VRAM para servir el base en Q8_0 junto con el adaptador F16.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una A100 40GB, H100 o RTX 4090 24GB (esta ultima al limite en Q8_0) serian opciones razonables, aunque no estan confirmadas por el autor.
- Cabe en consumer GPU: probablemente en RTX 4090 24GB con cuantizaciones mas agresivas del base (no documentadas en esta ficha); en Q8_0 el margen es ajustado.
- Opciones de despliegue: llama.cpp (`llama serve`) con `--lora` para cargar el adaptador; integracion con OpenCode via API compatible con OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento comparables con otros modelos, y el adaptador es un artefacto especifico para OpenCode sobre un base concreto, sin alternativas documentadas en la fuente.

## Limitaciones y advertencias

- El adaptador no ha sido reevaluado en formato GGUF; las metricas de la tarjeta original son de vLLM en BF16 y no se trasladan necesariamente a llama.cpp.
- El uso de una base cuantizada (por ejemplo, Q8_0) aleja los resultados del comportamiento entrenado, que se obtuvo sobre pesos BF16.
- Discrepancia entre el nombre del modelo (24B-A2B) y los parametros reportados en safetensors (18.710.528); conviene verificar el modelo base antes de desplegar.
- Licencia lfm1.0 (license: other): es necesario revisar los terminos en el enlace de licencia del modelo base antes de uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue.
- El adaptador esta disenado para el agente OpenCode (version 1.19.5 en entrenamiento y evaluacion); su uso fuera de ese entorno no esta validado.
- El repositorio tiene un tamano de 0.0 GB y pocas descargas (257), lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face (adaptador GGUF): https://huggingface.co/harness-hub/LFM2.5-24B-A2B-opencode-GGUF
- Adaptador original (PEFT): https://huggingface.co/harness-hub/LFM2.5-24B-A2B-opencode
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Repositorio OpenCode: https://github.com/sst/opencode
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
