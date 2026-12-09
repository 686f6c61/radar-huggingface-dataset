# hoangquocvietuet/sailor2-8b-viet-unwrap

## Resumen

sailor2-8b-viet-unwrap es un adaptador QLoRA publicado por el usuario hoangquocvietuet sobre el modelo base sail/Sailor2-8B-Chat, desarrollado por el grupo Sailor (Sail Research). Su proposito es muy concreto: reescribir parrafos en vietnamita que suenan "a maquina" para que lean como escritos por una persona nativa, alterando el minimo numero de fragmentos posible y preservando intactos todos los hechos, cifras y nombres propios. Si el texto ya suena natural, el adaptador debe devolverlo sin cambios.

El adaptador se presenta como la entrega del autor a la competicion White Circle Halo, en la pista ft-hf. La version enviada es la 3b, entrenada durante 3 epocas sobre el split v3 del dataset hoangquocvietuet/viet-unwrap-vi, que cubre seis registros: narrativa, noticia, blog, foro, publicacion en red social y comentario en red social. Las versiones 1, 2 y 3a se conservan como puntos de comparacion documentados.

Es relevante porque aborda una tarea de edicion estilistica fina (text rewriting con restriccion de fidelidad factual) en un idioma de recursos medios como el vietnamita, y lo hace mediante un adaptador ligero (0,7 GB de repositorio) que se monta sobre un modelo de 8B ya existente, sin necesidad de reentrenar el modelo completo. El interes practico esta en su uso como corrector de estilo para borradores generados por LLM antes de publicarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre transformer decoder-only Sailor2-8B-Chat |
| Parametros totales | 8B en el modelo base; el adaptador anade un subconjunto LoRA (no se detalla el numero exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Sailor2-8B-Chat) |
| Tipos de cuantizacion | QLoRA implica cuantizacion del base durante el entrenamiento; no se detallan formatos de cuantizacion de inferencia publicados |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre sail/Sailor2-8B-Chat, un modelo decoder-only de 8B parametros. El adaptador modifica el modelo base mediante matrices de bajo rango (LoRA) y se carga con la libreria PEFT. La generacion se evalua con decodificacion greedy (do_sample=False, num_beams=1, max_new_tokens=400), lo que sugiere que el autor prioriza la reproducibilidad y la fidelidad sobre la diversidad creativa.

El dataset de entrenamiento, hoangquocvietuet/viet-unwrap-vi (v3), contiene 14.242 filas de entrenamiento y 1.497 de desarrollo. Se compone de cinco tipos de fila: reuse (6.684, parrafo humano real emparejado con su reescritura automatica devuelta al original), soc (2.463, reescritura sintetica con voz de LLM de publicaciones y comentarios sociales emparejada de vuelta al texto humano), keep (3.573, texto ya natural donde el target es identico al draft, para entrenar el no-op), t1 (1.079, borrador de profesor generado desde notas factuales compactas en ingles) y t2 (443, texto humano con un "tell" inyectado y verificado por un escaner, conservado solo si un verificador confirma que no cambio ningun hecho). Las filas sociales representan el 25,94% del total de entrenamiento. La version 3 incorpora dos filtros opcionales sobre los pares sociales del split de entrenamiento que exigen conservacion de numeros y nombres propios.

## Capacidades

- Reescritura estilistica en vietnamita: transforma texto con voz de maquina en prosa que suena humana, limitando los cambios al minimo necesario.
- Preservacion de fidelidad: mantiene hechos, cifras y nombres propios del borrador original.
- Modo no-op: si el texto ya es natural, lo devuelve sin modificar.
- Cobertura de seis registros: narrativa, noticia, blog, foro, publicacion en red social y comentario en red social.
- Salida limpia: devuelve unicamente el parrafo reescrito, sin explicaciones ni texto adicional.
- Conversacional de un solo turno: usa una unica intervencion de usuario con la plantilla de chat de Sailor2.
- No soporta (por diseno): traduccion, resumen, verificacion de hechos ni generacion de contenido nuevo.

