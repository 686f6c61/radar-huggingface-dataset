# fintanlabs/Fintan-4B-GGUF

## Resumen

Fintan-4B-GGUF es una distribucion en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por Fintan Labs (Garnet Taurus Ltd, Reino Unido) bajo licencia Apache 2.0. No se trata de un modelo nuevo entrenado desde cero, sino de un empaquetado orientado a despliegue local que anade una capa de enrutamiento ("front door") y un mecanismo de actualizaciones incrementales sobre el modelo base de 4.326.350.848 parametros.

La propuesta del autor es un sistema de aprendizaje continuo ligero: el repositorio incluye dos variantes cuantizadas del modelo (una "plain" y otra con una actualizacion de noticias de noviembre de 2026 incorporada), junto con scripts en Python y shell para servir ambos modelos mediante Ollama y enrutar cada peticion al que corresponda. El modelo base Qwen3.5-4B aporta las capacidades generales de generacion, razonamiento y codigo; Fintan anade la capa de conocimiento actualizable.

Es relevante para desarrolladores que quieran experimentar con actualizaciones de conocimiento sin reentrenar el modelo completo, y para quienes necesiten un despliegue local en hardware modesto (el autor reporta 11,5 GB de VRAM con ambos modelos cargados y un contexto de 8k). El proyecto se declara en fase temprana y varias combinaciones (contextos menores, carga de un solo modelo en GPU de 8 GB, LM Studio, Windows) no han sido medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B); no se detalla en la informacion disponible |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8k en las mediciones reportadas; no se especifica el maximo del modelo base |
| Tipos de cuantizacion | Q4_K_M (4 bits, 2,8 GB) y Q8_0 (8 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (el modelo base Qwen/Qwen3.5-4B mantiene su propia licencia y terminos) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen/Qwen3.5-4B, un transformer de 4.326.350.848 parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card de Qwen y no se incluyen aqui.

La innovacion de esta distribucion no esta en el entrenamiento del modelo base, sino en el mecanismo de aprendizaje continuo: el repositorio incluye un "learner" y un conjunto de actualizaciones (`updates/`, `manifest.json`, `background.json`) que se cargan junto al modelo base y se activan por peticion. En Mac con Apple Silicon, las nuevas actualizaciones se aprenden localmente usando MLX. Un componente de enrutamiento en Python puro decide, para cada consulta, si se responde con el modelo "plain" o con la variante que incorpora la actualizacion de noticias. Las cuantizaciones se generan en Q4_K_M y Q8_0 para llama.cpp y Ollama.

## Capacidades

- Generacion de texto conversacional multi-turno (etiquetado como "conversational").
- Razonamiento y respuesta a preguntas de conocimiento general, heredados del modelo base.
- Razonamiento matematico: el autor reporta 92,0% en GSM8K (200 preguntas).
- Conocimiento factual actualizable mediante el mecanismo de actualizaciones incrementales (la actualizacion de noticias de 2026-11-27 responde a 172 preguntas especificas).
- Enrutamiento automatico de peticiones entre modelo base y modelo actualizado mediante el "front door".
- Aprendizaje continuo local en Apple Silicon mediante MLX (fase temprana).
- Servido compatible con la API de chat completions de OpenAI a traves del front door (puerto 8900).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente local de conocimiento actualizado: el front door envia las preguntas sobre temas cubiertos por la actualizacion al modelo "news" y el resto al modelo "plain", de modo que un asistente domestico puede responder sobre noticias recientes sin reentrenar el modelo completo.
- Despliegue en estaciones de trabajo con GPU de consumo: con Q4_K_M (2,8 GB) el modelo cabe en tarjetas de gama media; el autor reporta 11,5 GB de VRAM con ambos modelos cargados a 8k de contexto.
- Prototipado de aprendizaje continuo: investigadores pueden usar el learner y el modelo base Q8_0 para experimentar con actualizaciones de conocimiento sobre un Mac con Apple Silicon y MLX, midiendo la degradacion en tareas generales (el autor reporta 70,7% en MMLU frente a 71,3% del modelo plain).
- Evaluacion de pipelines RAG frente a actualizacion de pesos: el sistema permite comparar el enfoque de inyectar conocimiento en los pesos (actualizacion) con el enrutamiento a un modelo base, usando las mismas 172 preguntas de referencia.
- Servicio de chat compatible con OpenAI en infraestructura propia: al exponer `/v1/chat/completions` en el puerto 8900, puede integrarse como backend en aplicaciones existentes que ya hablan el formato de la API de OpenAI.
- Educacion y demos sobre cuantizacion: los ficheros Q4_K_M y Q8_0 permiten ilustrar el impacto de la cuantizacion en calidad (MMLU 70,7% frente a 71,3%) y en memoria en un mismo modelo.
- Automatizacion de resumenes de noticias: la variante con la actualizacion incorporada puede generar respuestas sobre los eventos cubiertos, aunque el autor advierte que responde "por la via corta" y no debe usarse de forma aislada.

## Benchmarks y rendimiento

Datos reportados por el autor (30 de noviembre, una tarjeta, Ollama 0.40.19, contexto de 8k, 8 peticiones simultaneas, a traves del front door, una sola ejecucion):

| Benchmark | Fintan-4B (con enrutamiento) | Modelo plain |
|---|---|---|
| Preguntas de noticias incluidas (172) | 144 correctas | no medido |
| MMLU (300 preguntas) | 70,7% | 71,3% |
| GSM8K (200 preguntas) | 92,0% | 92,0% |
| Enrutamiento de peticiones ordinarias (500) | 500 al modelo plain | no aplica |
| Enrutamiento de preguntas de noticias (172) | 172 al modelo news | no aplica |

En Apple M2 Pro (runner macOS de GitHub, 1 de diciembre, Ollama 0.40.19) el mismo directorio respondio 15 de 16 preguntas de noticias a traves del front door. En llama.cpp server con el modelo base Q8_0 (2 de diciembre, ejecutado sobre GPU), se obtuvieron 146 de 172 preguntas de noticias correctas y 0 de 20 peticiones cotidianas desviadas a la actualizacion. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,5 GB con ambos modelos cargados (Q4_K_M) a 8k de contexto, segun el autor.
- El fichero Q4_K_M ocupa 2,8 GB en disco; el Q8_0 es mayor (el repo completo son 10,2 GB).
- GPU recomendadas: no se especifican modelos concretos; las mediciones se hicieron "en una tarjeta" sin identificar y en un Apple M2 Pro.
- Cabe en GPU de consumo: si, al menos con la variante Q4_K_M; el autor no ha medido el caso de un solo modelo cargado en una tarjeta de 8 GB.
- Opciones de despliegue: Ollama 0.40.19 o superior (obligatorio; 0.40.17 arranca pero falla en cada respuesta), llama.cpp server y el front door en Python 3 incluido en el repositorio. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; solo se indica la configuracion de 8 peticiones simultaneas sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fintan-4B-GGUF | 4.326.350.848 | 8k medido | Apache 2.0 | GGUF (Q4_K_M, Q8_0) | Incluye capa de aprendizaje continuo y enrutamiento |
| Qwen/Qwen3.5-4B | 4.326.350.848 (mismo modelo base) | no disponible | propia de Qwen | safetensors | Modelo base sin actualizaciones ni front door |
| Alternativas de ~4B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion mas directa es con el propio Qwen/Qwen3.5-4B, del que este repositorio es una redistribucion cuantizada. No se dispone de datos de benchmarks de terceros para establecer comparaciones con otros modelos de tamano similar.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se garantiza calidad en castellano ni en otros idiomas.
- La variante con la actualizacion incorporada no debe usarse de forma aislada: responde todo "por la via corta" aprendida y no aprende en la maquina del usuario.
- Requiere Ollama 0.40.19 o superior; versiones anteriores fallan en cada respuesta.
- El aprendizaje continuo solo esta documentado para Apple Silicon con MLX; no se ha medido en Windows ni en LM Studio.
- No se han medido contextos menores ni la carga de un solo modelo en una GPU de 8 GB.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de fidelidad factual mas alla de las 172 preguntas de referencia.
- Sesgos: no se documentan analisis de sesgo en la informacion proporcionada.
- El modelo base Qwen/Qwen3.5-4B mantiene su propia licencia y terminos, que pueden imponer condiciones adicionales al uso comercial.
- Proyecto en fase temprana segun el propio autor; los resultados provienen de una unica ejecucion y no deben tomarse como medidas estables.
- El front door debe usarse en el puerto 8900, no en el puerto propio de Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fintanlabs/Fintan-4B-GGUF
- Modelo completo con learner y documentacion: https://huggingface.co/fintanlabs/Fintan-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio del autor: https://fintanlabs.com
