# mbur/agent02dh-armt-short-repair

## Resumen

Agent02dh ARMT short-context repair es un checkpoint de entrenamiento en PyTorch nativo publicado por el usuario mbur bajo el identificador `mbur/agent02dh-armt-short-repair`. No se trata de un modelo listo para inferencia directa, sino de un estado intermedio de entrenamiento (el archivo `final.pt`) de un modelo de lenguaje enmascarado (masked-language-modeling) orientado a genomica, guardado tras 2.094 actualizaciones y 10.000 millones de posiciones de entrada. El checkpoint contiene el backbone MLM, los parametros de memoria asociativa encadenada, los estados de los optimizadores Muon y AdamW, los nombres de parametros del optimizador, los estados RNG por rango y los contadores de entrenamiento.

El modelo emplea posiciones rotatorias locales por segmento en segmentos de 32.768 tokens, con 32 tokens de memoria aprendidos y una memoria de anchura 1.024 en los bloques 8 a 10. Se trata del checkpoint previo a cualquier ajuste fino de clasificacion de especies, por lo que su proposito declarado es servir como punto de partida para reentrenamiento o fine-tuning, no como modelo de produccion.

La relevancia de esta ficha es limitada: el repositorio no ofrece model card convencional, no declara licencia, idiomas ni pipeline, y depende de un repositorio de estudio privado en GitHub para poder cargarse. Es un artefacto de investigacion reproducible mas que un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con masked-language-modeling, memoria asociativa encadenada (ARMT) y posiciones rotatorias locales por segmento |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens por segmento |
| Tipos de cuantizacion | no disponible (solo se distribuye checkpoint PyTorch nativo) |
| Idiomas soportados | no disponible (dominio genomico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch nativo (`final.pt`), con `tokenizer.json` y configuraciones JSON |
| Tamano del repositorio | 4,7 GB |
| Tokens de memoria | 32 tokens de memoria aprendidos |
| Anchura de memoria | 1.024 en bloques 8 a 10 |
| Actualizaciones de entrenamiento | 2.094 |
| Posiciones de entrada vistas | 10.000 millones |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de modelado de lenguaje enmascarado con un mecanismo de memoria asociativa encadenada (chained associative memory) cuyos parametros se guardan junto al backbone. Las posiciones rotatorias son locales a cada segmento de 32.768 tokens, lo que implica que la atencion relativa se define dentro del segmento y no de forma global. El modelo incorpora 32 tokens de memoria aprendidos y una memoria de anchura 1.024 en los bloques 8, 9 y 10, segun la configuracion `agent02dh_armt_1024_segment_local_chained.json`.

El entrenamiento se realizo sobre datos MDS (Mosaic Data Shard) del estudio gencoder-scaling-study, con un esquema de reparacion de contexto corto ya completado, y utilizo los optimizadores Muon y AdamW, cuyos estados se conservan en el checkpoint. No se especifica en la informacion disponible el numero total de parametros, la composicion exacta del dataset ni si hubo RLHF o DPO; al tratarse de un modelo MLM genomico, es previsible que no se haya aplicado alineamiento por preferencias, pero esto no se confirma en la model card. La innovacion tecnica destacable es la memoria asociativa encadenada con tokens de memoria aprendidos integrada en un transformer MLM de contexto largo por segmentos.

## Capacidades

- Modelado de lenguaje enmascarado (MLM) sobre secuencias genomicas, no generacion de texto abierta.
- Procesamiento de contexto largo mediante segmentos de 32.768 tokens con posiciones rotatorias locales.
- Memoria asociativa encadenada con 32 tokens de memoria aprendidos y anchura 1.024 en bloques 8 a 10.
- Punto de partida para fine-tuning supervisado, en particular clasificacion de especies (el checkpoint es previo a ese ajuste).
- Reanudacion de entrenamiento con estados de optimizador Muon y AdamW conservados.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; el dominio declarado es genomico.

## Casos de uso

- Fine-tuning para clasificacion taxonomica de especies: el checkpoint esta disenado explicitamente como base previa al ajuste de clasificacion de especies, de modo que se anadiria una cabeza de clasificacion sobre el backbone MLM y se entrenaria con etiquetas taxonomicas.
- Investigacion en modelos de contexto largo genomico: los segmentos de 32.768 tokens permiten estudiar dependencias de largo alcance en secuencias de ADN, util para analisis de regiones regulatorias o variantes estructurales.
- Reproduccion de experimentos de escalado: al conservar estados de optimizador, RNG por rango y contadores, permite reproducir o continuar el estudio gencoder-scaling-study con las mismas condiciones.
- Estudio de mecanismos de memoria asociativa: los tokens de memoria y la memoria de anchura 1.024 en bloques concretos permiten analizar como el modelo almacena y recupera informacion en tareas MLM.
- Preentrenamiento continuado con datos genomicos propios: el checkpoint admite reanudar entrenamiento con un nuevo optimizador y schedule, segun indica la model card.
- Evaluacion comparativa de arquitecturas ARMT frente a transformers MLM estandar en tareas de genomica, usando el mismo protocolo de evaluacion del estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un informe de reparacion en el repositorio privado del estudio (`results/agent02dh-armt/short-repair/REPORT.md`), pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que no se declara el numero de parametros. El checkpoint completo ocupa 4,7 GB e incluye estados de optimizador, por lo que el peso del modelo es inferior a esa cifra pero no se puede calcular con precision.
- GPU recomendadas: no disponibles. El entrenamiento original uso un entorno CUDA y el codigo de carga invoca `kernel_backend` a partir del recibo de entrenamiento, lo que sugiere dependencia de kernels CUDA especificos.
- Compatibilidad con GPU de consumo: no confirmada; la necesidad de kernels CUDA personalizados y de un workspace escribible separado para caches de kernel complica el despliegue en GPU de consumo.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI. La unica via documentada es cargar el modelo con `contextstudy.armt_dh.load_model` desde el codigo fuente del estudio y el paquete Agent02 r0110 verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (MLM genomico con memoria asociativa y contexto de 32.768 tokens) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No es un modelo listo para inferencia: es un checkpoint de entrenamiento que requiere el codigo del estudio, el paquete Agent02 r0110 verificado y acceso a un repositorio privado de GitHub.
- La licencia no esta declarada, lo que impide determinar si se permite uso comercial; debe tratarse como no apto para produccion hasta aclararlo con el autor.
- El checkpoint es previo al fine-tuning de clasificacion de especies, por lo que no esta especializado en ninguna tarea downstream concreta.
- No se documentan sesgos, pero al ser un modelo genomico entrenado sobre un dataset no descrito, el riesgo de sesgo de representacion taxonomica o geografica es plausible y no evaluado.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero si de predicciones genomicas no calibradas fuera de la distribucion de entrenamiento.
- Dependencia de revisiones fijas de codigo (`128848f` del estudio y `7bd04e3` de recurrent-armt) y de comprobaciones SHA256, lo que hace fragil la reproducibilidad si esos repositorios cambian o se eliminan.
- El acceso al repositorio del estudio es privado y requiere una cuenta de GitHub con permisos, lo que limita la verificacion independiente.
- El modelo usa posiciones rotatorias locales por segmento, de modo que no hay atencion global mas alla de los 32.768 tokens de cada segmento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mbur/agent02dh-armt-short-repair
- Codigo fuente del estudio (revision fijada): https://github.com/burtsev/gencoder-scaling-study/tree/128848f7890f176fa33b887a55c252255d17770b
- Informe de reparacion: https://github.com/burtsev/gencoder-scaling-study/blob/128848f7890f176fa33b887a55c252255d17770b/results/agent02dh-armt/short-repair/REPORT.md
- Repositorio recurrent-armt (revision fijada): https://github.com/RodkinIvan/recurrent-armt/tree/7bd04e3101f972eae6d69faab2f731bf05759e54
