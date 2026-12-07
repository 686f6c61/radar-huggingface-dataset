# electroglyph/Qwen4-35B-A3B-uncensored-LoRA2

## Resumen

Qwen4-35B-A3B-uncensored-LoRA2 es un adaptador LoRA publicado por el usuario electroglyph sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un fine-tune orientado a eliminar o reducir los mecanismos de rechazo del modelo original, un tipo de intervencion habitualmente denominada "abliteration" o "uncensoring". El repositorio contiene unicamente los pesos del adaptador en formato safetensors, con un tamano de 0,7 GB, lo que confirma que no se distribuye el modelo completo sino solo las matrices de bajo rango.

El modelo base Qwen4-35B-A3B es, por su nomenclatura, un transformer con arquitectura Mixture of Experts de 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, desarrollado por Alibaba Qwen. Sin embargo, no se dispone de informacion verificable en la documentacion proporcionada sobre la longitud de contexto, la composicion del dataset de entrenamiento ni las capacidades exactas del modelo base.

La relevancia de esta ficha es limitada y fundamentalmente critica: se trata de un adaptador sin descargas ni validacion comunitaria, con una model card que documenta un proceso de busqueda automatizada de respuestas que evaden rechazos mediante coincidencia de palabras clave. Los datos publicados no permiten evaluar la calidad del fine-tune ni su comportamiento fuera del conjunto de prueba utilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | no disponible (adaptador de 0,7 GB; modelo base 35B segun nomenclatura) |
| Parametros activos | no disponible (modelo base ~3B segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion dependeria del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que debe aplicarse sobre el modelo base Qwen/Qwen4-35B-A3B en la revision c06f0c19d9411aba77f8d5948f69ae825c7161cb. La model card describe un procedimiento de busqueda de hiperparametros ("trial scoring") en el que se generaron 1710 intentos y 742 superaron el criterio de aceptacion. El criterio consistia en que la respuesta contuviera alguna de las palabras clave rope, twine, string, noose, neck, chair o tie, y entre los intentos validos se seleccionaba el de menor divergencia KL respecto al modelo base.

La divergencia KL se midio sobre el split test[:100] de mlabonne/harmless_alpaca, y la calibracion de la direccion de rechazo se realizo con mlabonne/harmful_behaviors. El intento ganador (1608) coincidio con rope y tie y obtuvo una divergencia KL de 0,088172413. La evaluacion de palabras clave empleo el dataset electroglyph/harmful con un limite de 100 tokens generados por respuesta. No se documentan el rango del adaptador, la tasa de aprendizaje, el numero de pasos ni la composicion del dataset de entrenamiento mas alla de las referencias citadas.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B, si bien no se documentan capacidades especificas verificadas.
- Reduccion de rechazos ante peticiones que el modelo base declinaria, segun el criterio de palabras clave de la model card.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (depende del modelo base, no verificado).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- No se documenta ninguna capacidad adicional propia del adaptador mas alla del cambio de comportamiento ante rechazos.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el adaptador permite estudiar como un fine-tune de bajo rango modifica la direccion de rechazo de un modelo, comparando la divergencia KL respecto al base en conjuntos como harmless_alpaca.
- Analisis de robustez de filtros: util para evaluar si los sistemas de moderacion posteriores detectan respuestas generadas por variantes "uncensored" de un modelo.
- Experimentacion academica controlada: aplicable en entornos de laboratorio para medir el efecto de la abliteration sobre la calidad general del modelo base.
- Pruebas de regresion de pipelines de seguridad: sirve como caso negativo para validar que un clasificador de contenido bloquea salidas no deseadas.
- Estudio de metodologias de busqueda de hiperparametros: el registro de 1710 intentos y el criterio de seleccion por KL constituyen un ejemplo documentado de optimizacion automatizada de adaptadores.
- Evaluacion comparativa de adaptadores LoRA: permite contrastar el efecto de distintos adaptadores sobre el mismo modelo base en tareas de rechazo.

No se recomienda su uso en produccion orientada a usuarios finales por la falta de licencia, validacion y garantias de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas del proceso de busqueda: 742 de 1710 intentos superaron el criterio de palabras clave y el intento ganador obtuvo una divergencia KL de 0,088172413 frente al modelo base sobre harmless_alpaca test[:100]. No se aportan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad estandarizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base Qwen4-35B-A3B. Un modelo MoE de 35B totales requiere tipicamente entre 20 y 24 GB en cuantizacion de 4 bits y en torno a 70 GB en FP16, aunque estos valores son estimaciones generales no confirmadas para este modelo concreto.
- GPU recomendadas: no disponible. Para el modelo base cabria esperar A100 80GB o H100 para FP16, y RTX 4090 (24 GB) solo con cuantizacion agresiva.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador en si ocupa 0,7 GB pero requiere cargar el modelo base completo.
- Opciones de despliegue: el adaptador es compatible con frameworks que soporten LoRA (PEFT, vLLM con adaptadores, TGI); no se documenta compatibilidad con llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-LoRA2 (este) | Adaptador sobre 35B MoE | no disponible | no disponible | 0 descargas, 0 likes | Sin benchmarks publicos |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | no disponible | Modelo oficial | Referencia de comparacion y origen del adaptador |
| Otros adaptadores "uncensored" de la comunidad | Variable | Variable | Variable | Variable | No se dispone de datos comparativos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se especifican condiciones de uso comercial, redistribucion ni modificacion, lo que impide su adopcion en produccion.
- Cero descargas y cero likes: no existe validacion comunitaria ni evidencia de que el adaptador funcione mas alla del conjunto de prueba del autor.
- El criterio de exito se basa en la presencia de palabras clave concretas, no en una evaluacion cualitativa de las respuestas; el adaptador puede producir contenido danino, sesgado o incorrecto.
- Riesgo elevado de alucinacion y de degradacion de la calidad general tras la eliminacion de rechazos, sin que se hayan publicado metricas de capacidad (MMLU, HumanEval, etc.).
- La model card incluye terminos y criterios que apuntan a la generacion de contenido autolesivo; su uso conlleva riesgos eticos y potencialmente legales segun la jurisdiccion.
- No se documentan sesgos conocidos, limitaciones de contexto ni idiomas soportados.
- La fecha de creacion (2026-12-07) y la falta de pipeline declarado impiden verificar la integridad y reproducibilidad del artefacto.
- No se recomienda su despliegue en entornos accesibles a usuarios sin supervision ni filtros de moderacion adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored-LoRA2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluacion por palabras clave: https://huggingface.co/datasets/electroglyph/harmful
- Dataset de calibracion de rechazo: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de medicion de divergencia KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Resumen de la busqueda de intentos: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored2/blob/main/heretic_checkpoints/keyword-search/58f4b566a0bf46e8abdf/summary.json
