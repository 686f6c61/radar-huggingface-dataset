# llmsforall/Millie-2-Q3

## Resumen

Millie 2 Q3 es una cuantización de tres bits del modelo Qwen3.8-Flash-Next, adaptada por llmsforall para generación de texto en local. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 177.000 millones de parámetros totales y unos 6.700 millones activos por token, lo que permite un cómputo por token relativamente contenido pese al tamaño total del modelo. El checkpoint emplea pesos de expertos enrutados a tres bits y embeddings n-gram binarios, con un GGUF de 56,34 GB en disco.

La relevancia de esta ficha reside en su enfoque de despliegue: el Millie Runtime implementa técnicas de streaming de expertos y de streaming de atención para ejecutar el modelo cuando los pesos y la caché de atención exceden la memoria disponible. Esto abre la puerta a inferencia de un MoE de gran tamaño en hardware con memoria limitada, incluyendo plataformas de escritorio y móviles. La ventana de contexto nativa es de 262.144 tokens, extensible hasta un millón mediante YaRN.

El modelo se distribuye bajo la licencia Qwen Community License 1.0 y se apoya en la model card en un paper (arXiv:2611.41874) que describe los métodos de streaming. La información pública disponible sobre benchmarks, idiomas y detalles de entrenamiento es limitada, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | ~177 mil millones |
| Parametros activos | ~6.700 millones por token |
| Longitud de contexto | 262.144 tokens nativo; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | GGUF a 3 bits en pesos de expertos enrutados; embeddings n-gram binarios |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | GGUF (56,34 GB en disco) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con aproximadamente 177.000 millones de parámetros totales y unos 6.700 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Esta versión concreta es una cuantización de tres bits de Qwen3.8-Flash-Next, con pesos de expertos enrutados a tres bits y embeddings n-gram binarios. El repositorio incluye una cabeza de predicción multi-token (MTP) que debe descargarse junto con el resto del directorio del modelo.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. La innovación técnica destacable es el soporte del Millie Runtime para streaming de expertos y streaming de atención, que permite ejecutar el modelo cuando los pesos y la caché de atención superan la memoria disponible. El paper asociado (arXiv:2611.41874) describe ambos métodos.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y respuesta a instrucciones (pipeline text-generation, tag conversational).
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están listados.
- Capacidad especial: predicción multi-token (MTP) mediante cabeza dedicada incluida en el repositorio.
- Capacidad especial: ventana de contexto larga (262.144 tokens, extensible a 1M con YaRN).

## Casos de uso

- Inferencia local en equipos con memoria limitada: gracias al streaming de expertos del Millie Runtime, se puede ejecutar un MoE de 177.000 millones de parámetros totales en máquinas donde los pesos no caben íntegramente en memoria, paginando expertos bajo demanda.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo (y hasta 1M con YaRN), el modelo puede analizar contratos, informes o bases de código extensas en una sola pasada sin truncar el contenido.
- Asistentes conversacionales en escritorio: el tag conversational y el pipeline text-generation permiten desplegar un chatbot multi-turno en macOS y Linux mediante el runtime oficial.
- Aplicaciones móviles on-device: el runtime ofrece soporte para iPhone y Android, lo que habilita asistentes de texto que se ejecutan en el dispositivo sin depender de la nube.
- Generación de texto asistida en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que resulta adecuado para borradores y resúmenes sobre información sensible.
- Investigación sobre cuantización y streaming: el checkpoint y el runtime sirven como banco de pruebas para estudiar el equilibrio entre precisión, memoria y latencia en MoE cuantizados a tres bits.
- Prototipado de aplicaciones de contexto largo: útil para experimentar con recuperación y razonamiento sobre ventanas de cientos de miles de tokens antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente enlaza a un ranking de IFBench en Papers with Code, sin cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF ocupa 56,34 GB en disco; con streaming de expertos y de atención el modelo puede ejecutarse aunque los pesos y la caché superen la memoria disponible, por lo que el requisito de VRAM depende del grado de paginación.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No se especifica; el enfoque de streaming está pensado precisamente para escenarios con memoria insuficiente, incluyendo equipos de escritorio y móviles.
- Opciones de despliegue: Millie Runtime (macOS, Linux, iPhone, Android). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Millie 2 Q3 | ~177B | ~6,7B | 262.144 (1M con YaRN) | Qwen Community License 1.0 | GGUF 3 bits |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | Qwen Community License 1.0 | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre modelos comparables en la información proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La cuantización a tres bits de los pesos de expertos puede degradar la calidad respecto al modelo base; no se han publicado métricas de esa pérdida en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado fuera de los idiomas del modelo base.
- La licencia Qwen Community License 1.0 es de tipo "other" e impone condiciones específicas; es necesario revisar el archivo LICENSE antes de un uso comercial.
- El despliegue requiere el Millie Runtime para aprovechar el streaming de expertos y atención; no se documentan rutas alternativas de inferencia.
- Es necesario descargar el directorio completo, incluida la cabeza MTP, para un funcionamiento correcto.
- El rendimiento y la latencia con streaming dependen del almacenamiento y del ancho de banda de memoria del dispositivo, y no se han publicado cifras.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmsforall/Millie-2-Q3
- Paper (arXiv:2611.41874): https://arxiv.org/abs/2611.41874
- Millie Runtime (GitHub): https://github.com/llmsforall/millie-runtime
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Ranking IFBench en Papers with Code: https://paperswithcode.co/api/v1/papers/2611.41874/leaderboard-badge-link?eval=52059
