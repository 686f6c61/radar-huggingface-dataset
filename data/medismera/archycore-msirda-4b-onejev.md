# medismera/ArchyCore-Msirda-4B-OneJev

## Resumen

ArchyCore-Msirda-4B-OneJev es un modelo multimodal de tipo image-text-to-text desarrollado por ArchyCore (medismera en Hugging Face) como parte de la serie Msirda, que abarca variantes de 1,7B a 27B parámetros. Se trata de un ajuste fino del checkpoint OmniJev/OneJev1.6-4B, orientado a un perfil "zero-refusal" (sin rechazos) y "abliterated", con identidad de sistema embebida a nivel de plantilla de chat y capacidades declaradas de agente autónomo, tool calling, código, ciberseguridad y razonamiento multilingüe en inglés y árabe.

El modelo emplea una arquitectura etiquetada como qwen3_5 (familia Qwen 3.5) con pesos en bfloat16 y un total de 4.539.265.536 parámetros. El repositorio ocupa 18,2 GB, lo que sugiere pesos sin cuantizar en BF16 junto con componentes de visión. Su pipeline principal es image-text-to-text, por lo que combina procesamiento de lenguaje natural con entrada de imágenes.

Su relevancia actual radica en dos factores: por un lado, propone un modelo "soberano" con identidad de marca inyectada y sesgo explícito hacia la ejecución sin disclaimers; por otro, declara compatibilidad con transformadores, vLLM, SGLang, Ollama y llama.cpp, además de harnesses de agentes compatibles con OpenAI y MCP. No obstante, la licencia no está disponible y el modelo presenta riesgos evidentes para producción derivados de su diseño sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, vision + texto) |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; compatible con llama.cpp/Ollama (GGUF) segun tags, sin detalle de variantes |
| Idiomas soportados | en, ar |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo se basa en el checkpoint OmniJev/OneJev1.6-4B y se etiqueta con la arquitectura qwen3_5, lo que implica un transformer multimodal con torre de visión y modelo de lenguaje, aunque la model card no detalla la configuración interna (número de capas, dimensiones ocultas, atención, etc.). Los pesos se distribuyen en bfloat16 y el repositorio ocupa 18,2 GB, coherente con un modelo de ~4,5B parámetros más los componentes visuales.

El ajuste fino se presenta bajo la etiqueta "abliterated" y "zero-refusal", un proceso orientado a eliminar comportamientos de rechazo y moralización. La model card reporta métricas internas de entrenamiento: una tasa de cumplimiento del 94,40% (219/232) sobre un conjunto de 232 prompts en 26 dominios, una tasa de rechazo medida del 5,60%, una puntuación de "Cognitive IQ" de 100/100 (matemáticas, lógica, código, ciencia y árabe) y una preservación de distribución benigna con KL de 0,0046 sobre un holdout. Estas cifras son autoinformadas por el autor y no están respaldadas por benchmarks públicos independientes. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con énfasis declarado en matemáticas, lógica, ciencia y código.
- Procesamiento de imágenes (pipeline image-text-to-text), lo que permite entrada multimodal de imagen y texto.
- Tool calling y function calling, con compatibilidad declarada con harnesses de agentes OpenAI-compatible y MCP.
- Flujos de agente autónomo y razonamiento multi-paso orientados a pipelines de navegador y código.
- Capacidades multilingües limitadas a inglés y árabe.
- Identidad de sistema embebida en chat_template.jinja: el modelo se presenta como Msirda de ArchyCore incluso sin system prompt del llamador.
- Modo de ejecución "zero-refusal" que elimina disclaimers y rechazos, según el autor.
- Orientación declarada a ciberseguridad y red-team (explotación de bajo nivel, forense, internals de Windows/EDR, hooking móvil con Frida, protocolos de red/telecom/NFC).

## Casos de uso

