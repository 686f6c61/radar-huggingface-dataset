# heabsy/Qwen3.8-27B-Uncensored-NVFP4

## Resumen

Qwen3.8-27B-Uncensored-NVFP4 es una cuantizacion en NVFP4 (formato de coma flotante de 4 bits de NVIDIA, integrado en ModelOpt) del modelo heabsy/Qwen3.8-27B-Uncensored, un modelo multimodal de tipo image-text-to-text construido sobre la familia arquitectonica qwen3_5 y publicado por el usuario heabsy. El modelo base es una variante "uncensored" (sin los filtros de rechazo habituales del modelo original) de 27.781 millones de parametros, y esta version concreta reduce el peso a unos 23,8 GB en el repositorio para facilitar su despliegue en hardware con memoria limitada.

El modelo resuelve el problema de servir un LLM multimodal de ~28B en GPUs con poca VRAM: la cuantizacion NVFP4 permite ejecutar el modelo con un coste de memoria notablemente inferior al de los pesos en BF16, manteniendo las capacidades declaradas de razonamiento, tool calling y contexto largo. La ficha del repositorio lo etiqueta como "reasoning", "tool-calling" y "long-context", lo que lo situa en el segmento de modelos orientados a agentes y tareas de razonamiento multi-paso.

Es relevante ahora porque combina tres tendencias del ecosistema open source: modelos multimodales de tamano medio, cuantizaciones de 4 bits nativas para aceleradores modernos y variantes sin censura para investigacion. No obstante, el acceso es restringido (gated) y la licencia es propietaria (heabsy-model-license), lo que condiciona su uso en produccion. La informacion publica disponible es muy escasa: apenas 4 descargas y ningun "like" en el momento de la consulta, y no se han publicado resultados de benchmarks ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (image-text-to-text), familia qwen3_5 |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la etiqueta indica "long-context") |
| Tipos de cuantizacion | NVFP4 (4 bits, ModelOpt); el repositorio se etiqueta como "8-bit" en los tags de Hugging Face, dato contradictorio con el nombre del modelo |
| Idiomas soportados | ingles y multilingue (segun tags) |
| Licencia | heabsy-model-license (licencia "other", propietaria) |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 23,8 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Modelo base | heabsy/Qwen3.8-27B-Uncensored |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta qwen3_5, que sugiere una arquitectura transformer derivada de la familia Qwen 3.5, con soporte multimodal de entrada (image-text-to-text). El modelo es una cuantizacion del checkpoint heabsy/Qwen3.8-27B-Uncensored, por lo que su entrenamiento corresponde al del modelo base: no se han publicado en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste fino adicional. Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento explicitos) mas alla de las etiquetas "reasoning" y "tool-calling".

La innovacion principal de esta version concreta es la cuantizacion NVFP4 mediante ModelOpt de NVIDIA, un formato de 4 bits con escalas por bloque disenado para aprovechar los tensor cores de las GPU Blackwell y Hopper. Esto reduce el peso de los pesos a aproximadamente una cuarta parte de lo que ocuparian en BF16, a costa de una perdida de precision que no se ha cuantificado publicamente. No se dispone de informacion sobre el proceso de calibracion ni sobre que capas se cuantizaron.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Razonamiento explicito ("reasoning" en los tags), presumiblemente con etiquetas think, aunque no se documenta el formato exacto.
- Tool calling / function calling, segun la etiqueta "tool-calling".
- Procesamiento de imagenes y texto (pipeline image-text-to-text): el modelo acepta entradas visuales junto a texto.
- Contexto largo, segun la etiqueta "long-context" (longitud concreta no disponible).
- Capacidades multilingues declaradas, con ingles como idioma principal.
- Variante "uncensored": el modelo base elimina o relaja los filtros de rechazo, lo que permite respuestas sobre temas que el modelo original declinaria.
- No se documentan capacidades de audio, video ni generacion de imagenes.

## Casos de uso

