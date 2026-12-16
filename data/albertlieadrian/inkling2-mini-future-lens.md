# albertlieadrian/inkling2-mini-future-lens

## Resumen
Inkling 2 Mini future lens (v1) es un conjunto de traductores lineales de baja graduacion (rank 128) entrenados para leer estados internos del modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura en bucle (looped transformer) en el que las capas 6 a 17 se ejecutan tres veces, de modo que un token atraviesa 48 visitas de capa (0 a 47). El artefacto lo publica el usuario albertlieadrian en Hugging Face como parte de la Looped Lens Challenge organizada por NDIF, y no es un modelo generativo autonomo: son pesos auxiliares que se aplican sobre las activaciones del modelo base para proyectarlas al espacio de logits.

Cada traductor lee un unico estado en una visita concreta, en el ultimo token del prompt, concretamente la entrada de la subcapa MoE de esa visita (`post_attention_layernorm.input`), y la transforma mediante un mapa afino de baja graduacion `y = x + U (V x) + b` seguido de la normalizacion final y el unembedding del propio Inkling 2 Mini. El objetivo de entrenamiento es que la lectura reproduzca la distribucion del modelo sobre el primer token de contenido de su respuesta (un "future lens"), es decir, el token que aparece justo despues del token de control de chat.

Su relevancia es de investigacion en interpretabilidad: permite inspeccionar que informacion esta ya codificada en capas intermedias de un transformer en bucle antes de que el modelo emita su respuesta, y comparar visitas tempranas y tardias del mismo bloque. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Traductor afino de baja graduacion (rank 128) sobre estados de un transformer en bucle (Inkling 2 Mini) |
| Parametros totales | No disponible (pesos auxiliares U, V, b por traductor; rank 128) |
| Parametros activos | No aplica (no es MoE; el modelo base si lo es) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos almacenados en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`future_lens_v1.safetensors`, `lens_v2.safetensors`) |

## Arquitectura y entrenamiento
El modelo base, Inkling 2 Mini, es un transformer en bucle: las capas 6 a 17 se ejecutan tres veces, lo que produce 48 visitas de capa numeradas de 0 a 47. Cada traductor es un mapa afino de baja graduacion de rango 128, `y = x + U (V x) + b`, que se aplica a la entrada de la subcapa MoE de una visita concreta en el ultimo token del prompt. Esa entrada es la mezcla de atencion de profundidad que la capa construye a partir de los bloques completados y del bloque activo, con el mensaje de la pasada anterior incorporado mediante una compuerta. Tras el mapa afino se aplican la normalizacion final y el unembedding del propio modelo base para obtener logits.

La version v1 incluye dos traductores: `mlp_in.34` (visita 34, capa 10, pasada 3) y `mlp_in.44` (visita 44, capa 20, bloque final). El entrenamiento uso aproximadamente 6.000 prompts: preguntas de dominio abierto de `nq_open` en el formato de chat del modelo, preguntas aritmeticas aleatorias y prefijos de frases de `wikitext-103`, sin incluir preguntas del propio reto. El objetivo son las 256 probabilidades logaritmicas mas altas del modelo en la posicion objetivo, renormalizadas. Se entrenaron 3 epocas con AdamW (lr 2e-3, weight decay 1e-4) y entropia cruzada frente al objetivo, con un 10% reservado para validacion; la entropia cruzada en validacion bajo de aproximadamente 25 a 3,7 nats. Los pesos se almacenan en bfloat16.

La version v2, en `lens_v2.safetensors`, amplia el conjunto a cinco traductores de rango 128: `future_mlp_in.34` y `future_mlp_in.44` (entrada MoE, primer token de contenido de la respuesta), `future_act_in.45` (visita 45, capa 21, bloque activo, mismo objetivo) y dos traductores de concepto, `concept_mlp_in.27` (visita 27, capa 15, pasada 2) y `concept_mlp_in.33` (visita 33, capa 9, pasada 3), entrenados solo con wikitext para predecir el conjunto de palabras limpias situadas a menos de cuatro palabras de la palabra actual, con un 15% de palabras de entrada corrompidas con erratas aleatorias para que la lente aprenda a nombrar la palabra pretendida.

