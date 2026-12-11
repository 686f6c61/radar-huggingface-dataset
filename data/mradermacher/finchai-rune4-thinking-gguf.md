# mradermacher/FinchAI-Rune4-Thinking-GGUF

## Resumen

FinchAI-Rune4-Thinking es un modelo de lenguaje conversacional y de razonamiento de aproximadamente 4.200 millones de parametros, desarrollado por whcl412 y publicado bajo licencia Apache 2.0. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo se etiqueta como orientado a tool calling, uso como agente, razonamiento y asistencia local, y declara soporte para chino (zh) e ingles (en).

La relevancia de esta ficha radica en que se trata de un modelo pequeno (rango 4B) con capacidades declaradas de razonamiento y llamada a herramientas, lo que lo situa en la categoria de asistentes locales desplegables en GPU de consumo. La cuantizacion GGUF de mradermacher ofrece un abanico amplio de niveles (desde Q2_K de 2,1 GB hasta f16 de 8,5 GB), lo que facilita el ajuste a distintos presupuestos de VRAM.

No se dispone de informacion publica sobre la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks en la informacion proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de la familia Qwen, tag qwen3.5); detalles no disponibles |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | chino (zh) e ingles (en) segun model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas de la model card, que apuntan a la familia Qwen (tag qwen3.5) y a un modelo base de tipo transformer. El modelo cuenta con 4.205.751.296 parametros totales segun los pesos en safetensors del modelo base. No se especifica si emplea atencion lineal, mezcla de expertos, decodificacion especulativa ni otras innovaciones tecnicas.

Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. La model card de la cuantizacion se limita a indicar que son cuantizaciones estaticas del modelo whcl412/FinchAI-Rune4-Thinking, generadas con un proceso de conversion a GGUF (convert_type hf). Existe ademas una variante con cuantizaciones ponderadas/imatrix publicada por el mismo autor.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito (etiqueta "Thinking" en el nombre y tag reasoning), presumiblemente con etiquetas think para el modo de razonamiento.
- Tool calling / function calling, segun los tags del modelo.
- Uso como agente y razonamiento multi-paso (tags agent, local-assistant).
- Capacidades multilingues limitadas a chino e ingles segun la model card.
- Orientado a despliegue local como asistente.
- No se declaran capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente local en estacion de trabajo: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de consumo gracias a sus cuantizaciones de 2,1 a 3,6 GB, sirviendo como asistente conversacional privado sin conexion.
- Automatizacion de tareas con herramientas: al declarar soporte de tool calling, puede integrarse en flujos de agente que invoquen APIs, funciones locales o scripts, coordinando llamadas a partir de instrucciones en lenguaje natural.
- Razonamiento multi-paso en entornos con recursos limitados: el modo thinking permite abordar problemas de logica o planificacion en dispositivos donde no caben modelos mayores.
- Prototipado de agentes en CI/CD: su tamano reducido facilita desplegarlo en contenedores o runners para pruebas automatizadas de pipelines de agentes antes de escalar a modelos mayores.
- Chat de soporte en chino e ingles: adecuado para aplicaciones bilingues de atencion al usuario en esas dos lenguas, con la salvedad de que no cubre castellano de forma declarada.
- Educacion y experimentacion: util como banco de pruebas para estudiar comportamiento de razonamiento y tool calling en modelos de ~4B sin grandes inversiones de hardware.
- Despliegue en edge o portatiles: las variantes Q2_K y Q3 permiten inferencia en equipos con poca VRAM o incluso CPU, para asistentes personales offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 2,1 GB (Q2_K) y 4,6 GB (Q8_0) para las cuantizaciones habituales; la version f16 requiere unos 8,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores permiten ejecutar Q8_0 con holgura. Para f16 se recomienda una GPU de 12 GB o mas.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas para cuantizaciones Q4_K_M o Q5_K_M; las variantes Q2/Q3 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base admite transformers. La model card menciona endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FinchAI-Rune4-Thinking (esta ficha) | ~4,2 B | no disponible | Apache 2.0 | GGUF / safetensors | Razonamiento y tool calling, zh/en |
| Qwen2.5-3B-Instruct | ~3,1 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Alternativa pequena multilingue de la familia Qwen |
| Llama-3.2-3B-Instruct | ~3,2 B | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Multilingue, requiere aceptar licencia |
| Phi-3.5-mini-instruct | ~3,8 B | 128.000 tokens (segun documentacion publica de Microsoft) | MIT | safetensors, GGUF | Fuerte en razonamiento y codigo |

Nota: los datos de contexto de los modelos comparativos proceden de su documentacion publica; los de FinchAI-Rune4-Thinking no estan disponibles.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad del modelo.
- Riesgo de alucinacion inherente a modelos de ~4B; no se han publicado evaluaciones de fiabilidad.
- Idiomas declarados limitados a chino e ingles; el castellano no figura como soportado, por lo que su rendimiento en espanol es incierto.
- Longitud de contexto desconocida; no apto para tareas que requieran ventanas largas sin verificacion previa.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene revisar la procedencia de los datos de entrenamiento del modelo base, no documentada.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente el razonamiento; se recomienda Q4_K_M o superior para tareas de thinking.
- Modelo con muy pocas descargas y sin likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/FinchAI-Rune4-Thinking-GGUF
- Modelo base: https://huggingface.co/whcl412/FinchAI-Rune4-Thinking
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/FinchAI-Rune4-Thinking-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#FinchAI-Rune4-Thinking-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
