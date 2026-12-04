# EuroswarmsInstitute/felixitas

## Resumen

Felixitas es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por EuroswarmsInstitute, publicado bajo licencia Apache 2.0 y distribuido en formatos safetensors y GGUF (con cuantizaciones optimizadas mediante imatrix para llama.cpp). Con 18.543.997.568 parámetros totales, está orientado a tareas de generación de texto, programación y uso como agente, y se presenta como un modelo "uncensored", es decir, sin los filtros de alineamiento habituales en modelos comerciales.

El modelo se distribuye con acceso restringido (gated) en Hugging Face: es necesario aceptar condiciones en la página del repositorio antes de poder descargar los pesos. Esta política de acceso, poco habitual en modelos Apache 2.0, sugiere que el autor quiere mantener cierta trazabilidad sobre los usuarios pese a la permisividad de la licencia.

La información pública disponible es escasa: no se especifican la longitud de contexto, los idiomas soportados ni los detalles del dataset de entrenamiento. Esta ficha recoge exclusivamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun tags del repositorio; detalles de capas y configuracion no disponibles |
| Parametros totales | 18.543.997.568 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye variantes optimizadas con imatrix); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El repositorio etiqueta el modelo como MoE (Mixture of Experts), lo que implica que solo un subconjunto de los 18.5 mil millones de parámetros totales se activa por token durante la inferencia. Sin embargo, no se ha publicado el número de expertos, la estrategia de enrutamiento ni la cifra de parámetros activos, por lo que no es posible estimar con precisión el coste computacional real por token.

Tampoco hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineamiento. La etiqueta "uncensored" sugiere que, si hubo alineamiento, este fue mínimo o deliberadamente omitido. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en múltiples turnos (tag "conversational").
- Programación y asistencia de código (tag "coding").
- Uso como agente y soporte de flujos multi-paso (tag "agent"), aunque no se detalla si implementa tool calling o function calling nativo.
- Comportamiento sin censura ("uncensored"), orientado a escenarios donde los filtros estándar resultan limitantes.
- Compatibilidad con endpoints estándar (tag "endpoints_compatible"), lo que facilita el despliegue en infraestructuras tipo Hugging Face Inference Endpoints.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Asistencia de programación en local: gracias a sus cuantizaciones GGUF con imatrix, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo con GPU de consumo, sirviendo como autocompletado y generación de código sin depender de APIs externas.
- Agentes autónomos de desarrollo: la etiqueta "agent" y el formato GGUF permiten integrarlo en pipelines de automatización (por ejemplo, generación de parches o refactorización) donde se requiere ejecución local y control total del modelo.
- Procesamiento de texto sin restricciones de contenido: útil en investigación sobre alineamiento, red teaming o análisis de textos sensibles donde los modelos censurados rechazan la tarea.
- Despliegue en inference endpoints: la compatibilidad con endpoints estándar permite servirlo mediante vLLM o TGI en infraestructura cloud con pesos safetensors.
- Experimentación académica con arquitecturas MoE: al ser Apache 2.0 y de tamaño medio (18.5B totales), es un candidato razonable para estudiar enrutamiento de expertos y eficiencia computacional.
- Chatbot conversacional autoalojado: para organizaciones que necesitan un asistente conversacional en su propia infraestructura sin salida de datos a terceros.
- Generación de documentación técnica y resúmenes: uso general de generación de texto en pipelines internos donde la licencia Apache 2.0 elimina fricciones legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en safetensors (FP16/BF16): aproximadamente 37 GB solo para pesos, más overhead de KV cache; requiere GPU de 48 GB o superior (A6000, A100 80 GB, H100).
- VRAM estimada en GGUF Q4_K_M: en torno a 10-12 GB, asumiendo que los parámetros activos sean una fracción de los totales; cifra orientativa, no confirmada por el autor.
- GPU de consumo: plausible en RTX 4090 (24 GB) con cuantizaciones de 4-5 bits; en RTX 3090 (24 GB) igualmente viable. En GPUs de 12-16 GB probablemente solo con cuantizaciones agresivas (Q3 o inferiores).
- Opciones de despliegue: llama.cpp y Ollama (por los GGUF con imatrix), vLLM o TGI (por safetensors y compatibilidad con endpoints).
- Latencia y throughput: no disponibles. Al ser MoE, el throughput por token debería ser inferior al de un modelo denso de 18.5B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Felixitas | 18.5B (MoE) | no disponible | Apache 2.0 | Acceso gated; sin benchmarks publicados |
| Mixtral 8x7B | 46.7B (MoE, 12.9B activos) | 32K | Apache 2.0 | Referencia MoE abierta con benchmarks publicados |
| Qwen2.5-Coder-14B | 14.7B (denso) | 128K | Apache 2.0 | Orientado a código, con evaluaciones publicadas |
| DeepSeek-Coder-V2-Lite | 15.7B (MoE, 2.4B activos) | 128K | DeepSeek License | Fuerte en código, requiere aceptar licencia propia |

La comparación es aproximada: Felixitas no publica contexto, parámetros activos ni resultados, por lo que la equiparación se basa únicamente en el orden de magnitud de parámetros y en las etiquetas de uso (código y agentes).

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible verificar calidad, robustez ni rendimiento frente a alternativas.
- Modelo "uncensored": mayor probabilidad de generar contenido inapropiado, dañino o legalmente problemático; requiere moderación externa en producción.
- Riesgo de alucinación no cuantificado: sin evaluaciones de fidelidad ni datos de entrenamiento, no se puede estimar su tasa de error factual.
- Contexto e idiomas desconocidos: no se puede garantizar soporte para ventanas largas ni para castellano.
- Acceso gated: la descarga requiere aceptar condiciones en Hugging Face, lo que añade fricción a la automatización de despliegues.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; la responsabilidad legal del uso recae en el desplegador.
- Comunidad mínima (8 descargas, 0 likes en el momento de la consulta): sin validación independiente ni ecosistema de herramientas probadas.
- Fecha de creación inusual (2026-11-29): conviene verificar la autenticidad y procedencia del repositorio antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/EuroswarmsInstitute/felixitas
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
