# jnordemann/partnercopilot-absa-qlora-v1

## Resumen

PartnerCopilot ABSA QLoRA v1 es un adaptador LoRA (QLoRA) publicado por el desarrollador independiente jnordemann sobre el modelo base Qwen2.5-1.5B-Instruct. Su proposito es la extraccion de aspectos y polaridad (aspect-based sentiment analysis, ABSA) en resenas de reparto de comida en portugues. El modelo no genera texto libre: devuelve un objeto JSON con la clave `aspects`, limitado a una taxonomia cerrada de seis aspectos (`sabor`, `tempo_entrega`, `temperatura`, `embalagem`, `preco`, `atendimento`), cada uno con polaridad `pos` o `neg`.

El checkpoint publicado es el 253, correspondiente a la primera epoca de un entrenamiento de tres, seleccionado por tener la menor perdida de validacion entre los tres evaluados. El autor lo presenta explicitamente como un artefacto de estudio y no como un componente listo para produccion: la propia model card declara fuera de alcance el uso en textos reales sin validacion en el dominio de destino.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de adaptacion eficiente (una sola Tesla T4, 41 minutos de entrenamiento) sobre un modelo de 1.500 millones de parametros. Por otro, y mas importante, expone con inusual honestidad las brechas entre evaluacion sintetica y texto real: el adaptador obtiene 0,9819 de macro-F1 en el gold sintetico pero solo 9 aciertos exactos sobre 30 en resenas reales de e-commerce, por debajo de un clasificador de reglas por palabras clave.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA entrenado mediante QLoRA |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado en la informacion disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Base cargada en NF4 con doble cuantizacion durante el entrenamiento; el adaptador se publica en safetensors |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-1.5B-Instruct en revision 989aa7980e4cf806f80c7fef2b1adb7bc71aa306 |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El entrenamiento usa QLoRA: el modelo base se cuantiza en NF4 con doble cuantizacion, mientras los pesos del adaptador se actualizan en FP16. La configuracion empleada fue 3 epocas y 759 pasos sobre una Tesla T4 en Kaggle, con un tiempo total de 41 minutos y 18 segundos incluyendo entrenamiento, validacion y checkpoints. Las versiones de las librerias fueron TRL 1.17.1, PEFT 0.21.2, Transformers 5.20.2, bitsandbytes 0.50.2 y PyTorch 2.11.0+cu130 con CUDA 13.0.

Los datos de entrenamiento y validacion son 100% sinteticos: un generador de resenas produjo 3.000 textos con semilla 42, ventana de 90 dias y fecha de referencia del 1 de noviembre de 2026. La division ABSA (semilla 2718) comprende 1.263 resenas de entrenamiento, 140 de validacion, 100 de gold sintetico con anotacion humana y 346 en un test de plantillas reservadas, de las cuales 36 corresponden exclusivamente a familias ineditas. No se uso ningun dato del servicio iFood. El conjunto B2W, con texto real de e-commerce, se empleo unicamente en la evaluacion externa, y el proyecto no redistribuye esos textos, solo los identificadores y las etiquetas humanas.

La innovacion tecnica destacable no esta en la arquitectura sino en el diseno del contrato de salida y en la metodologia de evaluacion: taxonomia cerrada de seis aspectos con polaridad binaria, omision obligatoria de aspectos sin evidencia, y una auditoria externa que separa validez sintactica del JSON (199/200) de validez estricta respecto a la taxonomia (172/200) sobre 200 resenas reales de B2W.

## Capacidades

- Extraccion de aspectos y polaridad en resenas de reparto de comida en portugues, con salida JSON estructurada bajo la clave `aspects`.
- Clasificacion binaria de polaridad (`pos` o `neg`) por cada uno de los seis aspectos de la taxonomia.
- Omision de aspectos sin evidencia en el texto, segun la convencion de entrenamiento.
- Generacion de JSON sintacticamente valido en el 100% de los conjuntos sinteticos evaluados (140/140 en validacion, 100/100 en gold, 346/346 en reservados) y en 172/200 de un lote real de B2W.
- Capacidad de seguir un contrato de formato estricto, lo que permite integrarlo en pipelines que consumen JSON directamente.
- No dispone de tool calling ni function calling documentados.
- No dispone de modo de razonamiento extendido (thinking mode) documentado.
- No soporta vision ni audio.
- Capacidad multilingue limitada al portugues segun la metadata del modelo.

