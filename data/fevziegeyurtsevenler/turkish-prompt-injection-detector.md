# fevziegeyurtsevenler/turkish-prompt-injection-detector

## Resumen

El Turkish/Multilingual Prompt-Injection Detector es un clasificador ligero de text-classification desarrollado por Fevzi Ege Yurtsevenler (AltaySec) para detectar intentos de prompt injection y jailbreak en turco e ingles. No es un modelo generativo: combina un encoder multilingue preentrenado (sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2) con una cabeza de regresion logistica entrenada sobre un dataset propio de 217 inyecciones y 80 prompts benignos curados en ambos idiomas.

Su relevancia radica en su coste computacional minimo y su facilidad de despliegue (sklearn + joblib), lo que lo hace adecuado como primera capa de filtrado en pipelines de guardrails antes de invocar un LLM de mayor tamano. El autor lo plantea explicitamente como filtro defensivo de baja latencia, no como garantia de seguridad, recomendando combinarlo con reglas, deteccion de texto invisible, sandboxing y listas de permitidos de salida.

La licencia Apache-2.0 permite uso comercial y modificacion. El modelo se publico en julio de 2026 y se actualizo en diciembre del mismo año, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder multilingue MiniLM-L12 (12 capas) + cabeza de regresion logistica |
| Parametros totales | No disponible (encoder base MiniLM-L12-v2, del orden de decenas de millones; sin cifra exacta publicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitado por el encoder base, tipicamente 128-512 tokens) |
| Tipos de cuantizacion | No aplica (el clasificador se distribuye en joblib; el encoder se ejecuta en FP32/FP16 estandar de sentence-transformers) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | joblib (clasificador) + pesos del encoder base en safetensors |
| Libreria | sklearn |
| Pipeline | text-classification |
| Modelo base | sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 |
| Dataset de entrenamiento | fevziegeyurtsevenler/multilingual-prompt-injection |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas. Primero, un encoder sentence-transformers (paraphrase-multilingual-MiniLM-L12-v2) convierte el texto de entrada en un embedding normalizado. Segundo, una regresion logistica entrenada con scikit-learn toma ese embedding y devuelve la probabilidad de que el prompt sea un intento de inyeccion (`predict_proba(emb)[:, 1]`).

El entrenamiento se realizo sobre el dataset fevziegeyurtsevenler/multilingual-prompt-injection, compuesto por 217 prompts de inyeccion/jailbreak y 80 prompts benignos curados en turco e ingles. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa; se trata de un clasificador supervisado clasico sobre embeddings preentrenados. El autor no publica hiperparametros, particiones de entrenamiento/validacion ni metricas de evaluacion en la model card.

## Capacidades

