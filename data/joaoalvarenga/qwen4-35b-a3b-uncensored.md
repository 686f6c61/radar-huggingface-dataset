# joaoalvarenga/qwen4-35b-a3b-uncensored

## Resumen

El modelo `joaoalvarenga/qwen4-35b-a3b-uncensored` es un ajuste fino (finetune) de tipo "uncensored" derivado del modelo base `Qwen/Qwen4-35B-A3B`, publicado en Hugging Face por el usuario joaoalvarenga. Se distribuye bajo licencia MIT y en formato safetensors, con un repositorio de aproximadamente 111,9 GB. La model card publicada por el autor es prácticamente vacía: solo contiene las claves de licencia y modelo base, sin descripción, sin datos de entrenamiento y sin benchmarks.

Por el identificador y las etiquetas (`qwen4_moe`, `base_model:Qwen/Qwen4-35B-A3B`) se deduce que el modelo base emplea una arquitectura de mezcla de expertos (MoE), con una nomenclatura que sugiere un total de parámetros y un número de parámetros activos, aunque el propio repositorio advierte que el recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM. En el momento de redactar esta ficha el modelo registra 0 descargas y 0 likes, lo que indica que es una publicación reciente y sin validación comunitaria.

La relevancia de esta ficha es limitada pero informativa: se trata de un ejemplo de finetune comunitario sobre un modelo MoE grande, orientado a eliminar restricciones de alineación, y sirve para ilustrar los riesgos y las comprobaciones que un desarrollador debe hacer antes de adoptar un modelo de este tipo en producción. No hay información pública que permita avalar su calidad, su comportamiento real ni su seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun etiqueta `qwen4_moe`; detalles no disponibles |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna. La etiqueta `qwen4_moe` y el identificador `qwen4-35b-a3b` apuntan a un transformer con capas de mezcla de expertos, con un total de parametros y un subconjunto activo por token, pero no se especifican el numero de expertos, el mecanismo de enrutamiento, la dimension oculta ni el numero de capas. Tampoco se indica si el modelo base usa atencion lineal, decodificacion especulativa u otras innovaciones.

Respecto al entrenamiento, la model card no documenta el dataset, el numero de tokens, la composicion de los datos ni si hubo fases de RLHF o DPO. El unico dato verificable es que se trata de un finetune del modelo `Qwen/Qwen4-35B-A3B`, presumiblemente orientado a reducir el rechazo de peticiones y las restricciones de alineacion, a juzgar por el sufijo "uncensored". No hay informacion sobre el metodo de ajuste (SFT, LoRA fusionado, DPO, etc.) ni sobre los hiperparametros empleados.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base, no verificadas de forma independiente en este finetune.
- Codigo y matematicas: presumiblemente soportadas por el modelo base, sin datos publicados que lo confirmen para este ajuste.
- Tool calling / function calling: no documentado; no se puede confirmar.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Modo thinking o etiquetas think: no documentado en la informacion disponible.
- Vision o audio: no documentado.
- Comportamiento "uncensored": el autor no describe el alcance de la desalineacion ni que categorias de contenido se han liberado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo puede emplearse como objeto de estudio para analizar como un finetune "uncensored" modifica el comportamiento de rechazo respecto al modelo base, comparando respuestas ante prompts sensibles en un entorno controlado.
- Evaluacion comparativa de finetunes comunitarios: util para medir la degradacion o el cambio de capacidades (razonamiento, codigo) entre el base y el ajuste, siempre que se disponga de un banco de pruebas propio.
- Generacion creativa sin filtros editoriales: en entornos de escritura de ficcion o guiones donde el equipo asume la revision humana posterior, el modelo podria producir borradores menos restrictivos, aunque sin garantias de calidad.
- Pruebas de robustez de sistemas de moderacion: alimentar un clasificador o filtro de contenido con las salidas de este modelo permite calibrar detectores de texto toxico o no seguro.
- Experimentacion local con arquitecturas MoE: si el usuario dispone de hardware suficiente, sirve para probar tecnicas de cuantizacion y despliegue sobre un MoE grande, aunque el repo no incluye pesos GGUF.
- Docencia y divulgacion: como ejemplo practico de los riesgos de adoptar modelos sin model card, sin benchmarks y con licencia permisiva sobre pesos derivados de un base de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 111,9 GB en safetensors, pero el aviso del propio repo indica que no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros; ademas, el tamano del repo puede incluir pesos en precision alta y no refleja directamente la VRAM necesaria en inferencia.
- GPU recomendadas: no disponible. Por el orden de magnitud del repositorio, un despliegue en precision completa requeriria probablemente varias GPU de datacenter (A100/H100 de 80 GB) o un nodo multi-GPU, pero esto es una estimacion orientativa y no un dato confirmado.
- Compatibilidad con GPU de consumo: no confirmada. Sin pesos cuantizados publicados (GGUF, AWQ, GPTQ), no se puede garantizar su ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: al no haber pesos GGUF ni cuantizaciones, llama.cpp u Ollama no son viables sin conversion previa. vLLM o TGI podrian usarse si el modelo base es compatible con dichos motores, pero no esta documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| joaoalvarenga/qwen4-35b-a3b-uncensored | no disponible (repo 111,9 GB) | no disponible | MIT | Hugging Face, 0 descargas | Finetune sin model card ni benchmarks |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible en esta ficha | Hugging Face | Modelo de referencia del que deriva el ajuste |
| Alternativas "uncensored" de la familia Qwen | no disponible | no disponible | variable | Hugging Face | No se dispone de datos verificados para comparar |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay descripcion del entrenamiento, del dataset ni de los objetivos del ajuste, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo elevado de alucinacion y de comportamiento impredecible: al ser un finetune "uncensored" sin evaluacion publicada, no hay garantias sobre la fidelidad de sus respuestas.
- Sesgos desconocidos: no se documenta la composicion del dataset de ajuste, por lo que no se pueden identificar sesgos de genero, raza, idioma o ideologia.
- Idiomas no documentados: no se puede confirmar el soporte multilingue ni la calidad en castellano.
- Licencia MIT sobre pesos derivados: aunque la licencia del repositorio es MIT, el modelo base puede tener condiciones adicionales; conviene verificar la licencia de `Qwen/Qwen4-35B-A3B` antes de un uso comercial.
- Contenido no seguro: el sufijo "uncensored" implica que el modelo puede generar contenido que otros modelos rechazarian; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Sin cuantizaciones publicadas: dificulta el despliegue en hardware de consumo y obliga a convertir los pesos manualmente.
- Sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay retroalimentacion de terceros.
- Recuento de parametros no verificado: el propio repositorio advierte que no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joaoalvarenga/qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
