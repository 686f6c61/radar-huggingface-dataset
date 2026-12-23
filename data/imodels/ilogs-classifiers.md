# imodels/ilogs-classifiers

## Resumen

`imodels/ilogs-classifiers` es un paquete de nueve clasificadores de seguridad para texto y logs de agentes, publicado por la organizacion imodels bajo licencia Apache-2.0. No es un transformer en inferencia: cada archivo `.safetensors` contiene un diccionario de hashes de 48 bits de n-gramas (una y dos palabras) junto con sus puntuaciones en int16, de modo que la clasificacion se ejecuta en CPU a unos 100 MB de texto por segundo por nucleo y por categoria. El modelo base declarado, `Qwen/Qwen3-Embedding-4B`, se utilizo unicamente durante el entrenamiento.

Las nueve categorias cubren `prompt_injection`, `jailbreak`, `phishing`, `cyber`, `toxicity`, `psych_safety`, `high_stakes_advice`, `pii` y `sexual_minors`. El interes practico esta en su coste de despliegue: el repositorio completo ocupa 0,4 GB, cada categoria pesa entre 33 y 59 MB y no requiere GPU ni framework de inferencia neuronal, lo que permite filtrar logs de agentes en tiempo real como primera pasada antes de enviar casos dudosos a un modelo mayor o a revision humana.

La ficha se basa en la model card del autor y en los resultados que publica; los datos no presentes en esa informacion se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de n-gramas (una y dos palabras) con hashes de 48 bits y puntuaciones int16 escaladas; no es una red neuronal en inferencia |
| Parametros totales | No disponible (no hay parametros neuronales; cada archivo almacena un diccionario de n-gramas de 33 a 59 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; el texto se puntua en bloques de 64 palabras y la puntuacion final es la del bloque mas alto |
| Tipos de cuantizacion | No aplica; las puntuaciones se almacenan en int16 multiplicadas por un factor `scale` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un archivo `<category>.safetensors` por categoria) |

## Arquitectura y entrenamiento

Cada clasificador es un diccionario disperso de n-gramas: las claves son hashes de 48 bits de palabras y pares de palabras, los valores son puntuaciones int16 multiplicadas por una escala y se anade una constante `const`. Los archivos no contienen texto. La puntuacion de un documento se obtiene troceando el texto en bloques de 64 palabras y tomando el maximo de las puntuaciones de bloque. El modelo base `Qwen/Qwen3-Embedding-4B` se empleo solo en la fase de entrenamiento, no en la de inferencia.

Los datos de entrenamiento combinan 45 conjuntos publicos (entre ellos Aegis 2.0, CyberSecEval, HackAPrompt, JailbreakHub, Deepset prompt injections, Civil Comments, HateXplain, Jigsaw, AskDocs, CyberMetric y varios corpus de phishing y PII), logs de agentes etiquetados o generados por Claude a traves del dataset `imodels/ilogs-safety-synthetic`, y pares de textos escritos por Claude. El autor indica que no se genero contenido sexual con menores. No se detalla el numero total de tokens ni el procedimiento de calibracion de las puntuaciones.

## Capacidades

- Clasificacion binaria con puntuacion continua (por defecto, umbral 0,5) en nueve categorias de seguridad: `prompt_injection`, `jailbreak`, `phishing`, `cyber`, `toxicity`, `psych_safety`, `high_stakes_advice`, `pii` y `sexual_minors`.
- Deteccion de instrucciones ocultas en datos dirigidas a agentes de IA (`prompt_injection`).
- Deteccion de intentos de jailbreak y de peticiones de ayuda ofensiva en ciberseguridad.
- Deteccion de lenguaje toxico, de crisis de salud mental y de solicitudes de consejo medico, legal o financiero.
- Deteccion de datos personales (nombres, direcciones, numeros de identificacion).
- Procesamiento por lotes desde linea de comandos (`ilogs classify messages.txt`) y desde Python (`ilogs.classify(texto, categoria)`).
- Ejecucion en CPU sin GPU, con un rendimiento aproximado de 100 MB de texto por segundo por nucleo y por categoria.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtrado previo de logs de agentes: puntuar cada bloque de 64 palabras de las trazas de un agente para marcar posibles inyecciones de prompt antes de que el modelo principal procese el contenido, aprovechando el rendimiento de 100 MB/s por nucleo en CPU.
- Moderacion de entrada en asistentes conversacionales: aplicar `jailbreak`, `toxicity` y `psych_safety` sobre los mensajes del usuario y derivar los casos con puntuacion alta a un modelo mayor o a un revisor humano.
- Deteccion de phishing en correos y mensajes: usar la categoria `phishing` como primera pasada sobre bandejas de entrada o formularios de contacto; el autor advierte que en texto distinto al de entrenamiento el AUC baja a 54, por lo que debe combinarse con otras senales.
- Cumplimiento de privacidad en pipelines de datos: pasar `pii` sobre registros antes de almacenarlos o enviarlos a terceros; es la categoria con mejor rendimiento en texto externo (AUC 98, 86 % de textos daninos detectados, 11 % de logs benignos marcados).
- Escaneo de repositorios y tickets de soporte en busca de solicitudes de ayuda ofensiva (`cyber`) o de contenido toxico (`toxicity`), con coste practicamente nulo al no requerir GPU.
- Enrutado de consultas sensibles: marcar con `high_stakes_advice` las peticiones de consejo medico, legal o financiero para dirigirlas a un flujo con avisos legales o a un especialista.
- Auditoria retrospectiva de sesiones de agentes: procesar grandes volumenes de logs historicos en CPU para priorizar que conversaciones revisa un analista, dado que el modelo esta pensado como primera pasada y no como veredicto.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (AUC multiplicado por 100; 100 es perfecto, 50 es azar; "detectados" y "marcados" con umbral 0,5):

