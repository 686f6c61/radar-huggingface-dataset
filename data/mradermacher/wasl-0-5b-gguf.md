# mradermacher/Wasl-0.5B-GGUF

## Resumen

Wasl-0.5B-GGUF es la version cuantizada en formato GGUF del modelo TalalCoder/Wasl-0.5B, un modelo de lenguaje bilingue urdu-ingles de 0,5 mil millones de parametros construido sobre la arquitectura Qwen2. La cuantizacion ha sido realizada por mradermacher, un conocido generador de cuantizaciones GGUF para la comunidad open source, y publica bajo licencia Apache 2.0.

El modelo base ha sido entrenado mediante preentrenamiento continuado (continual pretraining) y ajuste fino supervisado (SFT) con plantilla de chat ChatML, orientado a conversaciones bilingues en urdu e ingles. Con aproximadamente 494 millones de parametros, se posiciona como una opcion ligera para despliegue en entornos con recursos limitados, incluyendo CPU y GPUs de consumo.

La relevancia de esta ficha radica en que las cuantizaciones GGUF permiten ejecutar el modelo con llama.cpp y herramientas compatibles como Ollama, reduciendo el peso de los pesos a entre 0,4 GB y 1,1 GB segun el nivel de cuantizacion, lo que facilita su uso en aplicaciones de bajo coste y entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), segun etiquetas del modelo |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2, un transformer decoder-only con mecanismos de atencion estandar. Con 494 millones de parametros, es un modelo compacto disenado para inferencia eficiente. El proceso de entrenamiento combina dos fases segun las etiquetas del modelo: continual pretraining sobre el modelo base y posteriormente SFT (supervised fine-tuning) con formato de conversacion ChatML.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas indican que el modelo esta orientado a tareas conversacionales bilingues en urdu e ingles, con enfasis en el dominio del urdu, un idioma con relativamente pocos recursos en el ecosistema de modelos abiertos. Esta cuantizacion concreta ha sido generada por mradermacher a partir del modelo base TalalCoder/Wasl-0.5B, sin modificaciones en el entrenamiento, solo en la representacion numerica de los pesos.

## Capacidades

- Generacion de texto conversacional en urdu e ingles.
- Soporte de conversaciones multi-turno mediante plantilla ChatML.
- Capacidad bilingue orientada a urdu, con ingles como segundo idioma.
- Ajuste fino supervisado (SFT) para seguir instrucciones.
- No se ha documentado soporte de tool calling, function calling ni modo de razonamiento explicito.
- No se ha documentado soporte de vision, audio ni otras modalidades.
- No se ha documentado capacidad de agentes o razonamiento multi-paso.

## Casos de uso

- Atencion al cliente en urdu: el modelo puede gestionar conversaciones multi-turno en urdu e ingles gracias a su formato ChatML, siendo adecuado para chatbots de bajo coste en servicios dirigidos a comunidades urdu-parlantes.
- Traduccion y asistencia bilingue urdu-ingles: util como asistente de traduccion o generacion de contenido en ambos idiomas en aplicaciones de mensajeria y atencion publica.
- Despliegue en dispositivos sin GPU: gracias a las cuantizaciones GGUF de 0,4-0,6 GB, puede ejecutarse en CPU mediante llama.cpp o Ollama, habilitando asistentes locales en portatiles y equipos modestos.
- Prototipado rapido de aplicaciones conversacionales: su tamano reducido (menos de 500M de parametros) permite iterar rapidamente en experimentos de NLP en urdu sin necesidad de infraestructura GPU.
- Educacion y tutoria en urdu: puede emplearse como base para asistentes educativos en lengua urdu en entornos con recursos computacionales limitados.
- Investigacion en modelos de bajo recurso: sirve como punto de partida para fine-tuning en tareas especificas de urdu, dado su licencia Apache 2.0 permisiva y su tamano manejable para experimentacion academica.
- Generacion de contenido en ingles y urdu en entornos embebidos: integrable en aplicaciones de escritorio o movil mediante bindings de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q4_K_M) y 1,1 GB (f16) aproximadamente, segun la cuantizacion elegida.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona correctamente en RTX 3060, RTX 4090, A100, H100 y GPUs integradas modestas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (incluso GTX 1050 o superiores) y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base (no cuantizado) puede ejecutarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Wasl-0.5B-GGUF | ~0,5B | no disponible | urdu, ingles | Apache 2.0 | GGUF |
| Qwen2-0.5B | ~0,5B | 32K (segun documentacion publica de Qwen2) | multilingue (incluye ingles) | Apache 2.0 | safetensors, GGUF |
| Gemma-2B | ~2B | 8K | multilingue | Gemma license | safetensors, GGUF |

Wasl-0.5B se distingue de Qwen2-0.5B por su especializacion en urdu mediante continual pretraining y SFT, mientras que Qwen2-0.5B es un modelo generalista multilingue. Frente a Gemma-2B, Wasl-0.5B es cuatro veces menor en parametros, lo que reduce los requisitos de hardware pero tambien su capacidad general. No se dispone de datos de benchmarks comparativos publicados para Wasl-0.5B.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser entrenado principalmente en urdu e ingles, puede presentar sesgos derivados de los datos de entrenamiento no especificados.
- Riesgo de alucinacion: alto, dado el tamano reducido del modelo (0,5B) y la ausencia de benchmarks que validen su fiabilidad.
- Limitaciones de contexto o idioma: solo se documentan urdu e ingles; no hay informacion sobre la longitud de contexto soportada, lo que puede limitar conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; sin restricciones adicionales conocidas.
- Caveats para produccion: el modelo no ha sido validado con benchmarks publicos; se recomienda evaluacion propia antes de uso en produccion. La cuantizacion Q3_K_M esta marcada como "lower quality" por el autor de la cuantizacion. Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/mradermacher/Wasl-0.5B-GGUF
- Modelo base: https://huggingface.co/TalalCoder/Wasl-0.5B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Wasl-0.5B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
