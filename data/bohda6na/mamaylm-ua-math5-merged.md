# bohda6na/mamaylm-ua-math5-merged

## Resumen

MamayLM-ua-math5-merged es un ajuste fino por instrucciones (SFT con LoRA fusionado) del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario bohda6na en el marco de un proyecto academico (HW4, UCU Artificial Intelligence 2026) para la competicion de Kaggle «Ukrainian School Math with Small LLMs». Su objetivo concreto es mejorar la resolucion de problemas de matematicas de quinto curso de primaria en ucraniano: aritmetica, fracciones decimales y ordinarias, MCD/mcm, redondeo, ecuaciones, conversiones de unidades, porcentajes, medias y problemas de enunciado.

El modelo parte de la arquitectura Gemma 3 de 4.000 millones de parametros (4.300.079.472 en total segun los pesos safetensors) y se entrena mediante QLoRA con cuantizacion 4-bit NF4 de la base, rango 16 y alpha 32, sobre un conjunto de 2.132 ejemplos de solucion generados por autodestilacion de la propia modelo base y filtrados por verificacion programatica. El resultado es un artefacto de 8,6 GB en formato safetensors, con licencia Gemma y uso previsto exclusivamente en ucraniano.

Es relevante ahora porque ejemplifica una tendencia practica: adaptar modelos abiertos de 4B a dominios muy acotados (matematicas escolares) con recursos minimos (una sola GPU T4), usando datos sinteticos verificados en lugar de anotacion humana. No obstante, se trata de un modelo de investigacion con descargas y likes nulos en el momento de la consulta y con la metrica principal de validacion aun marcada como pendiente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste LoRA fusionado |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Gemma 3 4B; no declarada en la model card) |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 (QLoRA); pesos publicados en safetensors; otras cuantizaciones no disponibles |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (pesos fusionados); variante adapter en PEFT |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base: un transformer decoder-only de la familia Gemma 3 con 4.300 millones de parametros. El ajuste se realizo con QLoRA sobre la base cuantizada en 4-bit NF4, con adaptadores LoRA de rango 16, alpha 32 y dropout 0,05 aplicados a todas las capas lineales de la parte linguistica. Se entrenaron 2 epocas con learning rate 0,0002, batch efectivo de 16, longitud maxima de 640 tokens, calculo en fp16 y perdida solo sobre la respuesta, en una unica GPU T4 con semilla 42.

Los datos proceden exclusivamente de la particion train_pool de train.csv de la competicion (1.126 problemas); validacion (400) y test no se usaron. Las soluciones las genero la propia modelo base mediante autodestilacion: 4 muestras con cadena de pensamiento a temperatura 0,8 por problema y, para los problemas sin ninguna solucion correcta, 8 muestras con few-shot a temperatura 0,9. Se aplicaron filtros estrictos: la respuesta final debia coincidir con la respuesta dorada de train.csv, todas las igualdades simples a∘b=c del texto se verificaron por codigo, se deduplico y se limito a 2 soluciones por problema (3 en los dificiles). El conjunto final es de 2.132 ejemplos sobre 1.099 problemas, sin uso de modelos cerrados, copias externas de datos ni problemas sinteticos.

## Capacidades

- Generacion de texto y razonamiento matematico en ucraniano con formato de cadena de pensamiento y respuesta final del tipo «Відповідь: <numero>».
- Resolucion de aritmetica basica, fracciones decimales y ordinarias, MCD y mcm, redondeo, ecuaciones sencillas, conversiones de unidades, porcentajes, medias y problemas de enunciado de nivel de quinto curso.
- Seguimiento de instrucciones conversacionales heredado del modelo base IT (MamayLM-Gemma-3-4B-IT).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo produce cadenas de pensamiento, pero no se documenta integracion agentica.
- Capacidades multilingues: limitadas al ucraniano segun la model card; el resto de idiomas del base no se declara.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponibles.

## Casos de uso

