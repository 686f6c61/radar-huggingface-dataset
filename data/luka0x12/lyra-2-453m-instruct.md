# luka0x12/Lyra-2-453M-Instruct

## Resumen

Lyra-2-453M-Instruct es la variante ajustada por instrucciones del modelo base Lyra-2-453M, desarrollado por el autor independiente luka0x12 (Serbia). Se trata de un modelo de generacion de texto de 453 millones de parametros entrenado desde cero sobre una unica GPU RTX 3060 Ti, con una arquitectura propia denominada SPAN y una ventana de contexto de 8192 tokens.

El modelo resuelve el problema de disponer de un asistente conversacional pequeno y ligero (menos de 1 GB de pesos) que funcione en hardware de consumo, con soporte para ingles y serbio. Es relevante como ejemplo de entrenamiento from-scratch reproducible en hardware domestico, con codigo de entrenamiento publico y licencia permisiva Apache-2.0.

El propio autor advierte explicitamente de que el modelo es fluido pero no fiable: produce respuestas gramaticalmente correctas y con buen registro, pero falla en hechos, razonamiento multi-paso y consistencia entre turnos. Debe entenderse como una base experimental o didactica, no como un asistente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPAN (arquitectura personalizada, transformer con atencion grouped-query y capas con ventana) |
| Parametros totales | 452.951.808 (~453M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | Ingles (en) y serbio (sr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es identica a la del modelo base Lyra-2-453M, descrita por el autor como "SPAN": una arquitectura personalizada de tipo transformer que emplea atencion grouped-query (GQA) y capas con ventana (windowed layers). Esta combinacion reduce el coste de la cache KV a solo 41 MB con la ventana completa de 8192 tokens. El modelo se entreno desde cero en una unica RTX 3060 Ti; los detalles del corpus, del optimizador y de la especificacion SPAN remiten a la model card del modelo base, no incluida en la informacion disponible.

El ajuste por instrucciones consistio en 1791 pasos de supervised fine-tuning sobre el checkpoint base, con la perdida enmascarada unicamente en los tokens del asistente. El formato de chat empleado es `<|user|>...<|assistant|>...<|eos|>`. No se documenta el uso de RLHF, DPO u otras tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto conversacional en ingles y serbio.
- Buen manejo del registro, la gramatica, saludos y turnos conversacionales cortos.
- Capacidad de declarar su propia identidad.
- Formato de chat con roles de usuario y asistente y token de fin de secuencia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso (de hecho, el autor indica que falla en esta tarea).
- No se documenta modo de razonamiento explicito ni capacidades de vision o audio.
- Gestion de historial en el script `chat.py`: `/reset` limpia el historial, `/quit` sale y el historial se limpia automaticamente al llenarse la ventana de 8192 tokens.

## Casos de uso

- Chatbot ligero en local para pruebas de infraestructura: el modelo cabe en ~1,1 GB de VRAM con el contexto completo y permite validar pipelines de inferencia (tokenizacion, gestion de historial, servidor HTTP) sin depender de APIs externas.
- Prototipado de interfaces conversacionales: con 8192 tokens de contexto y un script de chat incluido, sirve para construir demos de UI de chat y evaluar el comportamiento de turnos cortos antes de escalar a un modelo mayor.
- Experimentacion educativa en entrenamiento from-scratch: el codigo de entrenamiento esta publicado y el modelo se entreno en una RTX 3060 Ti, lo que lo convierte en una referencia practica para estudiar el ciclo completo (tokenizador, preentrenamiento, SFT con enmascarado de perdida).
- Investigacion sobre arquitecturas con cache KV reducida: con solo 41 MB de cache a 8192 tokens gracias a GQA y capas con ventana, es un banco de pruebas para medir el impacto de estas tecnicas en memoria y latencia.
- Generacion de texto en serbio para pruebas de cobertura linguistica: al ser uno de los pocos modelos pequenos que declara soporte de serbio, puede usarse para validar tokenizadores y evaluaciones multilingues en ese idioma.
- Evaluacion de riesgos de alucinacion: dado que el autor documenta fallos factuales concretos (por ejemplo, afirmar que Francia es una ciudad de Alemania), el modelo es util como caso de estudio para disenar detectores de alucinacion y filtros de salida.
- Demos sin GPU: el script admite `--cpu` con ~2 GB de RAM del sistema, lo que permite ejecutar el modelo en portatiles o entornos sin acelerador para pruebas funcionales basicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1,1 GB a contexto completo (8192 tokens), segun la model card.
- Cache KV: 41 MB a 8192 tokens (atencion grouped-query mas capas con ventana).
- RAM en CPU: ~2 GB de memoria del sistema con la opcion `--cpu`.
- GPU recomendadas: no hay recomendaciones especificas; el modelo base se entreno en una RTX 3060 Ti, por lo que cualquier GPU consumer moderna (RTX 3060 Ti y superiores) es mas que suficiente.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos ~1,5 GB de VRAM libre.
- Opciones de despliegue: el autor publica un script `chat.py` con dependencias `torch`, `safetensors`, `sentencepiece` y `numpy`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables de la misma categoria. Como referencia estructural, el modelo se situa en la clase de modelos de ~450M parametros con contexto de 8192 tokens, licencia Apache-2.0 y soporte de ingles y serbio, pero no constan comparativas publicadas con alternativas concretas.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Lyra-2-453M-Instruct | ~453M | 8192 | en, sr | Apache-2.0 | Publicado (137 descargas, 3 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor declara que el modelo "es fluido y no es fiable": responde con seguridad a preguntas factuales de forma incorrecta (ejemplos documentados: "France is a cultural and historical city in Germany" y un fundador y fecha inventados).
- Inconsistencia entre muestreos: incluso en preguntas simples como la capital de Francia acierta en algunas muestreos y falla en otros.
- No es apto para razonamiento multi-paso, coherencia entre turnos ni para tareas que requieran datos en tiempo real.
- Cobertura linguistica limitada a ingles y serbio; no hay garantias para otros idiomas.
- Contexto maximo de 8192 tokens; el script de chat limpia el historial automaticamente al llenarlo, por lo que se pierde el contexto previo.
- Riesgo alto de alucinacion: cualquier uso en produccion requeriria verificacion de hechos o restriccion a tareas de plantilla y conversacion corta.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, etc.), por lo que el despliegue depende de PyTorch y safetensors.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion, siempre que se mantenga el aviso de licencia y la atribucion correspondiente. No obstante, las limitaciones de fiabilidad desaconsejan su uso comercial en tareas factuales.
- El modelo se creo y actualizo el 28 de diciembre de 2026, con un historial de adopcion muy bajo (137 descargas, 3 likes), lo que implica escasa validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/luka0x12/Lyra-2-453M-Instruct
- Modelo base: https://huggingface.co/luka0x12/Lyra-2-453M
- Codigo de entrenamiento: https://github.com/luka0x12/lyra2
