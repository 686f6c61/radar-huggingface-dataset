# mradermacher/cerno-vl-0.8b-v1.0-GGUF

## Resumen

cerno-vl-0.8b-v1.0-GGUF es la version cuantizada en formato GGUF del modelo vision-lenguaje cerno-vl-0.8b-v1.0, desarrollado por apertixai y cuantizado por mradermacher. Se trata de un modelo de 752 millones de parametros (aproximadamente 0,8B) orientado a la toma de decisiones tipadas con probabilidades calibradas, lo que lo posiciona como una alternativa ligera para inferencia en dispositivo (on-device) con capacidades multimodales.

El modelo destaca por su enfoque en "system-one" y "typed-decisions", es decir, decisiones estructuradas y rapidas con salida de probabilidades calibradas, un patron poco comun en modelos de este tamano. Al estar disponible en multiples cuantizaciones GGUF (desde Q2_K hasta f16, ademas de los ficheros mmproj para la parte multimodal), permite desplegarlo en hardware muy modesto, incluidas GPU de consumo e incluso CPU.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, tamano reducido y soporte multimodal en un paquete GGUF listo para usar con llama.cpp y ecosistemas compatibles, lo que facilita la integracion en aplicaciones locales de vision y decision automatizada sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (detalles de arquitectura no disponibles) |
| Parametros totales | 752.393.024 (aproximadamente 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (apertixai/cerno-vl-0.8b-v1.0). Los tags del repositorio indican que se trata de un modelo vision-lenguaje con capacidades de "system-one", "typed-decisions", "calibrated-probabilities" y "decision-index", lo que sugiere un diseno orientado a producir decisiones estructuradas acompanadas de probabilidades calibradas, en lugar de generacion de texto libre puramente conversacional.

El tag "qat" indica que el modelo base fue entrenado con tecnicas de quantisation-aware training, lo que explica que las cuantizaciones GGUF mantengan calidad razonable incluso en niveles agresivos como Q4_K_S o Q3_K. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion GGUF fue realizada por mradermacher con quantize_version 2 y output_tensor_quantised 1, partiendo del modelo en formato Hugging Face transformers.

## Capacidades

- Generacion de texto en ingles con enfoque en decisiones tipadas y estructuradas.
- Capacidades de vision-lenguaje: procesa imagenes junto con texto (requiere cargar el fichero mmproj correspondiente en Q8_0 o f16).
- Salida de probabilidades calibradas para las decisiones generadas.
- Modo "system-one": respuestas rapidas y directas orientadas a decision.
- Indice de decisiones (decision-index) para trazabilidad de las salidas estructuradas.
- Conversacional (tag "conversational").
- Compatible con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Clasificacion de imagenes con probabilidades calibradas: el modelo puede recibir una imagen y devolver una decision tipada acompanada de su probabilidad, util para sistemas de triaje donde se necesita umbral de confianza.
- Filtrado visual en dispositivo: al caber en cuantizaciones de 0,5-0,9 GB, puede ejecutarse en moviles o dispositivos edge para prefiltrar imagenes antes de enviarlas a un modelo mayor.
- Automatizacion de decisiones en pipelines ligeros: su enfoque en typed-decisions permite integrarlo como clasificador estructurado en flujos donde la salida debe ser parseable y con score de confianza.
- Asistente visual local sin conexion: con llama.cpp y el fichero mmproj, puede desplegarse en un portatil para responder preguntas basicas sobre imagenes sin enviar datos a la nube.
- Prototipado rapido de aplicaciones vision-lenguaje: su tamano reducido (0,8B) permite iterar rapido en desarrollo y validar ideas antes de escalar a modelos mayores.
- Moderacion o verificacion de contenido visual: las probabilidades calibradas facilitan definir umbrales de aceptacion/rechazo en sistemas de moderacion automatizada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes GGUF, lo que permite medir el impacto de la cuantizacion en calidad y latencia dentro de un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo, sin contar KV cache ni mmproj): aproximadamente 0,5 GB en Q2_K/Q3_K_S, 0,6 GB en Q4_K_S/IQ4_XS/Q4_K_M, 0,7 GB en Q5/Q6, 0,9 GB en Q8_0 y 1,6 GB en f16.
- El fichero multimodal mmproj anade 0,2 GB (Q8_0) o 0,3 GB (f16).
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU y CPU.
- Despliegue recomendado con llama.cpp u Ollama (formato GGUF). vLLM y TGI no soportan GGUF de forma nativa; para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada, aunque por el tamano (0,8B) se espera inferencia en tiempo real en GPU de consumo.
- El repo ocupa 7,8 GB en total porque incluye todas las cuantizaciones; solo es necesario descargar la variante deseada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| cerno-vl-0.8b-v1.0 (este) | 0,8B | No disponible | Si | Apache 2.0 | Si (12 variantes) |
| Qwen2-VL-2B | 2B | No disponible en esta ficha | Si | Apache 2.0 | Si (comunidad) |
| SmolVLM-500M | 0,5B | No disponible en esta ficha | Si | Apache 2.0 | Si (comunidad) |
| Moondream2 | 1,9B | No disponible en esta ficha | Si | Apache 2.0 | Si (comunidad) |

Los datos de contexto y rendimiento de los modelos comparados no se han verificado en la informacion proporcionada; se incluyen solo como referencia de categoria (modelos vision-lenguaje pequenos con licencia permisiva). cerno-vl-0.8b se distingue por su enfoque en decisiones tipadas con probabilidades calibradas y por el entrenamiento con QAT, aspectos poco frecuentes en esta categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con entradas largas.
- Al ser un modelo de 0,8B, la profundidad de razonamiento y el conocimiento del mundo son limitados en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion inherente a modelos pequenos, especialmente en tareas abiertas de generacion de texto.
- El enfasis en "typed-decisions" sugiere que el modelo esta optimizado para tareas de decision estructurada; su rendimiento en generacion libre puede ser inferior.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base (apertixai/cerno-vl-0.8b-v1.0) por si anaden restricciones adicionales.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_S o superior para produccion.
- El autor de la cuantizacion indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de publicar; podrian aparecer mas adelante.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria del rendimiento real.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/cerno-vl-0.8b-v1.0-GGUF
- Modelo base: https://huggingface.co/apertixai/cerno-vl-0.8b-v1.0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#cerno-vl-0.8b-v1.0-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
