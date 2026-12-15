# mradermacher/Qwable-9B-Claude-Fable-5-heretic-i1-GGUF

## Resumen

Qwable-9B-Claude-Fable-5-heretic-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher con metodo imatrix (i1), del modelo richardyoung/Qwable-9B-Claude-Fable-5-heretic. Se trata de un ajuste fino completo (SFT) sobre una base etiquetada como qwen3.5, con 8.953.803.264 parametros (aproximadamente 9B), orientado a tareas de codigo agentico y destilacion de trazas, segun los datasets declarados Glint-Research/Fable-5-traces y Roman1111111/gpt5.5-terminal.

El modelo se presenta como una variante "heretic", "uncensored", "decensored" y "abliterated", es decir, con las capas de rechazo eliminadas o atenuadas mediante tecnicas de abliteration. Esta orientado exclusivamente al idioma ingles y se distribuye bajo licencia Apache 2.0. Su relevancia practica radica en que ofrece un modelo de ~9B parametros ejecutable en hardware de consumo mediante llama.cpp u Ollama, con un amplio catalogo de cuantizaciones (desde IQ1_S de 2,8 GB hasta Q6_K) que permiten ajustar el compromiso entre calidad y recursos.

El repositorio contiene unicamente pesos GGUF cuantizados, no el modelo original en safetensors. El tamano total del repo es de 110,2 GB, correspondiente a la suma de todas las variantes de cuantizacion publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base etiquetada como qwen3.5; detalles de capas y atencion no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M y superiores (Q6_K, IQ4_XS, etc. listadas en los tags) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix i1); el modelo base esta en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base richardyoung/Qwable-9B-Claude-Fable-5-heretic se entreno mediante SFT (supervised fine-tuning) completo sobre una arquitectura etiquetada como qwen3.5, con aproximadamente 9B parametros. Los tags del repositorio mencionan tecnicas de distillation y el uso de la libreria TRL, lo que sugiere un pipeline de ajuste supervisado sobre trazas generadas por modelos mayores (los datasets Fable-5-traces y gpt5.5-terminal apuntan a destilacion de comportamiento de modelos tipo Claude/GPT en tareas de codigo y terminal).

