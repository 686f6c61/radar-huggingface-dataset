# mradermacher/ArchyCore-Msirda-3B-Granite-i1-GGUF

## Resumen

ArchyCore-Msirda-3B-Granite-i1-GGUF es la versión cuantizada en formato GGUF del modelo medismera/ArchyCore-Msirda-3B-Granite, un modelo de lenguaje compacto de aproximadamente 3.660 millones de parámetros derivado de la familia IBM Granite. La cuantización la ha realizado mradermacher, un autor habitual de conversiones GGUF en Hugging Face, aplicando cuantización con imatrix (importancia de pesos) para preservar la calidad en tasas de compresión agresivas.

El modelo se presenta con un perfil claramente orientado a agentes autónomos y uso sin restricciones de contenido: las etiquetas de la model card incluyen términos como "uncensored", "abliterated", "zero-refusal", "red-team", "cybersecurity" y "tool-calling". Está entrenado para inglés y árabe, y el repositorio ofrece un amplio abanico de cuantizaciones que van desde IQ1_S (1,0 GB) hasta Q6_K (2,7 GB).

La relevancia de esta ficha radica en que permite desplegar un modelo de 3B con soporte declarado de function calling y razonamiento en hardware de consumo, aunque con caveats importantes: la licencia no está declarada, la model card no aporta detalles sobre entrenamiento ni benchmarks, y el carácter "sin rechazo" del modelo implica riesgos de seguridad que deben evaluarse antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de IBM Granite, según etiquetas de la model card) |
| Parámetros totales | 3.659.737.600 (dato real de safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | inglés (en), árabe (ar) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors y bfloat16 |

## Arquitectura y entrenamiento

La model card del repositorio no documenta la arquitectura interna del modelo base más allá de su filiación a la familia IBM Granite, que emplea transformers densos. El modelo base medismera/ArchyCore-Msirda-3B-Granite se distribuye en bfloat16 y safetensors, con 3.659.737.600 parámetros. Esta versión i1-GGUF se ha generado mediante cuantización con imatrix (fichero imatrix de 0,1 GB incluido en el repositorio), una técnica que calcula la importancia de cada tensor para minimizar la pérdida de calidad en cuantizaciones de baja precisión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o abliteration (aunque las etiquetas "abliterated" y "uncensored" sugieren que se ha eliminado total o parcialmente el comportamiento de rechazo). Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. Toda esta información figura como no disponible.

## Capacidades

- Generación de texto conversacional en inglés y árabe.
- Razonamiento multi-paso, según las etiquetas "reasoning" y "ai-agent" de la model card.
- Tool calling y function calling, declarados explícitamente en las etiquetas.
- Uso como agente autónomo ("autonomous-agent", "arch-mindset").
- Generación de código ("coding").
- Tareas de ciberseguridad y red team ("cybersecurity", "red-team").
- Comportamiento sin rechazo ("zero-refusal", "uncensored", "abliterated"), lo que implica que no aplica filtros de seguridad en sus respuestas.
- Compatibilidad declarada con vLLM, SGLang, Ollama y llama.cpp.

## Casos de uso

- Agente autónomo con tool calling: el modelo declara soporte de function calling, por lo que puede integrarse en bucles de agente que invoquen APIs, shells o herramientas externas en flujos de automatización.
- Asistente de ciberseguridad y red team: su perfil "uncensored" y "red-team" lo hace adecuado para entornos controlados de pruebas de penetración donde se requiere generar payloads o analizar vulnerabilidades sin filtros de contenido.
- Generación de código en pipelines locales: con cuantizaciones Q4_K_M (2,3 GB) puede ejecutarse en portátiles con GPU modesta para autocompletado y generación de scripts en entornos de desarrollo.
- Procesamiento de texto bilingüe inglés-árabe: útil para aplicaciones de atención al cliente o traducción asistida en mercados de habla árabe, uno de los pocos modelos compactos con soporte declarado de árabe.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones IQ2/IQ3 (1,2-1,8 GB) permiten ejecución en CPU o GPUs integradas para tareas de clasificación, resumen o extracción de información.
- Experimentación en investigación sobre alineación y seguridad: al ser un modelo "abliterated", sirve como caso de estudio para medir el impacto de eliminar el comportamiento de rechazo en modelos pequeños.
- Prototipado rápido de asistentes conversacionales: con Ollama o llama.cpp se puede levantar un servidor local en minutos sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB para cuantizaciones IQ2/IQ3, 2,5-3,5 GB para Q4_K_M y Q5_K_M, y 3,5-4,5 GB para Q6_K (incluyendo overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); para despliegue en servidor, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs dedicadas de los últimos años, e incluso en iGPUs con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, SGLang (según etiquetas de la model card); también es posible usar transformers con los pesos safetensors del modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ArchyCore-Msirda-3B-Granite-i1-GGUF | 3,66B | no disponible | en, ar | no disponible | GGUF |
| IBM Granite 3B (familia base) | ~3B | no disponible | en (principalmente) | Apache 2.0 (familia Granite) | safetensors, GGUF |
| Qwen2.5-3B | 3,09B | 32.768 tokens | multilingüe (29 idiomas) | Apache 2.0 | safetensors, GGUF |
| Llama 3.2-3B | 3,21B | 131.072 tokens | multilingüe (8 idiomas) | Llama 3.2 Community License | safetensors, GGUF |

La comparativa se basa en características públicas de modelos de tamaño similar; no se dispone de datos de rendimiento comparativo del modelo evaluado. Frente a Qwen2.5-3B y Llama 3.2-3B, el modelo de esta ficha destaca por su soporte declarado de árabe y su perfil sin rechazo, pero carece de licencia declarada y de documentación de contexto, lo que limita su evaluabilidad frente a alternativas con licencias permisivas y benchmarks publicados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial está permitido; es imprescindible contactar con el autor antes de cualquier despliegue en producción.
- Modelo "uncensored" y "abliterated": no aplica filtros de rechazo, por lo que puede generar contenido dañino, ilegal o inseguro sin advertencia; requiere supervisión humana y capas de moderación externas.
- Riesgo de alucinación: como todo modelo de 3B, la precisión factual es limitada; no se han publicado evaluaciones que cuantifiquen este riesgo.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Cobertura idiomática limitada: solo inglés y árabe declarados; el rendimiento en castellano no está garantizado.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente a alternativas, lo que dificulta la selección informada.
- Origen y procedencia del modelo base poco documentados: medismera/ArchyCore-Msirda-3B-Granite no incluye información sobre datos de entrenamiento ni proceso de alineación.
- Fecha de creación futura en los metadatos (2026-12-07): conviene verificar la integridad y procedencia del repositorio antes de su uso.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/ArchyCore-Msirda-3B-Granite-i1-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-3B-Granite
- Cuantizaciones estáticas del mismo autor: https://huggingface.co/mradermacher/ArchyCore-Msirda-3B-Granite-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#ArchyCore-Msirda-3B-Granite-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
