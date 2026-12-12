# giribalaji/qwen3.5-4b-sob-json

## Resumen

Qwen3.5-4B-SOB-JSON es un ajuste fino supervisado del modelo multimodal Qwen3.5-4B de Alibaba, especializado en extracción de información guiada por esquema. Recibe un contexto, una pregunta y un esquema JSON, y devuelve un único objeto JSON válido, sin bloque de razonamiento y sin texto adicional. Lo desarrolla el usuario giribalaji y se entrena exclusivamente sobre el split de texto del Structured Output Benchmark (SOB) de interfaze-ai.

El modelo conserva la arquitectura del base: 4.539 millones de parámetros totales, de los cuales 4.210 millones corresponden al modelo de lenguaje y 330 millones a la torre de visión heredada del Qwen3.5 original. El ajuste se realizó con LoRA de rango 16 sobre las capas lineales del modelo de lenguaje (27,9 millones de pesos entrenables) y el adaptador se fusionó después en los pesos base, de modo que el checkpoint resultante es un Qwen3.5 estándar sin código personalizado.

Su relevancia práctica es que convierte un modelo generalista de 4B en un extractor JSON fiable: tasa de JSON válido del 99,7 %, cobertura de estructura del 99,1 % y precisión de valores del 85,9 % en el conjunto de texto de SOB, frente al 79,1 % del base sin ajustar. Además, modifica la plantilla de chat para desactivar por defecto el modo de razonamiento, lo que reduce la latencia de 2 s a 260 ms por petición en el escenario evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), ajuste LoRA fusionado |
| Parametros totales | 4.539.265.536 (4,21B LM + 0,33B visión) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K verificado en evaluación (longitud nativa del base no disponible) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM |
| Tamano del repositorio | 9,1 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | interfaze-ai/sob (split de texto) |
| Etiquetas de razonamiento | Modo thinking desactivado por defecto vía `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso con torre de visión de 0,33B parámetros. El ajuste se aplicó únicamente sobre el modelo de lenguaje mediante LoRA de rango 16, alpha 32 y dropout 0,05 en las capas lineales, con 27,9 millones de pesos entrenables. La pérdida se calcula solo sobre la respuesta, que es el JSON de referencia escrito de forma compacta. Tras dos épocas y 3.344 pasos con tasa de aprendizaje 1e-4, warm-up y decaimiento coseno (181 minutos en una H200), el adaptador se fusionó en los pesos base.

Los datos de entrenamiento son los splits de train y validación de SOB en su parte de texto: 18.938 ejemplos. Se excluyeron 300 registros de comprobación y 427 registros que compartían pregunta y contexto con registros de test o check, para evitar filtraciones. No se usó ningún otro dato. El modelo no se entrenó con thinking y no se probó la entrada de imágenes, aunque la torre de visión permanece en el checkpoint.

Dos cambios en los ficheros de configuración son relevantes para el despliegue: la plantilla de chat desactiva el modo thinking salvo que la petición active `enable_thinking`, y `generation_config.json` fija `do_sample: true` con `top_k: 1` para que una petición sin temperatura reciba el token más probable en cada paso.

## Capacidades

- Extracción de información guiada por esquema: dado un contexto, una pregunta y un JSON schema, produce un objeto JSON conforme al esquema.
- Salida JSON limpia sin bloque de razonamiento ni texto adicional (99,7 % de JSON válido en el test de texto de SOB).
- Cumplimiento de tipos y estructura: type safety del 99,7 % y cobertura de estructura del 99,1 % en texto.
- Manejo de contextos largos: mantiene JSON válido hasta 256K tokens de prompt, con precisión de valores del 81,9 % a esa longitud.
- Procesamiento de texto OCR y transcripciones de reuniones como entrada textual (no como imagen o audio nativo).
- Compatibilidad con la API estándar de chat completions de vLLM sin flags adicionales.
- No soporta de forma fiable tool calling, agentes multi-paso ni modo thinking (no entrenados).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Extracción de campos estructurados de documentos: convertir contratos, facturas o informes en texto a JSON conforme a un esquema definido, aprovechando la tasa de JSON válido del 99,7 % y la cobertura de estructura del 99,1 %.
- Enriquecimiento de registros en pipelines de datos: dado un contexto textual y una pregunta concreta, obtener un objeto JSON listo para insertar en una base de datos o un almacén documental.
- Procesamiento de texto OCR: el modelo fue evaluado con el conjunto de imagen de SOB convertido a texto OCR, con una precisión de valores del 61,6 %, por encima del 52,9 % del base, útil para digitalización de documentos escaneados.
- Extracción sobre contextos largos: con prompts de hasta 256K tokens mantiene JSON válido, lo que permite procesar expedientes completos o concatenaciones de documentos sin trocear.
- Servicio de extracción de baja latencia: 258 ms por registro en serie y unas 18 peticiones por segundo con 16 en paralelo en una H200, adecuado para APIs de extracción en tiempo casi real.
- Normalización de respuestas en asistentes conversacionales: forzar que la salida de un turno sea un JSON validable por esquema antes de pasarlo a un sistema posterior.
- Evaluación de pipelines de structured output: servir como referencia de extracción JSON en pruebas comparativas con otros modelos o esquemas.

## Benchmarks y rendimiento

Resultados con el `evaluate.py` de SOB sobre los registros públicos de test. Todos los conjuntos llegan al modelo como texto (el conjunto de imagen es texto OCR y el de audio, transcripciones de reuniones).

| Precisión de valores | Texto (5.000) | Imagen (209) | Audio (115) |
|---|---|---|---|
| Este modelo | 85,9 % | 61,6 % | 16,8 % |
| Qwen3.5-4B sin ajustar, mismo harness | 79,1 % | 52,9 % | 18,2 % |

Otras métricas de texto de este modelo:

| Métrica | Valor |
|---|---|
| Tasa de JSON válido | 99,7 % |
| Recuperación de rutas (path recall) | 99,2 % |
| Cobertura de estructura | 99,1 % |
| Seguridad de tipos | 99,7 % |
| Fidelidad (faithfulness) | 90,6 % |
| Respuestas perfectas | 57,1 % |
| Intervalo del 95 % en precisión de valores (texto) | 85,2 % – 86,6 % |

Rendimiento con entradas largas (100 registros de test de SOB rellenados con párrafos de Wikipedia):

| Longitud del prompt | 1,9K | 16K | 64K | 128K | 256K |
|---|---|---|---|---|---|
| Precisión de valores | 86,0 % | 85,3 % | 83,4 % | 84,8 % | 81,9 % |
| Tiempo por registro | 0,27 s | 0,5 s | 1,6 s | 3,8 s | 10,7 s |

Velocidad medida con vLLM 0.27.1 en una NVIDIA H200 compartida: mediana de 258 ms por registro de texto en serie y unas 18 peticiones por segundo con 16 en paralelo. Los ficheros del repositorio servidos con un `vllm serve` sin flags obtienen 85,8 % en los mismos 5.000 registros de texto, con 4.904 de 5.000 respuestas idénticas a la ejecución de la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB de pesos más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16-24 GB de VRAM para contextos moderados.
- GPU de datacenter recomendadas: NVIDIA H200 (medición oficial), A100 y H100 para despliegues con concurrencia y contextos largos.
- GPU de consumo: el modelo en bf16 cabe en tarjetas de 24 GB como la RTX 4090; en 16 GB requeriría cuantización, no publicada en el repositorio.
- Despliegue: vLLM es la vía documentada (`vllm serve giribalaji/qwen3.5-4b-sob-json`, sin flags adicionales). No se documentan otras opciones como llama.cpp, Ollama o TGI, ni formatos GGUF.
- Latencia: mediana de 258 ms por registro de texto en serie y 18 registros por segundo con 16 peticiones en paralelo en una H200 compartida.
- Configuración de inferencia recomendada: temperatura 0 y hasta 2.048 tokens de salida; una respuesta típica ronda los 50 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión de valores en texto SOB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SOB-JSON | 4,54B | Hasta 256K verificado | 85,9 % | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4,54B | No disponible | 79,1 % | Apache-2.0 | Hugging Face |
| Otros modelos evaluados en SOB | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con modelos de otros tamaños o familias no está disponible en la información proporcionada. La única referencia directa es el modelo base, sobre el que este ajuste gana 6,8 puntos de precisión de valores en texto y 8,7 puntos en el conjunto de imagen, pero pierde 1,4 puntos en el conjunto de audio.

## Limitaciones y advertencias

- Entrenado sobre el split de entrenamiento de SOB: las puntuaciones no son una comparación justa con modelos que nunca vieron datos de SOB.
- Solo se han medido registros públicos de test; no hay evaluación en variantes privadas o más difíciles.
- Problemas con listas: en aproximadamente el 5 % de los registros de texto el JSON es válido pero una lista tiene un elemento de más o de menos respecto a la referencia, y SOB puntúa esos registros como cero.
- Transcripciones de reuniones: la precisión de valores en el conjunto de audio es del 16,8 %, por debajo del 18,2 % del modelo base.
- Solo texto: las imágenes no formaron parte del entrenamiento y no se probó la entrada de imagen, pese a conservar la torre de visión.
- Entrenado y evaluado con texto de estilo Wikipedia en inglés; el rendimiento en otros dominios o idiomas no está caracterizado.
- El modo thinking no se entrenó y no se recomienda; activarlo puede degradar la salida y aumentar la latencia.
- Riesgo de alucinación en los valores extraídos no cuantificado más allá de la métrica de fidelidad del 90,6 %; conviene validar la salida contra el esquema en producción.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos de SOB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giribalaji/qwen3.5-4b-sob-json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
