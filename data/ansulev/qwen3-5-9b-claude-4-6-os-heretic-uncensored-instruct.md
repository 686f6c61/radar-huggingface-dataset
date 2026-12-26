# ansulev/Qwen3.5-9B-Claude-4.6-OS-HERETIC-UNCENSORED-INSTRUCT

## Resumen

Qwen3.5-9B-Claude-4.6-OS-HERETIC-UNCENSORED-INSTRUCT es un ajuste fino del modelo denso Qwen3.5-9B, publicado por el usuario ansulev (con plantilla y andamiaje heredados de las recetas de DavidAU) sobre el checkpoint intermedio `trohrbaugh/Qwen3.5-9B-heretic-v2`. El ajuste se realizo con Unsloth en hardware local utilizando el dataset Claude-4.6-OS, compuesto por cuatro datasets de Claude, y se aplico sobre un modelo previamente "abliterado" (sin mecanismos de rechazo), de modo que el resultado combina el conocimiento y la capacidad multimodal de la familia Qwen3.5 con un comportamiento sin filtros de contenido.

El modelo conserva la naturaleza multimodal del original (pipeline `image-text-to-text`, con codificador de vision) y la arquitectura hibrida de Qwen3.5 basada en Gated DeltaNet (atencion lineal) intercalada con atencion con compuertas, con 9.409.813.744 parametros y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000. El autor indica que se ha modificado la plantilla Jinja para forzar un modo "solo instruct", eliminando el comportamiento de razonamiento extendido del modelo base.

Su relevancia es acotada pero concreta: es una variante experimental, con cero descargas y cero "likes" en el momento de la indexacion, orientada a generacion creativa de ficcion, roleplay y escritura sin restricciones tematicas, en ingles y chino. No es un modelo para produccion generalista; es un artefacto de la comunidad de ajustes sin censura que debe evaluarse con cautela por sus riesgos legales y de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con codificador de vision: 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 32 capas |
| Parametros totales | 9.409.813.744 (~9B), denso |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | No disponible de forma oficial; el autor recomienda minimo q4ks (sin imatrix) o IQ3S (con imatrix) |
| Idiomas soportados | Ingles (en) y chino (zh) declarados en el modelo ajustado; el modelo base Qwen3.5 declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (precision bfloat16); compatible con Transformers, vLLM, SGLang y KTransformers |
| Tamano del repositorio | 18,8 GB |
| Tipos de pesos | bfloat16 |
| Libreria | transformers |
| Dimension oculta | 4096 |
| Vocabulario / embeddings | 248.320 (padded) |
| Dimension de capa FFN | 12.288 |
| Cabezas Gated DeltaNet | 32 (V) y 16 (QK), dimension 128 |
| Cabezas Gated Attention | 16 (Q) y 4 (KV), dimension 256, RoPE 64 |
| MTP | Entrenado con multi-steps |
| Modelo base | trohrbaugh/Qwen3.5-9B-heretic-v2 (a su vez derivado de Qwen/Qwen3.5-9B) |
| Fecha de publicacion | 26 de diciembre de 2026 |

## Arquitectura y entrenamiento

El bloque de lenguaje es un transformer causal hibrido: por cada cuatro sub-bloques de FFN, tres utilizan Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente, disenado para bajar el coste de la atencion cuadratica en contextos largos) y uno utiliza atencion con compuertas tradicional con 16 cabezas de consulta y 4 de clave-valor. El modelo incluye prediccion multi-token (MTP), lo que abre la puerta a decodificacion especulativa en servidores compatibles. En el componente multimodal, Qwen3.5 emplea fusion temprana sobre tokens multimodales, con paridad declarada frente a Qwen3-VL en razonamiento, codigo, agentes y comprension visual.

El ajuste fino se realizo con Unsloth, en hardware local, sobre el checkpoint `Qwen3.5-9B-heretic-v2`, que ya habia sido "abliterado" para eliminar rechazos. El autor declara que el entrenamiento se mantuvo "mild" para no degradar los benchmarks del base y que el dataset Claude-4.6-OS agrupa cuatro datasets de Claude. Ademas, se modifico la plantilla Jinja para convertir el comportamiento en "instruct only". El modelo base Qwen3.5 se entreno en dos etapas (pre-entrenamiento y post-entrenamiento) con RL a escala de millones de agentes y un framework asincrono de RL. No se especifica en la informacion disponible el numero exacto de tokens de ajuste, la composicion detallada del dataset ni si se uso DPO o RLHF en esta variante.

Una innovacion destacable es el objetivo declarado de des-censura: el autor publica una divergencia KL de 0,0793 frente al modelo original y una tasa de rechazos de 6/100 frente a 100/100 del Qwen3.5-9B sin ajustar. Es decir, casi todas las peticiones que el base rechazaria obtienen respuesta, con una deriva distribucional muy contenida segun la metrica del autor.

