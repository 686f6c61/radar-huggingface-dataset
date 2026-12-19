# Aleph-Alpha/Bienenelfe-1.1

## Resumen

Bienenelfe 1.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH, sucesor de Bienenelfe 1 y orientado específicamente al alemán y al inglés. Combina 75.128 millones de parámetros totales con solo 3,44 millones activos por token, lo que reduce el coste de cómputo por token manteniendo la capacidad de un modelo mucho mayor. Su contexto nativo es de 262.144 tokens, ampliable hasta 1.048.576 tokens.

La versión 1.1 introduce atención dispersa (sparse attention) para abaratar contextos largos y mejora sobre Bienenelfe 1 en varias capacidades, manteniendo el modo de razonamiento explícito y el soporte de tool calling. Se distribuye bajo licencia Apache 2.0, con cuantizaciones GGUF publicadas aparte, y está pensada para despliegue en vLLM. Su relevancia actual radica en la combinación de rendimiento y coste de servicio: según el gráfico de coste por tarea de la model card, alcanza un 73,2 % de puntuación agregada con 0,21 GPU-horas por cada 1.000 tareas de evaluación, frente a las 0,72 GPU-horas de Bienenelfe 1.0 (66,6 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer con 2 capas densas y 48 capas MoE) |
| Parametros totales | 75B (75.128.393.984) |
| Parametros activos | 3,44B (3.439.874.304) por token |
| Longitud de contexto | 262.144 tokens nativos, hasta 1.048.576 tokens |
| Tipos de cuantizacion | FP8 en el repositorio principal; cuantizaciones GGUF en repositorio separado |
| Idiomas soportados | Alemán y inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 77,5 GB); GGUF disponible aparte |
| Expertos | 384 expertos enrutados, 6 seleccionados por token, 1 experto compartido |
| Atención | 4:1 sliding-window frente a atención dispersa |
| Fecha de corte de conocimiento | 18 de junio de 2026 (EN y DE) |
| Fecha de lanzamiento | 23 de noviembre de 2026 |

## Arquitectura y entrenamiento

Bienenelfe 1.1 es un transformer MoE con 2 capas densas seguidas de 48 capas MoE. Cada capa MoE dispone de 384 expertos enrutados, de los que se seleccionan 6 por token, más 1 experto compartido. La atención combina capas de ventana deslizante con atención dispersa en una proporción 4:1, lo que abarata el procesamiento de contextos largos al concentrar la mayoría de las capas en texto cercano. El entrenamiento empleó Muon como optimizador y Exact Quantile Balancing para el enrutamiento de expertos.

El modelo continúa desde un checkpoint de mid-training de Bienenelfe 1, que acumulaba 20T tokens de pre-entrenamiento y 3,42T de mid-training. Sobre esa base se añadieron 805B tokens de mid-training con atención dispersa y 201B tokens de contexto largo, también con atención dispersa. El post-entrenamiento incluyó una mezcla SFT bilingüe filtrada con datos open source y sintéticos, seguida de RL sobre entornos que cubren razonamiento, uso agéntico y seguimiento de instrucciones. El cómputo de las fases propias de la versión 1.1 asciende a 5,52×10²² FLOPs, repartidos entre mid-training disperso (1,66×10²²), contexto largo (4,16×10²¹), generación de datos sintéticos (5,91×10²¹), SFT (2,08×10²²) y RL (7,77×10²¹).

## Capacidades

- Generación de texto en alemán e inglés con calidad equilibrada entre ambos idiomas.
- Modo de razonamiento explícito, activable mediante etiquetas think.
- Razonamiento multi-paso para tareas complejas de análisis y planificación.
- Generación de código y tareas de programación.
- Tool calling y function calling para integración en sistemas externos.
- Uso agéntico con cadenas de llamadas a herramientas y razonamiento multi-paso.
- Procesamiento de documentos largos gracias a su ventana de 262.144 tokens nativos (hasta 1.048.576).
- Extracción estructurada de información.
- Retrieval-augmented generation (RAG) sobre corpus extensos.
- Capacidad de obtener información posterior a su corte de conocimiento (junio de 2026) mediante herramientas.

## Casos de uso

- Asistente empresarial en alemán: el modelo está optimizado para alemán e inglés, por lo que puede gestionar conversaciones multi-turno con terminología técnica germana sin degradación frente al inglés, algo poco habitual en modelos open source.
- Procesamiento de documentos legales o contractuales largos: con 262.144 tokens nativos puede ingerir contratos completos, expedientes o normativa extensa en una sola pasada y responder preguntas sobre ellos sin fragmentación.
- RAG sobre corpus corporativos: su ventana de contexto permite incluir decenas de fragmentos recuperados por un retriever y razonar sobre ellos, reduciendo la pérdida de información que sufren modelos con contextos de 32k o 128k.
- Agentes con tool calling en producción: soporta function calling y razonamiento multi-paso, lo que permite construir agentes que consulten APIs, bases de datos o sistemas internos y encadenen varias llamadas antes de responder.
- Generación y revisión de código: puede integrarse en pipelines de CI/CD para revisar pull requests, generar tests o explicar código, con la ventaja de un coste de servicio bajo gracias a sus 3,44B parámetros activos.
- Atención al cliente automatizada bilingüe: gestiona conversaciones multi-turno en alemán e inglés con contexto largo para recuperar el historial completo del cliente y documentación de producto.
- Extracción estructurada de información: a partir de informes o facturas en alemán, puede devolver JSON con campos definidos mediante tool calling o prompting estructurado.
- Despliegue con coste controlado: al activar solo 3,44B parámetros por token, el coste por tarea medido por el autor es de 0,21 GPU-horas por cada 1.000 tareas, adecuado para cargas de trabajo de alto volumen.

