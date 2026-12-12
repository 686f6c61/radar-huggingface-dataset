# hoangquocvietuet/sailor2-8b-viet-unwrap-v7

## Resumen

sailor2-8b-viet-unwrap-v7 es un adaptador QLoRA (PEFT) sobre el modelo base sail/Sailor2-8B-Chat, desarrollado por el usuario hoangquocvietuet. Su proposito es reescribir texto en vietnamita que suena "a maquina" para que lea como escrito por una persona nativa, preservando hechos, cifras y nombres propios. Es la entrada del autor a la competicion White Circle Halo, en la categoria `ft-hf`.

El adaptador implementa dos contratos de prompt sobre un mismo conjunto de pesos: un modo "reparacion" (repair) que solo edita los fragmentos con tono artificial y conserva la estructura, y un modo "reescritura" (rewrite) que puede reestructurar libremente frases y parrafos sin alterar el contenido factual. Cubre seis registros: narrativa, noticia, blog, foro, publicacion en redes sociales y comentario en redes sociales.

Es relevante porque aborda un problema concreto y poco cubierto: la "voz maquina" en vietnamita generado por LLM, un idioma con recursos limitados. Al ser un adaptador de 0,4 GB sobre un modelo de 8B, ofrece un coste de despliegue bajo y se puede cargar en 4 bits junto al modelo base. No es un modelo de traduccion, resumen ni generacion desde cero: edita o reestructura borradores existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre transformer decoder-only (Sailor2-8B-Chat) |
| Parametros totales | No disponible (adaptador; el modelo base es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la informacion) |
| Tipos de cuantizacion | Carga en 4 bits (nf4) documentada; el adaptador es compatible con el base en bfloat16 |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base sail/Sailor2-8B-Chat |
| Tamano del repositorio | 0,4 GB |
| Libreria | peft (transformers) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/QLoRA entrenado mediante SFT con dos contratos de prompt sobre un unico conjunto de pesos. Segun la model card, el entrenamiento uso 21.152 filas (mismo recuento que la version v5), de las cuales 12.095 filas conservan... (la informacion se corta en este punto, por lo que no se detalla la composicion completa del dataset). No se especifican el numero total de tokens de entrenamiento, la mezcla de datos ni si hubo etapas de RLHF o DPO.

La innovacion principal es el diseno de doble contrato: el mismo adaptador responde de forma distinta segun el turno de usuario, con instrucciones literales copiadas de `prompt.py` y `prompt_rewrite.py` para que coincidan exactamente con el entrenamiento. El delimitador `<doan-van>` es literal, no un placeholder. La evaluacion se realizo con decodificacion greedy y `max_new_tokens=400`, que es el ajuste de referencia.

## Capacidades

- Reparacion de texto (repair mode): edita solo los fragmentos que suenan a maquina, conserva hechos, cifras, nombres y estructura del parrafo; devuelve sin cambios el texto ya natural.
- Reescritura libre (rewrite mode): fusiona o divide frases, elimina saludos, preambulos y relleno, manteniendo todo el contenido factual.
- Soporte de seis registros: narrativa (van ke), noticia (tin bao), blog, foro (dien dan), publicacion en redes sociales y comentario en redes sociales.
- Preservacion de hechos: instruido para no anadir detalles nuevos ni alterar numeros, fechas, nombres ni citas.
- Salida limpia: solo imprime el parrafo reescrito, sin preambulos ni explicaciones.
- Capacidades heredadas del base (Sailor2-8B-Chat) no documentadas para este adaptador: no disponible.
- Tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.

## Casos de uso

- Limpieza de borradores generados por LLM: pasar un parrafo redactado por otro modelo por el modo repair para eliminar el tono artificial sin tocar cifras ni nombres, util en flujos editoriales donde el contenido ya esta validado.
- Reestructuracion de articulos de blog: usar el modo rewrite para fusionar frases, eliminar preambulos y ajustar el ritmo de un texto de registro "blog chia se" antes de publicar.
- Normalizacion de noticias: adaptar notas de prensa generadas automaticamente al registro "tin bao", conservando fechas, cifras y citas textuales.
- Publicaciones en redes sociales: convertir un texto corporativo en una publicacion con voz personal ("bai dang mang xa hoi"), manteniendo la opinion del autor y los saltos de linea.
- Moderacion y mejora de comentarios: reescribir comentarios de foro o redes ("binh luan mang xa hoi") conservando jerga y abreviaturas propias del registro.
- Narrativa y storytelling: pulir relatos ("van ke") generados por asistentes para que suenen a autor nativo, sin alterar la trama ni los datos.
- Integracion en pipelines de generacion: colocar el adaptador como etapa de post-proceso tras un generador cuyo estilo no se controla, con carga en 4 bits para reducir requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion se realizo con decodificacion greedy y `max_new_tokens=400`, pero no incluye tablas de metricas ni comparaciones numericas.

## Requisitos de hardware

- El adaptador pesa 0,4 GB; requiere cargar ademas el modelo base Sailor2-8B-Chat (8B parametros).
- En bfloat16, el modelo base de 8B necesita aproximadamente 16 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache.
- En 4 bits (nf4), documentado en la model card, el conjunto base + adaptador cabe en torno a 5-6 GB de VRAM, lo que permite ejecucion en GPUs de consumo como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090.
- GPUs de datacenter recomendadas para mayor throughput: A100, H100 o L40S.
- Opciones de despliegue: transformers + peft (documentado), con posibilidad de exportar a otros runners; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada (adaptadores de reescritura en vietnamita o modelos de estilo sobre Sailor2). Se indica "no disponible".

## Limitaciones y advertencias

- No es un modelo de traduccion, resumen, verificacion de hechos ni generacion de contenido nuevo desde un brief: solo edita o reestructura un borrador existente.
- No verifica la veracidad del texto; preserva los hechos tal como aparecen, incluidos posibles errores del borrador.
- Riesgo de alucinacion: aunque las instrucciones prohiben anadir detalles, no hay garantia absoluta de que no introduzca cambios sutiles en textos largos.
- Solo soporta vietnamita; no se documenta comportamiento en otros idiomas.
- Longitud de contexto no especificada en la informacion; textos muy largos pueden exceder la ventana heredada del base.
- Requiere el modelo base sail/Sailor2-8B-Chat y su plantilla de chat; el adaptador no funciona de forma autonoma.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Sailor2-8B-Chat.
- El ajuste de evaluacion es greedy con `max_new_tokens=400`; usos con sampling o longitudes mayores pueden degradar la calidad.
- Modelo con muy poca traccion (57 descargas, 1 like) y sin benchmarks publicados: validar en el dominio propio antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoangquocvietuet/sailor2-8b-viet-unwrap-v7
- Modelo base: https://huggingface.co/sail/Sailor2-8B-Chat
