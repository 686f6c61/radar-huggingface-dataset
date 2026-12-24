# itxmsh/awc-router-qwen3-0.6b-lora

## Resumen

awc-router-qwen3-0.6b-lora es un adaptador LoRA sobre Qwen/Qwen3-0.6B publicado por el usuario itxmsh que convierte el modelo base en un clasificador de texto binario con cuatro etiquetas simultaneas (`off_topic`, `wants_action`, `needs_database`, `needs_documents`). Su proposito es enrutar preguntas de clientes de la empresa ficticia de bicicletas Adventure Works Cycles (AWC) hacia uno de cinco destinos: `sql`, `docs`, `hybrid`, `action` u `out_of_scope`. El autor lo entrenó para comprobar si un modelo de 0,6B con adaptador podia sustituir a un prompt sobre un modelo de 14B dentro del agente `awc-langgraph-agent`.

El resultado, segun la propia model card, se acerca al objetivo pero no lo alcanza: el adaptador obtiene 84 sobre 100 en el conjunto de test, frente a 88 y 91 de las variantes de prompt sobre qwen2.5:14b, aunque gana en peticiones de accion (18 frente a 14 y 17). La relevancia practica es reducida y acotada: demuestra un patron de destilacion de reglas de enrutamiento en un adaptador de 0,1 GB que clasifica en unos 0,02 s por pregunta, pero no es un modelo general ni un filtro de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA y cabecera de clasificacion de 4 etiquetas |
| Parametros totales | 0,6B en el modelo base; adaptador LoRA de rango 32 sobre todas las capas de atencion y MLP mas una capa de clasificacion nueva (tamano del repo: 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el ejemplo de uso carga el modelo en `torch.float32` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio PEFT) |

## Arquitectura y entrenamiento

Se parte de Qwen/Qwen3-0.6B (revision `c1899de289a04d12100db370d81485cdf75e47ca`) cargado como `AutoModelForSequenceClassification` con `num_labels=4`. Sobre todas las capas de atencion y MLP se aplica un adaptador LoRA de rango 32, alpha 64 y dropout 0,05, al que se anade una capa de clasificacion nueva. La inferencia produce cuatro logits que se interpretan con sigmoide y umbral 0,5, y codigo Python plano (no el modelo) traduce las cuatro senales booleanas en la ruta final. La entrada debe tener exactamente el formato `Customer message: {question}\nRoute signals:`, porque el modelo lee la respuesta en el ultimo token.

El dataset de entrenamiento consta de 500 preguntas escritas por `qwen3:8b`, 100 por ruta, con etiquetas revisadas por un asistente de IA y no por una persona. El entrenamiento se hizo durante 8 epocas, con tamano de lote 16 y tasa de aprendizaje 3e-4, en precision de 32 bits sobre un Apple M4 Pro. Los hiperparametros se eligieron entre 12 combinaciones con 3 semillas cada una sobre 90 preguntas de validacion; la publicada es la semilla con puntuacion mediana, y el autor advierte que las otras dos semillas obtuvieron 91 y 80, por lo que la reproducibilidad es baja.

## Capacidades

- Clasificacion multilabel de texto en ingles con cuatro senales booleanas: `off_topic`, `wants_action`, `needs_database` y `needs_documents`.
- Enrutamiento a cinco rutas derivadas por reglas externas: `sql`, `docs`, `hybrid`, `action` y `out_of_scope`.
- Deteccion basica de intentos de cambio de instrucciones del agente (senal `off_topic`), aunque el propio autor indica que no es un filtro de seguridad.
- Deteccion de peticiones de accion: devoluciones, presupuestos y solicitud de atencion humana.
- Discriminacion entre consultas que dependen de tablas (productos, precios, pedidos, clientes, ventas) y consultas que dependen de documentos (politicas, guias, manuales, listas de precios, catalogo).
- No dispone de generacion de texto libre, tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento; las etiquetas think del modelo base no se usan en este adaptador.

## Casos de uso

- Enrutamiento de entrada en un chatbot de atencion al cliente sobre AWC: el modelo clasifica cada mensaje en milisegundos y una capa de reglas lo deriva a `sql`, `docs`, `hybrid`, `action` u `out_of_scope`, sustituyendo el coste de un prompt sobre un modelo de 14B.
- Triaje previo a consulta en base de datos: la senal `needs_database` permite decidir si la pregunta debe pasar por un generador de SQL sobre productos, precios, pedidos o clientes antes de tocar cualquier LLM generativo.
- Derivacion a recuperacion documental: la senal `needs_documents` activa la busqueda sobre politicas, manuales y catalogo cuando la respuesta no vive en las tablas.
- Escalado a humano o a accion transaccional: la senal `wants_action` detecta peticiones de devolucion, presupuesto o contacto con una persona y las saca del flujo informativo.
- Filtrado de consultas fuera de alcance: la senal `off_topic` descarta mensajes ajenos al dominio de bicicletas y AWC o intentos de reescribir las instrucciones del agente.
- Evaluacion de patrones de destilacion: sirve como caso de estudio reproducible para medir cuando un adaptador de 0,6B resulta competitivo frente a un prompt grande en una tarea de clasificacion estrecha.
- Clasificacion de bajo coste en local: unos 0,02 s por pregunta en un Apple M4 Pro frente a 2,1 s de un prompt sobre un modelo de 14B, util en volumenes altos donde el margen de acierto de 84/100 sea aceptable.