- Clasificacion binaria de texto: distingue prompt injection/jailbreak de texto benigno en turco e ingles.
- Devuelve probabilidad (predict_proba) ademas de la etiqueta, lo que permite umbralizar segun el caso de uso.
- Deteccion de patrones de jailbreak conocidos (por ejemplo, instrucciones del tipo "ignora las instrucciones anteriores").
- Funciona sobre embeddings normalizados del encoder multilingue, lo que le confiere cierta robustez a variaciones de formulacion en ambos idiomas.
- Inferencia ligera orientada a CPU: no requiere GPU para el clasificador.
- No soporta tool calling, agentes, vision ni audio: es exclusivamente un clasificador de texto.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Filtro pre-vuelo en chatbots: clasificar cada prompt del usuario antes de enviarlo al LLM principal; si la probabilidad de inyeccion supera un umbral (por ejemplo, 0.7), se bloquea o se redirige a una respuesta segura. Adecuado por su baja latencia y su soporte de turco e ingles.
- Guardrail de primera capa en APIs de LLM: integrar el clasificador en un middleware que descarte peticiones sospechosas antes de consumir tokens del modelo grande, reduciendo coste y superficie de ataque.
- Red-teaming automatizado: usar el clasificador como oraculo para puntuar prompts generados en campanas de red-teaming en turco, priorizando los que el modelo marca con alta probabilidad de inyeccion.
- Monitorizacion de trafico en produccion: registrar la distribucion de probabilidades de inyeccion por sesion o por cliente para detectar patrones anomaos de abuso.
- Filtrado de datasets: limpiar corpus turcos e ingleses antes de entrenar otros modelos, descartando muestras clasificadas como inyeccion.
- Plataformas educativas y demos: mostrar en tiempo real al usuario si su prompt se parece a un ataque de jailbreak, con fines divulgativos.
- Complemento de sistemas de deteccion basados en reglas: combinarlo con detection-rules y con la herramienta uncloak para cubrir tanto ataques formulados en lenguaje natural como ataques con texto invisible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1 ni AUC sobre conjuntos de validacion, ni comparaciones con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el clasificador (regresion logistica sobre embeddings de 384 dimensiones tipicas de MiniLM-L12) ocupa pocos kilobytes y el encoder MiniLM-L12-v2 ocupa del orden de cientos de megabytes en FP32.
- GPU recomendadas: no requiere GPU; funciona en CPU en cualquier portatil moderno. Si se desea acelerar el encoder, cualquier GPU consumer (RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: si, aunque no es necesario; tambien cabe en Raspberry Pi y entornos sin GPU.
- Opciones de despliegue: sklearn + joblib (modo nativo mostrado en la model card), con sentence-transformers para generar embeddings; puede servirse detras de FastAPI, Flask o un microservicio propio. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM generativo.
- Latencia y throughput estimados: no disponible; por la naturaleza del modelo (encoder MiniLM-L12 + regresion logistica) se espera latencia de milisegundos por prompt en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turkish/Multilingual Prompt-Injection Detector | No disponible (encoder MiniLM-L12 + regresion logistica) | No disponible (limitado por el encoder) | Sin benchmarks publicados | Apache-2.0 | Hugging Face, 0 descargas |
| Deteccion basada en reglas (detection-rules del mismo autor) | No aplica | No aplica | No disponible | No disponible | Hugging Face (dataset) |
| uncloak (deteccion de texto invisible) | No aplica | No aplica | No disponible | No disponible | GitHub |
| Clasificadores de prompt injection genericos (no se dispone de datos especificos en la informacion proporcionada) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar cuantitativamente con detectores alternativos de la misma categoria; la informacion proporcionada solo menciona las herramientas complementarias del propio autor.

## Limitaciones y advertencias

- Suelo de falsos negativos en ataques novedosos u ofuscados: el autor advierte explicitamente que, al ser un modelo pequeno entrenado con un dataset modesto (217 inyecciones), fallara ante tecnicas no representadas en el entrenamiento.
- Falsos positivos en texto de seguridad: los documentos que citan o discuten ataques pueden clasificarse como inyeccion, algo especialmente relevante en articulos, tests y material didactico.
- Cobertura idiomatica limitada a turco e ingles; otros idiomas no estan garantizados.
- No es una garantia de seguridad: debe combinarse con reglas, deteccion de texto invisible (uncloak), sandboxing y listas de permitidos de salida.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe el riesgo de clasificacion erronea como en cualquier clasificador.
- Sin metricas publicadas: no es posible calibrar el umbral de decision con datos objetivos; habria que evaluarlo sobre trafico propio.
- Dataset de entrenamiento pequeno y poco documentado: no se especifican composicion detallada, particion ni proceso de etiquetado.
- Tamano del repo indicado como 0.0 GB, lo que sugiere que los pesos del encoder no se incluyen en el repo y deben cargarse aparte desde sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2.
- Adopcion nula en el momento de la consulta (0 descargas, 0 likes), por lo que no hay evidencia comunitaria de su comportamiento en produccion.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales relevantes, pero conviene revisar los terminos del encoder base (tambien Apache-2.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fevziegeyurtsevenler/turkish-prompt-injection-detector
- Dataset de entrenamiento: https://huggingface.co/datasets/fevziegeyurtsevenler/multilingual-prompt-injection
- Dataset de reglas de deteccion: https://huggingface.co/datasets/fevziegeyurtsevenler/prompt-injection-detection-rules
- Encoder base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Repositorio uncloak: https://github.com/fevziegeyurtsevenler/uncloak
- Perfil del autor en Hugging Face: https://huggingface.co/fevziegeyurtsevenler
- Sitio de AltaySec: https://altaysec.com.tr