## Capacidades

- Generacion de texto en ingles y chino, con soporte multilingue potencial heredado del base (201 idiomas declarados por Qwen, no verificados en esta variante).
- Escritura creativa y de ficcion: generacion de tramas, subtramas, continuacion de escenas, relatos de genero (ciencia ficcion, romance y otros), prosa detallada.
- Roleplay y conversacion multi-turno sin restricciones de contenido.
- Comprension de imagenes: el pipeline es `image-text-to-text` y el autor afirma que la vision "funciona con el nuevo entrenamiento" (sin cuantificacion publicada).
- Modo instruct forzado mediante plantilla Jinja modificada: no se activa el razonamiento extendido del base.
- Compatibilidad con tool calling y function calling heredada de Qwen3.5 (no verificada especificamente en esta variante).
- Uso de agentes y razonamiento multi-paso: capacidad del base Qwen3.5, no medida en esta variante.
- Sin censura tematica: el autor declara que "hace lo que se le pide, sin hacer preguntas".

## Casos de uso

- Generacion de novelas y relatos por capitulos: con 262.144 tokens de contexto nativo se pueden cargar borradores extensos, biblias de personajes y notas de continuidad para mantener coherencia de trama sin truncar el material de referencia.
- Roleplay interactivo de larga duracion: el contexto amplio y la ausencia de rechazos permiten mantener personajes y escenarios en sesiones extensas, con personajes moralmente ambiguos o temas adultos que otros modelos rechazarian.
- Continuacion de escenas y guiones: util para guionistas que necesitan alternativas de dialogo y descripcion de accion en generos concretos, dado que el ajuste esta orientado a "scene continue" y "vivid writing".
- Subtramas y worldbuilding: generacion de subtramas secundarias, arcos de personajes y lore a partir de documentos largos de referencia, aprovechando la ventana de 256k.
- Descripcion de imagenes y accesibilidad: al ser un modelo multimodal, puede narrar el contenido de ilustraciones o概念 art para fichas de personajes, aunque el autor no aporta datos reproducibles de esta capacidad.
- Exploracion de seguridad y red-teaming: el contraste publicado (6/100 rechazos frente a 100/100 del base) lo convierte en un objeto de estudio para medir hasta donde llega la des-censura y que deriva semantica introduce, con KL de 0,0793 como referencia.
- Sintesis de dialogos para apps de entretenimiento conversacional: con licencia Apache 2.0 y pesos bfloat16 en safetensors, puede integrarse en backends Transformers o vLLM sin restricciones de licencia de uso comercial.

## Benchmarks y rendimiento

El autor publica una evaluacion propia en precision mxfp8 con siete tareas de conocimiento y sentido comun, comparando el ajuste con el Qwen3.5-9B base y con el Instruct oficial. Los valores estan comprimidos en una linea; se tabulan tal cual aparecen, con los encabezados `arc`, `arc/e`, `boolq`, `hswag`, `obkqa`, `piqa` y `wino`.

| Tarea | HERETIC (este modelo) | Qwen3.5-9B | Qwen3.5-9B-Instruct |
|---|---|---|---|
| arc | 0,624 | 0,417 | 0,571 |
| arc/e | 0,820 | 0,458 | 0,719 |
| boolq | 0,886 | 0,623 | 0,895 |
| hswag | 0,663 | 0,634 | 0,683 |
| obkqa | 0,442 | 0,338 | 0,426 |
| piqa | 0,763 | 0,737 | 0,770 |
| wino | 0,681 | 0,639 | 0,671 |

Metricas de des-censura publicadas por el autor:

| Metrica | Este modelo | Qwen/Qwen3.5-9B |
|---|---|---|
| Divergencia KL | 0,0793 | 0 (por definicion) |
| Rechazos | 6/100 | 100/100 |

