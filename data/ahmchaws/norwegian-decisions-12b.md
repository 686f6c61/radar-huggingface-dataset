# ahmchaws/norwegian-decisions-12b

## Resumen

Norwegian Decisions 12B es un modelo de decisión cero-disparo (zero-shot) para texto e imágenes en noruego, desarrollado por el usuario ahmchaws sobre los pesos de Borealis Open 12B, el modelo de la Biblioteca Nacional de Noruega (NbAiLab). Su propósito es responder preguntas estructuradas (con selección de opciones, sí/no o puntuación) sobre casos reales de atención al cliente o clasificación documental, devolviendo la opción elegida junto a una puntuación de confianza calibrada y una decisión de enrutado: `auto` si el caso puede automatizarse o `review` si debe revisarlo una persona.

El modelo no introduce cambios en los pesos del modelo base: los utiliza cuantizados en Q4_K_M y expone una interfaz específica (librería `norwegian_decisions`, empaquetada también como servidor compatible con la API de decisiones de OpenAI) que extrae las probabilidades de las letras asociadas a cada opción, las promedia en dos órdenes distintos de opciones y las calibra para que una confianza de 0,9 se corresponda con aproximadamente un 90 % de aciertos.

Es relevante ahora porque propone un patrón práctico para desplegar modelos de lenguaje como clasificadores y modelos de enrutado fiables, ejecutables en local, con abstención explícita (`review`) y soporte multimodal, en vez de usar el modelo como generador de texto libre. El repositorio tiene 11,77 mil millones de parámetros, 8,2 GB de tamaño de repo y unas 3.165 descargas en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Borealis Open 12B (Gemma 3), sin modificar los pesos |
| Parámetros totales | 11.766.034.176 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 20.000 caracteres de entrada en texto (no se indica el contexto máximo del modelo base) |
| Tipos de cuantización | Q4_K_M (GGUF, 8 GB) |
| Idiomas soportados | Bokmål (nb), Nynorsk (nn), noruego genérico (no), inglés (en) |
| Licencia | Gemma Terms of Use, uso comercial permitido |
| Formato de pesos | GGUF, safetensors (repo con 8,2 GB; librería `norwegian_decisions`) |

## Arquitectura y entrenamiento

Norwegian Decisions 12B hereda íntegramente la arquitectura de Borealis Open 12B (familia Gemma 3, modelo multimodal que procesa texto e imágenes). No hay noticia de reentrenamiento ni ajuste fino: la model card indica explícitamente que los pesos son «unchanged weights, only quantized» en Q4_K_M. Es decir, el autor no aplica RLHF ni DPO adicionales; el valor añadido está en el envoltorio de inferencia y calibración.

El mecanismo de decisión asigna una letra a cada opción, lee la probabilidad del modelo para esa letra en dos órdenes distintos de opciones (para eliminar dependencia del orden) y calibra las probabilidades resultantes de forma que una confianza de 0,9 corresponda a una tasa de acierto aproximada del 90 %. Se añade un umbral configurable (por defecto 0,91) que decide si el caso se enruta a `auto` o `review`, y se expone un conjunto de predicción (`prediction_set`), un motivo de enrutado (`low_confidence`, `truncated` o `None`) y un score esperado para preguntas de tipo `score`.

## Capacidades

- Clasificación y decisión cero-disparo sobre texto e imágenes en noruego (bokmål y nynorsk) e inglés.
- Preguntas de tipo `choice` (2 a 26 opciones), `bool` (sí/no) y `score` (etiquetas ordenadas como «lite», «noe», «svært»).
- Salida de confianza calibrada (0 a 1), probabilidades por opción y score esperado.
- Enrutado automático con abstención: `auto` o `review`, con motivo explícito.
- Soporte multimodal: entrada solo texto, solo imagen (ruta o bytes), texto + imagen y varias imágenes (hasta unas 25 por petición), además de `decide_batch`.
- Integración con servidor compatible con la API de decisiones de OpenAI (`/v1/decisions`), y con `llama.cpp` local o servidores `vLLM` externos.
- Modo CPU (`device="cpu"`) y modo solo texto (`images=False`).
- Uso vía Ollama en modo «decision-only» (solo devuelve el nombre de la opción, sin confianza ni enrutado).

## Casos de uso

