# abcorrea/rl-recipes-for-planning-ministral-3-3b

## Resumen

`abcorrea/rl-recipes-for-planning-ministral-3-3b` es un conjunto de adaptadores LoRA sobre el modelo base `mistralai/Ministral-3-3B-Reasoning-2512` orientados a la generacion de planes PDDL en los ocho dominios de la pista de aprendizaje de la competicion IPC 2023. Lo publica el usuario de Hugging Face `abcorrea` como material complementario del articulo *Experts, Generalists, or Distillation? Reinforcement Learning Post-Training Recipes for Planning* (arXiv:2612.36734). Resuelve un problema concreto: que un modelo de 3B parametros produzca planes validos para un validador externo (VAL) en tareas de planificacion clasica, algo que el modelo base apenas consigue de forma directa.

La relevancia actual esta en el metodo: los adaptadores se entrenan con GRPO (Group Relative Policy Optimization) usando una recompensa binaria del validador VAL, sin datos de preferencia anotados por humanos. El repositorio incluye dos recetas: ocho adaptadores expertos (`expert-<dominio>`, entrenados en un unico dominio durante 20 epocas) y un adaptador generalista (`generalist`, entrenado simultaneamente en los ocho dominios). La licencia es Apache 2.0 y el tamano del repositorio es de 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA (PEFT) sobre Ministral 3 3B Reasoning; rango 16, alpha 32, en proyecciones q, k, v, o, gate, up y down |
| Parametros totales | No disponible (modelo base de 3B; los adaptadores LoRA se suman sobre el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador son safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El modelo base es `mistralai/Ministral-3-3B-Reasoning-2512`, un transformer de 3B parametros con caracteristicas de razonamiento. Sobre el se añaden adaptadores LoRA (rango 16, alpha 32) aplicados a las proyecciones q, k, v, o, gate, up y down del bloque de lenguaje. El entrenamiento se realiza con GRPO, una variante de RL que estima ventajas relativas dentro de un grupo de muestras, usando como recompensa la salida binaria del validador VAL sobre la validez del plan PDDL generado.

Hay dos recetas: los adaptadores expertos se entrenan 20 epocas en un unico dominio; el adaptador generalista se entrena 20 epocas con los ocho dominios a la vez. Se entrenaron sobre una copia del repositorio base en formato Hugging Face unicamente (script `scripts/hf_only_copy.py` del repositorio de GitHub), porque vLLM cargaba por defecto los pesos nativos de Mistral que el repositorio tambien contiene. No se especifica el numero de tokens ni la composicion del dataset de entrenamiento, mas alla de las tareas de los ocho dominios IPC 2023 Learning Track: blocksworld, childsnack, ferry, floortile, miconic, satellite, spanner y transport.

## Capacidades

- Generacion de planes PDDL para tareas de planificacion clasica en los ocho dominios IPC 2023 Learning Track.
- Razonamiento secuencial en multiple pasos para construir una secuencia de acciones valida segun las precondiciones y efectos del dominio.
- Dos modos de uso: especializacion por dominio (ocho adaptadores expertos) o cobertura conjunta (adaptador generalista).
- Compatible con el ecosistema `transformers` + `peft` (se carga con `PeftModel.from_pretrained` sobre `AutoModelForImageTextToText`).
- No se ha documentado soporte de tool calling, function calling, capacidades de agente fuera del bucle de planificacion ni capacidades vision o audio.
- No se ha documentado soporte multilingue ni etiquetas think especificas mas alla de las del modelo base.

## Casos de uso

- **Planificacion automatica en dominios de logistica y transporte**: con el adaptador experto de `transport` o el generalista se puede pedir al modelo que genere planes PDDL para problemas de entrega y enrutamiento; la recompensa de validacion con VAL garantiza que la salida es verificable automaticamente antes de ejecutarla.
- **Generacion de planes en entornos con dependencias de recursos**: los dominios `satellite`, `spanner` y `ferry` implican asignacion de recursos con restricciones; el adaptador especializado (`spanner` 99% ID, `ferry` 98% ID) reduce la tasa de planes invalidos frente al modelo base (18% y 37% ID respectivamente).
- **Investigacion en RL post-training**: el repositorio sirve como referencia reproducible para comparar estrategias de RL con recompensa binaria de validador, comparando expertos por dominio contra un generalista; util para disenar experimentos propios con GRPO.
- **Evaluacion de robustez fuera de distribucion**: los resultados OOD (media 40% del generalista frente a 1% del base) permiten estudiar el degrado frente a problemas mas dificiles y disenar estrategias de generalizacion.
- **Sistemas de ayuda a la decision que requieren secuencias de acciones validadas**: en entornos donde las acciones tienen precondiciones estrictas (por ejemplo, coordinacion de misiones con satelites), el plan generado se valida antes de aplicarse, lo que evita ejecutar secuencias incompatibles.
- **Herramienta docente para ensenar planificacion clasica y PDDL**: los dominios de bloques (`blocksworld`) y `miconic` tienen resultados medibles y reproducibles; se puede usar para mostrar la diferencia entre busqueda simbolica y generacion neuronal.
- **Pipeline de generacion + validacion en produccion**: el bucle muestrear-generar-validar con VAL es directamente implentable; el generalista resuelve 84% de media en tareas ID, suficiente para filtrar por validacion y reintentar con muestreo adicional.

## Benchmarks y rendimiento

Resultados del articulo (Tabla 1): porcentaje de tareas de test resueltas (avg@3), 30 tareas por dominio y conjunto de test. ID = en distribucion (facil), OOD = fuera de distribucion (medio). Cada experto se evalua en su propio dominio. Base = modelo base, Exp = adaptador experto, Gen = adaptador generalista.

| Dominio | ID Base / Exp / Gen | OOD Base / Exp / Gen |
|---|---|---|
| blocksworld | 0 / 3 / 88 | 0 / 0 / 8 |
| childsnack | 28 / 98 / 96 | 0 / 18 / 39 |
| ferry | 37 / 98 / 97 | 2 / 53 / 71 |
| floortile | 0 / 0 / 7 | 0 / 0 / 0 |
| miconic | 39 / 98 / 98 | 1 / 56 / 74 |
| satellite | 20 / 48 / 98 | 2 / 3 / 44 |
| spanner | 18 / 99 / 100 | 0 / 37 / 61 |
| transport | 9 / 68 / 91 | 0 / 9 / 24 |
| **Todos los dominios** | 19 / 64 / 84 | 1 / 22 / 40 |

Conclusiones extraidas de la tabla: el generalista supera al promedio de expertos en ID (84% frente a 64%) y en OOD (40% frente a 22%), pero los expertos rinden mejor en childsnack (98% frente a 96% en ID y 18% frente a 39% en OOD deja al generalista mejor alli tambien) y en miconic a nivel OOD; en satellite el generalista es muy superior (98% ID frente a 48% del experto). `floortile` es practicamente irresuelto (maximo 7% en ID).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Asumiendo el modelo base de 3B en `bfloat16` (2 bytes por parametro), el peso ronda los 6 GB; el adaptador LoRA añade una fraccion pequena (repositorio de 0,9 GB con varios subfolders). En cuantizaciones de 4-8 bits el modelo base cabria en tarjetas consumer de 8-12 GB, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: no disponibles. Una RTX 4090 (24 GB) o una A100/H100 permitirian cargar el modelo base en `bfloat16` y servir con holgura; una GPU consumer de 12-16 GB probablemente sea suficiente en cuantizacion 8 bits, aunque no se ha probado en el material disponible.
- Opciones de despliegue: la model card indica explicitamente que vLLM cargaba los pesos nativos de Mistral en lugar de los adaptadores, y que para vLLM hay que partir de una copia del repositorio base solo en formato Hugging Face (`scripts/hf_only_copy.py`). Para `transformers` + `peft` el uso esta documentado con `AutoModelForImageTextToText` y `PeftModel.from_pretrained`. No se documentan `llama.cpp`, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han documentado comparaciones contra otros modelos de planificacion neuronales en la informacion disponible; la unica comparacion reportada es contra el propio modelo base `mistralai/Ministral-3-3B-Reasoning-2512`, con los resultados de la tabla de benchmarks. Como referencia, la pista IPC 2023 Learning Track suele compararse con planificadores simbolicos clasicos, pero no hay datos en esta ficha.

## Limitaciones y advertencias

- La evaluacion solo cubre los ocho dominios IPC 2023 Learning Track; no hay evidencia de generalizacion a dominios no vistos.
- El rendimiento en `floortile` es practicamente nulo (maximo 7% ID, 0% OOD), por lo que el modelo no es viable en ese dominio.
- El rendimiento OOD cae drasticamente (media 40% del generalista frente a 84% ID); los planes OOD fallan con frecuencia.
- El modelo base de 3B parametros tiene una tasa alta de alucinacion fuera del ambito PDDL; no esta pensado para generacion de texto abierto.
- La licencia del modelo es Apache 2.0, pero el uso comercial sobre el modelo base `Ministral-3-3B-Reasoning-2512` debe verificarse en la model card del base.
- Requiere cargar el modelo base completo (3B) ademas del adaptador; no es un modelo autonomo de 0,9 GB.
- El repositorio contiene varios subfolders (`expert-<dominio>` y `generalist`); es necesario seleccionar el subfolder correcto en `PeftModel.from_pretrained`.
- Se entrene una unica ejecucion por receta, segun la model card; no hay informacion sobre varianza entre semillas.
- Idiomas y contexto maximo no estan documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abcorrea/rl-recipes-for-planning-ministral-3-3b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512
- Articulo: https://arxiv.org/abs/2612.36734
- Repositorio de codigo y protocolo: https://github.com/abcorrea/rl-recipes-for-planning