## Capacidades
- Lectura de estados internos: proyecta la activacion de una visita concreta del transformer en bucle al espacio de logits del modelo base.
- Prediccion del primer token de contenido de la respuesta (future lens) a partir de estados intermedios, antes de que el modelo genere.
- Prediccion de contexto lexico local (traductores de concepto en v2): palabras cercanas a la palabra actual, robusta frente a erratas inyectadas.
- Comparacion entre visitas: permite contrastar capas y pasadas distintas (por ejemplo, visita 34 frente a visita 44) sobre el mismo prompt.
- No es un modelo generativo: no produce texto por si mismo, no soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingues propias.
- No dispone de modo de pensamiento ni de capacidades de vision o audio.

## Casos de uso
- Investigacion en interpretabilidad mecanica: aplicar el traductor a la visita 34 o 44 de un prompt y comparar la distribucion leida con los logits reales del modelo, para medir cuanto de la respuesta final esta ya decidido en capas intermedias.
- Analisis de transformers en bucle: usar las visitas 34 (capa 10, pasada 3) y 44 (capa 20) para estudiar como evoluciona la representacion a lo largo de las pasadas repetidas de las capas 6 a 17.
- Deteccion temprana de respuestas: en un pipeline de evaluacion, leer el primer token de contenido previsto antes de ejecutar la generacion completa, lo que permite descartar prompts o clasificar respuestas sin coste de decodificacion.
- Auditoria de sesgos y contenido: inspeccionar que token predice la lente en estados intermedios para identificar sesgos latentes antes de que aparezcan en la salida final.
- Estudio de representaciones lexicas: con los traductores de concepto de la v2, analizar si el modelo codifica el contexto de una palabra (ventana de cuatro palabras) en las visitas 27 y 33, incluso con erratas en la entrada.
- Reproduccion de resultados del Looped Lens Challenge: ejecutar los traductores sobre los prompts del reto para comparar metodologias de lectura de estados en modelos con arquitectura en bucle.
- Docencia y formacion: ilustrar con un caso real y reproducible como se construye una sonda lineal de baja graduacion sobre las activaciones de un LLM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la evolucion de la entropia cruzada en validacion durante el entrenamiento de la v1: de aproximadamente 25 a 3,7 nats en 3 epocas con un 10% de datos reservados.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma aislada; el traductor es un mapa de rango 128 (matrices U y V de dimension oculta por 128 y vector b), por lo que su huella es minima frente al modelo base.
- El coste real lo determina Inkling 2 Mini: es necesario cargar el modelo base para obtener las activaciones de la visita y aplicar la normalizacion final y el unembedding.
- GPU recomendadas: no disponibles en la informacion proporcionada; dependen del modelo base.
- Cabe en GPU de consumo: el traductor en si si; el modelo base no se especifica.
- Opciones de despliegue: carga directa con `safetensors.torch.load_file` en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye otros traductores o lentes comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias
- No es un modelo generativo autonomo: requiere el modelo base thinkingmachines/Inkling-2-Mini y acceso a las activaciones internas de la visita correspondiente.
- Los traductores estan ajustados a un objetivo concreto (primer token de contenido de la respuesta o palabras cercanas en wikitext); fuera de ese regimen su lectura puede no ser fiable.
- El entrenamiento de la v1 uso aproximadamente 6.000 prompts de `nq_open`, aritmetica aleatoria y `wikitext-103`; la generalizacion a otros dominios o formatos no esta documentada.
- Los traductores de concepto de la v2 se entrenaron solo con wikitext, por lo que su comportamiento en otros generos textuales es incierto.
- Riesgo de alucinacion: la lente refleja la distribucion del modelo base, por lo que hereda sus errores y sesgos; no corrige ni filtra.
- Idiomas soportados: no disponible; el entrenamiento documentado es en ingles (`nq_open`, `wikitext-103`).
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el modelo base puede tener condiciones propias que deben verificarse.
- Repositorio sin descargas ni likes y con fecha de creacion reciente (25 de noviembre de 2026): no hay evidencia de uso en produccion ni de validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/albertlieadrian/inkling2-mini-future-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
- Repositorio del reto: https://github.com/ndif-team/looped-lens-challenge
