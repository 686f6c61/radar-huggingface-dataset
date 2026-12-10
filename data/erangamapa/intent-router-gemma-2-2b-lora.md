# erangamapa/intent-router-gemma-2-2b-lora

## Resumen

`erangamapa/intent-router-gemma-2-2b-lora` es un adaptador LoRA sobre el modelo instructivo `google/gemma-2-2b-it`, desarrollado por el usuario erangamapa. Su funcion es clasificar un mensaje de cliente de una casa de apuestas deportivas en una de seis intenciones cerradas: `place_bet`, `check_balance`, `odds_question`, `bet_status`, `set_limit` u `other`. La salida del modelo es unicamente el nombre de la intencion, sin texto adicional, lo que lo convierte en un componente de enrutamiento previo a un sistema conversacional mayor.

El modelo no pretende ser un router de produccion: el propio autor lo describe como una prueba de concepto de pipeline sobre un conjunto de datos sintetico muy pequeno (180 mensajes escritos por una sola persona). La relevancia de la ficha esta, por tanto, en documentar con rigor que es un adaptador PEFT pequeno, como se entreno y que evidencia empirica existe, mas que en presentarlo como una solucion lista para desplegar.

Tecnicamente es un LoRA de rango 8 aplicado a las proyecciones q/k/v/o de un transformer decoder de 2.600 millones de parametros, con un contexto de entrenamiento de 256 tokens. El repositorio es minimo (0.0 GB) y contiene unicamente los pesos del adaptador, la configuracion PEFT, el tokenizer y los ficheros de datos y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 2) con adaptador LoRA sobre proyecciones q/k/v/o |
| Parametros totales | 2.600 millones (modelo base); adaptador LoRA de rango 8, numero exacto de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens en entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos del adaptador en fp32 durante el entrenamiento) |
| Idiomas soportados | no disponible (datos de entrenamiento en ingles; no se declaran idiomas) |
| Licencia | gemma (Gemma terms of use) |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors` y `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-2-2b-it`, un transformer decoder de 2.600 millones de parametros. El LoRA usa rango 8, alpha 16 y dropout 0.05 sobre las proyecciones de query, key, value y output, con pesos en fp32 y atencion eager (recomendada para Gemma 2). El entrenamiento se ejecuto con el script `foundry/finetune/sft.py` y el `train_config.yaml` incluido en el repositorio: 5 epocas (75 pasos), batch size 8, learning rate 2e-4 con scheduler coseno, semilla 13 y longitud maxima de secuencia 256. Se realizo en una Apple M1 Max (MPS) en aproximadamente 3 minutos y 20 segundos. Como la plantilla de chat de Gemma no tiene rol de sistema, la instruccion de la tarea se incorpora al turno del usuario.

Los datos son completamente sinteticos: 180 mensajes cortos escritos a mano por un unico autor, 30 por cada una de las seis intenciones. El split es estratificado con semilla 13: 114 mensajes de entrenamiento (19 por clase), 24 de desarrollo (4 por clase) y 42 de test (7 por clase), sin solapamiento entre train y test. No se menciona uso de RLHF ni DPO; el entrenamiento es un SFT supervisado clasico sobre pares mensaje-etiqueta. La innovacion tecnica es minima: se trata de un ajuste ligero de bajo coste para una tarea de clasificacion cerrada.

## Capacidades

- Clasificacion de intencion en seis etiquetas cerradas de dominio sportsbook: `place_bet`, `check_balance`, `odds_question`, `bet_status`, `set_limit`, `other`.
- Salida restringida al nombre de la intencion, sin explicaciones ni texto adicional (en el conjunto de test, 0 salidas invalidas).
- Comprension de mensajes cortos en ingles sobre apuestas deportivas, saldo, cuotas, estado de apuestas y limites de juego.
- No soporta tool calling ni function calling de forma documentada.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no evaluadas ni declaradas.
- No dispone de modo thinking, vision ni audio.
- El modelo nunca ejecuta la accion implicita en la intencion (por ejemplo, no coloca apuestas): solo devuelve la etiqueta.

## Casos de uso

- Enrutamiento de intenciones en un chatbot de atencion al cliente de una casa de apuestas: el adaptador recibe el mensaje del usuario y devuelve la etiqueta que decide a que flujo interno derivar la conversacion (consulta de saldo, estado de apuesta, etc.).
- Prototipado rapido de pipelines de clasificacion: sirve como plantilla reproducible (datos, config, script y evaluacion incluidos) para validar un flujo de SFT con LoRA sobre Gemma 2 antes de invertir en datos reales.
- Investigacion sobre ajuste eficiente: al ser un adaptador de rango 8 entrenado en minutos en hardware de consumo, es util para estudiar el efecto del SFT en tareas de clasificacion cerrada frente al modelo base sin ajustar.
- Deteccion de solicitudes de limite responsable: la etiqueta `set_limit` permite derivar mensajes relacionados con autoexclusion o limites de deposito a un flujo especifico de juego responsable.
- Filtrado previo en sistemas de triaje: la etiqueta `other` permite descartar mensajes fuera de dominio antes de pasarlos a un modelo mayor o a un agente humano.
- Base para experimentos de destilacion o comparacion con clasificadores clasicos: el autor ya compara contra TF-IDF mas regresion logistica, lo que facilita replicar el experimento con otros modelos o tecnicas.

## Benchmarks y rendimiento

Evaluacion sobre 42 mensajes de test no vistos, decodificacion greedy:

| Sistema | Accuracy | Macro F1 | Salidas no validas |
|---|---|---|---|
| Este adaptador | 1.000 | 1.000 | 0 |
| `gemma-2-2b-it` con el mismo prompt, sin adaptador | 0.929 | 0.939 | 1 |
| TF-IDF + regresion logistica (mismas 114 filas) | 0.786 | 0.748 | 0 |
| Clase mayoritaria (clases balanceadas) | 0.167 | 0.048 | 0 |

El propio autor advierte que 42 filas, un autor, una ejecucion y una semilla no permiten extrapolar el 100% a trafico real; los mensajes de test estan escritos con la misma voz que los de entrenamiento. La mejora del adaptador sobre Gemma sin ajustar es de 3 mensajes de 42. Los tres fallos del modelo base fueron: escribir un poema en lugar de una etiqueta, responder `other` a "Set up a time out for 24 hours" (etiquetado `set_limit`) y responder `place_bet` a "How much would I win if I bet 10 on Liverpool?" (etiquetado `odds_question`).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2.600 millones de parametros en fp16 requiere aproximadamente 5-6 GB, mas el pequeno overhead del adaptador LoRA; en cuantizacion de 4 bits puede situarse en torno a 2-3 GB, aunque no se publican cuantizaciones especificas del adaptador.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza el modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar `google/gemma-2-2b-it` y aplicar el adaptador con la libreria `peft`; es compatible con frameworks que soportan LoRA (por ejemplo vLLM con soporte de adaptadores, TGI o transformers mas peft). No se documenta soporte directo en llama.cpp u Ollama, que requeririan fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles. Como referencia, el entrenamiento completo duro 3 minutos 20 segundos en una M1 Max con 75 pasos, lo que sugiere una carga computacional muy baja por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Gemma 2 2B IT) | 2.600 M + LoRA r=8 | 256 tokens en entrenamiento | Clasificacion de intencion cerrada (6 etiquetas) | gemma | Hugging Face, 20 descargas |
| `gemma-2-2b-it` sin adaptador | 2.600 M | Contexto nativo de Gemma 2 (no detallado aqui) | Modelo instructivo generalista | gemma | Hugging Face (Google) |
| TF-IDF + regresion logistica | No aplica (bolsa de palabras) | No aplica | Clasificador clasico supervisado | No aplica | Implementacion propia |
| Clasificador BERT pequeno ajustado (alternativa generica) | ~110 M | 512 tokens | Clasificacion de texto | Variable segun modelo | Hugging Face |

La comparacion directa disponible en la model card es contra el modelo base sin adaptador y contra TF-IDF mas regresion logistica; no se han publicado comparaciones con otros adaptadores de enrutamiento de intenciones para sportsbook.

## Limitaciones y advertencias

- El autor lo describe explicitamente como una prueba de pipeline sobre un dataset sintetico diminuto, no como un router de produccion.
- Los 180 mensajes fueron escritos por un unico autor, por lo que la diversidad de fraseo es limitada y el 100% en test probablemente no se generalize a trafico real.
- No se ha probado con mensajes reales de clientes, otros idiomas, erratas, mensajes con multiples intenciones ("check my balance then bet 20") ni texto adversarial.
- Riesgo de alucinacion: el modelo base sin adaptador ya genero un poema en lugar de una etiqueta en un caso; el adaptador reduce este comportamiento en el conjunto de test, pero no hay garantia fuera de el.
- El modelo solo devuelve una etiqueta; no ejecuta acciones ni valida la coherencia de la intencion detectada.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma, que imponen restricciones y obligaciones de atribucion; conviene revisarlos antes de cualquier despliegue.
- No se declaran idiomas soportados ni se ha evaluado el rendimiento fuera del ingles.
- El contexto de entrenamiento es de solo 256 tokens, adecuado para mensajes cortos pero insuficiente para conversaciones largas o documentos.
- El repositorio tiene 20 descargas y 0 likes, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erangamapa/intent-router-gemma-2-2b-lora
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Libreria PEFT: https://huggingface.co/docs/peft
