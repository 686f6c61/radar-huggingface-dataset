# IzonIcty/qwen3-0.6b-lovecraft

## Resumen

qwen3-0.6b-lovecraft es un ajuste fino mediante LoRA del modelo Qwen3-0.6B de Alibaba, entrenado por el usuario IzonIcty para continuar texto en el estilo del escritor estadounidense H. P. Lovecraft. No es un asistente conversacional ni un modelo instruido: su unica funcion es la generacion de prosa de continuacion a partir de un fragmento inicial, reproduciendo el registro, el vocabulario y la cadencia del autor de Providence.

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B, con 596 millones de parametros, y anade un adaptador LoRA de rango 8 aplicado sobre 16 de las 28 capas del modelo base, lo que supone 2,88 millones de parametros entrenables (el 0,48 % del total). El entrenamiento se realizo sobre el corpus completo de ficcion de Lovecraft (105 obras, 712.529 palabras, aproximadamente 1,03 millones de tokens) y se ejecuto durante 3.700 iteraciones en un Apple M1 de 8 GB mediante mlx-lm.

Su relevancia es acotada y de nicho: sirve como ejemplo reproducible de ajuste de estilo sobre un modelo pequeno, con un coste de entrenamiento minimo, y como herramienta para generar pastiche lovecraftiano. No compite en capacidades generales con los modelos de su categoria y su propia model card advierte de que carece de seguimiento de instrucciones mas alla del que aporta el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con adaptador LoRA integrado |
| Parametros totales | 596.049.920 (596M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout estandar de transformers, con embeddings atados) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 596 millones de parametros y embeddings atados. Sobre esa base se aplico un ajuste LoRA de rango 8 limitado a 16 de las 28 capas, con 2,88 millones de parametros entrenables. El entrenamiento consistio en 3.700 iteraciones con batches de 1 y secuencias de 1.024 tokens, lo que suma 889.400 tokens procesados, con optimizador Adam a una tasa de aprendizaje de 1e-4. Se ejecuto en un Apple M1 con 8 GB de memoria usando mlx-lm.

El corpus de entrenamiento procede del dataset Lla-bas/lovecraft-comprehensive-corpus (licencia MIT, originado en Wikisource) y comprende las 105 piezas de ficcion de Lovecraft, con 712.529 palabras y aproximadamente 1,03 millones de tokens. El autor excluyo cartas, ensayos y poesia para mantener el caracter narrativo del corpus. La perdida de validacion oscilo entre 3,67 y 3,95 durante el entrenamiento y termino en 3,74, frente a 4,36 de una version anterior entrenada con una cuarta parte del texto. No se documenta uso de RLHF, DPO ni ninguna tecnica de alineacion; tampoco innovaciones de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto por continuacion: recibe un fragmento de prosa y lo prolonga en el registro de Lovecraft.
- Reproduccion de estilo: imita vocabulario, cadencia y giros propios del autor, incluida la adjetivacion arcaizante y la sintaxis larga.
- Generacion de prosa narrativa de ambientacion gotica y cosmica, con descripciones de decadencia, ruina y horror implicito.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles; no se documenta comportamiento fiable en castellano.
- No dispone de modo de pensamiento (thinking), vision ni audio.
- No es un modelo conversacional: la plantilla de chat se incluye en el repositorio, pero el entrenamiento se hizo sobre prosa plana.

## Casos de uso

- Generacion de ficcion de ambientacion lovecraftiana: dado un inicio de escena, el modelo la continua con el tono adecuado, util para escritores que buscan borradores de atmosfera antes de reescribir.
- Prototipado de estilo en proyectos de escritura creativa: sirve para comparar rapidamente variantes de continuacion con distintos prompts sin coste de inferencia relevante.
- Creacion de material para juegos de rol de horror cosmico: descripciones de localizaciones, diarios de personajes y fragmentos de manuscritos malditos generados en lote.
- Ejemplo docente de ajuste fino por LoRA: por su tamano y su coste de entrenamiento (un solo M1 de 8 GB), es un caso reproducible para explicar adaptadores de bajo rango y ajuste de estilo.
- Generacion de texto de relleno tematico para demos y prototipos: parrafos de ambientacion para maquetas de videojuegos o sitios web antes de contar con contenido definitivo.
- Investigacion sobre pastiche y atribucion de estilo: permite estudiar hasta que punto un modelo de 596M reproduce giros concretos del corpus y como varia la fidelidad con la longitud de la continuacion.
- Pruebas de infraestructura de inferencia: al ser pequeno y de licencia permisiva, sirve para validar pipelines de transformers, text-generation-inference o despliegues ligeros antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de evaluacion es la perdida de validacion reportada por el autor: 3,74 al final del entrenamiento, frente a 4,36 de una version previa entrenada con una cuarta parte del corpus.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- En cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF o se aplica cuantizacion dinamica) el consumo de pesos baja a rangos de 0,6 a 0,3 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU y en Apple Silicon.
- Cabe en GPU consumer: si, con margen amplio, incluidas GPUs de gama baja y portatiles.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (el repositorio esta marcado como compatible con endpoints), y previsiblemente llama.cpp u Ollama si se convierten los pesos, aunque no esta documentado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-0.6b-lovecraft | 596M | No disponible | Ajuste de estilo LoRA sobre Qwen3-0.6B | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 596M | No disponible en la informacion proporcionada | Modelo base generalista e instruido | Apache 2.0 | Hugging Face |
| IzonIcty/qwen3-1.7b-lovecraft | No disponible (base Qwen3-1.7B) | No disponible | Misma tarea de estilo, version mayor segun el autor | Apache 2.0 (presumible, no confirmado en la informacion) | Hugging Face |

El modelo base Qwen3-0.6B ofrece capacidades generales, instruccion y conversacion que este ajuste no conserva; a cambio, el ajuste aporta fidelidad de estilo que el base no tiene. La version de 1,7B del mismo autor se presenta en la model card como "la version mas grande y mejor", sin que se aporten metricas comparativas.

## Limitaciones y advertencias

- Con 596M de parametros, el modelo captura cadencia y vocabulario, pero no trama; pierde el hilo en continuaciones largas.
- Reproduce giros y frases del corpus original, lo que lo convierte en un pastiche y no en un escritor original; el texto de entrenamiento es de dominio publico en Estados Unidos, lo que mitiga el riesgo de licencia sobre el contenido.
- Entrenado en una sola pasada y sin ajuste de adherencia a instrucciones: no debe usarse como asistente ni esperar que siga ordenes.
- Riesgo de alucinacion alto en el sentido de generar contenido incoherente o sin relacion con el prompt a medida que avanza la continuacion.
- Sesgos: hereda los del corpus de Lovecraft, incluidos sus topicos racistas y xenofobos caracteristicos de la obra del autor; el modelo puede reproducir ese registro.
- Limitacion idiomatica: solo ingles; no hay evidencia de funcionamiento en castellano.
- Licencia Apache 2.0, que permite uso comercial, pero el uso comercial del estilo generado debe evaluarse por separado en cuanto a derechos de imagen o marca del autor.
- La model card advierte de que una version anterior del repositorio contenia pesos entrenados sobre un corpus reducido por un bug de parseo; esos pesos fueron sustituidos por el reentrenamiento descrito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IzonIcty/qwen3-0.6b-lovecraft
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Version mayor del mismo autor: https://huggingface.co/IzonIcty/qwen3-1.7b-lovecraft
- Dataset de entrenamiento: https://huggingface.co/datasets/Lla-bas/lovecraft-comprehensive-corpus
