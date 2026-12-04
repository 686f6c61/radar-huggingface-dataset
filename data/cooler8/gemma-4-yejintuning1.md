# cooler8/Gemma-4-yejintuning1

## Resumen

Gemma-4-yejintuning1 es un modelo de lenguaje y vision de 29.901.352.796 parámetros (29,90B) derivado de google/gemma-4-31B-it y de VIDraft/JGOS-31B-Citizen-v2, publicado por el usuario cooler8 bajo el pipeline de post-entrenamiento denominado "Yejin". El modelo conserva la arquitectura Gemma 4 de 60 capas con atención deslizante y atención completa, y se distribuye ya empaquetado en FP8 dinámico con la librería compressed-tensors, lo que reduce el repositorio a 31,4 GB frente a los aproximadamente 60 GB que ocuparía en BF16.

Su propósito declarado es el razonamiento en coreano y el conocimiento de dominio: la model card indica un ajuste supervisado con LoRA en BF16 sobre trazas de razonamiento narrativo multi-salto, sentido común causal, licencias profesionales e historia y cultura coreanas, seguido de una fase de DPO anclado con pérdida NLL auxiliar. El resultado es un modelo conversacional orientado a coreano e inglés, con pipeline image-text-to-text, aunque el codificador visual se preserva en BF16 y el autor no documenta con detalle el uso multimodal.

Es relevante ahora porque ejemplifica una práctica creciente en la comunidad open source: adaptar un modelo base grande mediante reducción de anchura validada, ajuste fino eficiente y cuantización FP8 lista para servir, todo bajo licencia Apache 2.0. No obstante, se trata de un modelo con 22 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados en la información disponible, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 con 60 capas, bloques de atención deslizante (sliding_attention) y atención completa (full_attention), y capas GeGLU en el MLP |
| Parametros totales | 29.901.352.796 (29,90B) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso de vLLM fija max_model_len=8192 |
| Tipos de cuantizacion | FP8_DYNAMIC con compressed-tensors (canales simétricos, capas Linear del lenguaje cuantizadas); visión y embeddings preservados en BF16 |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 31,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de la familia Gemma 4 y mantiene intactas las 60 capas del transformer, los 60 bloques de atención (combinando atención deslizante y atención completa) y las normas residuales. La modificación estructural consiste en una reducción de anchura del 4,17 % en los canales intermedios GeGLU (de 21.504 a 20.608), seleccionando los canales de menor energía y compensando el error mediante mínimos cuadrados con validación Ridge/Cholesky sobre un conjunto de validación reservado; el autor reporta un error medio de reconstrucción MLP fuera de muestra del 1,3126 %. También se eliminan capas no utilizadas del codificador visual.

