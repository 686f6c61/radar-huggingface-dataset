# mradermacher/Counselling-QA-GGUF

## Resumen

Counselling-QA-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo RDeepak/Counselling-QA, un ajuste fino orientado a preguntas y respuestas en el ambito del asesoramiento psicologico. El trabajo de cuantizacion lo realiza mradermacher, un conocido publicador de versiones GGUF de modelos open source, manteniendo la licencia Apache 2.0 del modelo original. El modelo base esta construido sobre la arquitectura Gemma 2 y ha sido entrenado con las librerias Unsloth y TRL, lo que sugiere un ajuste fino supervisado (posiblemente con SFT/DPO) partiendo de un modelo Gemma 2 de aproximadamente 2.600 millones de parametros.

El modelo resuelve el problema de disponer de un asistente conversacional especializado en tematicas de salud mental y consejeria, con un enfoque en ingles, que pueda desplegarse en entornos con recursos limitados gracias a las cuantizaciones de 1,3 GB a 5,3 GB. Es relevante ahora porque permite ejecutar un modelo de dominio especifico en hardware de consumo (GPU de gama media o incluso CPU) mediante llama.cpp u Ollama, algo imposible con los modelos originales en precision completa.

Las cuantizaciones disponibles cubren desde Q2_K hasta f16, con recomendaciones explicitas del autor para Q4_K_M (rapida, recomendada) y Q8_0 (mejor calidad). El repositorio ocupa 24,5 GB e incluye todos los ficheros de cuantizacion estaticos; no se han publicado (por el momento) cuantizaciones ponderadas con imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) |
| Parametros totales | 2.614.341.888 (~2,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base RDeepak/Counselling-QA esta construido sobre Gemma 2, la familia de modelos abiertos de Google basada en transformer decoder-only con atencion por ventanas alternas y normalizacion RMSNorm. El ajuste fino se realizo con Unsloth (para eficiencia en memoria y velocidad de entrenamiento) y TRL, lo que indica un pipeline de entrenamiento supervisado tipico de la comunidad open source. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de consejeria ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La innovacion principal de esta ficha no reside en el modelo en si, sino en el trabajo de cuantizacion: mradermacher genera versiones estaticas en GGUF compatibles con llama.cpp, lo que permite ejecutar el modelo en CPU y GPU de consumo con perdida de calidad controlada. El autor advierte que no se han generado cuantizaciones ponderadas con imatrix, que suelen ofrecer mejor calidad por bit que las estaticas equivalentes.

## Capacidades

- Generacion de texto conversacional en ingles orientada a preguntas y respuestas sobre consejeria psicologica.
- Razonamiento basico y respuesta a consultas de salud mental dentro del dominio de entrenamiento.
- Soporte de conversaciones multi-turno (formato conversacional, tag `conversational`).
- Compatible con text-generation-inference y transformers.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No se ha documentado soporte de tool calling, function calling, agentes ni modos de razonamiento extendido (thinking mode).
- No se ha documentado soporte de vision ni audio.

## Casos de uso

- Asistente de primera acogida en portales de salud mental: el modelo puede gestionar conversaciones iniciales con usuarios que buscan orientacion, derivando a profesionales cuando sea necesario, gracias a su ajuste especifico en consejeria y a su bajo coste de despliegue en GGUF.
- Prototipado rapido de chatbots de apoyo emocional en entornos de investigacion: al ocupar entre 1,3 y 2,9 GB en cuantizaciones Q2-Q8, puede ejecutarse en una unica GPU de consumo o incluso en CPU, lo que facilita experimentacion sin infraestructura dedicada.
- Generacion de respuestas de ejemplo para entrenamiento de anotadores: el modelo puede producir respuestas de referencia en ingles para tareas de anotacion o evaluacion de calidad en proyectos de datos clinicos.
- Despliegue en dispositivos con recursos limitados: mediante llama.cpp u Ollama, el modelo puede integrarse en aplicaciones de escritorio o moviles que requieran inferencia local sin conexion.
- Educacion y simulacion de entrevistas: estudiantes de psicologia pueden practicar entrevistas simuladas con un modelo afinado en el dominio, usando la cuantizacion Q4_K_M por su equilibrio entre velocidad y calidad.
- Filtrado y triaje de consultas: en un pipeline de atencion al usuario, el modelo puede clasificar y responder consultas frecuentes sobre ansiedad, estres o duelo, reduciendo la carga de los profesionales.
- Investigacion sobre sesgos en modelos de dominio clinico: al ser un modelo pequeno y abierto, permite analizar como responde un sistema afinado en consejeria ante prompts sensibles, con fines de auditoria etica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~1,3 GB; Q4_K_M ~1,8 GB; Q8_0 ~2,9 GB; f16 ~5,3 GB. A esto hay que sumar el espacio para el contexto KV cache, que depende de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput. Tambien puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM (Q4_K_M ocupa ~1,8 GB).
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (para el modelo base en safetensors), transformers con el modelo original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tratarse de un modelo de ~2,6 B de parametros, se espera una latencia baja en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Counselling-QA-GGUF (este) | ~2,6 B | no disponible | Apache 2.0 | GGUF | Afinado en consejeria, solo ingles |
| Gemma 2 2B (base) | ~2,6 B | no disponible | Gemma license | safetensors, GGUF | Modelo generalista de Google, multilingue |
| Llama 3.2 3B | ~3,2 B | 128k | Llama 3.2 license | safetensors, GGUF | Generalista, multilingue, con tool calling |
| Phi-3-mini | ~3,8 B | 4k-128k | MIT | safetensors, GGUF | Generalista con buen rendimiento en razonamiento |

La comparativa se basa en caracteristicas publicas de los modelos; no se dispone de datos de benchmarks del modelo Counselling-QA para comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Modelo especializado en un dominio sensible (salud mental): no debe usarse como sustituto de atencion profesional. Riesgo de respuestas inadecuadas ante casos clinicos graves.
- Riesgo de alucinacion: como todo modelo generativo, puede producir informacion incorrecta o inventada, especialmente fuera de su dominio de entrenamiento.
- Limitacion de idioma: solo soporta ingles; no se ha validado su comportamiento en castellano u otros idiomas.
- Longitud de contexto no documentada: se desconoce la ventana real del modelo base, lo que limita el diseno de aplicaciones con contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma 2 tiene su propia licencia (Gemma license) que puede imponer restricciones adicionales; conviene revisar los terminos del modelo original.
- Sin cuantizaciones imatrix: las versiones disponibles son estaticas, por lo que la calidad por bit puede ser inferior a la de cuantizaciones ponderadas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Modelo pequeno (~2,6 B): capacidad limitada para razonamiento complejo o tareas que requieran conocimiento amplio del mundo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Counselling-QA-GGUF
- Modelo base: https://huggingface.co/RDeepak/Counselling-QA
- Pagina de descargas del autor: https://hf.tst.eu/model#Counselling-QA-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Reflexiones de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