El calificativo "heretic" y los tags "uncensored", "decensored" y "abliterated" indican que se aplico abliteration, una tecnica que identifica y proyecta fuera las direcciones del espacio de activaciones responsables del rechazo, reduciendo la tendencia del modelo a negarse a responder. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La cuantizacion i1 de mradermacher utiliza un fichero imatrix (incluido en el repo, 0,1 GB) para ponderar la importancia de cada tensor durante la cuantizacion, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno (tag "conversational").
- Codigo agentico: el modelo esta entrenado con trazas de tareas de programacion y terminal ("agentic-coding", dataset gpt5.5-terminal), orientado a resolucion de tareas de codigo en entornos de linea de comandos.
- Destilacion de trazas de modelos mayores: el ajuste sobre Fable-5-traces sugiere capacidad de imitar patrones de razonamiento y estilo de modelos tipo Claude.
- Modo sin censura: la abliteration reduce los rechazos, permitiendo respuestas sobre temas que modelos alineados rechazarian.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que el modelo puede servirse mediante infraestructura compatible con la API de Hugging Face.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- No se dispone de informacion sobre soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente de programacion local en estaciones de trabajo: con cuantizaciones Q4_K_M (5,7 GB) o Q5_K_M (6,6 GB) el modelo cabe en GPUs de consumo de 8-12 GB y puede usarse como copiloto de codigo offline mediante llama.cpp u Ollama, sin enviar codigo a servicios externos.
- Automatizacion de tareas de terminal: el entrenamiento sobre trazas de terminal (dataset gpt5.5-terminal) lo hace adecuado para generar comandos de shell, scripts de automatizacion y secuencias de diagnostico en pipelines de administracion de sistemas.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como paso de generacion de parches o tests en entornos controlados donde se requiera un modelo pequeno y desplegable en contenedores con GPUs modestas.
- Investigacion sobre abliteration y alineacion: al ser una variante "heretic" reproducible (tag "reproducible"), sirve como objeto de estudio para comparar el comportamiento de modelos con y sin capas de rechazo en tareas de seguridad y evaluacion de sesgos.
- Prototipado de agentes conversacionales en ingles: su naturaleza conversacional y el soporte de endpoints compatibles permiten desplegarlo como backend de chatbots experimentales en entornos de desarrollo.
- Evaluacion de cuantizaciones: el amplio abanico de variantes (desde IQ1_S de 2,8 GB hasta Q6_K) permite estudiar el impacto de la cuantizacion en calidad para un modelo de ~9B, util en laboratorios de investigacion sobre eficiencia de inferencia.
- Generacion de contenido sin restricciones en entornos de investigacion: para estudios sobre seguridad de modelos donde se necesita un modelo sin rechazos sistematicos, siempre con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): IQ1_S ~2,8 GB; IQ2_M ~3,7 GB; IQ3_S ~4,5 GB; Q4_K_M ~5,7 GB; Q5_K_M ~6,6 GB; Q6_K y superiores por encima de 7 GB. A esto hay que anadir el KV cache, que depende de la longitud de contexto (no disponible) y del backend.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090). Para cuantizaciones altas o contextos largos, A100 o H100 no son necesarias dado el tamano de 9B, pero permitirian mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q4_K_M o inferiores; en 6 GB con cuantizaciones IQ3/IQ2.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), LM Studio, y servidores compatibles con la API de Hugging Face (tag endpoints_compatible). No se indica soporte nativo de vLLM o TGI para GGUF, aunque vLLM puede servir el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwable-9B-Claude-Fable-5-heretic (este) | ~9B | No disponible | Apache 2.0 | GGUF (i1) | SFT sobre qwen3.5, abliterated, solo ingles |
| Qwen3 8B (referencia de la familia base) | ~8B | No disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base de la familia; alineado y multilingue |
| Llama 3.1 8B Instruct | ~8B | 128K (segun documentacion publica del modelo) | Llama 3.1 Community License | safetensors, GGUF | Multilingue, alineado, ecosistema amplio |
| Mistral 7B Instruct | ~7B | 32K (segun documentacion publica) | Apache 2.0 | safetensors, GGUF | Multilingue, alineado, muy desplegado |

La comparativa se ofrece como referencia de categoria (modelos de ~7-9B desplegables en hardware de consumo); los datos de Qwen3 8B, Llama 3.1 8B y Mistral 7B provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda, por lo que deben verificarse antes de usarse en decisiones tecnicas.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion especifica; al tratarse de un modelo entrenado solo en ingles y con abliteration, es previsible que presente sesgos del corpus de entrenamiento y del proceso de destilacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los modelos de ~9B con SFT sobre trazas suelen alucinar en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta disponible, lo que impide garantizar ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets de destilacion pueden tener condiciones adicionales que deben revisarse; el tag "heretic/uncensored" implica que el modelo puede generar contenido inapropiado y el usuario asume la responsabilidad legal y etica de su uso.
- Caveats para produccion: la abliteration puede degradar la calidad en tareas que requieren matices de seguridad; no hay benchmarks publicados que respalden el rendimiento; el repositorio contiene unicamente GGUF cuantizados (no safetensors), por lo que para fine-tuning adicional habria que acudir al modelo base richardyoung/Qwable-9B-Claude-Fable-5-heretic; el tamano del repo (110,2 GB) refleja muchas variantes y no debe descargarse completo sin seleccionar la cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwable-9B-Claude-Fable-5-heretic-i1-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwable-9B-Claude-Fable-5-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwable-9B-Claude-Fable-5-heretic-GGUF
- Pagina de descargas de mradermacher para este modelo: https://hf.tst.eu/model#Qwable-9B-Claude-Fable-5-heretic-i1-GGUF
- Dataset Glint-Research/Fable-5-traces: https://huggingface.co/datasets/Glint-Research/Fable-5-traces
- Dataset Roman1111111/gpt5.5-terminal: https://huggingface.co/datasets/Roman1111111/gpt5.5-terminal
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
