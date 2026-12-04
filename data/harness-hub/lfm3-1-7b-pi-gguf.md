# harness-hub/LFM3-1.7B-pi-GGUF

## Resumen

LFM3-1.7B-pi-GGUF es la version en formato GGUF del adaptador LoRA `harness-hub/LFM3-1.7B-pi`, un ajuste fino del modelo base LiquidAI/LFM3-1.7B entrenado con aprendizaje por refuerzo dentro del agente de programacion pi (earendil-works/pi). El adaptador esta pensado para ejecutarse sobre llama.cpp y mejora el comportamiento del modelo base en tareas de agente: segun la model card, resuelve 10,7 puntos porcentuales mas de tareas que el modelo base y realiza un 37% menos de llamadas a herramientas en las tareas que ambos resuelven.

El modelo subyacente, LFM3-1.7B, es un transformer de aproximadamente 1.700 millones de parametros desarrollado por Liquid AI. El adaptador LoRA tiene 32.937.472 parametros entrenables (segun los safetensors publicados) y se distribuye en F16 dentro de un unico fichero GGUF de unos 0,1 GB de tamano de repositorio. La licencia es LFM1.0 (etiquetada como "other" en los metadatos), la misma del modelo base de Liquid AI.

Su relevancia actual radica en que permite desplegar un agente de programacion afinado sobre un modelo pequeno en hardware modesto mediante llama.cpp, sin necesidad de infraestructura de GPU dedicada, y en que documenta un caso de entrenamiento por RL dentro de un agente real. Es una pieza de nicho: no es un modelo autonomo, sino un adaptador que requiere descargar por separado el GGUF del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM3-1.7B de Liquid AI); adaptador LoRA sobre el mismo |
| Parametros totales | 32.937.472 (adaptador LoRA, segun safetensors); modelo base de ~1.700 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en el ejemplo de servicio (`-c 65536`); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Adaptador en F16; el modelo base se sirve en Q8_0 como valor recomendado |
| Idiomas soportados | no disponible |
| Licencia | LFM1.0 (etiqueta `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (adaptador LoRA en F16: `LFM3-1.7B-harbor-pi-lora-F16.gguf`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre los pesos BF16 del modelo base LFM3-1.7B mediante aprendizaje por refuerzo dentro del agente de programacion pi. Segun la model card, el entrenamiento se realiza con RL (no se especifica el algoritmo concreto ni el numero de pasos o tokens), y el objetivo es mejorar la resolucion de tareas de agente y reducir el numero de llamadas a herramientas. El adaptador resultante se convierte desde formato PEFT a GGUF con la herramienta `convert_lora_to_gguf.py` de llama.cpp, en precision F16.

La innovacion principal no esta en la arquitectura del transformer subyacente, sino en el procedimiento de entrenamiento: el ajuste se produce dentro de un agente real (pi), lo que alinea el modelo con el bucle de uso de herramientas y razonamiento multi-paso propio de tareas de programacion. La model card advierte que el adaptador se entreno sobre pesos BF16 y que cuanto mas cerca este el modelo base de esa precision, mas fiel sera el comportamiento aprendido; por ello recomienda Q8_0 como opcion por defecto. No se detalla la composicion del dataset de entrenamiento ni si hubo fases adicionales de DPO o RLHF fuera del RL descrito.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de agente.
- Uso de herramientas (tool calling / function calling) dentro del bucle del agente pi.
- Razonamiento multi-paso para resolver tareas de programacion y edicion de codigo.
- Reduccion de llamadas a herramientas redundantes: un 37% menos en las tareas que resuelve igual que el modelo base, segun la model card.
- Mejora de tasa de exito: 10,7 puntos porcentuales mas de tareas resueltas que el modelo base.
- Integracion con llama.cpp mediante `llama serve` y el plugin `pi-llama` para apuntar el agente al servidor local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion local: servir el adaptador sobre un GGUF Q8_0 del modelo base con `llama serve` y apuntar pi al endpoint para tareas de edicion y refactorizacion de codigo, aprovechando el entrenamiento por RL dentro del propio agente.
- Automatizacion de tareas de CI/CD con bajo coste: al reducir un 37% las llamadas a herramientas, el adaptador disminuye el numero de invocaciones y el tiempo total en pipelines donde cada paso implica una llamada al modelo.
- Entornos con hardware limitado: al tratarse de un adaptador sobre un modelo de ~1,7B en GGUF, puede ejecutarse en estaciones de trabajo sin GPU de datacenter, lo que facilita prototipos de agentes en local.
- Evaluacion de tecnicas de RL para agentes: sirve como referencia reproducible para estudiar como el RL dentro de un agente concreto mejora la eficiencia en el uso de herramientas frente al modelo base.
- Asistente de codigo integrado en el editor: mediante el plugin `pi-llama`, el agente puede conectarse a un servidor llama.cpp local para sugerencias y edicion guiada por herramientas.
- Investigacion sobre adaptadores LoRA en formato GGUF: el flujo de conversion documentado (`convert_lora_to_gguf.py` con `--base` y `--outtype f16`) es un ejemplo practico para convertir adaptadores PEFT a GGUF y desplegarlos con llama.cpp.

## Benchmarks y rendimiento

La model card proporciona dos metricas relativas al modelo base, pero no una tabla de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Resultado |
|---|---|
| Tareas resueltas frente al modelo base | +10,7 puntos porcentuales |
| Llamadas a herramientas en tareas resueltas por ambos | -37% |

Advertencia de la propia model card: estas cifras proceden de la evaluacion del adaptador original con vLLM en BF16 y no han sido reevaluadas a traves de llama.cpp; ademas, servir el adaptador sobre una base cuantizada puede desplazar los resultados. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de ~1,7B, la huella es moderada y depende de la cuantizacion del base (Q8_0 recomendado por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, es plausible su ejecucion en GPU de consumo, aunque el autor no lo confirma.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (`llama serve`) con el adaptador LoRA cargado mediante `--lora`; el agente pi se conecta con el plugin `pi-llama` (`pi install git:github.com/huggingface/pi-llama`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada para establecer una comparativa rigurosa. La unica comparacion documentada es contra el propio modelo base LFM3-1.7B, donde el adaptador resuelve 10,7 puntos porcentuales mas de tareas con un 37% menos de llamadas a herramientas en las tareas comunes.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| LFM3-1.7B-pi (adaptador) | 32,9M (LoRA) sobre base ~1,7B | 65.536 en ejemplo de servicio | LFM1.0 | GGUF F16 |
| LFM3-1.7B (base) | ~1,7B | no disponible | LFM1.0 | safetensors / GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No reevaluado en GGUF: las metricas de la model card provienen de vLLM en BF16; este fichero no se ha evaluado a traves de llama.cpp y una base cuantizada puede alterar los resultados.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere descargar el GGUF de LiquidAI/LFM3-1.7B y servirlo conjuntamente.
- Sensibilidad a la precision del base: el adaptador se entreno sobre BF16; servir el base en cuantizaciones agresivas puede degradar el comportamiento aprendido.
- Licencia LFM1.0: es necesario revisar los terminos del modelo base de Liquid AI para uso comercial, ya que la licencia se hereda y no es una licencia permisiva estandar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo pequeno orientado a agentes, debe validarse en produccion.
- Limitaciones de contexto o idioma: no documentadas; el contexto nativo del base y los idiomas soportados no se especifican.
- Ambito restringido: el ajuste esta orientado al agente pi y a tareas de programacion; su rendimiento fuera de ese dominio no esta caracterizado.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/harness-hub/LFM3-1.7B-pi-GGUF
- Adaptador original: https://huggingface.co/harness-hub/LFM3-1.7B-pi
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Agente pi: https://github.com/earendil-works/pi
- Plugin pi-llama: https://github.com/huggingface/pi-llama
- llama.cpp: https://github.com/ggml-org/llama.cpp
