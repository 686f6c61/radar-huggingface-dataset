# baranyalcin/Slate-Small-v0.1-LoRA

## Resumen

Slate-Small-v0.1-LoRA es un adaptador LoRA publicado por el usuario baranyalcin sobre el modelo base Qwen/Qwen2.5-0.5B. Su proposito es la extraccion de informacion guiada por esquema (*schema-guided information extraction*), es decir, transformar texto libre en salidas estructuradas conformes a un esquema JSON predefinido. El modelo completo resultante se publica como Slate-Small-v0.1, y este repositorio contiene unicamente los pesos del adaptador.

El adaptador emplea LoRA con rango 32, alpha 64 y dropout 0.05, aplicado a los modulos de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y a los modulos MLP (`gate_proj`, `up_proj`, `down_proj`) del transformer de Qwen2.5-0.5B. Cuenta con 17,6 millones de parametros entrenables y un tamano de 70 MB, lo que lo hace extremadamente ligero y adecuado para despliegues con recursos limitados.

Su relevancia radica en la combinacion de un modelo base muy pequeno (0,5 mil millones de parametros) con un adaptador especializado en una tarea concreta, lo que permite ejecutar extraccion estructurada en CPU o GPUs de consumo. La licencia Apache 2.0 facilita su uso comercial, si bien el autor remite al repositorio del modelo fusionado para la documentacion completa de formatos, evaluacion y limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2.5-0.5B) |
| Parametros totales | 0,5 mil millones (modelo base) + 17,6 millones entrenables (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only de 0,5 mil millones de parametros. La configuracion LoRA utiliza rango 32, alpha 64 y dropout 0.05, con modulos objetivo que cubren tanto la atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) como las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`). El adaptador resultante contiene 17,6 millones de parametros entrenables y ocupa 70 MB.

Los datos de entrenamiento se derivaron de ejemplos de SQuAD 2.0 (licencia CC BY-SA 4.0) y CrossNER (licencia MIT, con texto procedente de Wikipedia bajo CC BY-SA). No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla si hubo innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de informacion guiada por esquema: genera salidas estructuradas conformes a un esquema JSON proporcionado en el prompt.
- Generacion de salida estructurada (*structured output*) con formato JSON validable.
- Procesamiento de texto en ingles para tareas de extraccion de entidades y relaciones.
- Especializacion en *information extraction* sobre texto libre, incluyendo datos derivados de SQuAD 2.0 y CrossNER.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.

## Casos de uso

- Extraccion de entidades en documentos: el adaptador transforma texto no estructurado en campos JSON definidos por el usuario, aprovechando su especializacion en information extraction para poblar bases de datos o indices de busqueda.
- Procesamiento de respuestas de formularios o encuestas: convierte texto libre en registros estructurados conforme a un esquema, facilitando la ingestion automatizada en sistemas de gestion.
- Enriquecimiento de articulos de Wikipedia o corpus tipo CrossNER: al haberse entrenado con datos de esa naturaleza, es adecuado para extraer entidades nombradas y relaciones de textos enciclopedicos.
- Preprocesamiento en pipelines de NLP: actua como paso previo de estructuracion antes de tareas de analisis, clasificacion o almacenamiento, con un coste computacional minimo al ejecutarse sobre un modelo de 0,5B.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 70 MB sobre un modelo de 0,5B, puede ejecutarse en CPU o GPUs de consumo para tareas de extraccion por lotes.
- Prototipado rapido de esquemas de extraccion: permite validar disenos de esquemas JSON y flujos de extraccion antes de escalar a modelos mayores, gracias a su licencia Apache 2.0 y su ligereza.
- Extraccion de campos en atencion al cliente o correo: estructurar mensajes entrantes en campos definidos (nombre, producto, incidencia) para su enrutamiento automatico, siempre que el texto este en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados se midieron con el modelo fusionado en float32 y remite al repositorio de Slate-Small-v0.1 para la evaluacion; el adaptador por si mismo no tiene evaluacion separada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida al tratarse de un modelo base de 0,5B; el adaptador anade 70 MB. No se dispone de cifras exactas en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo base de 0,5B es viable en GPUs de consumo.
- Cabe en GPU de consumo: si, por el reducido tamano del modelo base (0,5B) y del adaptador (70 MB), aunque no se documentan requisitos oficiales.
- Opciones de despliegue: la carga se documenta mediante `peft.AutoPeftModelForCausalLM` con `merge_and_unload()`; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El adaptador solo proporciona pesos LoRA; para ejecutar extracciones debe consultarse el repositorio del modelo fusionado Slate-Small-v0.1, que documenta formatos de prompt y salida.
- El adaptador no tiene evaluacion separada; los resultados publicados corresponden al modelo fusionado en float32.
- Idioma limitado al ingles segun la etiqueta del repositorio.
- Modelo base de solo 0,5 mil millones de parametros, lo que limita su capacidad de razonamiento y su robustez ante esquemas complejos o textos largos.
- Riesgo de alucinacion y de generar JSON invalido o incompleto; se recomienda validacion del esquema en produccion.
- No se documentan sesgos conocidos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento derivan de SQuAD 2.0 (CC BY-SA 4.0) y CrossNER (MIT, texto de Wikipedia bajo CC BY-SA); deben respetarse las atribuciones indicadas en la model card del modelo fusionado.
- No se especifica la longitud de contexto efectiva del adaptador ni su comportamiento mas alla de la ventana del modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/baranyalcin/Slate-Small-v0.1-LoRA
- Modelo fusionado: https://huggingface.co/baranyalcin/Slate-Small-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
