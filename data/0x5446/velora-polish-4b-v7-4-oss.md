# 0x5446/Velora-Polish-4B-v7.4-OSS

## Resumen

Velora-Polish-4B-v7.4-OSS es un modelo de generacion de texto de 4.000 millones de parametros desarrollado por 0x5446, con licencia Apache 2.0, especializado en la limpieza y formateo de dictado por voz (post-procesado de ASR), traduccion en dos pasos y comandos de voz. Se distribuye como actualizacion de Velora-Polish-4B-v7.2-OSS y esta pensado para ejecutarse en Apple Silicon en el tier de calidad de Velora 2.2+ (24 GB de RAM o mas), aunque su licencia permisiva y su formato de pesos lo hacen reutilizable fuera de ese ecosistema.

El modelo parte de la familia Qwen3 y se ha afinado con una unica etapa de QLoRA sobre el checkpoint v7.2, con el 0,81 % de parametros entrenables y un merge final en BF16. Los cambios de v7.4 se centran en tres tareas concretas: segmentacion de parrafos por cambio de tema, maquetacion de cuerpo de correo electronico y correccion de autocorrecciones en frases largas en ingles y chino, con mejoras medidas en bancos externos como Kanso y EnviousWispr.

Es relevante porque ataca un nicho poco cubierto por los modelos genericos: el dicado asistido por voz en local, donde la latencia, la fidelidad literal y el formato exacto importan mas que el conocimiento general. La model card documenta resultados con decodificacion especulativa y una variante cuantizada en MLX de 6 bits (unos 3,27 GB) para equipos Apple con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (no se detalla si es denso o MoE en la informacion disponible) |
| Parametros totales | 4B (segun el nombre del modelo; no se especifica la cifra exacta) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 de referencia; variante MLX de 6 bits (~3,27 GB) publicada aparte |
| Idiomas soportados | Ingles, chino, japones y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 + LoRA integrado via merge); variante MLX de 6 bits en repositorio hermano |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3 y se ha ajustado mediante una unica etapa de QLoRA (LoRA con cuantizacion) desde Velora-Polish-4B-v7.2-OSS. El adaptador emplea rango 16, alpha 32, learning rate 4e-5, 2 epocas y 300 pasos, con un 0,81 % de parametros entrenables. Tras el entrenamiento se realizo un merge en BF16 sobre CPU, sin perdida de precision apreciable segun el autor. El conjunto de datos consta de 1.333 filas 100 % unicas, divididas en 1.197 de entrenamiento y 136 de validacion, con verificacion de 0 fugas en siete suites de holdout que suman 8.927 textos y 0 solapamiento de 4-gramos entre entrada y salida de train y dev.

Las mejoras introducidas respecto a v7.2 se distribuyen en cuatro frentes: insercion de dobles saltos de linea para cambios de tema con una tasa de falsos positivos del 0,00 % en prosa continua (0 de 383), una politica de maquetacion de correo llamada POLICY-EMAIL-v1 que cubre direcciones desnudas y frases de agradecimiento en mitad de la oracion, correccion de autocorrecciones complejas en multi-clausula y entre frases en ingles y chino, y una mejora general del formateo en el banco Kanso. El repositorio menciona compatibilidad de formato de cable `velora_format.txt = v7.2` y el uso de decodificacion especulativa en el pipeline de Velora, pero no se ofrecen detalles sobre la aplicacion de RLHF o DPO; no disponible.

## Capacidades

