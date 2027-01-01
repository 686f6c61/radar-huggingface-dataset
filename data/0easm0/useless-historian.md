# 0EASM0/Useless-Historian

## Resumen

Useless-Historian es un modelo de lenguaje de 51 millones de parametros desarrollado por el usuario 0EASM0, publicado en Hugging Face bajo el identificador 0EASM0/Useless-Historian. Se trata de un modelo GPT-2 entrenado desde cero como parodia sobre articulos de la Wikipedia en ingles acerca de la Segunda Guerra Mundial, con algunos nombres sustituidos por otros absurdos. El propio autor lo presenta explicitamente como una broma: el modelo inventa acontecimientos, mezcla responsabilidades historicas y no debe usarse como fuente de informacion historica.

Es relevante ahora unicamente como ejemplo de modelo de juguete (tiny model) con licencia abierta CC BY-SA 4.0, util para experimentar con inferencia local en GGUF, comprender el ciclo completo de publicacion en el Hub y probar pipelines de generacion de texto. No compite en capacidades con modelos de produccion: su contexto es de 256 tokens, solo procesa ingles y carece de entrenamiento para seguir instrucciones, chat o uso de herramientas.

La model card lo describe como un modelo de continuacion de texto, no como un asistente conversacional, y sugiere la entrada de prueba "World war two was".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (según model card y tags) |
| Parametros totales | 51.082.752 (~51 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer autoregresiva del tipo GPT-2, con aproximadamente 51 millones de parametros y una ventana de contexto de 256 tokens. La informacion disponible no detalla el numero de capas, dimensiones de atencion ni tamano del vocabulario.

El entrenamiento se realizo desde cero sobre articulos de la Wikipedia en ingles acerca de la Segunda Guerra Mundial, adaptados por el autor: se eliminaron las secciones de referencias y los encabezados, y algunos nombres fueron sustituidos por otros jocosos. El dataset original es obra de colaboradores de Wikipedia y esta bajo licencia CC BY-SA 4.0, lo que condiciona la licencia final del modelo. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion detallada del dataset, ni sobre etapas de ajuste (RLHF, DPO u otras). La unica innovacion tecnica destacable es su propia naturaleza de parodia: el autor advierte que el modelo fabrica eventos y mezcla hechos a proposito.

## Capacidades

- Generacion y continuacion de texto en ingles, a partir de un prefijo dado.
- No soporta chat ni dialogo multi-turno; la model card indica explicitamente que continua texto y no es un chatbot.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: solo ingles.
- No dispone de vision, audio, modo razonamiento ni otras capacidades especiales.
- Generacion de texto parodico con hechos historicos distorsionados de forma deliberada.

## Casos de uso

- Experimentacion docente con modelos GPT-2: sirve para explicar el funcionamiento de un transformer autoregresivo y de la generacion token a token en talleres de formacion, ya que su tamano permite ejecutarlo en cualquier portatil.
- Pruebas de pipelines de inferencia local: al estar distribuido en GGUF, permite validar integraciones con llama.cpp, Ollama o APIs compatibles con endpoints sin consumir recursos significativos.
- Pruebas de carga y benchmarking ligero de infraestructura: con 51 millones de parametros y un repo de 0,1 GB, es adecuado para comprobar despliegues, contenedores y sistemas de servido antes de escalar a modelos grandes.
- Generacion de texto creativo y absurdo para prototipos: su naturaleza parodica lo hace adecuado para demos de bots o narrativas generativas sin expectativas de veracidad.
- Ejemplo de publicacion y licenciamiento en el Hub: sirve para ilustrar como se aplica una licencia CC BY-SA 4.0 derivada de contenido de Wikipedia en un modelo publicado.
- Pruebas de seguridad y evaluacion de falsedad: utilizado como caso negativo para demostrar por que los modelos de lenguaje pueden producir informacion historica falsa, comparando sus salidas con fuentes reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy inferior a 1 GB en cuantizacion GGUF; con 51 millones de parametros en FP32 rondaria los 200 MB y en cuantizaciones de 4-8 bits significativamente menos.
- GPU recomendadas: no requiere GPU; funciona en CPU, y cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer, incluida la serie RTX 4090, RTX 30/20, GPUs integradas o incluso en una Raspberry Pi.
- Opciones de despliegue: llama.cpp, Ollama, transformers con el formato original, y APIs compatibles con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles; por su tamano se espera generacion de decenas de tokens por segundo en CPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Useless-Historian | ~51 M | 256 tokens | no disponible | CC BY-SA 4.0 | Hugging Face (GGUF) |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | benchmarks publicos conocidos | modificada de MIT | ampliamente disponible |
| DistilGPT-2 | 82 M | 1024 tokens | benchmarks publicos conocidos | modificada de Apache 2.0 | ampliamente disponible |
| TinyStories (modelos de ~50 M) | ~50 M | variable | benchmarks publicos en tareas de cuentos | variable segun version | Hugging Face |

La comparativa con GPT-2 small y DistilGPT-2 es solo estructural: ambos son modelos de continuacion de texto en ingles de tamano similar o algo mayor, con contexto superior (1024 tokens), mientras que Useless-Historian es un modelo de parodia sin evaluaciones publicadas.

## Limitaciones y advertencias

- Falsedad deliberada: la model card avisa de que "nada de lo que dice es verdad"; inventa acontecimientos y mezcla personajes y hechos historicos.
- Sesgos derivados de una fuente unica parcial (articulos de Wikipedia sobre la Segunda Guerra Mundial) y de las sustituciones de nombres introducidas por el autor; no hay informacion sobre sesgos medidos.
- Riesgo alto de alucinacion, acentuado por su naturaleza parodica y por el tamano reducido del modelo.
- Contexto muy limitado (256 tokens), insuficiente para tareas que requieran coherencia a largo plazo.
- Solo soporta ingles; no hay capacidades multilingues.
- No es un asistente: no sigue instrucciones ni mantiene conversaciones.
- Licencia CC BY-SA 4.0: permite uso comercial siempre que se mantenga la atribucion y se comparta igual; cualquier obra derivada debe publicarse bajo la misma licencia, lo que supone obligaciones de copyleft que hay que tener en cuenta en produccion.
- No debe utilizarse en contextos educativos, informativos o de atencion al publico donde se pueda tomar el texto generado como informacion historica real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0EASM0/Useless-Historian
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Wikipedia en ingles (fuente del dataset): https://en.wikipedia.org