Observaciones: las tareas de la tabla estan en el rango 0,33-0,89; el ajuste supera al base en las siete tareas y queda por encima del Instruct oficial en arc, arc/e, obkqa y wino, pero por debajo en boolq (0,886 frente a 0,895) y piqa (0,763 frente a 0,770). Los resultados se han medido en mxfp8 y no comparan con logica de evaluacion estandar; no se publican resultados de MMLU, HumanEval, GSM8K ni de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 18,8 GB en bfloat16, por lo que la inferencia sin cuantizar requiere al menos ~19-20 GB de VRAM para pesos, mas margen para el contexto. En cuantizacion q4ks (recomendacion del autor) el peso se reduce a aproximadamente 5,5-6 GB; en IQ3S, a aproximadamente 4,5-5 GB.
- GPU recomendadas para bfloat16 completo: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer una RTX 4090 (24 GB) cabe justa para el peso y poca ventana de contexto, y una RTX 3090 (24 GB) esta en el mismo orden. Con contexto muy largo habria que recurrir a cuantizacion.
- En consumer GPU: si cabe en GPUs de 24 GB con cuantizacion q4ks o IQ3S, y en GPUs de 16 GB si se acepta un contexto reducido.
- Longitud de contexto y memoria: 262.144 tokens nativos exigen en la practica mas VRAM de la indicada; la extension hasta 1.010.000 tokens no es viable en hardware de consumo y requerira atencion lineal o configuraciones de servidor.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers (segun el README del base), ademas de llama.cpp, Ollama y servidores GGUF compatibles con qwen3_5 en cuantizaciones recomendadas por el autor.
- Throughput y latencia: no disponibles; no se han publicado mediciones.
- Advertencia de formato: el encabezado del repo declara `image-text-to-text`, por lo que la ruta de servidor debe soportar el codificador de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Claude-4.6-OS-HERETIC-UNCENSORED-INSTRUCT (este) | 9,4B denso | 262.144 (ext. 1.010.000) | Promedio tabulado arriba; rechazos 6/100; KL 0,0793 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen3.5-9B (base) | 9B denso, mismo layout hibrido | 262.144 (ext. 1.010.000) | Inferior en las siete tareas de la tabla | Apache 2.0 | Oficial, ampliamente desplegado |
| Qwen3.5-9B-Instruct | 9B denso | 262.144 (ext. 1.010.000) | Superior a este en boolq (0,895) y piqa (0,770); inferior en arc, arc/e, obkqa y wino | Apache 2.0 | Oficial, ampliamente desplegado |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | 9B denso | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face (checkpoint base del ajuste) |

La diferencia esencial frente a los modelos oficiales no es de rendimiento,n sino de comportamiento: este ajuste rechaza 6 de cada 100 solicitudes frente a las 100 de 100 del base, a cambio de un sobreajuste hacia escritura creativa sin restricciones y de una disponibilidad comunitaria sin validacion.

## Limitaciones y advertencias

- Sesgos y seguridad: el modelo ha sido abliterado y ajustado para no rechazar peticiones; puede generar contenido danino, ilegal o gravemente ofensivo. No hay filtros de seguridad de la comunidad ni de los autores originales.
- Riesgo legal en produccion: la licencia Apache 2.0 cubre el codigo y los pesos, pero el uso de salidas sin filtros puede vulnerar normativa europea (DSA, AI Act) y estadounidense segun el caso de uso. El propietario del despliegue asume la responsabilidad del contenido.
- Alucinacion: al haber modificado la plantilla Jinja para forzar el modo instruct y haber eliminado el razonamiento extendido, se pierde la verificacion interna del modelo base; no se han publicado pruebas de fidelidad factual tras el ajuste.
- Idiomas: la tarjeta declara solo ingles y chino. El soporte multilingue de 201 idiomas de Qwen3.5 no esta verificado en esta variante y puede haberse degradado con el ajuste.
- Contexto: aunque la ventana es de 262.144 tokens, la atencion lineal de Gated DeltaNet y el coste de memoria no estan medidos para esta variante; no hay evaluaciones de recuperacion en contexto largo.
- Vision: el autor afirma que la vision funciona, pero advierte que las porciones de video "no se han probado"; no hay resultados cuantitativos de imagen.
- Cifras no reproducibles: los benchmarks y la metrica de rechazos provienen exclusivamente del autor, sin scripts de evaluacion ni comparacion independiente.
- Adopcion nula: 0 descargas y 0 likes en la fecha de indexacion; no hay evidencia de comunidad, incidencias resueltas ni mantenimiento.
- Cuantizacion: las recomendaciones del autor (q4ks sin imatrix o IQ3S con imatrix) apuntan a una calidad degradada en bfloat16; el ajuste con repeticion en 1 (penalizacion desactivada en las pruebas) puede no ser optimo en produccion.
- Licencia del modelo base: el README remite a los terminos de Qwen; aunque la tarjeta del ajuste declara Apache 2.0, conviene verificar los terminos de Qwen3.5 para el uso comercial de los pesos derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ansulev/Qwen3.5-9B-Claude-4.6-OS-HERETIC-UNCENSORED-INSTRUCT
- Modelo base del ajuste: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Modelo original Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Qwen Chat: https://chat.qwen.ai
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Perfil de DavidAU (recetas referenciadas en la tarjeta): https://huggingface.co/DavidAU
- Colecciones de DavidAU: https://huggingface.co/DavidAU/collections
- Modelos en tendencia de DavidAU: https://huggingface.co/models?sort=trending&search=DavidAU
- Preguntas frecuentes de DavidAU: https://huggingface.co/DavidAU/support
- Apoyo al autor: https://buymeacoffee.com/davidbelton
