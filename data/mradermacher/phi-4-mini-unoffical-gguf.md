# mradermacher/Phi-4-mini-UNOFFICAL-GGUF

## Resumen

Phi-4-mini-UNOFFICAL-GGUF es el repositorio de cuantizaciones GGUF estáticas del modelo Xiaojian9992024/Phi-4-mini-UNOFFICAL, publicado por el usuario mradermacher el 26 de enero de 2025. No se trata de un modelo entrenado desde cero por este autor, sino de una conversión a formato GGUF de un modelo base de aproximadamente 3.750 millones de parámetros (3.753.989.120 según los metadatos del Hub) etiquetado como conversacional y en inglés.

El repositorio proporciona 11 ficheros GGUF con cuantizaciones que van de Q2_K (1,7 GB) a f16 (7,6 GB), pensadas para ejecución local con llama.cpp y sus derivados. El modelo de origen es una fusión (merge) realizada con mergekit, según las etiquetas de la model card, lo que lo convierte en una variante no oficial del modelo Phi-4-mini.

Su relevancia práctica es acotada: facilita probar localmente una variante mergeada del modelo Phi-4-mini con requisitos de memoria muy bajos (2,4-2,8 GB en cuantizaciones recomendadas Q4_K_S y Q4_K_M), pero no dispone de licencia declarada, de ficha técnica detallada ni de datos de entrenamiento o benchmarks verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base Phi-4-mini; no detallada en la información disponible) |
| Parámetros totales | 3.753.989.120 (~3,75 mil millones) |
| Parámetros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (repo de 34,3 GB con todos los ficheros); modelo base en formato de transformers |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura a nivel de capas, atención ni detalles de entrenamiento del modelo. La model card identifica el modelo base como Xiaojian9992024/Phi-4-mini-UNOFFICAL y etiqueta el repositorio con mergekit y merge, lo que indica que el modelo de origen se generó mediante una fusión de pesos, presumiblemente de variantes de Phi-4-mini. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni procesos de RLHF o DPO.

Este repositorio concreto es una cuantización estática (quantize_version: 2, output_tensor_quantised: 1) de los pesos del modelo base para el formato GGUF. No se proporcionan cuantizaciones ponderadas ni imatrix, aunque el autor indica que podrían solicitarse mediante una discusión de la comunidad. Tampoco se detalla si el modelo incorpora innovaciones técnicas propias.

## Capacidades

- Generación de texto en inglés, con etiqueta de pipeline "conversational".
- Conversación multi-turno, en la medida que permita el modelo base.
- Capacidades de código, matemáticas o razonamiento: no documentadas en la información disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Multilingüismo: limitado al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Inferencia local en portátil: con Q4_K_M (2,5 GB) puede ejecutarse en CPU con llama.cpp o en una GPU integrada, útil para prototipos de chat en inglés sin conexión.
- Pruebas de evaluación de fusiones: sirve para comparar una combinación concreta de pesos Phi-4-mini frente al modelo oficial antes de invertir en infraestructura.
- Asistentes de chat embebidos en aplicaciones de escritorio: el tamaño de 2,4-2,8 GB permite integrar un modelo conversacional en herramientas locales tipo cliente de escritorio.
- Experimentación académica con cuantizaciones: el rango de Q2_K a Q8_0 facilita estudiar el impacto de la cuantización en la calidad y la latencia.
- Pipelines de texto en entornos sin GPU: al ser GGUF ejecutable en CPU, encaja en tareas de generación de texto en lotes en servidores modestos.
- Desarrollo de aplicaciones compatibles con endpoints: la etiqueta endpoints_compatible sugiere desplegabilidad mediante servidores que exponen la API correspondiente (llama.cpp server, Ollama).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con Q2_K, 2,4-2,8 GB con Q4_K_S/Q4_K_M, 3,2-4,1 GB con Q6_K/Q8_0 y 7,6 GB con f16, más el espacio necesario para el contexto KV.
- GPU recomendadas: no hay cifras oficiales; por tamaño, cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente, e incluso GPUs integradas o ejecución en CPU.
- Cabe en GPU consumer: sí, en todas las cuantizaciones hasta Q8_0; f16 requiere alrededor de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM y TGI no consumen GGUF directamente sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Phi-4-mini-UNOFFICAL-GGUF | ~3,75 mil millones | No disponible | No disponible | GGUF | Fusión no oficial cuantizada |
| Modelo original Phi-4-mini (Microsoft) | ~3,8 mil millones | No disponible en esta ficha | No disponible en esta ficha | Safetensors / GGUF de terceros | Modelo oficial de referencia |
| Xiaojian9992024/Phi-4-mini-UNOFFICAL | ~3,75 mil millones | No disponible | No disponible | Transformers | Modelo base de este repositorio |

No se dispone de datos de benchmarks ni de contexto que permitan comparar calidad entre estas variantes.

## Limitaciones y advertencias

- No consta licencia en los metadatos ni en la model card; no se debe asumir uso comercial sin verificar la licencia del modelo base.
- Se trata de una fusión no oficial y de una cuantización de terceros, sin validación documentada de calidad frente al Phi-4-mini oficial.
- Solo se declara inglés como idioma.
- El autor advierte de que Q3_K_M tiene "lower quality" y que las cuantizaciones IQ suelen ser preferibles a cuantizaciones de tamaño similar.
- f16 (7,6 GB) se califica como "overkill" para un modelo de este tamaño.
- Sin documentación de contexto, datos de entrenamiento ni benchmarks, por lo que el riesgo de alucinación y los sesgos son desconocidos y no cuantificables.
- Al ser una fusión y una cuantización, pueden aparecer degradaciones específicas frente al modelo original no recogidas en la información.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Phi-4-mini-UNOFFICAL-GGUF
- Modelo base: https://huggingface.co/Xiaojian9992024/Phi-4-mini-UNOFFICAL
- Página de descargas del autor: https://hf.tst.eu/model#Phi-4-mini-UNOFFICAL-GGUF
- Referencia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
- Perfil del colaborador: https://huggingface.co/nicoboss