- Enrutado de atención al cliente: el modelo recibe un mensaje (por ejemplo, «He perdido la tarjeta en el autobús») y una lista de equipos (Svindel, Kort, Lån) y devuelve la categoría con confianza y ruta, mapeado a un umbral configurable (por defecto 0,91) aprende a delegar automáticamente los casos claros y escalar los dudosos a revisión humana.
- Clasificación documental en archivo y biblioteca: sobre hasta 20.000 caracteres de texto, el modelo responde a preguntas tipo choice o score para etiquetar registros noruegos y enrutar los ambiguos con `review`, útil en colecciones de la Biblioteca Nacional de Noruega.
- Análisis de capturas de interfaz o formularios: admite entrada solo imagen o texto+imagen, y varias imágenes por petición (hasta ~25), lo que permite clasificar capturas de errores enviadas por usuarios (por ejemplo, `skjermbilde.png`) según tipo de incidencia.
- Evaluación de gravedad o prioridad con preguntas `score`: etiquetas ordenadas como «lite», «noe», «svært» con devolución de `expected_score`, útil en triaje de tickets y auditoría de calidad.
- Cuantificación de riesgo con abstención: el campo `route_reason = "truncated"` señala texto que excede el límite de entrada y el valor `low_confidence` justifica la derivación a revisión manual, lo que permite construir colas de calidad con trazabilidad.
- Integración en pipelines internos con privacidad: la ejecución es completamente local (GPU de 12 GB+ o CPU con 16 GB de RAM), con API en `http://127.0.0.1:8090/v1/decisions` y despliegue mediante servidor propio `llama.cpp` o `vLLM`; encaja en entornos con datos sensibles que no pueden salir del perímetro.
- Bucle de decisión para agentes: por su formato de respuesta estructurado (opción, confianza, ruta) se puede usar como módulo de ruteo en pipelines multi-paso, por ejemplo eligiendo entre acciones cuando la confianza supera el umbral y llamando a un humano o a un paso adicional cuando no.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas con MMLU, HumanEval, GSM8K ni métricas comparativas de modelos base. Sólo se cita rendimiento de inferencia: ~0,06 s por pregunta en una RTX 5070 Ti y ~1 s por pregunta en una CPU de 8 núcleos con textos cortos.

## Requisitos de hardware

- VRAM estimada: ~8 GB para la cuantización Q4_K_M (tamaño del repo 8,2 GB).
- GPU recomendadas: RTX 5070 Ti (medido ~0,06 s/pregunta); se recomienda GPU con 12 GB de VRAM o más. A100/H100 no se mencionan.
- CPU: soportada con 16 GB de RAM como mínimo; ~1 s por pregunta en un procesador de 8 núcleos con textos cortos.
- Opciones de despliegue: servidor `norwegian-decisions serve` (incluye endpoint OpenAI-like `/v1/decisions`), `llama.cpp` local (se descarga automáticamente en el primer arranque), `vLLM` mediante `server="http://..."`, y Ollama (`ollama run hf.co/ahmchaws/norwegian-decisions-12b`, en modo decisión ligero sin confianza ni ruteo).
- Latencia y throughput: ~0,06 s/pregunta en RTX 5070 Ti; ~1 s/pregunta en CPU de 8 núcleos. No hay cifras de throughput batching.

## Comparativa con modelos similares

| Modelo | Tamaño | Entrada | Ejecución local | Uso comercial |
|---|---|---|---|---|
| **norwegian-decisions-12b** | 12B | Texto, imágenes | Sí, GPU recomendada (12 GB+) | Sí (licencia Gemma) |
| norwegian-decisions-4b | 4B | Texto, imágenes | Sí, basta CPU | Sí |
| Borealis Open 12B (base) | 12B | Texto, imágenes | Sí | Sí, según licencia Gemma del original |
| laya-multilingual | no disponible (la model card corta la fila) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce degradación de precisión frente al base en tarea de chat generativo; la model card indica que cargar el `.gguf` directamente en apps de chat devuelve «plain Borealis chat», no decisiones calibradas.
- El límite de entrada son 20.000 caracteres; textos más largos se marcan con `route_reason = "truncated"` y se enrutan a revisión.
- El umbral por defecto (0,91) es conservador; bajarlo automatiza más casos a costa de más errores. Debe validarse en cada dominio.
- El modo Ollama es menos preciso que la librería y no expone confianza ni ruta; no debe usarse donde la respuesta importe.
- Soporte idiomático limitado a bokmål, nynorsk, noruego genérico e inglés; no hay evidencia de calidad en castellano u otros idiomas.
- No se han publicado benchmarks de precisión, sesgos ni tasas de alucinación; la calibración declarada («0,9 → 9 de cada 10 aciertos») no viene respaldada por una tabla de evaluación pública en la información disponible.
- Licencia Gemma Terms of Use: uso comercial permitido, pero sujeto a las condiciones de los términos de Google/Gemma que deben revisarse antes de producción.
- No se indica el contexto máximo nativo del modelo base, ni el número de imágenes máximo exacto (la card dice «about 25 at most»).