El post-entrenamiento se organiza en dos etapas. La primera es un ajuste LoRA en BF16 puro con r=32 y alpha=64 sobre datos coreanos de razonamiento narrativo multi-salto, sentido común causal, licencias profesionales e historia y cultura, con decontaminación estricta por n-gramas de 13 tokens (0 % de solapamiento declarado frente a KMMLU-Pro, CLIcK, Ko-MuSR, Com2, KMMLU, HAE-RAE y KoBEST). La segunda etapa aplica DPO anclado a límites duros con r=16 y alpha=32, combinando la pérdida DPO con 0,25 veces la pérdida NLL, y finaliza con el empaquetado W8A8 FP8. La model card no detalla el volumen total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con plantilla de chat propia (chat_template.jinja) calibrada para el modo de alta precisión nativo.
- Razonamiento multi-salto y sentido común causal, según los datos de ajuste declarados por el autor.
- Conocimiento de dominio en materia de licencias profesionales, historia y cultura coreanas.
- Pipeline image-text-to-text: el repositorio declara entrada de imagen y texto, con codificador visual preservado en BF16, aunque no se documentan ejemplos de uso multimodal.
- Modo de razonamiento (reasoning) etiquetado en los tags del repositorio; la model card no especifica el formato exacto de las etiquetas think.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue con vLLM y Transformers.
- No se documenta soporte explícito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Asistencia conversacional en coreano: el modelo puede mantener diálogos multi-turno con la plantilla de chat nativa y responder en registro formal coreano, adecuado para atención al usuario en mercados de habla coreana.
- Consulta de normativa profesional coreana: gracias al ajuste sobre trazas de licencias profesionales, puede emplearse como primer nivel de orientación en colegios profesionales o portales de trámites, siempre con revisión humana.
- Educación y divulgación de historia y cultura de Corea: útil para generar material didáctico o responder preguntas de usuarios sobre patrimonio, tradiciones y cronología, con verificación posterior de fuentes.
- Razonamiento multi-salto en analítica documental: para encadenar inferencias sobre varios pasajes de un informe en coreano, con temperatura 0 y max_tokens amplio como en el ejemplo de la model card.
- Procesamiento de documentos con imagen y texto: al declarar pipeline image-text-to-text, puede emplearse para extraer y describir contenido de capturas o formularios escaneados, aunque la falta de documentación multimodal exige validación previa.
- Servicio de inferencia en FP8 con vLLM: el empaquetado compressed-tensors permite desplegarlo en una GPU con memoria suficiente usando gpu_memory_utilization=0.90 y max_model_len=8192, reduciendo coste frente a BF16.
- Generación de borradores bilingües coreano-inglés: para localización de contenidos o resúmenes cruzados entre ambos idiomas en equipos de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 31,4 GB, por lo que se necesita al menos una GPU con 40 GB de memoria para cargar los pesos con margen para caché KV; en BF16 el requisito se duplicaría aproximadamente.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para el empaquetado FP8; una RTX 4090 de 24 GB no es suficiente para cargar el modelo completo sin offloading.
- Cabe en GPU de consumo: no de forma holgada; requeriría cuantizaciones adicionales (por ejemplo GGUF de 4 bits) no publicadas en el repositorio.
- Opciones de despliegue: vLLM (soportado explícitamente en el ejemplo de la model card) y Transformers; no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-yejintuning1 | 29,90B | No disponible (ejemplo con 8192) | Apache 2.0 | Hugging Face, FP8 | Ajuste coreano, sin benchmarks publicados |
| google/gemma-4-31B-it | 31B (aproximado) | No disponible | Apache 2.0 | Hugging Face | Modelo base original, sin ajuste coreano específico |
| VIDraft/JGOS-31B-Citizen-v2 | 31B (aproximado) | No disponible | No disponible | Hugging Face | Modelo base intermedio del que deriva el ajuste |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo entre estos modelos.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real en KMMLU, CLIcK, KoBEST u otras pruebas coreanas no está verificado de forma independiente.
- El proceso de reducción de anchura introduce un error de reconstrucción declarado del 1,3126 % en el MLP, que puede degradar sutilmente capacidades no cubiertas por el conjunto de validación.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en datos históricos, culturales y de licencias profesionales, donde el ajuste puede reforzar respuestas plausibles pero incorrectas.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- La capacidad multimodal se declara en el pipeline, pero no se documenta con ejemplos, por lo que su fiabilidad es incierta.
- El modelo tiene muy poca tracción (22 descargas, 0 likes) y fue creado en diciembre de 2026; no ha pasado por validación comunitaria.
- Aunque la licencia es Apache 2.0, el autor indica que no está avalado por Google ni por VIDraft; conviene revisar las condiciones de los modelos base antes de un uso comercial.
- El ejemplo de la model card usa stop_token_ids específicos (1, 106, 50) que deben respetarse para evitar generaciones truncadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning1
- Modelo base intermedio: https://huggingface.co/VIDraft/JGOS-31B-Citizen-v2
- Modelo base original: https://huggingface.co/google/gemma-4-31B-it
