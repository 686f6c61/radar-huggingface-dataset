# kjarni-ai/nli-MiniLM2-L6-H768

## Resumen
`kjarni-ai/nli-MiniLM2-L6-H768` es una redistribución del cross-encoder `cross-encoder/nli-MiniLM2-L6-H768` del equipo de sentence-transformers, publicado sin modificaciones en pesos, configuración ni tokenizador. El modelo original es un MiniLMv2 de 6 capas y dimensión oculta 768, destilado de RoBERTa-large y entrenado sobre SNLI y MultiNLI para inferencia de lenguaje natural (NLI) en inglés. Su uso principal es la clasificación zero-shot: dado un texto y un conjunto de etiquetas definidas en tiempo de ejecución, el modelo puntúa cada etiqueta mediante una hipótesis textual y devuelve la más probable, sin necesidad de reentrenamiento.

La relevancia de esta ficha concreta es de empaquetado y distribución: el autor lo aloja para que se ejecute localmente a través de Kjarni, una librería nativa (Rust con bindings para Python, C#, C++ y Go) que no requiere runtime de Python, PyTorch, ONNX Runtime ni servidor. El repositorio ocupa 0,3 GB y los pesos suman 82.121.221 parámetros. La licencia es Apache 2.0 y el modelo está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder MiniLMv2 (destilado de RoBERTa-large), 6 capas, dimensión oculta 768 |
| Parametros totales | 82.121.221 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (las copias ONNX y OpenVINO del modelo original se han omitido) |

## Arquitectura y entrenamiento
El modelo es un cross-encoder basado en MiniLMv2, una familia de transformers pequeña obtenida por destilación de RoBERTa-large. A diferencia de un bi-encoder, procesa simultáneamente el par (premisa, hipótesis) en una sola pasada de atención, lo que permite capturar interacciones finas entre ambos textos a costa de no poder precomputar embeddings. La salida es una clasificación de tres clases NLI: implicación (entailment), contradicción y neutralidad.

El entrenamiento original, realizado por el equipo de sentence-transformers, se hizo sobre SNLI y MultiNLI. No se documentan en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. La redistribución de `kjarni-ai` no introduce cambios en el modelo: los ficheros safetensors, configuración y tokenizador son idénticos byte a byte a los de `cross-encoder/nli-MiniLM2-L6-H768` en la revisión `b95119ce93d3e065de6214e38cd4a97b0f2f2c6d`. El único cambio es el README y la exclusión de las copias ONNX y OpenVINO.

## Capacidades
- Clasificación zero-shot de texto en inglés: asigna un texto a etiquetas arbitrarias definidas en tiempo de ejecución sin entrenamiento adicional.
- Inferencia de lenguaje natural (NLI): evalúa si una premisa implica, contradice o es neutral respecto a una hipótesis.
- Clasificación multi-etiqueta opcional (`--multi-label` / `multi_label=True`), útil cuando un texto puede pertenecer a varias categorías simultáneamente.
- Plantillas de hipótesis personalizables (`--hypothesis`), por ejemplo `"This review is about {}."`, para adaptar el formato de evaluación al dominio.
- Ejecución local sin dependencias de Python, PyTorch, ONNX Runtime ni servidor, mediante la librería nativa Kjarni.
- API disponible en línea de comandos, Rust, Python, C#, C++23 y Go.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.

## Casos de uso
- **Enrutamiento de tickets de soporte**: clasificar mensajes de clientes en categorías como `shipping`, `sizing`, `price` o `quality` sin entrenar un clasificador específico. El ejemplo de la model card muestra puntuaciones del 81,6 % para `shipping` en un mensaje sobre un paquete retrasado, lo que ilustra la viabilidad en producción para triaje automático.
- **Moderación de contenido**: etiquetar comentarios o publicaciones en categorías como `spam`, `abuso`, `off-topic` o `legítimo` definidas en tiempo de ejecución, con la ventaja de poder cambiar el conjunto de etiquetas sin reentrenar.
- **Análisis de reseñas de producto**: clasificar reseñas en aspectos como `calidad`, `precio`, `envío` o `talla`, usando el modo multi-etiqueta cuando una reseña cubre varios temas.
- **Clasificación de documentos en pipelines internos**: asignar correos, informes o contratos a departamentos o tipos documentales mediante la CLI de Kjarni, integrándolo en scripts sin levantar un servicio Python.
- **Filtrado previo en pipelines de datos**: descartar o etiquetar grandes volúmenes de texto en inglés antes de pasarlos a un modelo generativo, reduciendo coste computacional.
- **Aplicaciones de escritorio o embebidas**: al ejecutarse desde una librería nativa sin runtime de Python, encaja en aplicaciones Rust, C# o C++ que necesiten clasificación local con requisitos de despliegue mínimos.
- **Sistemas de encuestas y feedback**: categorizar respuestas abiertas en etiquetas definidas por el analista en el momento de la consulta, sin necesidad de anotar datos de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: el modelo pesa aproximadamente 330 MB en safetensors, por lo que la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libre; también es viable en CPU.
- **GPU recomendadas**: no requiere GPU dedicada. Cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) ejecuta el modelo con margen sobrado; en entornos de servidor, A100 o H100 no aportan ventaja significativa dado el tamaño.
- **Consumer GPU**: sí, cabe en cualquier GPU consumer moderna e incluso en equipos sin GPU.
- **Opciones de despliegue**: Kjarni (CLI, Rust, Python, C#, C++, Go) es la vía documentada. Al ser pesos safetensors estándar de un cross-encoder, también es compatible con `transformers` (`pipeline("zero-shot-classification")`) y con sentence-transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a cross-encoders de clasificación.
- **Latencia y throughput**: no disponibles en la información proporcionada. La model card indica que las puntuaciones de Kjarni coinciden con las de `transformers` hasta cuatro decimales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/nli-MiniLM2-L6-H768 | 82,1 M | No disponible | Zero-shot classification / NLI (en) | Apache 2.0 | Hugging Face, Kjarni |
| cross-encoder/nli-MiniLM2-L6-H768 | 82,1 M | No disponible | Zero-shot classification / NLI (en) | Apache 2.0 | Hugging Face (modelo original) |
| cross-encoder/nli-deberta-v3-base | No disponible en la información | No disponible | Zero-shot classification / NLI (en) | No disponible en la información | Hugging Face |
| facebook/bart-large-mnli | No disponible en la información | No disponible | Zero-shot classification / NLI (en) | No disponible en la información | Hugging Face |

La comparativa con `cross-encoder/nli-MiniLM2-L6-H768` es directa: son el mismo modelo con pesos idénticos; la diferencia es el empaquetado para Kjarni y la omisión de las copias ONNX y OpenVINO. Frente a alternativas como `nli-deberta-v3-base` o `bart-large-mnli`, el MiniLMv2 es sustancialmente más pequeño, lo que reduce requisitos de memoria y latencia a costa de capacidad potencial en tareas más complejas; no se dispone de datos de benchmark en la información proporcionada para cuantificar esa diferencia.

## Limitaciones y advertencias
- **Solo inglés**: el modelo está entrenado y etiquetado para inglés; su uso en castellano u otros idiomas no está soportado y probablemente degrade la calidad de forma notable.
- **Riesgo de alucinación en clasificación**: al basarse en NLI, el modelo puede asignar puntuaciones altas a etiquetas semánticamente próximas o ambiguas; conviene calibrar umbrales y validar con datos del dominio.
- **Sesgos**: al derivar de RoBERTa-large y entrenarse sobre SNLI y MultiNLI, hereda sesgos presentes en esos corpus; no se documentan análisis específicos de sesgo en la información disponible.
- **Longitud de contexto**: no disponible en la información proporcionada; los cross-encoders MiniLM suelen tener límites moderados, por lo que textos largos pueden truncarse.
- **Licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- **Caveat de producción**: el modelo no genera texto ni mantiene conversaciones; es exclusivamente un clasificador. Las puntuaciones suman uno en modo estándar y se evalúan de forma independiente en modo multi-etiqueta, lo que cambia la interpretación de los resultados.
- **Compatibilidad de versiones**: en Kjarni, la clasificación zero-shot en lenguajes distintos de CLI y Rust requiere la versión 0.8.8 o superior; la 0.8.7 no la soporta en esos lenguajes.

## Enlaces
- Hugging Face: https://huggingface.co/kjarni-ai/nli-MiniLM2-L6-H768
- Modelo base original: https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768
- Guía de clasificación zero-shot sin PyTorch: https://kjarni.ai/blog/zero-shot-classification-python/
- Documentación de Kjarni: https://kjarni.ai
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings Go: https://github.com/kjarni-ai/kjarni-go
