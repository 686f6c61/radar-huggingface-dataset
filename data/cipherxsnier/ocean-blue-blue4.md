# cipherxsnier/ocean-blue-blue4

## Resumen

Ocean Blue: Blue-4 es un modelo de generacion de texto afinado a partir de Qwen2.5-7B-Instruct (linaje declarado en la licencia) y desarrollado por el usuario de Hugging Face `cipherxsnier`. Se presenta como la cuarta iteracion de la familia "Ocean Blue", obtenida mediante un bucle de auto-destilacion denominado RSI (recursive self-improvement) en el que el modelo aprende de respuestas verificadas por codigo generadas por el profesor Qwen2.5-72B-Instruct.

El modelo se distribuye como adaptador LoRA sobre `cipherxsnier/ocean-blue-blue3` (que a su vez deriva del modelo base), con pesos en formato safetensors y licencia Apache-2.0. Su propuesta de valor es el entrenamiento sobre datos filtrados por verificacion automatica: solo se conservan respuestas del profesor que pasan comprobaciones de codigo, y se generan soluciones paso a paso para los problemas que el profesor falla.

Es relevante porque documenta un flujo completo de mejora iterativa con evaluacion estadistica (test de signos unilateral, p = 0.0551) sobre un banco congelado de 300 tareas doblemente verificadas, ademas de un mecanismo de notarizacion criptografica de la model card (AgentProof). No obstante, el autor no publica especificaciones tecnicas detalladas como longitud de contexto, cuantizaciones o idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (linaje Qwen2 / Qwen2.5-7B-Instruct) |
| Parametros totales | no disponible (el recuento sin verificar no debe usarse para inferir tamano) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento parcialmente generados con Qwen2.5-72B-Instruct bajo Qwen License |
| Formato de pesos | safetensors (adaptador LoRA sobre `cipherxsnier/ocean-blue-blue3`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct, un transformer decoder-only con atencion causal estandar. Sobre esa base se aplica un adaptador LoRA entrenado en un bucle de auto-destilacion: primero se identifica una "banda de dificultad" en la que el profesor Qwen2.5-72B-Instruct resuelve entre el 30% y el 70% de los problemas; despues se conservan unicamente las respuestas del profesor verificadas por codigo (1178 ejemplos); para los problemas que el profesor falla se escriben y comprueban por codigo soluciones paso a paso (477 ejemplos, mas 480 adicionales para lectura de codigo). Finalmente, Blue-4 se entrena sobre sus propias victorias verificadas.

El criterio de aceptacion como "campeon" es un test estadistico sobre el banco congelado OCEAN BLUE BENCH v1 (300 tareas doblemente verificadas): 21 tareas resueltas solo por Blue-4 frente a 11 resueltas solo por Blue-3 (margen 10, umbral requerido 3), con test de signos unilateral p = 0.0551, y sin empeoramiento en una suite de confirmacion fresca (52.9% frente a 51.1%). No se documentan detalles de hiperparametros, numero total de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla de chat compatible con `apply_chat_template`).
- Razonamiento paso a paso y resolucion de problemas, reforzado por el entrenamiento sobre soluciones verificadas por codigo.
- Generacion y lectura de codigo (se mencionan 480 ejemplos especificos de lectura de codigo en el dataset de entrenamiento).
- Capacidad de auto-mejora iterativa documentada mediante el bucle RSI de la familia Ocean Blue.
- Integracion con el agente de terminal Ocean Code, lo que sugiere soporte para tareas de codificacion en terminal.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Asistente de programacion en terminal: el modelo alimenta Ocean Code, un agente de codificacion gratuito para terminal, por lo que puede usarse para tareas interactivas de edicion y generacion de codigo en linea de comandos.
- Resolucion de problemas de razonamiento verificables: adecuado para tareas con respuesta comprobable automaticamente (matematicas, logica, ejercicios de programacion), ya que el entrenamiento se filtro por verificacion de codigo.
- Generacion de funciones y fragmentos de codigo: el ejemplo de la model card (funcion de Fibonacci en Python) ilustra su uso como generador de codigo bajo demanda en scripts y notebooks.
- Prototipado de pipelines de auto-mejora: util como referencia para investigadores que quieran replicar un bucle de destilacion con filtrado por verificacion y evaluacion estadistica sobre un banco congelado.
- Evaluacion comparativa de variantes: el banco OCEAN BLUE BENCH v1 permite comparar Blue-1 a Blue-4 y el profesor Qwen2.5-72B bajo las mismas 300 tareas, lo que sirve para estudios de escalado y destilacion.
- Integracion via Transformers y TGI: al estar etiquetado como `endpoints_compatible` y `text-generation-inference`, puede desplegarse detras de una API compatible con endpoints de Hugging Face para servicios de generacion de texto.
- Lectura y explicacion de codigo: los 480 ejemplos de lectura de codigo del dataset apuntan a un uso especifico en revision y comprension de fragmentos de codigo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre OCEAN BLUE BENCH v1 (banco congelado de 300 tareas doblemente verificadas):