## Casos de uso

- Analisis de resenas de plataformas de reparto de comida: el adaptador convierte texto libre en pares aspecto-polaridad sobre la taxonomia de seis aspectos, lo que permite agregar quejas por `tempo_entrega` o `temperatura` en dashboards operativos. Es adecuado por su contrato JSON fijo, aunque requiere validacion previa en el dominio concreto.
- Prototipado rapido de pipelines ABSA: al ser un adaptador LoRA sobre un modelo de 1.500 millones de parametros, se puede desplegar en hardware modesto y sirve para validar el diseno de la taxonomia y del esquema de salida antes de invertir en un modelo mayor.
- Investigacion sobre QLoRA y evaluacion de robustez: el repositorio publica semillas, manifiestos de dataset, splittings y resultados de auditoria, lo que lo convierte en un caso de estudio reproducible sobre la brecha entre datos sinteticos y texto real.
- Clasificacion auxiliar en triaje de tickets de soporte: aplicado a mensajes de clientes sobre pedidos, puede etiquetar automaticamente los aspectos afectados para enrutar el caso al equipo correspondiente, siempre con una capa de validacion de esquema.
- Baseline para comparacion de metodos: sus resultados frente a reglas por palabras clave, TF-IDF y Qwen few-shot permiten usarlo como referencia en experimentos de extraccion de aspectos en portugues.
- Etiquetado asistido en anotacion humana: el modelo puede preanotar resenas para que un revisor humano corrija, reduciendo el coste inicial, dado que el autor documenta explicitamente que el adaptador tiende a anadir pares de mas en texto real.
- Educacion y divulgacion: util como ejemplo didactico de entrenamiento QLoRA completo en una GPU consumer con presupuesto de menos de una hora.

## Benchmarks y rendimiento

Cada celda muestra aciertos exactos sobre el total y el macro-F1 de los pares con soporte. El acierto exacto exige que todos los pares coincidan con la referencia.

| Conjunto | QLoRA (checkpoint 253) | Qwen few-shot | Reglas | TF-IDF |
|---|---:|---:|---:|---:|
| Gold sintetico con anotacion humana | 85/100 · 0,9819 | 5/100 · 0,5162 | 10/100 · 0,4156 | 60/100 · 0,8688 |
| Plantillas reservadas | 340/346 · 0,9948 | 11/346 · 0,5524 | 26/346 · 0,3198 | 101/346 · 0,7240 |
| Solo familias ineditas | 36/36 · 1,0000 | 7/36 · 0,4719 | 16/36 · 0,3333 | 22/36 · 0,3980 |
| B2W con referencia humana | 9/30 · 0,6758 | 0/30 · 0,3996 | 23/30 · 0,4100 | 18/30 · 0,2171 |

En el lote real de 200 textos de B2W, la validez estricta fue de 172/200 (86%) y la validez sintactica de 199/200 (99,5%). De las 28 salidas invalidas por contrato, 27 incluyeron claves fuera de la taxonomia y una tuvo error de sintaxis. En 87 de 200 textos (43,5%) el adaptador atribuyo `sabor` o `temperatura`, aspectos fuera del recorte de e-commerce. Sobre los 30 textos anotados por una persona, el QLoRA recupero 9 pares, anadio 20 y omitio 3; Qwen few-shot recupero 12, anadio 95 y omitio 0; las reglas recuperaron 6, anadieron 2 y omitieron 6; TF-IDF recupero 5, anadio 8 y omitio 7. El macro-F1 de 0,9819 corresponde al gold sintetico y no es comparable directamente con el de B2W, que cubre cuatro aspectos y cinco pares con soporte.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se sirve junto al modelo base de 1.500 millones de parametros. En cuantizacion NF4 el conjunto cabe holgadamente en GPUs de 8 GB; en FP16 requiere aproximadamente 3 GB solo para pesos mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con 8 GB o mas para cuantizacion de 4 bits (RTX 3060, RTX 4060, RTX 4070). Para FP16, una RTX 4090 o una A100/H100 sobran; una T4 fue suficiente para el entrenamiento completo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas usando NF4.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con Transformers y PEFT; es compatible con vLLM y TGI si se fusionan los pesos del adaptador con la base. Para entornos ligeros, llama.cpp u Ollama requieren convertir el modelo fusionado a GGUF, paso no documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento completo (3 epocas, 759 pasos) tardo 41 minutos y 18 segundos en una Tesla T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PartnerCopilot ABSA QLoRA v1 | 1,5B (base) + adaptador | no disponible | Adaptador LoRA para ABSA en portugues | Apache 2.0 | Hugging Face, 95 descargas |
| Qwen2.5-1.5B-Instruct (base, few-shot) | 1,5B | no disponible | Modelo generalista usado como baseline few-shot | Apache 2.0 | Hugging Face |
| Clasificador de reglas por palabras clave | no aplica | no aplica | Baseline determinista por lexico | no aplica | Implementacion propia |
| Clasificador TF-IDF | no aplica | no aplica | Baseline estadistico clasico | no aplica | Implementacion propia |

