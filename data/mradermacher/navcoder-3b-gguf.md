# mradermacher/NavCoder-3B-GGUF

## Resumen

NavCoder-3B-GGUF es la distribucion en formato GGUF del modelo NavCoder-3B, un modelo de lenguaje especializado en codigo desarrollado por el usuario Navaneeth123456789 y cuantizado por mradermacher. Se trata de un modelo de aproximadamente 3.086 millones de parametros construido sobre la arquitectura Qwen2 (derivado de Qwen2.5-Coder-3B-Instruct) y afinado mediante la tecnica rsLoRA, lo que lo situa en la categoria de modelos compactos orientados a tareas de programacion.

El modelo base original (Navaneeth123456789/NavCoder-3B) ha sido convertido a formato GGUF para permitir su ejecucion eficiente en hardware de consumo mediante llama.cpp y herramientas compatibles. Esta version incluye un conjunto completo de cuantizaciones estaticas que van desde Q2_K (1,4 GB) hasta f16 (6,3 GB), cubriendo distintos compromisos entre calidad y requisitos de memoria.

La relevancia de esta ficha reside en que el repositorio GGUF es el artefacto practico para desplegar el modelo en entornos locales y de produccion ligera. El modelo hereda la licencia qwen-research del modelo Qwen original, lo que condiciona su uso comercial. La informacion disponible sobre el entrenamiento, los datos utilizados y los benchmarks es muy limitada, por lo que numerosos aspectos tecnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen2 |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | qwen-research (other) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención completa estandar, tal como se deduce de la etiqueta `qwen2` y del modelo base Qwen2.5-Coder-3B-Instruct referenciado en la licencia. Sobre esta base, el autor aplico un ajuste fino mediante rsLoRA (rank-stabilized LoRA), una variante de LoRA que estabiliza el entrenamiento con rangos de adaptacion bajos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion la realiza mradermacher mediante su pipeline estandar de conversion a GGUF, con cuantizaciones estaticas (sin versiones ponderadas/imatrix en el momento de la publicacion). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Toda la informacion sobre el proceso de entrenamiento del modelo base original es no disponible en la documentacion proporcionada.

## Capacidades

- Generacion de codigo en ingles: el modelo esta etiquetado como especializado en tareas de programacion (`code`, `coding`).
- Conversacion multi-turno: la etiqueta `conversational` indica que el modelo base esta orientado a instrucciones y dialogo.
- Razonamiento sobre codigo y asistencia en programacion, heredado del modelo Qwen2.5-Coder-3B-Instruct subyacente.
- Soporte de tool calling / function calling: no disponible (no documentado en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Autocompletado de codigo en editores: el modelo, con 3,09 mil millones de parametros y cuantizaciones de 1,9-2,3 GB, puede ejecutarse localmente en un portatil con GPU de consumo para sugerir lineas y funciones en tiempo real.
- Asistente de programacion en local sin conexion: al distribuirse en GGUF, permite desplegar un asistente de codigo en entornos aislados o con requisitos de privacidad estrictos mediante llama.cpp u Ollama.
- Generacion de fragmentos de codigo en pipelines de CI: integrable como servicio ligero que genere o complete codigo en tareas automatizadas de desarrollo, dado su bajo coste de inferencia.
- Educacion y aprendizaje de programacion: el modelo puede explicar fragmentos de codigo y responder preguntas tecnicas en ingles, adecuado para entornos de formacion con recursos limitados.
- Prototipado rapido de funciones y scripts: util para generar borradores de codigo en fases tempranas de desarrollo donde prima la velocidad sobre la precision absoluta.
- Evaluacion y experimentacion en investigacion: al ser un modelo pequeno y cuantizado, sirve como banco de pruebas para estudiar ajustes rsLoRA y tecnicas de cuantizacion en tareas de codigo.
- Despliegue en dispositivos de borde: las cuantizaciones Q2_K (1,4 GB) y Q3_K_S (1,6 GB) permiten ejecucion en hardware con poca memoria, como mini-PC o Raspberry Pi con suficiente RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 1,4 GB (Q2_K), 1,9-2,0 GB (Q4_K_S / Q4_K_M), 2,3 GB (Q5_K), 2,6 GB (Q6_K), 3,4 GB (Q8_0) y 6,3 GB (f16), a los que hay que sumar la memoria para el contexto KV cache.
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM es suficiente para las cuantizaciones Q4-Q8; para f16 se recomienda al menos 8 GB. GPUs de datacenter (A100, H100) no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas de consumo (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, etc.), e incluso en GPUs integradas con suficiente memoria compartida para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI, pero esta version GGUF esta pensada para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NavCoder-3B-GGUF | 3,09 mil millones | no disponible | qwen-research | GGUF | Ajuste rsLoRA sobre Qwen2.5-Coder-3B-Instruct; solo ingles |
| Qwen2.5-Coder-3B-Instruct | 3,09 mil millones | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (modelo original de Qwen) | safetensors, GGUF | Modelo base de referencia, mas documentado y con benchmarks publicos |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 mil millones | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Alternativa mas ligera para hardware muy limitado |

La comparativa con el modelo base Qwen2.5-Coder-3B-Instruct es la mas relevante: NavCoder-3B anade un ajuste rsLoRA especifico, pero carece de la documentacion, benchmarks y licencia permisiva del original. Para uso comercial, el modelo original de Qwen ofrece licencia Apache 2.0, mientras que NavCoder-3B hereda la licencia qwen-research, mas restrictiva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datos de codigo en ingles, puede reflejar sesgos presentes en dichos datos.
- Riesgo de alucinacion: como todo modelo generativo de 3 mil millones de parametros, puede producir codigo sintacticamente plausible pero incorrecto o APIs inexistentes; requiere validacion.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada y se desconoce si conserva los 32.768 tokens del modelo base.
- Restricciones de licencia: la licencia qwen-research no es permisiva para uso comercial general; es necesario revisar los terminos en el enlace de licencia de Qwen2.5-Coder-3B-Instruct antes de cualquier despliegue comercial.
- Documentacion escasa: no hay informacion sobre datos de entrenamiento, benchmarks ni proceso de ajuste, lo que dificulta evaluar su calidad frente al modelo base.
- Cuantizaciones estaticas: no hay versiones ponderadas/imatrix, lo que puede suponer una ligera perdida de calidad frente a cuantizaciones optimizadas.
- Modelo de nicho con cero descargas y cero likes en el momento de la ficha: sin validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/NavCoder-3B-GGUF
- Modelo base original: https://huggingface.co/Navaneeth123456789/NavCoder-3B
- Licencia (Qwen2.5-Coder-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#NavCoder-3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