- Limpieza y formateo de dictado por voz: correccion de puntuacion, mayusculas, listas habladas y autocorrecciones en un solo paso de post-procesado.
- Segmentacion de parrafos por cambio de tema, con 94,4 % de recall en el banco EnviousWispr EN y 0 falsos positivos sobre prosa continua.
- Maquetacion de cuerpo de correo electronico segun POLICY-EMAIL-v1, con 100 % de precision en 18 casos con etiqueta de correo y 15 casos negativos.
- Traduccion en dos pasos: la model card lo describe como modelo traductor de dos etapas, aunque no detalla pares de idiomas concretos.
- Comandos de voz: orientado al control por dictado en el ecosistema Velora.
- Soporte multilingue para ingles, chino, japones y coreano, con la mayoria de benchmarks publicados en ingles y chino.
- Generacion de texto conversacional como capacidad base del checkpoint Qwen3.
- Decodificacion especulativa en el pipeline de Velora para reducir latencia en local.
- Tool calling y function calling: no se documenta en la informacion disponible.
- Capacidades de razonamiento de multiples pasos o modo de razonamiento: no se documenta en la informacion disponible.
- Vision y audio: no disponibles; el modelo no procesa audio, solo texto ya transcrito.

## Casos de uso

- Dicatado local en Mac: el modelo se ejecuta en Apple Silicon con al menos 24 GB de RAM dentro de Velora 2.2+, tomando la salida de un ASR y devolviendo texto limpio y con formato sin enviar datos a la nube. Es adecuado porque el modelo esta entrenado especificamente sobre errores tipicos de transcripcion y autocorrecciones habladas.
- Post-procesado de ASR en productos de notas: integrado entre el motor de reconocimiento y el almacenamiento, corrige autocorrecciones del hablante (CER de 7,59 % en ingles y 8,43 % en chino en el banco EnviousWispr) y reduce el texto a un formato legible.
- Composicion de correos dictados: la politica POLICY-EMAIL-v1 separa cuerpo y direcciones sin inventar saludos ni despedidas; es util en clientes de correo con dictado integrado y en asistentes empresariales.
- Segmentacion automatica de transcripciones largas: la mejora en insercion de dobles saltos de linea (recall del 94,4 % frente al 17,8 % de v7.3) permite dividir reuniones o notas por temas sin post-edicion manual.
- Formateo de notas y listas habladas: la deteccion de listas habladas mantiene 100 % de recall y 99,1 % de precision, adecuada para convertir dictado en listas estructuradas en herramientas de toma de notas.
- Traduccion de dictado en dos pasos: en escenarios multilingues con ingles y chino, el modelo puede reescribir y traducir el texto transcrito antes de almacenarlo, manteniendo correcciones de estilo.
- Investigacion sobre cuantizacion en Apple Silicon: la variante MLX de 6 bits (3,27 GB) sirve como punto de partida para reproducir los benchmarks del autor o para evaluar la perdida de calidad al cuantizar este tipo de tareas de formateo.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card y los resultados comparados con la version anterior son los siguientes. No se han publicado resultados en benchmarks generalistas como MMLU, HumanEval o GSM8K.

| Benchmark / metrica | 4B-v7.3-OSS | 4B-v7.4-OSS |
|---|---:|---:|
| Kanso Formatting mean WER (1.200 EN) | 0,30 % | 0,23 % |
| Kanso Formatting EM / Punct F1 / Added | 67,8 % / 81,6 % / 0,06 % | 68,8 % / 82,0 % / 0,06 % |
| Kanso Facts EM (250) | 97,2 % | 98,8 % (247/250) |
| Kanso Clean EM (300) | 96,7 % | 97,0 % (291/300) |
| EnviousWispr EN topic_shift recall de parrafos (90) | 17,8 % | 94,4 % (85/90) |
| EnviousWispr EN Pooled CER / EM (1.462) | 1,86 % / 47,2 % | 1,72 % / 51,2 % |
| EnviousWispr EN self_correction / quoted | 9,42 % / 3,22 % | 7,59 % / 2,73 % |
| EnviousWispr EN spoken_list recall / precision | 100,0 % / 99,1 % | 100,0 % / 99,1 % |
| EnviousWispr ZH Pooled CER / self_corr (270) | 2,98 % / 11,11 % | 2,26 % / 8,43 % |
| Email-Envelope holdout independiente (40) | 45,0 % (18/40) | 90,0 % (36/40) |