- Correccion automatizada de deberes de matematicas de primaria: el modelo recibe el enunciado en ucraniano y devuelve el desarrollo y la respuesta numerica con el formato «Відповідь: <numero>», lo que permite parsear y comparar con la solucion esperada en una plataforma educativa.
- Generacion de explicaciones paso a paso para tutoria escolar: al estar entrenado con cadenas de pensamiento verificadas, puede producir desarrollos intermedios utiles para mostrar al alumno como se llega al resultado.
- Banco de problemas resueltos para docentes: dado un enunciado de nivel de quinto curso, genera una solucion candidata que el profesor puede revisar y reutilizar en materiales didacticos.
- Evaluacion comparativa de modelos pequenos en ucraniano: sirve como referencia de ajuste fino de 4B con QLoRA para experimentos academicos sobre matematicas escolares, replicando el pipeline de autodestilacion descrito.
- Prototipado de asistentes educativos en ucraniano: integrable via transformers o vLLM con los pesos fusionados, adecuado para demos de bajo coste en una unica GPU.
- Filtrado y clasificacion de respuestas en pipelines de datos: puede usarse para generar soluciones candidatas que luego se validen por codigo, tal como se hizo en la construccion del propio dataset.
- Investigacion sobre autodestilacion y verificacion programatica: el modelo documenta un flujo completo (muestreo multiple, filtro por igualdades, deduplicacion) reproducible con recursos modestos.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son de validacion interna (400 problemas de train.csv con particion fija):

| Configuracion | Accuracy |
|---|---|
| Base MamayLM, cot (greedy) | 0,830 |
| Base MamayLM, fewcot | 0,918 |
| Esta modelo, cot (greedy) | pendiente (marcado como TODO en la model card) |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible, ni la comparacion directa del modelo ajustado frente a su base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 8,6 GB solo para pesos, mas cache KV y overhead; aproximadamente 10-12 GB en total para contextos moderados (estimacion a partir del tamano del repo, no confirmada por el autor).
- En cuantizacion 4-bit (GGUF/AWQ, no publicadas): estimacion de 3-4 GB de pesos, aunque el autor no distribuye estos formatos.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3090/4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas en fp16; en 8 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: transformers y vLLM segun la model card (pesos fusionados); PEFT para cargar el adaptador sobre la base; llama.cpp/Ollama no estan documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bohda6na/mamaylm-ua-math5-merged | 4,3B | no disponible | Matematicas escolares en ucraniano (LoRA fusionado) | Gemma Terms of Use | Hugging Face, 0 descargas |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | Modelo base instructivo en bulgaro/ucraniano | Gemma Terms of Use | Hugging Face (modelo base) |
| Gemma 3 4B IT | 4B | no disponible | Instructivo general multilingue | Gemma Terms of Use | Hugging Face (Google) |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la unica comparacion publicada es la de la propia base consigo misma en la tabla de validacion.

## Limitaciones y advertencias

- Ambito restringido a matematicas de nivel de quinto curso; no es un modelo de proposito general ni un resolutor matematico avanzado.
- El autor advierte de posibles errores aritmeticos con numeros de varias cifras y recomienda verificar las respuestas.
- La metrica principal del modelo ajustado figura como pendiente (TODO) en la model card, por lo que no hay evidencia publicada de mejora frente a la base.
- Entrenado exclusivamente con datos de autodestilacion de la propia base filtrados por coincidencia con la respuesta dorada; puede heredar sesgos y errores del modelo original y sobreajustar al formato de la competicion.
- Idioma limitado al ucraniano; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en enunciados ambiguos o fuera de distribucion; el filtro por igualdades no garantiza correccion logica completa.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a las condiciones de Google para la familia Gemma; debe revisarse antes de un despliegue en produccion.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte documentado.
- No se publican formatos cuantizados (GGUF, AWQ) ni plantilla de prompt formalizada mas alla de la indicacion de usar CoT en ucraniano con «Відповідь: <numero>».

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bohda6na/mamaylm-ua-math5-merged
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Competicion de referencia (Kaggle «Ukrainian School Math with Small LLMs»): no disponible como enlace directo en la informacion proporcionada.