| Modelo | OCEAN BLUE BENCH v1 |
|---|---|
| Blue-4 final | 54.0% |
| Blue-3 (campeon anterior, ancestro de Blue-4) | 50.7% |
| Blue-2 | 50.3% |
| Blue-1 | 41.7% |
| Profesor Qwen2.5-72B | 40.3% |

En la suite de confirmacion fresca, Blue-4 obtiene 52.9% frente a 51.1% de Blue-3. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 15.2 GB, pero el autor advierte que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference`) y endpoints compatibles (`endpoints_compatible`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OCEAN BLUE BENCH v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocean Blue: Blue-4 | no disponible | no disponible | 54.0% | Apache-2.0 | Hugging Face (`cipherxsnier/ocean-blue-blue4`) |
| Ocean Blue: Blue-3 | no disponible | no disponible | 50.7% | no disponible | Hugging Face (`cipherxsnier/ocean-blue-blue3`) |
| Qwen2.5-72B-Instruct (profesor) | 72B | no disponible | 40.3% | Qwen License | Hugging Face |
| Qwen2.5-7B-Instruct (base del linaje) | 7B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos de la propia familia y al profesor, ya que no se han publicado comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no debe usarse para estimar tamano de pesos ni requisitos de VRAM.
- No se declaran idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingues o con ventanas largas.
- El resultado del test de signos (p = 0.0551) no alcanza el umbral convencional de 0.05, por lo que la mejora sobre Blue-3 es estadisticamente marginal segun el propio autor.
- Los datos de entrenamiento incluyen salidas generadas por Qwen2.5-72B-Instruct bajo Qwen License, lo que introduce una obligacion de atribucion ("Built with Qwen") aunque los pesos se liberen como Apache-2.0.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- La model card incluye enlaces comerciales (piloto de AgentProof por 998 USD, suscripcion Pro de Ocean Code por 15 USD/mes) y una seccion de notarizacion criptografica; conviene tratarlos como contenido promocional del autor, no como especificaciones tecnicas.
- El modelo es un adaptador LoRA sobre Blue-3, por lo que su uso requiere cargar la cadena de modelos base correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-blue4
- Modelo base (Blue-3): https://huggingface.co/cipherxsnier/ocean-blue-blue3
- Ocean Code (agente de terminal): https://huggingface.co/cipherxsnier/ocean-code
- Instalador de Ocean Code: https://huggingface.co/cipherxsnier/ocean-code/resolve/main/install.sh
- AgentProof (verificacion de la model card): https://aioceanblue.com/agentproof/
- Entrada firmada de este modelo: https://aioceanblue.com/agentproof/log/kv3dyjbmnaqym
- Prueba gratuita de AgentProof: https://aioceanblue.com/agentproof/prove/
- Piloto comercial de AgentProof: https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