El autor indica que las mediciones se realizaron con temperatura 0,0 en modo solo modelo y con pesos BF16 de referencia.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 5,8 GB, coherente con pesos BF16 de 4B; el tier de calidad de Velora exige 24 GB de RAM en Apple Silicon.
- Variante para equipos con menos memoria: el repositorio hermano Velora-Polish-4B-v7.4-OSS-mlx-6bit ocupa alrededor de 3,27 GB, pensado para Apple Silicon con 6 bits.
- Modelo hermano de menor tamano: Velora-Polish-1.7B-v7.3-OSS esta indicado para equipos con 8 a 16 GB de RAM.
- GPU recomendadas: no se especifican. El despliegue documentado se orienta a Apple Silicon; el uso en GPU NVIDIA no esta validado en la informacion disponible.
- Opciones de despliegue: el pipeline oficial es Velora (repositorio GitHub del autor), con decodificacion especulativa y formato de cable `velora_format.txt = v7.2`; el repositorio MLX usa el runtime de Apple Silicon. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Los pesos BF16 se pueden cargar en GPU de consumo con al menos 8 GB si se usa un runtime compatible, pero esa configuracion no esta documentada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Velora-Polish-4B-v7.4-OSS | 4B | no disponible | Limpieza y formateo de dictado, traduccion en dos pasos | Apache 2.0 | Hugging Face, repo GitHub |
| Velora-Polish-4B-v7.3-OSS | 4B | no disponible | Version anterior del mismo linaje | Apache 2.0 | Hugging Face |
| Velora-Polish-1.7B-v7.3-OSS | 1,7B | no disponible | Version para 8-16 GB de RAM | Apache 2.0 | Hugging Face |
| Velora-Polish-4B-v7.2-OSS | 4B | no disponible | Modelo base del ajuste | no disponible | Hugging Face |

La model card no compara con modelos genericos de la misma escala, como otros 4B de la familia Qwen3 u otros instruct de 3-4B, y no se dispone de puntuaciones comunes (MMLU, conocimientos generales) para fijar una comparativa de rendimiento frente a ellos.

## Limitaciones y advertencias

- El entrenamiento se realizo sobre 1.333 filas; aunque el autor destaca la unicidad y la ausencia de fugas, el volumen es pequeno y puede limitar la generalizacion a dominios fuera de los bancos evaluados.
- El modelo esta optimizado para tareas de post-procesado de dictado y formateo; no hay evidencia publicada de su rendimiento en tareas generales de razonamiento, codigo o matemematicas.
- La evaluacion se limita a ingles y chino; para japones y coreano no se publican metricas, y su rendimiento real no esta verificado en la informacion disponible.
- Riesgo de alucinacion: existe en cualquier modelo generativo; las mejoras de correccion de autocorrecciones y de maquetacion de correos podrian producir reescrituras involuntarias en textos que no siguen los patrones de entrenamiento.
- No se documenta tool calling, agentes ni procesamiento de audio de forma nativa; la entrada debe ser texto ya transcrito.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo puede heredar sesgos y limitaciones de seguridad del modelo base Qwen3, no analizados en la informacion disponible.
- Los requisitos de despliegue se centran en Apple Silicon; el uso en GPU NVIDIA o en servidores Linux no esta documentado y podria requerir conversion o validacion adicional.
- La compatibilidad se garantiza con Velora 2.2+ mediante `velora_format.txt = v7.2`; cambios de version en ese formato podrian romper la integracion.

## Enlaces

- Hugging Face: https://huggingface.co/0x5446/Velora-Polish-4B-v7.4-OSS
- Modelo base: https://huggingface.co/0x5446/Velora-Polish-4B-v7.2-OSS
- Variante MLX 6 bits: https://huggingface.co/0x5446/Velora-Polish-4B-v7.4-OSS-mlx-6bit
- Modelo hermano 1.7B: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.3-OSS
- Codigo fuente: https://github.com/0x5446/velora
- Web del proyecto: https://velora.novabox.ai
- Articulo sobre decodificacion especulativa: https://velora.novabox.ai/blog/speculative-mlx/
