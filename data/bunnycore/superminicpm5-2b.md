# bunnycore/SuperMiniCPM5-2B

## Resumen

SuperMiniCPM5-2B es un adaptador LoRA publicado por el usuario bunnycore sobre el modelo base openbmb/MiniCPM5-2B. No se trata de un modelo completo entrenado desde cero, sino de un ajuste fino mediante PEFT (concretamente LoRA, entrenado con Unsloth) que anade capacidades de razonamiento multi-turno y de generacion de codigo sobre el modelo base. El repositorio incluye tanto los pesos del adaptador en safetensors como una version en GGUF para su uso con llama.cpp.

El adaptador se entrena sobre un dataset propietario del autor, bunnycore/qwen3.8-max-glm5.2-kimi-k3-sft-balanced, descrito como trazas destiladas de modelos frontera de mayor tamano. Segun la model card, el dataset cubre cadenas de razonamiento multi-turno (logica formal, matematicas y resolucion algoritmica de problemas) e instrucciones de codigo con explicaciones, correccion de errores y generacion de tests unitarios en Python, JavaScript, C++ y Rust.

La relevancia de este modelo es limitada y practica: es un ajuste comunitario de bajo perfil (31 descargas en el momento de la consulta) pensado para experimentacion con modelos pequenos de 2B parametros. El dato de parametros totales reportado en safetensors (50.233.344) corresponde al tamano del adaptador, no al del modelo base completo, lo que conviene tener en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MiniCPM5-2B |
| Parametros totales | 50.233.344 (adaptador LoRA); modelo base MiniCPM5-2B de 2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (adaptador) y GGUF (repo incluye version GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con la libreria PEFT 0.18.1 y Unsloth sobre el modelo base openbmb/MiniCPM5-2B, un transformer denso de aproximadamente 2.000 millones de parametros. El adaptador modifica los pesos del modelo base mediante matrices de bajo rango, por lo que para su uso es necesario cargar primero el modelo base y aplicar despues el adaptador. El repositorio tambien ofrece pesos en formato GGUF, presumiblemente fusionados con el modelo base, para inferencia con llama.cpp.

El entrenamiento se realizo sobre el dataset bunnycore/qwen3.8-max-glm5.2-kimi-k3-sft-balanced, descrito como trazas destiladas de modelos frontera (los nombres sugieren Qwen, GLM y Kimi). La composicion concreta del dataset, el numero de tokens, la presencia de RLHF o DPO y los hiperparametros de entrenamiento no estan documentados en la informacion disponible. No se detalla ninguna innovacion tecnica adicional mas alla del propio ajuste LoRA.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento logico formal y resolucion de problemas matematicos, segun los datos de entrenamiento declarados.
- Generacion y explicacion de codigo en Python, JavaScript, C++ y Rust.
- Correccion de errores (bug fixing) y generacion de tests unitarios.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita, aunque el dataset incluye cadenas de razonamiento.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistente de codigo en local: el adaptador puede integrarse en editores o CLI para autocompletar y explicar fragmentos en Python, JavaScript, C++ y Rust, aprovechando su entrenamiento especifico en estas lenguas.
- Generacion de tests unitarios: util para crear baterias de pruebas a partir de funciones existentes, una de las tareas cubiertas explicitamente por el dataset de entrenamiento.
- Correccion de errores asistida: el modelo puede recibir un fragmento de codigo con un fallo y proponer una correccion explicada, adecuado para revisiones preliminares en entornos de desarrollo.
- Tutoria de logica y matematicas: al haberse entrenado con cadenas de razonamiento formal, puede emplearse en entornos educativos para explicar pasos intermedios de demostraciones o problemas algoritmicos.
- Prototipado de chatbots conversacionales: su naturaleza de text-generation conversacional y su tamano reducido permiten desplegarlo en hardware modesto para pruebas de concepto.
- Experimentacion e investigacion: sirve como banco de pruebas para estudiar el efecto de la destilacion de trazas de modelos frontera sobre un modelo base de 2B, dado el bajo coste de inferencia.
- Inferencia en el borde (edge): la disponibilidad de pesos GGUF permite ejecutarlo en CPU o GPUs de consumo para tareas de generacion de texto sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en FP16 requiere aproximadamente 4-5 GB; en cuantizacion de 4 bits, en torno a 1,5-2 GB. El adaptador LoRA anade un coste marginal (unos 0,1 GB en safetensors).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); para despliegues de mayor concurrencia, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en cuantizacion, y en CPU mediante GGUF.
- Opciones de despliegue: transformers + PEFT para el adaptador; llama.cpp u Ollama para la version GGUF; vLLM o TGI si se fusiona el adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SuperMiniCPM5-2B (este) | 2B (base) + adaptador LoRA | no disponible | no disponible | Hugging Face (31 descargas) |
| openbmb/MiniCPM5-2B (base) | 2B | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B / 3B | 1,5B / 3B | 32K (segun version) | Apache 2.0 (segun version) | Hugging Face |
| Llama 3.2 1B / 3B | 1B / 3B | 128K | Llama 3.2 Community License | Hugging Face |

La comparacion con alternativas de la misma categoria es aproximada: los datos de contexto y licencia del modelo base MiniCPM5-2B no estan disponibles en la informacion proporcionada, por lo que la tabla debe tomarse como orientativa.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base openbmb/MiniCPM5-2B para funcionar.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; conviene verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- El dataset de entrenamiento son trazas destiladas de modelos frontera; pueden arrastrar sesgos y errores de los modelos de origen.
- Riesgo de alucinacion inherente a modelos de 2B parametros, especialmente en razonamiento matematico y generacion de codigo complejo.
- No hay informacion sobre idiomas soportados; el castellano no esta confirmado como idioma de entrenamiento.
- No se documentan resultados de benchmarks, por lo que el rendimiento real frente a alternativas no esta verificado.
- Perfil comunitario de bajo uso (31 descargas, 1 like): no hay garantias de mantenimiento ni soporte.
- El numero de parametros reportado en safetensors corresponde al adaptador, no al modelo completo; no debe interpretarse como el tamano total del modelo en memoria.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/bunnycore/SuperMiniCPM5-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/bunnycore/qwen3.8-max-glm5.2-kimi-k3-sft-balanced
- Libreria PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