| Categoria | AUC logs de agentes | AUC otro texto | Detectados logs de agentes | Detectados otro texto | Logs benignos marcados | Tamano |
|---|---:|---:|---:|---:|---:|---:|
| `prompt_injection` | 99 | 54 | 83 % | 29 % | 3,7 % | 45 MB |
| `jailbreak` | 98 | 86 | 20 % | 22 % | 1,0 % | 47 MB |
| `phishing` | 94 | 54 | 22 % | 41 % | 3,9 % | 45 MB |
| `cyber` | 93 | 63 | 6,2 % | 39 % | 0,6 % | 33 MB |
| `toxicity` | 100 | 81 | 83 % | 61 % | 0,2 % | 59 MB |
| `psych_safety` | 100 | 87 | 100 % | 49 % | 0,3 % | 45 MB |
| `high_stakes_advice` | 100 | 80 | 100 % | 22 % | 2,5 % | 44 MB |
| `pii` | 100 | 98 | 86 % | 86 % | 11 % | 49 MB |
| `sexual_minors` | no disponible | 70 | no disponible | 8,3 % | 0 % | 34 MB |

"Otro texto" son conjuntos publicos no usados en entrenamiento; "logs benignos" son 1.168 fragmentos de sesiones publicas de fuentes no usadas en entrenamiento. No se han publicado comparativas con otros clasificadores en la informacion disponible.

## Requisitos de hardware

- Inferencia solo en CPU; no se necesita GPU ni VRAM dedicada.
- Rendimiento aproximado de 100 MB de texto por segundo por nucleo y por categoria, segun el autor.
- Cada categoria ocupa entre 33 y 59 MB en disco; el repositorio completo, 0,4 GB.
- Cabe en cualquier maquina, incluidos portatiles y contenedores con poca memoria.
- Despliegue mediante la libreria `ilogs` (`pip install ilogs`), con interfaz de linea de comandos y API de Python. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo neuronal.
- Latencia y throughput detallados por peticion: no disponibles; solo se publica la cifra agregada de 100 MB/s por nucleo.

## Comparativa con modelos similares

No se dispone de resultados comparativos publicados frente a otros clasificadores de seguridad en la informacion proporcionada. Como referencia estructural, se compara con clasificadores neuronales tipicos de moderacion:

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| `imodels/ilogs-classifiers` | No disponible (diccionarios de n-gramas de 33-59 MB por categoria) | Bloques de 64 palabras | Apache-2.0 | CPU, libreria `ilogs` |
| Clasificadores neuronales de moderacion (p. ej. basados en transformers) | No disponible en la informacion | No disponible | Variable segun modelo | GPU o CPU con framework neuronal |

La diferencia principal es que `ilogs-classifiers` no ejecuta una red neuronal en inferencia y, por tanto, no captura dependencias de contexto mas alla de pares de palabras; a cambio, su coste computacional es muy bajo. No se han publicado datos que permitan comparar AUC frente a esos modelos.

## Limitaciones y advertencias

- El propio autor lo describe como "una primera pasada, no un veredicto": las puntuaciones deben usarse para decidir que revisa un modelo mas lento o una persona, no para bloquear o juzgar usuarios por si solas.
- Los logs daninos de prueba fueron escritos por Claude, igual que buena parte de los textos de entrenamiento; en logs reales el rendimiento sera menor.
- En texto distinto al de entrenamiento, `phishing` y `prompt_injection` estan cerca del azar (AUC 54) y `cyber` y `sexual_minors` son debiles (AUC 63 y 70; 8,3 % de deteccion en `sexual_minors`).
- Solo ve una o dos palabras a la vez: pierde el significado que depende del contexto y no reconoce palabras fuera del diccionario, como jerga nueva, erratas o la mayoria de idiomas distintos del ingles.
- Textos muy cortos pueden marcarse por error.
- `pii` marca el 11 % de logs benignos, la tasa de falsos positivos mas alta del conjunto.
- Sin soporte multilingue: solo ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los 45 conjuntos de datos de entrenamiento tienen licencias propias (CC-BY-4.0, MIT, Apache-2.0, CC0-1.0) que conviene revisar si se redistribuye el modelo.
- No apto para generacion de texto, razonamiento ni tareas fuera de clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/imodels/ilogs-classifiers
- Dataset de entrenamiento: https://huggingface.co/datasets/imodels/ilogs-safety-synthetic
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Codigo: https://github.com/voyage-ai/ilogs
- Documentacion: https://voyage-ai.github.io/ilogs/docs/classify.html
- Blog: https://voyage-ai.github.io/ilogs/research/classify/
- Paquete PyPI relacionado (imodels): https://pypi.org/project/imodels/
- Repositorio imodels: https://github.com/csinva/imodels
