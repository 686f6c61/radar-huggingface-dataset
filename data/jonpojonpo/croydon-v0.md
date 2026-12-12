# jonpojonpo/croydon-v0

## Resumen

Croydon v0 es un clasificador de texto derivado de ModernBERT-base, desarrollado por el usuario jonpojonpo, que asigna a cada pagina web una puntuacion de 0 a 5 indicando cuanto conocimiento sobre el Reino Unido puede aportar a un modelo de lenguaje. Forma parte del experimento abierto FineWeb-UK, cuyo objetivo es evaluar si filtrar texto por relevancia britanica produce modelos del Reino Unido mejores. El modelo esta pensado para convivir con la puntuacion educativa de FineWeb-Edu, de modo que cada pagina reciba dos notas en la misma escala 0-5.

Tecnicamente es un fine-tune de ModernBERT-base (149 millones de parametros, encoder transformer) con mean pooling y una cabeza lineal de seis salidas, entrenado por destilacion de las distribuciones de probabilidad de un profesor Qwen3.8-27B. El resultado es un clasificador rapido (unas 220 paginas por segundo en una RTX 4090 en bf16) que reproduce el juicio del profesor con una correlacion de rangos de Spearman de 0,965 sobre paginas retenidas.

Su relevancia es doble: por un lado, demuestra un flujo de destilacion de etiquetas suaves para filtrado de datos a gran escala; por otro, es un componente practico para construir corpus orientados a un dominio geografico concreto. El autor lo marca explicitamente como experimental y aun no validado contra juicio humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base) con mean pooling y cabeza lineal de 6 clases |
| Parametros totales | 149.018.886 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (truncacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor reporta inferencia en bf16) |
| Idiomas soportados | en (ingles; dominio definido como britanico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) mas configuracion croydon.json |
| Pipeline | text-classification |
| Tamano del repo | 0,6 GB |
| Modelo base | answerdotai/ModernBERT-base |
| Profesor de destilacion | Qwen3.8-27B (UD-IQ4_XS, thinking desactivado) |
| Salida | Distribucion de probabilidad sobre 6 clases (0-5); score como media ponderada |

## Arquitectura y entrenamiento

El estudiante es ModernBERT-base, un encoder transformer con atencion bidireccional, al que se anade mean pooling sobre la ultima capa oculta y una cabeza lineal de 6 dimensiones (una por nivel de la escala). La entrada se trunca a 512 tokens, de modo que las paginas largas se juzgan por su apertura. El modelo no ejecuta codigo del repositorio: el autor proporciona una clase Python minima que carga el encoder con `AutoModel.from_pretrained` y los pesos con `safetensors.torch.load_file`.

El entrenamiento se hizo por destilacion de etiquetas suaves. Se recopilaron 27.000 paginas `.uk`, mitad del shard `000_00000` de `sample/10BT` de FineWeb-Edu (revision `87f09149`) y mitad del mismo shard de FineWeb plano (revision `9bb295dd`), para cubrir todo el rango de calidad. El profesor Qwen3.8-27B leyo los primeros 2.400 caracteres de cada pagina y se extrajo la probabilidad de cada nivel directamente de los logits del token de respuesta, sin parsear texto generado. El estudiante se entreno durante 3 epocas sobre esas distribuciones completas. La distribucion de etiquetas redondeadas del profesor fue muy desigual: en FineWeb-Edu, 508 paginas con 0, 3.649 con 1, 1.803 con 2, 3.980 con 3, 3.462 con 4 y 98 con 5; en FineWeb plano, 557 con 0, 1.964 con 1, 1.854 con 2, 4.791 con 3, 4.316 con 4 y 18 con 5.

## Capacidades

- Clasificacion de texto en una escala ordinal de 0 a 5 segun relevancia y riqueza de conocimiento sobre el Reino Unido.
- Salida probabilistica por clase, lo que permite usar el score continuo (media ponderada, p. ej. 3,47), normalizarlo como `score / 5`, o calcular la probabilidad de "fuertemente britanico" (clases 4 o 5).
- Filtrado de corpus a gran escala: pensado para combinarse con la puntuacion de FineWeb-Edu en pipelines de curacion de datos.
- Discriminacion por contenido y no por dominio del sitio: una pagina `.co.uk` sobre politica estadounidense debe puntuar 0.
- Inferencia rapida en GPU consumer (unas 220 paginas por segundo en RTX 4090 en bf16).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Curacion de corpus para modelos britanicos: puntuar cada pagina de un crawl `.uk` y conservar las que superan un umbral (por ejemplo, probabilidad de clase 4 o 5 alta) para entrenar modelos con conocimiento local mas denso.
- Filtrado combinado con FineWeb-Edu: aplicar ambas puntuaciones sobre la misma escala 0-5 y quedarse con paginas que sean a la vez educativas y britanicas, reduciendo el ruido de contenido global irrelevante.
- Construccion de datasets de dominio para administracion publica: seleccionar paginas sobre derecho, gobierno local, servicios publicos o historia institucional britanica para fine-tunes especializados.
- Analisis de cobertura geografica de un crawl: medir la distribucion de scores de un corpus para detectar sesgos hacia contenido global o estadounidense y decidir que fuentes ampliar.
- Enriquecimiento de metadatos en un motor de busqueda o RAG: anadir a cada documento un atributo de "britanicidad" que module el ranking o la seleccion de contexto en consultas con intencion local.
- Investigacion sobre destilacion de clasificadores: usar el par profesor Qwen3.8-27B / estudiante ModernBERT como referencia reproducible para experimentos de etiquetas suaves en filtrado de datos.
- Preetiquetado para anotacion humana: priorizar que paginas revisar manualmente (las cercanas al umbral 3,5) en lugar de muestrear aleatoriamente.