## Casos de uso

- Correccion de estilo de borradores generados por LLM: un pipeline que produce articulos con un modelo grande puede pasar el texto por este adaptador antes de publicarlo, para eliminar giros que delatan la generacion automatica y conservar cifras y nombres.
- Moderacion y humanizacion de comentarios en plataformas sociales: dado un comentario sintetico o demasiado formal, el adaptador lo reescribe en un registro de comentario de red social manteniendo la opinion del autor original.
- Preparacion de publicaciones para blogs corporativos: el equipo de contenido redacta con asistencia de IA y luego aplica el adaptador en registro blog para que el texto final tenga voz de autor.
- Redaccion de noticias a partir de notas factuales: el adaptador puede procesar borradores generados desde notas compactas (tipo t1 del dataset) para darles un tono de noticia natural sin alterar datos.
- Adaptacion de textos de foro y comunidad: en foros tecnicos o de soporte, reescribir respuestas generadas automaticamente para que encajen con el tono coloquial del hilo.
- Limpieza de textos narrativos en proyectos editoriales: escritores que usan IA para primeros borradores pueden pasar el resultado por el adaptador en registro narrativo para acercarlo a su propia voz antes de la edicion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,7 GB, pero requiere cargar el modelo base Sailor2-8B-Chat completo; en bfloat16 esto supone aproximadamente 16 GB de pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para despliegue en bfloat16 sin cuantizar. En GPUs de consumo, una RTX 4090 (24 GB) puede alojar el modelo en bfloat16 con margen limitado, y una RTX 3090/4080 (16 GB) requeriria cuantizacion.
- Cabe en GPU de consumo: si, con cuantizacion de 8 o 4 bits del modelo base; en bfloat16 completo requiere al menos 24 GB.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), con posible integracion en vLLM o TGI si se fusiona el adaptador con el modelo base. llama.cpp/Ollama requeririan convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles. La evaluacion usa decodificacion greedy con max_new_tokens=400, lo que da una referencia de longitud de salida esperada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sailor2-8b-viet-unwrap | 8B (base) + adaptador | no disponible | Reescritura estilistica en vietnamita | apache-2.0 | Hugging Face (adaptador PEFT) |
| sail/Sailor2-8B-Chat | 8B | no disponible | Chat general multilingue (asiatico) | apache-2.0 | Hugging Face |
| Modelos de reescritura genericos (p. ej. instrucciones de estilo via prompt) | variable | variable | Reescritura via prompt sin entrenamiento especifico | variable | variable |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido: no sirve para traduccion, resumen, verificacion de hechos ni creacion de contenido nuevo; solo edita borradores existentes.
- Un solo idioma: unicamente vietnamita; no se garantiza comportamiento en otros idiomas.
- Un solo turno: el prompt de entrenamiento usa una unica intervencion de usuario; no esta disenado para conversaciones multi-turno.
- Registro "giai-thich": existe en el codigo del prompt pero no tiene filas de entrenamiento, por lo que su comportamiento en ese registro no esta validado.
- Riesgo de alucinacion: aunque el entrenamiento refuerza la preservacion de hechos, cifras y nombres, no hay garantia absoluta; conviene revisar la salida en contextos sensibles.
- Datos de entrenamiento con licencia mixta: el dataset hoangquocvietuet/viet-unwrap-vi es un paquete de licencias mixtas; el uso comercial del adaptador puede depender de los terminos de cada fuente recogidos en su model card.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que dificulta la comparacion objetiva.
- Versionado: la version enviada es la 3b; las versiones 1, 2 y 3a se conservan solo como referencia y los adaptadores de investigacion posteriores no se han publicado.
- Sin soporte declarado de tool calling ni agentes: la model card no menciona function calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoangquocvietuet/sailor2-8b-viet-unwrap
- Modelo base: https://huggingface.co/sail/Sailor2-8B-Chat
- Dataset de entrenamiento: https://huggingface.co/datasets/hoangquocvietuet/viet-unwrap-vi
