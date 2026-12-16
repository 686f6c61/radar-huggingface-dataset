# alibayram/magibu-melez-mlx-4bit

## Resumen

Magibu Melez (variante MLX 4-bit) es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por el usuario alibayram y publicado en Hugging Face. Se trata de una cuantizacion en 4 bits del modelo base `alibayram/magibu-melez`, empaquetada en formato MLX para su ejecucion en hardware Apple Silicon a traves de la libreria `mlx` y `mlx-vlm`.

El modelo emplea una arquitectura hibrida que combina capas Mamba (concretamente Mamba-3) con componentes transformer, orientada a tareas conversacionales y de comprension conjunta de imagen y texto. Su ambito linguistico declarado cubre turco (tr) e ingles (en), lo que lo posiciona como una propuesta poco habitual en el ecosistema open source: un modelo multimodal con soporte nativo de turco y arquitectura basada en space state models en lugar de atencion pura.

Su relevancia actual radica en dos factores: por un lado, la adopcion de arquitecturas hibridas Mamba/transformer, que buscan reducir el coste cuadratico de la atencion en contextos largos; por otro, la disponibilidad de una version cuantizada en 4 bits para MLX, que facilita su despliegue en equipos con memoria unificada de Apple. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-3 + transformer (tags: mamba, mamba-3, hybrid) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como hibrido con componentes Mamba y Mamba-3, lo que sugiere una columna vertebral de space state models combinada con capas de atencion o proyecciones multimodales propias de un modelo vision-language. La libreria declarada es `mlx` y el pipeline es `image-text-to-text`, con la etiqueta adicional `mlx-vlm`, lo que confirma que el modelo procesa imagenes y texto de forma conjunta y genera texto como salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla de la propia arquitectura hibrida. Esta ficha es una cuantizacion 4-bit del modelo base `alibayram/magibu-melez`, por lo que hereda su arquitectura y capacidades, con la perdida de precision inherente a la cuantizacion.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Comprension de imagenes y respuesta textual a partir de entradas imagen-texto (pipeline image-text-to-text).
- Razonamiento multimodal basico: descripcion de imagenes, respuesta a preguntas sobre contenido visual.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Ejecucion optimizada en Apple Silicon mediante MLX y mlx-vlm.
- No se declara soporte explicito de tool calling, function calling ni modos de razonamiento extendido (thinking).
- No se declara soporte de audio ni de video.

## Casos de uso

- Asistente visual en turco para aplicaciones moviles o de escritorio en macOS: el modelo puede recibir una imagen y una pregunta en turco y devolver una respuesta textual, aprovechando su soporte nativo de ese idioma y su ejecucion local via MLX.
- Descripcion automatica de imagenes en flujos de accesibilidad: integrado en una app de Apple Silicon, genera descripciones textuales de fotografias para usuarios con discapacidad visual, sin depender de servicios en la nube.
- Moderacion de contenido visual con contexto textual: el modelo puede analizar una imagen junto con un texto de acompanamiento para clasificar o resumir su contenido en entornos donde la privacidad exige inferencia local.
- Prototipado de agentes multimodales en investigacion: al ser un modelo pequeno cuantizado a 4 bits, sirve como banco de pruebas para estudiar el comportamiento de arquitecturas hibridas Mamba/transformer en tareas vision-language.
- Extraccion de informacion de documentos escaneados: dado un recorte de factura o formulario y una instruccion en turco o ingles, el modelo puede devolver los campos relevantes en texto estructurado.
- Chat conversacional con imagenes en entornos educativos: tutoria donde el estudiante sube una foto de un ejercicio y el modelo responde en turco explicando el contenido.
- Evaluacion comparativa de cuantizacion: util para medir la degradacion de calidad entre el modelo base y su version 4-bit en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El tamano del repositorio es de 56,2 GB, aunque el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Al estar en formato MLX 4-bit, el modelo esta pensado para ejecutarse en Apple Silicon (series M1, M2, M3, M4) con memoria unificada.
- No se dispone de estimaciones fiables de VRAM para GPU NVIDIA; la cuantizacion 4-bit reduce el requisito respecto al modelo base, pero no se publica la cifra exacta.
- Opciones de despliegue: libreria `mlx` y `mlx-vlm` en macOS. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de parametros para establecer una comparativa cuantitativa fiable con alternativas de la misma categoria. Como referencia cualitativa, los modelos multimodales open source habituales (por ejemplo, familias tipo LLaVA o Qwen-VL) emplean arquitecturas transformer puras con atencion completa, mientras que Magibu Melez se distingue por su componente Mamba-3 y por su soporte nativo de turco. No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- La cuantizacion 4-bit introduce perdida de precision respecto al modelo base; no se publican metricas de degradacion.
- Cobertura linguistica limitada a turco e ingles; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos generativos; en tareas visuales puede describir elementos no presentes en la imagen.
- La licencia Apache 2.0 permite uso comercial, pero el acceso gated y la ausencia de documentacion sobre el dataset de entrenamiento introducen incertidumbre sobre obligaciones adicionales.
- No se declara soporte de tool calling ni de modos de razonamiento, lo que limita su uso en pipelines de agentes complejos.
- La ausencia de benchmarks publicados impide validar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/alibayram/magibu-melez-mlx-4bit
- Modelo base: https://huggingface.co/alibayram/magibu-melez