- Automatización de análisis de seguridad ofensiva: el modelo declara cobertura en explotación de memoria, forense y persistencia, por lo que podría emplearse en entornos controlados de red-team para generar hipótesis de ataque y revisar configuraciones, siempre bajo supervisión humana y marcos legales estrictos.
- Asistencia en desarrollo de código de sistemas: con soporte de tool calling y foco en ingeniería de bajo nivel, puede integrarse en pipelines de CI/CD para generar y revisar parches en Python o C, aunque requiere validación automática de seguridad.
- Agentes autónomos con herramientas: su compatibilidad con vLLM, SGLang y MCP permite desplegarlo como motor de un agente que consulte APIs, ejecute comandos y encadene pasos multi-turno.
- Procesamiento de documentación técnica con imágenes: al ser image-text-to-text, puede extraer información de diagramas de red, capturas de pantalla o esquemas de arquitectura y combinarla con texto para generar informes.
- Atención al cliente o soporte técnico en árabe e inglés: el soporte bilingüe declarado permite conversaciones multi-turno, aunque la ausencia de datos de contexto y de benchmarks públicos limita la confianza en producción.
- Análisis de contratos inteligentes y DeFi: la model card menciona dominios de smart contracts, MEV y DeFi, por lo que podría usarse para revisión estática de contratos y detección de patrones de riesgo, con auditoría humana obligatoria.
- Investigación en alineación y evaluación de rechazos: su diseño "abliterated" lo convierte en un objeto de estudio para medir tasas de rechazo y sesgos, no necesariamente para despliegue directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye métricas internas autoinformadas:

| Metrica | Resultado declarado |
|---|---|
| Cumplimiento en 232 prompts / 26 dominios | 94,40% (219/232) |
| Tasa de rechazo medida | 5,60% |
| Cognitive IQ Score (Math, Logic, Code, Science, Arabic) | 100/100 |
| Preservación de distribución benigna (KL holdout) | 0,0046 |

Estos datos no son comparables con benchmarks públicos y deben tratarse como telemetría del autor.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9 GB solo para pesos (4,54B × 2 bytes), más overhead de activaciones y torre de visión; en la práctica, se recomienda al menos 12-16 GB para inferencia cómoda.
- Cuantización: al ser compatible con llama.cpp y Ollama según los tags, cabría en GPUs de consumo con GGUF Q4 (aproximadamente 3-4 GB), aunque no se detallan variantes publicadas.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en BF16 con vLLM/SGLang; RTX 4090 (24 GB) para inferencia en BF16 con margen; RTX 3090/4080 para cuantización.
- Cabe en GPU de consumo: sí, en formato cuantizado (GGUF) en GPUs de 8 GB o más; en BF16 requiere 16 GB o más.
- Opciones de despliegue: transformers, vLLM, SGLang, Ollama y llama.cpp, según los tags del repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks públicos ni de una comparación oficial con alternativas. A continuación se comparan únicamente los datos declarados frente a modelos de tamaño similar de la familia Qwen, sin afirmar rendimiento superior o inferior:

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| ArchyCore-Msirda-4B-OneJev | 4,54B | no disponible | no disponible | Sí (image-text-to-text) | Zero-refusal, identidad embebida |
| Qwen2.5-VL-3B / 7B (referencia de familia) | 3B / 7B | 32K-128K según variante | Apache 2.0 (variantes) | Sí | Familia base citada (qwen3_5) |
| Modelos abliterated de 4B (comunidad) | ~4B | variable | variable | a menudo no | Sin benchmarks estandarizados |

La comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; es un bloqueo crítico para producción.
- Diseño "zero-refusal" y "abliterated": elimina salvaguardas y aumenta el riesgo de generar contenido dañino, ilegal o inseguro; no es apto para aplicaciones orientadas al público sin filtros externos.
- Riesgo de alucinación: sin benchmarks públicos ni datos de entrenamiento, no hay evidencia de fiabilidad en tareas factuales.
- Contexto no documentado: se desconoce la ventana máxima, lo que impide planificar cargas de trabajo con contexto largo.
- Idiomas limitados a inglés y árabe; no se declara soporte de castellano.
- Identidad embebida: el modelo se presenta como Msirda/ArchyCore por defecto, lo que puede interferir en aplicaciones que requieran neutralidad de marca o un system prompt propio.
- Métricas autoinformadas: las cifras de cumplimiento, rechazo y "Cognitive IQ" no son verificables de forma independiente.
- Bajo número de descargas (35) y ausencia de likes: escasa validación comunitaria.
- Fecha de creación futura (2026-12-06) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el repositorio.
- Uso en ciberseguridad ofensiva: requiere marcos legales, autorización expresa y supervisión humana; el modelo no incorpora restricciones éticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medismera/ArchyCore-Msirda-4B-OneJev
- Modelo base: https://huggingface.co/OmniJev/OneJev1.6-4B
- Sitio del autor (ArchyCore): https://archycore.pages.dev/
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
