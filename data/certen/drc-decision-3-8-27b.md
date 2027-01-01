# certen/DrC-Decision-3.8-27B

## Resumen

DrC-Decision-3.8-27B es un modelo de decision neuro-simbolico publicado por el usuario certen en Hugging Face, disenado para ejecutarse sobre MLX en Apple Silicon. Su tarea es acotada y explicita: elegir una opcion de un conjunto finito bajo restricciones declaradas, o abstenerse cuando ninguna opcion cumple las condiciones. No es un modelo de chat general, sino un checkpoint especializado que se apoya en el modelo base `mlx-community/Qwen3.8-27B-4bit` (una version cuantizada a 4 bits de Qwen3.8-27B) y requiere un runtime propio, por lo que no se puede cargar con `mlx_lm.load`.

El paquete se distribuye en formato MLX con pesos safetensors (`config.json` y `drc_model.safetensors`) bajo licencia Apache 2.0. El autor lo etiqueta como neuro-symbolic, decision-making, multimodal y apple-silicon. El repositorio es muy reciente (creado el 10 de diciembre de 2026 y actualizado el 31 de diciembre de 2026) y tiene una adopcion inicial minima: 61 descargas y 0 likes en el momento de la consulta. La informacion publica sobre arquitectura interna, datos de entrenamiento, benchmarks y requisitos de memoria es muy limitada, mas alla del rinculo al modelo base de 27B en cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo neuro-simbolico derivado del modelo base; arquitectura del transformer subyacente no especificada) |
| Parametros totales | 27B nominales segun el nombre y el modelo base; no disponible el desglose real del checkpoint |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en el modelo base (`Qwen3.8-27B-4bit`); el checkpoint publicado es un derivado MLX en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), con `config.json` y `drc_model.safetensors` |

## Arquitectura y entrenamiento

La informacion publicada describe el modelo como neuro-simbolico y orientado a toma de decisiones, emparejado con `mlx-community/Qwen3.8-27B-4bit`. El modelo base es un transformer de 27B de parametros cuantizado a 4 bits para MLX, segun la nomenclatura del repositorio. La capa neuro-simbolica se implementa mediante un checkpoint propio (`drc_model.safetensors`) que necesita el runtime DrC; no hay documentacion publica sobre el mecanismo de integracion entre la parte neuronal y la parte simbolica.

No se han publicado datos sobre el numero de tokens de entrenamiento, composicion del dataset, procesos de RLHF o DPO, ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). Tampoco se detalla si el ajuste se hizo sobre el modelo cuantizado o sobre el modelo original antes de la cuantizacion.

## Capacidades

- Seleccion de una opcion dentro de un conjunto finito de alternativas bajo restricciones explicitas.
- Abstencion explicita cuando ninguna opcion satisface las restricciones.
- Razonamiento de decision con componente neuro-simbolica, segun la descripcion del autor.
- Capacidad multimodal declarada en los tags del repositorio, sin detalle de las modalidades soportadas.
- Ejecucion en Apple Silicon mediante MLX.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Seleccion de politicas bajo restricciones en sistemas de configuracion: dado un conjunto finito de reglas o perfiles y una serie de restricciones declaradas (coste, latencia, compatibilidad), el modelo elige una opcion valida o se abstiene si ninguna cumple.
- Toma de decisiones en flujos de enrutamiento: enrutar una peticion hacia uno de varios backends o modelos candidatos segun restricciones de presupuesto, latencia maxima o disponibilidad, usando la abstencion cuando ningun backend cumple.
- Validacion de acciones en agentes: antes de ejecutar una accion propuesta por un agente, comprobar si pertenece al conjunto de acciones permitidas bajo las restricciones actuales y rechazarla o abstenerse si es inviable.
- Clasificacion con absteccion en entornos regulados: casos donde es preferible no decidir a decidir mal, como triaje de incidencias o asignacion de prioridades con reglas de negocio explicitas.
- Planificacion de recursos en local sobre Apple Silicon: al ejecutarse con MLX, permite integrar la decision en aplicaciones de escritorio o prototipos en Mac sin depender de servicios en la nube.
- Evaluacion de alternativas en pipelines de seleccion de modelos: usar el modelo para escoger entre variantes de un modelo o configuracion segun restricciones de memoria, latencia y calidad declaradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: al estar basado en `Qwen3.8-27B-4bit`, el peso del modelo ronda el orden de los 27B parametros en cuantizacion de 4 bits; no se especifica el consumo real de memoria del checkpoint DrC.
- GPU recomendadas: Apple Silicon con MLX. No se indican modelos concretos de Mac ni requisitos minimos de memoria unificada.
- Cabe en consumer GPU: el soporte declarado es Apple Silicon; no hay datos sobre GPUs NVIDIA/AMD.
- Opciones de despliegue: MLX con el runtime DrC. No es compatible con `mlx_lm.load`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DrC-Decision-3.8-27B | 27B nominales | No disponible | Apache 2.0 | Safetensors (MLX) | Neuro-simbolico, requiere runtime DrC |
| `mlx-community/Qwen3.8-27B-4bit` | 27B | No disponible | No disponible | MLX 4-bit | Modelo base del que deriva |
| Otros modelos de decision neuro-simbolicos | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas publicas comparables en la informacion disponible |

## Limitaciones y advertencias

- El checkpoint no se puede cargar con `mlx_lm.load`: depende del runtime DrC, cuya documentacion y disponibilidad no constan en la ficha.
- El campo `pipeline` del repositorio aparece como no disponible, lo que dificulta su integracion automatica en herramientas que dependen de ese metadato.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de decision con restricciones.
- No se documentan benchmarks ni evaluaciones de fiabilidad; el riesgo de alucinacion o de seleccion erronea no esta cuantificado.
- El repositorio tiene un tamano declarado de 0.0 GB y un numero muy bajo de descargas (61), lo que sugiere un proyecto incipiente y con poca validacion externa.
- Aunque la licencia es Apache 2.0, la falta de documentacion sobre el origen de los datos de entrenamiento impide evaluar riesgos de uso comercial mas alla de la licencia del propio checkpoint.
- La cuantizacion a 4 bits del modelo base puede degradar la precision en tareas de razonamiento simbolico; no hay datos que cuantifiquen ese efecto.

## Enlaces

- Hugging Face: https://huggingface.co/certen/DrC-Decision-3.8-27B
- Modelo base: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