La comparativa relevante no es frente a otros modelos generativos del mismo tamano, sino frente a los baselines clasicos evaluados por el propio autor. En texto real de B2W, el clasificador de reglas supera al adaptador en acierto exacto (23/30 frente a 9/30), lo que indica que en dominios fuera del sintetico un enfoque lexico sencillo puede ser mas fiable. No se dispone de comparacion con otros adaptadores ABSA publicados para portugues en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente fuera de alcance el uso en produccion sin validacion en el dominio de destino.
- El adaptador sigue la convencion de etiquetas del generador sintetico en 13 de los 100 textos del gold en los que esa convencion diverge de la guia de anotacion humana.
- El gold sintetico comparte el 70,4% de las ocurrencias de frases con el conjunto de entrenamiento, lo que infla las metricas sinteticas.
- En texto real de B2W el modelo anade pares en exceso: recupero 9, anadio 20 y omitio 3 sobre 30 textos anotados, con tendencia a atribuir aspectos fuera del recorte de e-commerce (43,5% de los textos).
- Riesgo de confusion semantica documentado: en dos resenas confundio demora en la respuesta de atencion al cliente con retraso en la entrega; en `rev_002800` clasifico como sabor negativo un gusto distinto del habitual cuya polaridad quedo abierta en la guia humana.
- El desempeno en resenas reales de restaurantes sigue sin medirse.
- El entrenamiento se realizo integramente con datos sinteticos y sin datos de iFood, por lo que la distribucion de vocabulario y plantillas puede no cubrir la variabilidad del lenguaje real.
- Las reglas y partes del pipeline se escribieron con asistencia de IA; el autor reviso los resultados, pero el acceso previo a los textos durante su redaccion no esta documentado.
- Licencia Apache 2.0 en el adaptador y en el modelo base, lo que permite uso comercial, pero la licencia no cubre los datos B2W, que no se redistribuyen.
- El repositorio ocupa 0,0 GB y registra 95 descargas y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria practicamente nula.
- Idioma limitado al portugues; no hay evidencia de comportamiento correcto en castellano u otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jnordemann/partnercopilot-absa-qlora-v1
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia oficial de la base (revision fijada): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/989aa7980e4cf806f80c7fef2b1adb7bc71aa306/LICENSE
- Revision original de los pesos del adaptador: https://huggingface.co/jnordemann/partnercopilot-absa-qlora-v1/tree/742d1dcb93d71aee84fda6a84f5ca23dd8c281d6
- Relatorio externo de evaluacion: https://github.com/JoaoNordemann/partner-copilot/blob/main/docs/absa-external-evaluation.md
- Generador de datos sinteticos: https://github.com/JoaoNordemann/partner-copilot/blob/main/scripts/generate_synthetic_data.py
- Manifiesto del dataset y semillas: https://github.com/JoaoNordemann/partner-copilot/blob/main/data/absa/dataset-v1.json
- Division de los datos: https://github.com/JoaoNordemann/partner-copilot/blob/main/docs/absa-splits.md
- Relatorio y configuracion del entrenamiento: https://github.com/JoaoNordemann/partner-copilot/blob/main/reports/absa-qlora-train-v1/README.md
- Resultados sinteticos y auditoria: https://github.com/JoaoNordemann/partner-copilot/blob/main/reports/absa-eval-checkpoint-253-v1/README.md
