# nasrellahkharroubi/DarijaDZ_Encoder

## Resumen

DarijaDZ Encoder es un modelo de lenguaje enmascarado (masked language model) de 101 millones de parámetros desarrollado por el autor nasrellahkharroubi, entrenado desde cero sobre comentarios de redes sociales argelinas y transcripciones de vídeos. Emplea una arquitectura de encoder Transformer bidireccional en el formato de ModernBERT (`ModernBertForMaskedLM`), con 12 capas, dimensión oculta de 768 y 12 cabezas de atención.

El modelo está diseñado para comprender dariya argelina (arq) en escritura árabe, en arabizi (dariya escrita con letras latinas y dígitos) y en texto con alternancia de códigos (code-switching). Su propósito principal es servir como base para ajuste fino (fine-tuning) en tareas de clasificación y comprensión de texto, no para generación.

Forma parte del proyecto DarijaDZ, un ecosistema abierto de recursos NLP para dariya argelina que incluye corpus, conjuntos de datos etiquetados, tokenizadores, embeddings y modelos. Su relevancia radica en cubrir un dialecto árabe poco representado en los modelos multilingües convencionales y en tratar de forma explícita el arabizi y la alternancia de códigos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer bidireccional estilo ModernBERT (`ModernBertForMaskedLM`), 12 capas, hidden size 768, 12 cabezas de atencion, embeddings posicionales rotatorios (RoPE), capas feed-forward GeGLU, pre-layer normalization |
| Parametros totales | 100.998.272 (aproximadamente 101M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (ventanas de entrenamiento de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | arq (dariya argelina), incluyendo arabizi y code-switching |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de ModernBERT: un encoder Transformer bidireccional con 12 capas, dimension oculta de 768, 12 cabezas de atencion, embeddings posicionales rotatorios, capas feed-forward GeGLU y normalizacion previa a cada capa. La eleccion del tamano se baso en experimentos de leyes de escala al estilo Chinchilla (Hoffmann et al., 2022) realizados sobre modelos pequenos de dariya; la perdida seguia mejorando tanto con datos como con parametros en los mayores tamanos probados, por lo que el tamano final lo determinaron los datos y el computo disponibles.

Los datos de entrenamiento proceden de comentarios de YouTube y TikTok, transcripciones automaticas de videos de YouTube argelinos y arabizi sintetico generado por un modelo de transliteracion propio. Tras seleccion, el corpus de entrenamiento comprende 92,08M de tokens por epoca en 195.996 ventanas de 512 tokens. El preprocesado incluye limpieza basada en reglas, como maximo dos copias de cualquier texto y eliminacion de casi duplicados con MinHash. En cuanto a datos personales, solo se usa el texto sin nombres de usuario, identificadores ni direcciones de pagina; las menciones y enlaces se sustituyen por marcadores y se descartan comentarios con secuencias de nueve o mas digitos. No se menciona el uso de RLHF ni DPO. El tokenizador es un modelo SentencePiece unigram de 20.000 piezas convertido a `tokenizer.json`, con el archivo original incluido como `unigram_20000.model`.

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) sobre texto en dariya argelina.
- Comprension de dariya en escritura arabe, en arabizi (letras latinas y digitos) y en texto con alternancia de codigos.
- Extraccion de caracteristicas y representaciones de texto tras ajuste fino.
- Base para ajuste fino en clasificacion de texto: analisis de sentimiento, identificacion de dialecto, clasificacion de temas.
- Base para ajuste fino en tareas a nivel de token sobre texto de redes sociales argelinas.
- Investigacion sobre arabizi, alternancia de codigos y ortografia no estandar.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un encoder, no un modelo de chat o completado.

## Casos de uso

- Analisis de sentimiento en comentarios de redes sociales: ajustando una cabeza de clasificacion sobre el encoder, se pueden clasificar comentarios de YouTube y TikTok en dariya, tanto en arabe como en arabizi, gracias a que el modelo fue entrenado sobre ese dominio concreto.
- Identificacion de dialecto y deteccion de alternancia de codigos: el modelo puede ajustarse para distinguir dariya argelina de otras variantes y detectar fragmentos en arabizi dentro de un mismo texto, un caso frecuente en redes sociales magrebies.
- Moderacion de contenido en plataformas: clasificacion de comentarios en dariya para detectar toxicidad o temas sensibles, usando la ventana de 512 tokens y el preprocesado de menciones y enlaces del propio modelo.
- Extraccion de caracteristicas para busqueda y agrupacion: tras ajuste fino, las representaciones del encoder pueden alimentar sistemas de agrupacion de comentarios o recuperacion de informacion en dariya.
- Investigacion linguistica sobre ortografia no estandar: el modelo y su tokenizador unigram permiten estudiar la variabilidad ortografica del arabizi y la alternancia de codigos en corpus reales.
- Clasificacion de temas en transcripciones de video: ajustando el modelo sobre transcripciones de YouTube argelinas, se pueden etiquetar videos por tematica, aprovechando que el entrenamiento incluyo transcripciones automaticas de ese origen.

## Benchmarks y rendimiento

La model card declara las metricas `f1` y `accuracy` como metricas del modelo, pero no se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 101M de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,4 GB de pesos, segun el tamano del repositorio.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible de forma explicita, aunque el tamano de pesos (0,4 GB en el repositorio) sugiere que cabe en GPU de consumo; no se confirma en la informacion.
- Opciones de despliegue: libreria `transformers` (requiere version 4.48 o superior para soporte de ModernBERT); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia de categoria, el propio modelo se enmarca en la familia de encoders ModernBERT, pero no se ofrecen datos de comparacion con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generacion de texto, chat ni completado.
- No sirve para similitud de frases ni recuperacion sin entrenamiento adicional.
- No debe usarse para identificar o perfilar personas ni para tomar decisiones automatizadas sobre ellas.
- No se evaluo en otros dialectos arabes ni en arabe formal, por lo que su rendimiento fuera de la dariya argelina no esta garantizado.
- Sesgos conocidos: no disponible.
- Riesgo de alulcinacion: no aplica directamente al ser un encoder, pero las predicciones de fill-mask pueden ser incorrectas; no se documenta tasa de error.
- Limitaciones de contexto: ventana de 512 tokens.
- Restricciones de licencia: cc-by-4.0 permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo fue entrenado con texto limpio; para mejores resultados conviene aplicar las reglas de limpieza del autor (eliminar diacriticos arabes, sustituir enlaces por `[URL]` y menciones por `[MENTION]`). Los nombres, direcciones de correo y telefonos escritos con espacios no se eliminan especificamente. La cabeza de clasificacion nueva debe ajustarse antes de usarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nasrellahkharroubi/DarijaDZ_Encoder
- Dataset DarijaDz: https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz
- Blog de ModernBERT: https://huggingface.co/blog/modernbert
- Paper de leyes de escala (Hoffmann et al., 2022): https://proceedings.neurips.cc/paper_files/paper/2022/hash/c1e2faff6f588870935f114ebe04a3e5-Abstract-Conference.html
