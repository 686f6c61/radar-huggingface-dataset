# artao/tpn-koth-2d-f-1208-v1-w2

## Resumen

tpn-koth-2d-f-1208-v1-w2 es un modelo de lenguaje de tipo transformer decoder-only derivado de HuggingFaceTB/SmolLM2-135M-Instruct, publicado por el usuario artao dentro de la competición King of the TPN (koth-2d-f-1208, versión 1) organizada por True Performance Network. No se trata de un modelo entrenado desde cero, sino de un candidato generado por un proceso automatizado de optimización que parte de los pesos del SmolLM2-135M-Instruct original y se distribuye en formato GGUF.

El modelo resuelve un problema muy concreto: ofrecer una variante de SmolLM2-135M-Instruct que conserva el 94,4 % de las predicciones del modelo base (KL media de 0,0573 nats) con un incremento de perplejidad de solo el 4,6 %, y que ocupa 550.912 KB de memoria de GPU medida durante la inferencia. Su relevancia es acotada: es un artefacto de competición de bajo perfil (0 descargas, 0 likes en el momento de la consulta), útil principalmente como referencia de eficiencia y fidelidad frente al modelo original.

Con 134.515.008 parámetros totales y un repositorio de 0,1 GB, se sitúa en la gama ultracompacta, apta para entornos con recursos muy limitados. No hay información pública sobre licencia, idiomas soportados ni detalles del corpus de entrenamiento o del proceso de destilación/optimización empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-135M-Instruct emplea 8.192 tokens, dato no confirmado para esta variante) |
| Tipos de cuantizacion | GGUF (fichero `model.gguf`); nivel de cuantizacion concreto no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,1 GB |
| Memoria GPU medida | 550.912 KB |
| Modelo base | HuggingFaceTB/SmolLM2-135M-Instruct (commit `12fd25f`) |
| Fuente de los pesos | artao/c43-d8be-a (commit `323dff271296fff9b7f33ad880b1924e99fde04c`) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base SmolLM2-135M-Instruct: un transformer decoder-only de 135 millones de parámetros con atención causal estándar. No se dispone de información sobre modificaciones estructurales introducidas por el proceso de la competición; la model card solo indica que el modelo se generó a partir de `artao/c43-d8be-a` y que se evalúa contra el SmolLM2-135M-Instruct original.

El entrenamiento o proceso de derivación no está documentado en la información disponible: no se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o destilación. Lo que sí se documenta es la fidelidad respecto al modelo base: una KL media de 0,0573 nats (equivalente a retener el 94,4 % de las predicciones del original) y un aumento de perplejidad del 4,6 %, medidos el 2026-10-23. En la competición se reporta además una puntuación KL de 0,309 nats en P99 y un KL score de 0,7342 sobre el corpus privado de la competición, métricas que la propia model card advierte que no son comparables con la KL media de la sección de fidelidad.

## Capacidades

- Generación de texto conversacional, heredada de SmolLM2-135M-Instruct (modelo ajustado para instrucciones).
- Razonamiento básico y respuesta a instrucciones de complejidad baja, limitado por el tamaño de 135M parámetros.
- Generación de código y matemáticas elementales: capacidad presente en el modelo base, pero sin métricas publicadas para esta variante.
- Compatibilidad con endpoints (`endpoints_compatible` según los tags), lo que facilita su despliegue en infraestructuras de inferencia estándar.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación y etiquetado de texto a gran escala: con 135M parámetros y 550 MB de memoria GPU, se puede desplegar en lotes masivos sobre CPU o GPU de gama baja para tareas de categorización, análisis de sentimiento o extracción de entidades simples.
- Autocompletado y generación de texto en el navegador o en el dispositivo: el tamaño del GGUF (0,1 GB) permite ejecutarlo con llama.cpp u Ollama en portátiles sin GPU dedicada, útil para asistentes de escritura locales y sin conexión.
- Filtrado y moderación de contenido en tiempo real: su baja latencia potencial (modelo pequeño) lo hace adecuado para prefiltrar mensajes antes de pasarlos a un modelo mayor, reduciendo costes en pipelines en cascada.
- Prototipado rápido de aplicaciones conversacionales: sirve como sustituto económico del modelo base durante el desarrollo de interfaces de chat, ya que conserva el 94,4 % de las predicciones del original.
- Generación de datos sintéticos a pequeña escala: puede producir textos de relleno, variaciones de plantillas o ejemplos para aumentar datasets en dominios acotados.
- Evaluación comparativa de técnicas de compresión y cuantización: al ser un artefacto de competición con métricas de fidelidad publicadas (KL media, perplejidad), es útil como caso de estudio para medir el impacto de la optimización sobre un modelo de referencia.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | ± stderr | Setting | Fecha |
|---|---:|---|---|---|
| Fluid Knowledge | 8,5 | – | 0-shot | 2026-12-02 |

| Chequeo de fidelidad | Comparado con | KL media | Retencion (Keeps) | Perplejidad | Fecha |
|---|---|---:|---:|---:|---|
| Comparison | SmolLM2-135M-Instruct @ `12fd25f` | 0,0573 | 94,4 % | +4,6 % | 2026-10-23 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 550.912 KB medidos en GPU (aproximadamente 538 MB), según la model card.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo cabe holgadamente en GTX 1050 Ti, RTX 3050, RTX 4060 y superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints estándar de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| tpn-koth-2d-f-1208-v1-w2 | 134,5 M | no disponible | no disponible | GGUF | Derivado de SmolLM2-135M-Instruct; 94,4 % de retención de predicciones |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | 8.192 tokens (modelo base) | Apache 2.0 (modelo base) | safetensors, GGUF | Modelo de referencia; ajustado para instrucciones |
| SmolLM2-360M-Instruct | 360 M | 8.192 tokens (modelo base) | Apache 2.0 (modelo base) | safetensors, GGUF | Misma familia, mayor capacidad a costa de más memoria |

La comparativa se limita a la familia SmolLM2 porque no se dispone de datos de rendimiento de esta variante frente a otros modelos de 135M. El dato diferencial es la fidelidad medida (KL 0,0573) y el coste de memoria (538 MB), no una mejora de capacidad.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue en producción.
- Artefacto de competición con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- Alucinación: al ser un modelo de 135M parámetros, la tasa de errores factuales y de invención de contenido es alta en comparación con modelos mayores.
- Capacidad limitada: razonamiento complejo, matemáticas avanzadas y generación de código extenso quedan fuera de su alcance práctico.
- Idiomas no documentados: no se puede garantizar un rendimiento aceptable fuera del inglés sin verificación empírica.
- Contexto no confirmado: no se especifica la longitud de contexto efectiva de esta variante; el dato del modelo base (8.192 tokens) no está validado aquí.
- Las métricas de la competición (KL 0,309 en P99, KL score 0,7342) se midieron sobre un corpus privado y no son reproducibles ni comparables con la KL media de la sección de fidelidad.
- El proceso de generación es automatizado y no está documentado; no se conocen posibles sesgos introducidos durante la optimización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artao/tpn-koth-2d-f-1208-v1-w2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Modelo fuente de los pesos: https://huggingface.co/artao/c43-d8be-a
- TPN Workbench (plataforma de evaluación): https://bench.trueperformancenetwork.com
- Modelos TPN Workbench en Hugging Face: https://huggingface.co/models?other=tpn-workbench