- Asistente conversacional multi-turno: el modelo puede mantener dialogos largos gracias a su ventana de contexto extendida (longitud exacta no publicada), adecuado para chat de soporte o asistentes personales.
- Analisis de documentos con imagenes: al aceptar entradas image-text-to-text, puede extraer informacion de capturas, diagramas o formularios combinados con instrucciones en texto.
- Automatizacion de agentes con tool calling: su soporte de function calling permite integrarlo en pipelines donde el modelo decide que herramienta invocar (APIs, busquedas, calculadoras) dentro de flujos multi-paso.
- Generacion de codigo asistida: aunque no se documenta un benchmark de codigo, la etiqueta de razonamiento y tool calling lo hace utilizable en asistentes de programacion que necesitan consultar documentacion o ejecutar herramientas.
- Investigacion sobre alineacion y censura: al ser una variante uncensored, sirve para estudiar el comportamiento de modelos sin filtros de rechazo y comparar respuestas frente al modelo original.
- Despliegue en hardware con VRAM limitada: la cuantizacion NVFP4 permite servir un modelo de ~28B en GPUs de 24-48 GB, habilitando prototipos en estaciones de trabajo con RTX 4090 o A6000.
- Procesamiento por lotes de contenido multimodal: clasificacion o resumen de imagenes y texto en pipelines offline donde el throughput importa mas que la latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 23,8 GB en NVFP4, por lo que se necesita al menos ~24 GB de VRAM para cargar los pesos, mas overhead de cache KV y activaciones (estimacion no publicada).
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 50) para aprovechar NVFP4 de forma nativa; Hopper (H100, H200) con soporte parcial; A100 y RTX 4090 requieren kernels de dequantizacion y pierden parte de la ventaja del formato.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) de forma ajustada y en RTX 5090 (32 GB) con mayor margen, siempre que el runtime soporte NVFP4.
- Opciones de despliegue: transformers con ModelOpt; vLLM y TensorRT-LLM si incorporan soporte para NVFP4 en la version usada; llama.cpp y Ollama no soportan NVFP4 de forma nativa y requeririan reconvertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| heabsy/Qwen3.8-27B-Uncensored-NVFP4 | ~27,8B | no disponible | heabsy-model-license (propietaria) | gated | Cuantizacion NVFP4, multimodal |
| heabsy/Qwen3.8-27B-Uncensored (base) | ~27,8B | no disponible | no disponible | no disponible | Pesos sin cuantizar del que deriva |
| Qwen2.5-VL-32B-Instruct | ~32B | 128K (segun model card publica de Qwen) | Apache 2.0 | publica | Alternativa multimodal open source de tamano comparable |
| Gemma 3 27B | ~27B | 128K (segun model card publica de Google) | Gemma license | publica | Alternativa multimodal de tamano similar con licencia permisiva |

La comparacion con Qwen2.5-VL-32B y Gemma 3 27B se basa en caracteristicas publicas de esos modelos; no se dispone de comparaciones de rendimiento directas con el modelo de heabsy.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia propietaria (heabsy-model-license): no es una licencia open source reconocida; el uso comercial requiere revisar los terminos, que no se detallan en la informacion disponible.
- Variante uncensored: puede generar contenido inapropiado, ofensivo o inseguro; no es apta para aplicaciones de cara al publico sin capas de moderacion adicionales.
- Cuantizacion NVFP4: la perdida de precision frente al modelo base no esta documentada; puede degradar tareas sensibles a la precision como matematicas o codigo.
- Contradiccion en los metadatos: el nombre indica NVFP4 (4 bits) pero los tags incluyen "8-bit"; conviene verificar el formato real de los tensores antes de desplegar.
- Datos de uso minimos (4 descargas, 0 likes): no hay evidencia de comunidad ni de validacion independiente.
- Riesgo de alucinacion no evaluado: no se han publicado evaluaciones de fidelidad ni de sesgos.
- Idiomas: aunque se declara multilingue, solo el ingles esta confirmado; el rendimiento en castellano no esta documentado.
- Contexto: la etiqueta "long-context" no especifica la longitud real; no se debe asumir una ventana concreta sin verificarla.

## Enlaces

- Hugging Face: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/heabsy/Qwen3.8-27B-Uncensored
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales sobre este modelo.