## Benchmarks y rendimiento

Los datos publicados miden la concordancia con el profesor en 1.500 paginas retenidas, no la calidad absoluta del juicio:

| Medida | Global | FineWeb-Edu | FineWeb plano |
|---|---|---|---|
| Correlacion de rangos (Spearman) | 0,965 | 0,956 | 0,972 |
| Error absoluto medio | 0,18 | 0,20 | 0,17 |
| Mismo score redondeado | 86,1% | 84,1% | 88,1% |
| Dentro de un punto | 98,9% | 98,4% | 99,4% |
| Recall con score >= 3,5 | 89,8% | 89,8% | 90,2% |
| Precision con score >= 3,5 | 92,3% | 91,6% | 93,0% |

Throughput reportado: aproximadamente 220 paginas por segundo en una RTX 4090 compartida en bf16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con otros clasificadores de filtrado.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en bf16 para los 149 millones de parametros, mas el overhead de activaciones con batch; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: RTX 4090 (referencia del autor, 220 paginas/s), A100 o H100 para procesamiento masivo de corpus; cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente.
- Cabe en GPU consumer: si, sin problema, incluso en tarjetas de gama baja.
- CPU: viable para volumenes moderados, aunque no se publica throughput en CPU.
- Opciones de despliegue: el autor solo documenta inferencia directa con PyTorch, Transformers y safetensors mediante la clase `Croydon`. Al ser un modelo con cabeza personalizada, no es plug-and-play en vLLM, TGI u Ollama sin adaptacion; llama.cpp requeriria conversion a GGUF y soporte de la cabeza de clasificacion.
- Latencia: no se publica latencia por peticion; el dato disponible es el throughput agregado de 220 paginas/s en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Croydon v0 | 149 M | 512 tokens | Clasificacion UK 0-5 | Apache 2.0 | Hugging Face |
| FineWeb-Edu classifier | no disponible en la informacion | no disponible | Clasificacion educativa 0-5 | no disponible | Hugging Face |
| ModernBERT-base (base) | 149 M | 8.192 tokens (segun modelo base) | Encoder general | Apache 2.0 | Hugging Face |

La comparacion con FineWeb-Edu es la mas directa porque comparte escala y proposito de filtrado, pero no se dispone de sus especificaciones ni metricas en la informacion proporcionada. No se conocen otros clasificadores publicos de "britanicidad" con los que contrastar.

## Limitaciones y advertencias

- No validado por humanos: la concordancia reportada mide cuanto copia a Qwen3.8-27B, no si el profesor acierta; los errores del profesor pueden copiarse o amplificarse. Hay un conjunto de validacion etiquetado a mano pendiente.
- La escala mezcla dos conceptos ("sobre el Reino Unido" y "conocimiento britanico util"), y la frontera entre 3 y 4 es difusa.
- Solo se entreno con paginas `.uk`; el comportamiento sobre contenido britanico alojado en otros dominios (por ejemplo, `.com`) es incierto.
- Lee como maximo 512 tokens: las paginas largas se juzgan solo por su apertura, lo que puede infravalorar documentos densos.
- Definicion de "britanico" sesgada hacia la vision del profesor; puede infrarrepresentar Escocia, Gales, Irlanda del Norte o comunidades concretas. No se ha medido.
- No es un filtro de calidad ni de seguridad: debe combinarse con FineWeb-Edu u otros filtros y no usarse para juzgar personas.
- Clases extremas poco pobladas (solo 98 y 18 ejemplos de clase 5 en el conjunto de entrenamiento), lo que puede limitar la calibracion en la parte alta de la escala.
- El modelo no incluye codigo ejecutable en el repositorio; requiere definir la clase de carga manualmente, lo que anade friccion de integracion.
- Licencia Apache 2.0 permite uso comercial, pero el texto de entrenamiento (FineWeb y FineWeb-Edu) esta bajo ODC-By 1.0, con las obligaciones de atribucion que ello implica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonpojonpo/croydon-v0
- Repositorio del proyecto FineWeb-UK: https://github.com/jonpojonpo/fineweb-uk
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Profesor Qwen3.8-27B (GGUF): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
