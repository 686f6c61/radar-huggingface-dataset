# afsozer/Veciz-12B-MLX-8bit

## Resumen

Veciz-12B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo afsozer/Veciz-12B, un modelo de lenguaje especializado en reescritura y edicion de texto en turco. Lo desarrolla el usuario afsozer y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-lm y servidores compatibles con MLX. El modelo base deriva de la familia Gemma 4 (etiqueta gemma4_unified) y cuenta con 11.907.350.272 parametros totales, empaquetados en un repositorio de 12,7 GB.

El problema que resuelve es concreto: la reescritura natural de textos en turco preservando hechos, cifras, fechas y formato. El modelo base Gemma 4 tiende a introducir cliches estilisticos y a perder fidelidad factual en tareas de edicion; Veciz se entrena para reducir ese ruido estilistico manteniendo la integridad de los datos. La version MLX-8bit reduce el peso de aproximadamente 24 GB en BF16 a unos 12 GB, lo que permite su ejecucion en equipos con memoria unificada de Apple.

La relevancia actual radica en que ofrece una alternativa local y ligera para tareas de edicion de texto en turco sobre hardware de consumo Apple, con licencia Apache 2.0 y un conjunto de evaluacion propio de 72 tareas que mide fidelidad factual y formato. No obstante, el modelo es de nicho: solo soporta turco y su proposito esta acotado a reescritura y edicion, no a generacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, etiqueta gemma4_unified) |
| Parametros totales | 11.907.350.272 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (group_size=64, solo capas de texto) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base pertenece a la familia Gemma 4 con la etiqueta gemma4_unified, lo que sugiere una arquitectura transformer densa de aproximadamente 12.000 millones de parametros. La version aqui descrita es una cuantizacion de 8 bits realizada con MLX, con group_size=64 y aplicada unicamente a las capas de texto. No se detalla en la informacion proporcionada si el modelo base emplea mezcla de expertos, atencion lineal u otras innovaciones arquitectonicas.

Respecto al entrenamiento, la model card remite a la ficha del modelo base (afsozer/Veciz-12B) para los detalles de entrenamiento, limites y ejemplos antes/despues. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion publicada se realizo sobre un conjunto interno de 72 tareas de reescritura en turco (60 de reescritura y 12 de formato, con 313 elementos factuales), lo que indica un ajuste orientado a la edicion de texto mas que a la generacion general.

## Capacidades

- Generacion de texto y reescritura en turco: reformulacion de parrafos, correo electronico, redaccion juridica y preservacion de texto limpio.
- Edicion de estilo: eliminacion de cliches y adornos innecesarios, con una puntuacion de cliche estilistico de 2,42 (menor es mejor) en la evaluacion interna.
- Preservacion factual: retiene el 98,1% de los 313 elementos factuales (307/313) en las tareas de evaluacion.
- Tareas de formato: 12/12 tareas de formato superadas en el conjunto de evaluacion.
- Conversacional: pipeline etiquetado como text-generation con soporte de plantilla de chat y modo thinking desactivable mediante chat_template_kwargs.
- No se documentan capacidades de vision, audio, tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Edicion de correo electronico profesional en turco: el modelo reescribe borradores eliminando formulas vacias y cliches, manteniendo cifras, fechas y referencias de expediente, como muestra el ejemplo de la model card con importes y fechas concretas.
- Redaccion juridica y administrativa: adecuado para pulir textos legales en turco preservando numeros de expediente y terminos tecnicos, gracias a su alta retencion factual (98,1%).
- Limpieza de textos generados por otros modelos: actua como capa de post-procesado para eliminar estilo inflado y devolver un tono natural en turco.
- Normalizacion de documentacion interna: reescritura de manuales y comunicados manteniendo datos operativos (presupuestos, plazos, codigos) sin alterarlos.
- Preprocesado de datasets en turco: mejora de calidad estilistica de corpus antes de usarlos en entrenamiento o publicacion.
- Despliegue local en Apple Silicon: integrable en flujos de trabajo de escritorio o servidores locales mediante mlx-lm o servidores compatibles con la API de OpenAI, sin depender de la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto interno de 72 tareas de reescritura en turco (313 elementos factuales):

| Modelo | Precision | Tamano | Puntuacion de cliche estilistico (menor es mejor) | General | Email | Legal | Control de texto limpio | Retencion factual | Formato |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-4-12B-it (base) | BF16 | ~24 GB | 8,08 | 19,02 | 0,41 | 8,70 | 0,00 | 99,4% (311/313) | 12/12 |
| afsozer/Veciz-12B | BF16 | ~24 GB | 2,59 | 5,70 | 0,42 | 2,89 | 0,00 | 98,4% (308/313) | 12/12 |
| afsozer/Veciz-12B-MLX-8bit | MLX 8-bit | 12 GB | 2,42 | 5,16 | 0,52 | 2,73 | 0,00 | 98,1% (307/313) | 12/12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 12 GB para la cuantizacion de 8 bits (tamano del repositorio 12,7 GB).
- Hardware objetivo: Apple Silicon con memoria unificada; se recomienda un equipo con al menos 16 GB de memoria unificada para dejar margen al contexto y al runtime.
- No esta pensado para GPU NVIDIA/AMD: el formato MLX es especifico de Apple Silicon. Para otras plataformas existe la version GGUF del mismo autor.
- Opciones de despliegue: mlx-lm (CLI y API de Python) y servidores compatibles con MLX que expongan una API compatible con OpenAI en el puerto 8000.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| afsozer/Veciz-12B-MLX-8bit | 11,9 B | no disponible | MLX 8-bit | Apache 2.0 | Reescritura y edicion en turco, Apple Silicon |
| afsozer/Veciz-12B | 11,9 B (aprox.) | no disponible | BF16 safetensors | Apache 2.0 | Reescritura y edicion en turco, uso general |
| afsozer/Veciz-12B-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Reescritura y edicion en turco, Ollama/llama.cpp/LM Studio |
| google/gemma-4-12B-it | ~12 B | no disponible | BF16 | no disponible en la informacion | Modelo base generalista multilingue |

## Limitaciones y advertencias

- Soporte exclusivo de turco: no se documentan capacidades en castellano ni en otros idiomas.
- Especializacion estrecha: orientado a reescritura y edicion; su uso como modelo generativo general no esta validado.
- Riesgo de alucinacion: aunque la retencion factual es alta (98,1%), un 1,9% de los elementos factuales se pierden o alteran, lo que exige revision humana en contextos legales o financieros.
- Dependencia de hardware Apple: el formato MLX no es portable a GPU convencionales; para otros entornos debe usarse la version GGUF o BF16.
- Sin datos de contexto: se desconoce la longitud maxima de contexto, lo que impide planificar tareas con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero la model card remite a la ficha del modelo base para condiciones y limitaciones adicionales.
- Modelo con muy poca traccion (0 descargas, 1 like en el momento de la consulta): no hay validacion externa independiente.
- Configuracion de inferencia recomendada por el autor: temperature 0.50, top_p 0.90, presence_penalty 0.0 y thinking desactivado; desviarse de estos valores puede degradar la calidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/afsozer/Veciz-12B-MLX-8bit
- Modelo base BF16: https://huggingface.co/afsozer/Veciz-12B
- Version GGUF (Ollama / llama.cpp / LM Studio): https://huggingface.co/afsozer/Veciz-12B-GGUF