## Benchmarks y rendimiento

La model card publica un gráfico de puntuación agregada frente a coste de servicio (GPU-horas por 1.000 tareas de evaluación), pero no una tabla con resultados por benchmark individual. Los datos disponibles son:

| Metrica | Bienenelfe 1.1 | Bienenelfe 1.0 | Qwen3.8 Flash Next | GLM-5.3 Flash | Qwen3.8 27B |
|---|---|---|---|---|---|
| Puntuacion agregada | 73,2 % | 66,6 % | en la frontera de Pareto (valor no disponible) | no disponible | no disponible |
| GPU-horas / 1.000 tareas | 0,21 | 0,72 | no disponible | 2,49 | 1,97 |

El coste se modeló con el throughput de prefill y decode medido con vLLM 0.33 en un nodo de 8×B200, con pesos de 8 bits (GPT-OSS 120B con sus propios pesos MXFP4), a ocho longitudes de contexto (1k, 2k, 4k, 16k, 32k, 64k, 128k y 256k tokens; GPT-OSS 120B hasta 128k) e interpolando entre ellas. Se probaron distintas disposiciones de paralelismo (TP1, TP2, TP4, TP8, DP4+EP4, DP8+EP8, DP4×TP2+EP8, DP2×TP4+EP8 y TP8+EP8) y se conservó la más rápida por modelo. La puntuación agregada pondera inglés y alemán al 50 % cada uno. No se han publicado resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Huella de memoria del modelo: aproximadamente 77,6 GB.
- Mínimo según el autor: 2× H100 SXM5, 2× H200, 1× B200 o 1× B300.
- Recomendado: 4× H100 SXM5, 2× H200, 2× B200 o 1× B300.
- No cabe en GPU de consumo (RTX 4090, 24 GB) con los pesos completos; sería necesario recurrir a cuantizaciones GGUF agresivas y offloading, con la penalización de latencia correspondiente.
- Opciones de despliegue: vLLM (librería declarada en el repo, versión 0.33 usada en las mediciones), GGUF para llama.cpp/Ollama mediante el repositorio de cuantizaciones.
- Throughput y latencia: el autor reporta 0,21 GPU-horas por cada 1.000 tareas de evaluación en un nodo 8×B200 con pesos de 8 bits; no se publican cifras de tokens por segundo por configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion agregada | Coste (GPU-h / 1.000 tareas) | Licencia |
|---|---|---|---|---|---|
| Bienenelfe 1.1 | 75B totales / 3,44B activos | 262.144 (hasta 1.048.576) | 73,2 % | 0,21 | Apache 2.0 |
| Bienenelfe 1.0 | MoE (parametros no disponibles en la informacion) | no disponible | 66,6 % | 0,72 | no disponible |
| Qwen3.8 Flash Next | no disponible | no disponible | en la frontera de Pareto | no disponible | no disponible |
| GLM-5.3 Flash | no disponible | no disponible | no disponible | 2,49 | no disponible |
| Qwen3.8 27B | 27B (segun nombre) | no disponible | no disponible | 1,97 | no disponible |
| GPT-OSS 120B | 120B | 128.000 | no disponible | no disponible | no disponible |

La comparativa se limita a los datos del gráfico de coste publicados por Aleph Alpha; no hay tablas de benchmarks por tarea que permitan comparaciones más finas.

## Limitaciones y advertencias

- Solo admite alemán e inglés de forma nativa; el rendimiento en otros idiomas no está garantizado.
- El corte de conocimiento es el 18 de junio de 2026; para información posterior debe recurrirse a herramientas.
- Aunque el contexto llega a 1.048.576 tokens, el propio autor recomienda no superar 262.144 tokens en tareas complejas, ya que la calidad puede degradarse.
- El modelo completo debe residir en memoria aunque solo se activen 3,44B parámetros por token: la huella de ~77,6 GB impide su despliegue en GPU de consumo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se publican tasas específicas.
- Sesgos conocidos: no se documentan en la información disponible; el autor publica un documento de uso responsable separado que conviene revisar antes de desplegar.
- Licencia Apache 2.0: permite uso comercial con atribución, pero Aleph Alpha es firmante del EU GPAI Code of Practice, con obligaciones asociadas de transparencia.
- El modo de razonamiento explícito (etiquetas think) incrementa el número de tokens generados, lo que afecta al coste real en producción si no se controla su activación.
- No hay resultados desglosados por benchmark publicados en la información disponible, lo que dificulta evaluar el rendimiento en tareas concretas antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Cuantizaciones GGUF: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1-GGUF
- Blog post de Bienenelfe 1.1: https://aleph-alpha.com/en/blog/bienenelfe-1-1/
- Tech report de Bienenelfe 1: https://arxiv.org/pdf/2610.31945
- Documento de uso responsable: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1/blob/main/RESPONSIBLE_USE.md
- EU GPAI Code of Practice: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Referencias arXiv adicionales citadas en los tags: arxiv:2512.11614, arxiv:2601.17858
