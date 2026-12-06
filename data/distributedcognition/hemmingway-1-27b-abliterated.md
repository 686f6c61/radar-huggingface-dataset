# distributedcognition/Hemmingway-1-27B-abliterated

## Resumen

Hemmingway-1-27B-abliterated es una variante «abliterated» (con los mecanismos de rechazo atenuados o eliminados mediante intervención sobre las direcciones de activación) del modelo Hemmingway-1, publicado por el usuario distributedcognition en Hugging Face. El modelo base, Hemmingway-1, deriva a su vez de Qwen/Qwen3.8-27B, según los metadatos de la model card, y se distribuye con licencia Apache 2.0. El repositorio contiene pesos en formato GGUF y safetensors, con un total de 26.895.998.464 parámetros (aproximadamente 26,9 mil millones), lo que lo sitúa en la categoría de modelos densos de tamaño medio-grande.

La relevancia de esta ficha es doble: por un lado, documenta un modelo conversacional orientado a generación de texto con etiquetas think (modo de razonamiento explícito), y por otro, ilustra el fenómeno de las variantes abliterated, que modifican el comportamiento de seguridad del modelo original. El acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

La información pública disponible es escasa: no se detallan idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks. Esta ficha refleja únicamente los datos verificables en los metadatos y advierte explícitamente de las lagunas de información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, según metadatos; detalles no disponibles) |
| Parametros totales | 26.895.998.464 (≈26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye ficheros GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Los metadatos identifican el modelo como perteneciente a la familia `qwen3_5_text` y lo vinculan a Qwen/Qwen3.8-27B como modelo base, además de a HemmingwayAI/Hemmingway-1. Se trata, por tanto, de un transformer denso de aproximadamente 26,9 mil millones de parámetros, sin indicios de arquitectura MoE en la información disponible. La etiqueta `abliteration` indica que se ha aplicado una técnica de edición de pesos o de direcciones de activación para reducir la tendencia del modelo a rechazar peticiones; no se especifica la metodología exacta (por ejemplo, si se usó proyección ortogonal sobre la dirección de rechazo, ajuste fino selectivo o ambas).

No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La etiqueta `conversational` sugiere un ajuste orientado a diálogo, y la presencia de etiquetas think en la model card apunta a un modo de razonamiento explícito heredado del linaje Qwen. Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` y la pipeline `text-generation`.
- Razonamiento explícito mediante etiquetas think, si se confirma la herencia del linaje Qwen3.8 (la model card las menciona).
- Generación de código y matemáticas: capacidad esperable por el tamaño y linaje, pero no verificada con benchmarks en la información disponible.
- Soporte de tool calling / function calling: no confirmado en los metadatos.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; no se declara lista de idiomas.
- Modo «uncensored»: la abliteración reduce los rechazos, lo que cambia el perfil de comportamiento en temas sensibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede desplegarse en infraestructura de inferencia compatible con la API de Hugging Face.

## Casos de uso

- Generación de texto creativo y narrativa: el modelo, con casi 27 B de parámetros y ajuste conversacional, puede producir textos largos y coherentes; la abliteración amplía el rango temático aceptado, lo que resulta útil en ficción y guiones.
- Asistencia conversacional en dominios sensibles (salud, legal, seguridad): al reducir los rechazos automáticos, puede mantener conversaciones técnicas que un modelo alineado estándar bloquearía; requiere revisión humana obligatoria.
- Investigación sobre alineación y seguridad: sirve como contrapunto experimental para estudiar cómo la abliteración afecta a la calidad, la coherencia y la tasa de alucinación frente al modelo base.
- Despliegue local con GGUF: los ficheros GGUF permiten ejecución en llama.cpp u Ollama en estaciones de trabajo con GPU de consumo, útil para prototipado sin conexión.
- Generación de código en pipelines internos: si se confirma la capacidad de código del linaje Qwen, podría integrarse en asistentes de programación autoalojados; conviene validar con HumanEval antes de producción.
- Evaluación comparativa de cuantizaciones: el repositorio con múltiples formatos facilita medir la degradación de calidad entre safetensors y distintos niveles GGUF.
- Fine-tuning posterior: al ser Apache 2.0 y estar en safetensors, puede servir como base para ajuste supervisado en dominios especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se dispone de datos de MMLU, HumanEval, GSM8K ni de comparaciones numéricas con el modelo base o con Qwen3.8-27B.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 54 GB solo para pesos (26,9 B × 2 bytes), más overhead de KV cache; requiere GPU de 80 GB (A100, H100) o multi-GPU.
- Cuantización GGUF Q8: ~27-29 GB; cabe en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas o con offload parcial a CPU.
- Cuantización Q4_K_M: ~16-17 GB; viable en RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs de 16 GB con contexto reducido.
- Cuantización Q3/Q2: ~10-13 GB; cabe en GPUs de consumo de 12-16 GB, con pérdida de calidad apreciable.
- Despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors en servidor; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles; dependerán de la GPU, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hemmingway-1-27B-abliterated | ≈26,9 B | no disponible | Apache 2.0 | Gated en HF | Variante abliterated, GGUF y safetensors |
| Hemmingway-1 (base) | no disponible | no disponible | no disponible | HF | Modelo original sin abliterar |
| Qwen3.8-27B | ≈27 B (por linaje) | no disponible | no disponible | HF | Modelo de referencia del linaje |
| Modelos densos de ~27 B con abliteración (familia Qwen) | ~27 B | variable | Apache 2.0 en muchos casos | HF | Alternativas habituales para experimentación sin rechazos |

La comparación cuantitativa de rendimiento no es posible con la información disponible; la tabla recoge solo parámetros, licencia y disponibilidad verificables.

## Limitaciones y advertencias

- La abliteración elimina o atenúa los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o sexualmente explícito sin filtros; no es adecuado para aplicaciones orientadas al público sin moderación externa.
- Riesgo elevado de alucinación en dominios factuales, sin datos de benchmarks que lo cuantifiquen.
- No se declaran idiomas soportados; el rendimiento en castellano es incierto y debe evaluarse empíricamente.
- Longitud de contexto desconocida; no planificar aplicaciones con contexto largo sin verificar la configuración del modelo base.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatización de descargas en CI/CD.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador; conviene revisar las condiciones de acceso del modelo base.
- El tamaño del repositorio (143,7 GB) implica costes de almacenamiento y ancho de banda considerables.
- No hay información sobre sesgos específicos; por el linaje Qwen, es esperable un sesgo hacia datos en inglés y chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/distributedcognition/Hemmingway-1-27B-abliterated
- Modelo base Hemmingway-1: https://huggingface.co/HemmingwayAI/Hemmingway-1
- Modelo de referencia Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
