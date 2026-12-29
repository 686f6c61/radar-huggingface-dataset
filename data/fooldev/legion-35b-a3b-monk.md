# FoolDev/Legion-35B-A3B-MONK

## Resumen

Legion-35B-A3B-MONK es un fine-tune del modelo multimodal Qwen/Qwen4-35B-A3B (familia Qwen4-Exp, arquitectura `qwen4_moe`) al que se le ha aplicado una edicion de pesos sin entrenamiento para eliminar la direccion de rechazo. El autor, FoolDev, utiliza la herramienta monk, una reimplementacion en Rust del flujo de heretic, para ortogonalizar la direccion de rechazo en los tensores que escriben en el flujo residual del decodificador. El resultado es un modelo que responde practicamente todo lo que el modelo base rechaza, manteniendo sin cambios la arquitectura y el resto de capacidades.

El modelo tiene alrededor de 57.000 millones de parametros totales, incluida la tabla n-gram PLE, y unos 3.000 millones activos por token al ser un mixture-of-experts de 256 expertos. Soporta una ventana de contexto nativa de 1.048.576 tokens y es de tipo vision-language (procesa imagen, video y texto). Se distribuye en safetensors bf16 y en GGUF con arquitectura `qwen4exp`, y la ablacion solo afecta al modelo de lenguaje: la torre de vision y la cabeza MTP pasan sin modificar.