## Benchmarks y rendimiento

| | Test set (100) | Action requests (20) | Policy questions sent to the database |
|---|---|---|---|
| Prompt on qwen2.5:14b | 88 | 14 | 1 |
| Same prompt plus a rule for quotes | 91 | 17 | 1 |
| Qwen3-0.6B with that prompt, no training | 38 | 8 | 0 |
| awc-router-qwen3-0.6b-lora | 84 | 18 | 2 |

La diferencia de 4 preguntas respecto al prompt de 14B puede ser azar (p = 0,52 segun la model card). El tiempo por pregunta es de unos 0,02 s en un Apple M4 Pro, frente a 2,1 s del prompt de 14B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el ejemplo de la model card carga el modelo base de 0,6B en `torch.float32`, lo que lo hace ejecutable en CPU y en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: no hay recomendaciones del autor; por tamano, puede ejecutarse en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin restriccion practica.
- Cabe en GPU consumer: si, al tratarse de un modelo base de 0,6B y un adaptador de 0,1 GB en el repositorio.
- Opciones de despliegue: la model card solo proporciona un ejemplo con `transformers` y `peft` (`PeftModel.from_pretrained(...).merge_and_unload()`). No se documentan vLLM, llama.cpp, Ollama ni TGI. Es necesario usar la revision fijada del modelo base y mantener el formato exacto de la cadena de entrada.
- Latencia: aproximadamente 0,02 s por pregunta en un Apple M4 Pro. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| awc-router-qwen3-0.6b-lora | 0,6B (LoRA rango 32) | no disponible | 84/100 en test; 18/20 en action; 0,02 s por pregunta | apache-2.0 | Hugging Face (PEFT) |
| Qwen3-0.6B sin entrenar con el mismo prompt | 0,6B | no disponible | 38/100 en test; 8/20 en action | licencia de Qwen3 | Hugging Face |
| Prompt sobre qwen2.5:14b | 14B | no disponible | 88/100 en test; 14/20 en action; 2,1 s por pregunta | licencia de Qwen2.5 | Ollama / Hugging Face |
| Prompt sobre qwen2.5:14b mas regla de presupuestos | 14B | no disponible | 91/100 en test; 17/20 en action | licencia de Qwen2.5 | Ollama / Hugging Face |

## Limitaciones y advertencias

- Solo es valido para AWC: las rutas, productos y politicas son especificos de una tienda ficticia, y todas las preguntas estan en ingles. No es trasladable a otros dominios sin reentrenar.
- Puntos debiles declarados: fallo en 7 de 20 preguntas simples de producto y pedido, en su mayoria por consultar tambien los documentos, y dejo pasar 3 de 20 mensajes fuera de tema. No debe usarse como filtro de seguridad.
- Los datos los escribio y etiqueto una IA, incluido el conjunto de test; un segundo asistente coincidio en 30 de 30 etiquetas de test, pero ninguna persona las ha revisado. Clientes reales escriben de forma distinta, por lo que cabe esperar puntuaciones inferiores en produccion.
- El conjunto de test es pequeno (100 ejemplos) y la diferencia de 4 preguntas frente al prompt de 14B no es estadisticamente significativa (p = 0,52).
- La varianza entre semillas es amplia: las otras dos semillas puntuaron 91 y 80, por lo que el resultado publicado corresponde a la semilla mediana y no es estable.
- El ejemplo no incluye las reglas de politica del agente que si se aplicaron al medir los resultados, asi que la reproduccion directa dara cifras distintas.
- La licencia apache-2.0 cubre el adaptador, pero el uso del modelo base Qwen3-0.6B queda sujeto a la licencia de Qwen.
- Al cargar con `AutoModelForSequenceClassification` aparece un aviso de que `score.weight` se inicializa de cero; el adaptador lo sustituye, pero es necesario no saltarse ese paso.

## Enlaces

- Hugging Face: https://huggingface.co/itxmsh/awc-router-qwen3-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/itxmsh/awc-router-questions
- Repositorio del agente: https://github.com/mohsadiq/awc-langgraph-agent
- Repositorio del entrenamiento y comparativa: https://github.com/mohsadiq/awc-router-finetune
