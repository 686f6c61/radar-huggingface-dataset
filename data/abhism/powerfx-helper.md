# abhism/powerfx-helper

## Resumen

PowerFx Helper es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario abhism, especializado en la generacion de formulas de Microsoft Power Fx, el lenguaje de expresiones de bajo codigo empleado en Power Apps, Dataverse, Copilot Studio y otras herramientas de Power Platform. El adaptador recibe un esquema de tabla y una peticion en ingles, y devuelve una unica formula Power Fx como respuesta.

El modelo resuelve un problema muy acotado: asistir a creadores noveles de Power Apps en la redaccion de formulas como Filter, Sort, LookUp, Sum, Concat, If/Switch o CountRows. Con un tamano de adaptador de aproximadamente 166 MB en precision bfloat16 y un rango LoRA de 32, es un fine-tuning ligero sobre un modelo de unos 4B parametros, pensado para ejecucion local y experimentacion.

Su relevancia es limitada pero practica: demuestra un flujo completo de especializacion con datos sinteticos y LoRA sobre un modelo pequeno, e incluye el generador de datos, los CSV de entrenamiento/prueba y un script de evaluacion por coincidencia exacta en un repositorio de GitHub. No obstante, el propio autor advierte de que el modelo no ha sido validado con benchmarks de precision sobre el conjunto de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer multimodal con torre de vision excluida del entrenamiento) |
| Parametros totales | ~4B (modelo base); adaptador LoRA de ~166 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Heredada del modelo base (no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | bfloat16 en el adaptador; cuantizaciones del modelo base no disponibles |
| Idiomas soportados | Ingles (prompts) y Power Fx (salidas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), libreria peft |

Configuracion LoRA: rango (r) 32, alpha 64, dropout 0.0, bias none, modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Se excluye la torre de vision (model.visual.*).

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un modelo de la familia Qwen 3.5 con capacidad multimodal (el codigo de ejemplo usa AutoModelForImageTextToText y AutoProcessor). El fine-tuning LoRA afecta unicamente a las proyecciones de atencion y de las capas MLP del modelo de lenguaje; la torre de vision no se entrena, por lo que el adaptador no anade capacidades de comprension de imagen.

El entrenamiento se realizo mediante SFT con LoRA a traves de Adaption AutoScientist (Tiny AutoScientist, instruction tuning), usando los campos originales de prompt y completion en lugar de las completions reescritas por la herramienta, porque estas alteraban algunas formulas. Los datos consisten en 1.429 pares sinteticos instruccion-formula generados a partir de plantillas, con 27 intenciones de formula, varios esquemas de tabla y formulaciones variadas. Existe un conjunto de prueba separado de 86 filas con tablas y formulaciones no vistas en entrenamiento. Hiperparametros: 3 epocas, 72 pasos totales (24 por epoca), batch size por dispositivo de 1, learning rate pico de 5e-5, warmup lineal de 8 pasos seguido de decaimiento coseno, precision bf16.

## Capacidades

- Generacion de formulas Power Fx a partir de un esquema de tabla y una peticion en ingles (Filter, Sort, LookUp, Sum, Concat, If/Switch, CountRows, entre otras).
- Seguimiento de instrucciones en un formato de prompt especifico (linea "Table:" seguida de "Request:").
- Especializacion en el dominio Power Platform / Power Apps / Dataverse / Copilot Studio.
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso de forma documentada.
- Capacidades multilingues limitadas al ingles como idioma de entrada y Power Fx como salida.
- No soporta comprension de imagen ni video: la torre de vision no fue entrenada.
- No dispone de modo de razonamiento extendido documentado.

## Casos de uso

- Asistente de redaccion de formulas para creadores noveles: el modelo recibe el esquema de una tabla y una peticion en lenguaje natural, y devuelve una formula de partida que el usuario revisa en Power Apps Studio.
- Generacion de borradores en herramientas internas de Power Platform: integrado en un asistente que sugiere formulas de filtrado, ordenacion o agregacion sobre tablas de Dataverse.
- Formacion y documentacion: util para generar ejemplos de formulas a partir de esquemas de tabla en materiales didacticos sobre Power Fx.
- Prototipado local de asistentes de bajo codigo: al ser un adaptador de ~166 MB sobre un modelo de 4B, puede ejecutarse en equipos de desarrollo sin infraestructura en la nube.
- Experimentacion academica con LoRA y datos sinteticos: el repositorio incluye generador de datos, CSV de entrenamiento/prueba y script de evaluacion por coincidencia exacta, lo que facilita reproducir y ampliar el experimento.
- Evaluacion de tecnicas de especializacion en dominios acotados: sirve como caso de estudio de SFT con LoRA sobre un modelo multimodal pequeno para una tarea de generacion de codigo DSL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la precision por coincidencia exacta sobre el conjunto de prueba de 86 filas no se ha ejecutado aun, y que las cifras de perdida de evaluacion durante el entrenamiento (0.01353 en el paso 16 hasta 0.00024 en el paso 72) no demuestran un buen funcionamiento porque el conjunto de evaluacion era diminuto y los datos estaban basados en plantillas faciles. La tasa de victoria de 94 frente a 6 reportada por AutoScientist es una comparacion de preferencia sobre el mismo conjunto de datos, no una medida de precision de formulas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de ~4B en bfloat16 requiere aproximadamente 8-10 GB de VRAM; con cuantizacion de 4 bits podria reducirse a unos 3-4 GB (estimacion orientativa, no documentada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs consumer de gama alta.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8-12 GB o mas de VRAM en bfloat16, y en tarjetas de 4-6 GB con cuantizacion (estimacion no verificada).
- Opciones de despliegue: el ejemplo oficial usa transformers (>=5.13.0), peft, accelerate y torch, con PeftModel.from_pretrained; tambien se documenta la fusion del adaptador con merge_and_unload y guardado con save_pretrained. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abhism/powerfx-helper | ~4B (base) + LoRA de ~166 MB | Heredado del base (no disponible) | Power Fx (LoRA) | Apache 2.0 | Hugging Face, 30 descargas, 0 likes |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Generalista multimodal | no disponible | Hugging Face |
| Adaptadores LoRA de codigo de proposito general | no disponible | no disponible | Generacion de codigo | variable | Hugging Face |

No se conocen adaptadores LoRA publicos comparables especificamente orientados a Power Fx en la informacion disponible.

## Limitaciones y advertencias

- No validado: las formulas generadas no se han compilado ni ejecutado en Power Apps, y no se ha completado ningun benchmark de precision.
- Datos sinteticos y basados en plantillas: es probable el sobreajuste a las plantillas; se esperan resultados mas debiles con funciones, conectores, formulaciones o formulas anidadas complejas no vistas en entrenamiento.
- Las formulas pueden ser incorrectas: pueden usar nombres de columna erroneos, funciones inexistentes o superar limites de delegacion en origenes de datos grandes.
- Limitaciones heredadas: el adaptador conserva los sesgos y limitaciones del modelo base.
- Uso fuera de alcance: no es adecuado para chat generalista ni para otros lenguajes de programacion; puede rendir peor que el modelo base fuera de Power Fx.
- Sin soporte de imagen ni video: la torre de vision no fue entrenada.
- Restricciones de licencia: Apache 2.0 en el adaptador; deben verificarse las condiciones del modelo base Qwen/Qwen3.5-4B para uso comercial.
- Recomendacion del autor: probar siempre las formulas en Power Apps Studio antes de llevarlas a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhism/powerfx-helper
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub (generador de datos, CSV y script de evaluacion): https://github.com/Abhi-38/powerfx-helper