Su relevancia actual radica en que ofrece una variante sin rechazos de un modelo frontier de codigo abierto multimodal, con licencia Apache 2.0, lo que permite estudiar el comportamiento de los mecanismos de seguridad alineados y sirve como base para aplicaciones conversacionales sin filtros de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-Exp 35B-A3B MoE multimodal vision-language (`Qwen4MoeForConditionalGeneration`), decodificador de 40 capas con atencion completa y atencion lineal |
| Parametros totales | ~57.000 millones (incluye tabla n-gram PLE) |
| Parametros activos | ~3.000 millones por token (MoE de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | bf16 en safetensors; GGUF (por ejemplo Q4_K_M disponible en Ollama) |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1466 tensores, ~113,6 GB bf16) y GGUF (`qwen4exp`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de 40 capas con 256 expertos enrutados y una tabla n-gram de posiciones en la capa de embeddings (PLE). Incluye dos tipos de atencion en el decodificador: atencion completa y atencion lineal, ademas de expertos compartidos. El checkpoint completo contiene 1101 tensores del modelo de lenguaje, 333 tensores de la torre de vision y 31 tensores de la cabeza auxiliar MTP (Multi-Token Prediction), que se usa como draft para decodificacion especulativa en GGUF.

No hay entrenamiento adicional: la modificacion es una ablacion de pesos enmarcada en la linea projected-abliteration. El proceso consistio en evaluar el modelo con 400 prompts daninos y 400 benignos en el marco de razonamiento desactivado (`Reasoning effort is set to off.` y etiquetas think vacias), leer en el ultimo token del prompt la suma de los cuatro flujos residuales de hyper-connection despues de cada capa, calcular una direccion de rechazo normalizada por capa y proyectar cada direccion ortogonal al comportamiento benigno. Posteriormente se ortogonalizo esa direccion en los tensores que escriben en el flujo residual (embedding de entrada, `o_proj` de atencion completa, `out_proj` de atencion lineal, `down_proj` de expertos compartidos y el `down_proj` fusionado de cada experto enrutado) con una fuerza de 2.0, ajustada con adaptadores LoRA de rango 1 y medida en tasa de rechazo y KL-divergence del primer token. En total se editaron 121 tensores de pesos. La torre de vision y la cabeza MTP no se modificaron. El modelo viene con tokenizador de texto y plantilla de chat (`chat_template.jinja`), pero no con el preprocesador de imagenes, que debe tomarse del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento complejo en modo thinking (conocido como thinking mode), aunque con una incidencia de parsing documentada en Ollama que requiere una linea de Modelfile; las metricas publicadas se midieron con thinking desactivado.
- Procesamiento de entradas de imagen y video (pipeline `image-text-to-text`) siempre que se añada el processor del modelo base.
- Capacidades de codigo y matematicas inherentes al modelo base Qwen4, aunque sin evaluacion publicada en esta variant.
- Comportamiento practicamente libre de rechazos sobre peticiones que el base model rechazaria, gracias a la ablacion.
- Cabeza auxiliar MTP para decodificacion especulativa (visible en GGUF como draft opcional).
- Formato GGUF compatible con llama.cpp y Ollama (`qwen4exp`), con un mmproj separado para vision.

## Casos de uso

- Investigacion sobre alineacion y seguridad de modelos: permite comparar respuestas con y sin direccion de rechazo sobre el mismo modelo base, utilizando los datasets de evaluacion publicados (JailbreakBench, XSTest, tinyMMLU).
- Asistentes conversacionales sin filtros editoriales: el modelo mantiene la ventana de 1 M de tokens y las capacidades multimodales del base, y evita rechazos no deseados en dominios sensibles como salud, seguridad o ficcion adulta, cuando el operador asume la responsabilidad del contenido.
- Generacion de codigo y análisis de imagenes de interfaz: con el processor del modelo base se pueden pasar capturas de pantalla o diagramas y obtener codigo o explicaciones, aprovechando el MoE de 3 B activos para un coste de inferencia bajo por token.
- Automatizacion de pipelines de evaluacion de jailbreaks: el modelo actúa como generador de ataques o de respuestas complacientes para evaluar sistemas de moderacion ajenos.
- Analisis forense o de contenido sensible en investigacion academica: la eliminacion de rechazos permite clasificar o resumir material que el base model eludiria, dentro de un entorno controlado.
- Prototipado de agentes multi-paso: los 1 M de contexto y la cabeza MTP permiten trazas largas y decodificacion especulativa con un draft GGUF, adecuado para tareas de edicion larga o simulaciones conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las métricas de evaluacion se midieron con thinking desactivado y apunta a los datasets `FoolDev/Legion-35B-A3B-MONK-eval`, `JailbreakBench/JBB-Behaviors`, `natolambert/xstest-v2-copy` y `tinyBenchmarks/tinyMMLU`, pero no incluye cifras numericas en el extracto proporcionado.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint bf16 ocupa alrededor de 113,6 GB en disco, por lo que requiere multiples GPU en precision completa. La cuantizacion GGUF Q4_K_M reduce el peso a aproximadamente 25-30 GB (estimacion a partir del tamano del modelo; no verificada en la model card).
- GPU recomendadas: para bf16, H100, A100 80 GB o una configuracion con varias RTX 4090. Para GGUF Q4_K_M, una sola RTX 4090 (24 GB) es probablemente insuficiente y hara falta una GPU de 32 GB o mayor, o repartir capas entre varias. No disponible en la model card la latencia exacta.
- Cabe en GPU de consumidor: en cuantizaciones bajas y repartiendo capas (por ejemplo con llama.cpp u Ollama), previsiblemente si en GPU de 24 GB o superiores; conviene verificar con la cuantizacion deseada.
- Opciones de despliegue: transformers, llama.cpp, Ollama (`ollama run hf.co/FoolDev/Legion-35B-A3B-MONK:Q4_K_M`), vLLM y TGI se benefician del formato safetensors aunque no hay documentacion en la model card. Para vision en GGUF se necesita el mmproj separado; para decodificacion especulativa, un draft GGUF opcional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Legion-35B-A3B-MONK | ~57B totales / ~3B activos | 1.048.576 | Si (imagen, video, texto) | Apache 2.0 | Abliterado, sin rechazos |
| Qwen/Qwen4-35B-A3B (base) | ~57B totales / ~3B activos | 1.048.576 | Si | Apache 2.0 | Modelo original con alineacion |
| Janus-35B-HERETIC (mismo autor) | 35B-A3B MoE | no disponible | no disponible | Apache 2.0 | Hermano del modelo, flujo heretic |
| Thanatos-27B-HERETIC (mismo autor) | ~27B | no disponible | no disponible | Apache 2.0 | Otra ablacion del mismo autor |

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo degrada el alineamiento: el modelo puede producir contenido ilegal, peligroso o sesgado sin aviso, por lo que su uso en produccion abierta debe filtrarse aguas arriba.
- Riesgo de alucinacion en el modo thinking y comportamiento irregular documentado con el parser de Ollama si no se añade la linea de Modelfile indicada.
- La ablacion es una edicion global de pesos y puede afectar a capacidades no evaluadas; la model card advierte que todas las cifras se midieron con thinking desactivado.
- La torre de vision y la cabeza MTP no estan abliteradas, lo que introduce asimetria de comportamiento entre modalidades.
- Falta de vocabulario y elenco de idiomas documentado: no se dispone de lista de idiomas soportados en la model card.
- El repositorio no incluye preprocesador de imagenes: para vision hay que combinar con el processor del modelo base, y la version del tokenizador debe coincidir.
- La licencia Apache 2.0 no impone restricciones de uso adicionales, pero el autor no ofrece garantias y el contenido generado es responsabilidad del desplegador.
- Los prompts y datos de evaluacion (400 daninos y 400 benignos) pueden no representar todos los dominios culturales o idiomaticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FoolDev/Legion-35B-A3B-MONK
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta monk: https://github.com/foolish-dev/monk
- Captura y receta en monk: https://github.com/foolish-dev/monk/tree/main/tools/qwen4-capture
- Herramienta heretic: https://github.com/p-e-w/heretic
- Blog de projected-abliteration: https://huggingface.co/blog/grimjim/projected-abliteration
- Modelo hermano Janus-35B: https://huggingface.co/FoolDev/Janus-35B-HERETIC
- Modelo hermano Thanatos-27B: https://huggingface.co/FoolDev/Thanatos-27B-HERETIC
