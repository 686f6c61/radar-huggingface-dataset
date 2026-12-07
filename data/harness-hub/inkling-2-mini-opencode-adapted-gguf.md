# harness-hub/Inkling-2-Mini-opencode-adapted-GGUF

## Resumen

Inkling-2-Mini-opencode-adapted-GGUF es la conversion a formato GGUF de un adaptador LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario harness-hub. No se trata de un modelo completo, sino de un adaptador de bajo rango (LoRA) en F16 pensado para cargarse en llama.cpp sobre una cuantizacion GGUF del modelo original. Su proposito es especializar al modelo base para tareas de agente de codigo, concretamente para su uso con OpenCode como cliente de desarrollo asistido.

El adaptador se ha entrenado y evaluado con el nivel de esfuerzo de razonamiento por defecto (`high`) de la plantilla de chat del modelo base, y requiere la flag `--jinja` en llama-server para habilitar el tool calling. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o que el repo se acaba de crear.

La relevancia de esta ficha es limitada: se trata de un artefacto derivado de un modelo base del que no se proporcionan especificaciones tecnicas en la informacion disponible. Los datos de parametros (13.369.344) corresponden al safetensors del adaptador, no al modelo completo. Cualquier dato sobre arquitectura, contexto o rendimiento del modelo subyacente debe consultarse en la model card de thinkingmachines/Inkling-2-Mini, que no forma parte de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA; el modelo base no se detalla en la informacion disponible) |
| Parametros totales | 13.369.344 (del adaptador safetensors; el modelo base no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (configurado en el ejemplo de llama-server con `-c 131072`; no confirmado como maximo del modelo base) |
| Tipos de cuantizacion | LoRA en F16; el modelo base se referencia como GGUF Q8_0 en el ejemplo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA en F16, generado con `convert_lora_to_gguf.py`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base thinkingmachines/Inkling-2-Mini. El artefacto publicado es exclusivamente un adaptador LoRA en formato GGUF F16, convertido con el script `convert_lora_to_gguf.py` de llama.cpp en el commit `33aeb17f85869279e3821f746bc645357139bc2c`. El adaptador se entrena sobre el modelo base Inkling-2-Mini y esta disenado para cargarse dinamicamente en llama.cpp mediante la flag `--lora`, sin necesidad de fusionar pesos.

El entrenamiento del adaptador se realizo con el nivel de razonamiento por defecto (`high`) de la plantilla de chat del modelo base, que es el ajuste con el que fue evaluado. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor remite a la model card del adaptador original (harness-hub/Inkling-2-Mini-opencode-adapted) para resultados y detalles de entrenamiento, que no estan incluidos en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base, sin detalle en la informacion disponible.
- Tool calling / function calling: soportado a traves de la plantilla de chat del modelo base, que requiere la flag `--jinja` en llama-server para funcionar.
- Uso como agente de codigo: el adaptador esta especificamente entrenado para integrarse con OpenCode como cliente de desarrollo asistido.
- Razonamiento multi-paso: se infiere del uso previsto como agente, aunque no se documenta explicitamente.
- Capacidades multilingues: no disponible.
- Modo de razonamiento: la plantilla de chat del modelo base expone un parametro de esfuerzo de razonamiento cuyo valor por defecto es `high`, que es el ajuste de entrenamiento del adaptador.
- Capacidades especiales (vision, audio): no disponible.

## Casos de uso

- Asistencia de codigo en el terminal con OpenCode: el adaptador se carga sobre el modelo base en llama-server y se apunta OpenCode a `http://localhost:8080/v1`, de modo que el agente puede leer, editar y ejecutar codigo en el flujo de trabajo del desarrollador. Es el caso de uso principal para el que fue entrenado.
- Automatizacion de tareas de refactorizacion: al estar especializado en un agente de codigo, puede aplicarse a la modificacion controlada de ficheros en un repositorio, con el modelo base aportando la comprension del lenguaje y el adaptador ajustando el comportamiento al protocolo de OpenCode.
- Integracion en pipelines de CI/CD como revisor: desplegado con llama-server y `--jinja`, puede recibir diffs y emitir sugerencias mediante tool calling, siempre que el pipeline gestione el formato de funciones del modelo base.
- Despliegue local en estaciones de trabajo: al ser un adaptador LoRA F16 sobre una cuantizacion GGUF Q8_0, permite ejecutar el agente en hardware de consumo sin reentrenar ni fusionar pesos, reduciendo el coste de almacenamiento frente a una copia completa del modelo.
- Experimentacion con adaptadores de agente: sirve como ejemplo reproducible de como convertir un LoRA a GGUF y cargarlo en llama.cpp con `--lora`, util para equipos que quieran replicar el flujo con sus propios adaptadores.
- Evaluacion comparativa de ajustes de razonamiento: al fijar el esfuerzo `high` como ajuste de entrenamiento, permite comparar el comportamiento del adaptador frente al modelo base sin adaptador bajo la misma configuracion de plantilla.
- Prototipado de asistentes de codigo autoalojados: para equipos que necesiten un agente de codigo sin dependencia de APIs externas, combinando el modelo base GGUF con este adaptador en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la version GGUF no ha sido reevaluada y remite a la card del adaptador original para resultados, que no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; el adaptador LoRA en F16 anade un coste marginal sobre la cuantizacion Q8_0 del modelo base.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no determinable sin conocer el tamano del modelo base; el uso de Q8_0 y un adaptador LoRA sugiere un despliegue orientado a equipos locales, pero no se confirma.
- Opciones de despliegue: llama.cpp mediante `llama-server` con las flags `-m` (modelo base GGUF), `--lora` (adaptador), `--jinja` (obligatoria para tool calling), `-c 131072` (contexto) y `--alias`. Cliente recomendado: OpenCode apuntando a `http://localhost:8080/v1`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion fundamentada.

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA, no un modelo autonomo: requiere descargar por separado una cuantizacion GGUF del modelo base thinkingmachines/Inkling-2-Mini y cargarla con `--lora`.
- La version GGUF no ha sido reevaluada; el autor advierte explicitamente de que los resultados del adaptador original no estan confirmados en este formato.
- El tool calling depende de la flag `--jinja`; sin ella, el adaptador no funciona correctamente como agente.
- El adaptador fue entrenado con el esfuerzo de razonamiento por defecto (`high`); cambiar ese valor en la plantilla puede degradar el comportamiento respecto al ajuste evaluado.
- El repositorio registra 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que plantea dudas sobre la disponibilidad efectiva de los pesos. Conviene verificar los ficheros antes de integrarlo en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base, que no se detalla en la informacion disponible.
- Al ser un adaptador especializado en OpenCode, su comportamiento fuera de ese flujo de agente puede no estar alineado con el entrenamiento recibido.

## Enlaces

- Repositorio del adaptador GGUF: https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted-GGUF
- Adaptador original (referenciado): https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted
- Modelo base (referenciado): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones GGUF del modelo base (referenciadas): https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Cliente OpenCode (referenciado): https://opencode.ai
