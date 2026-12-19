# alperalnikizil/dursun-anlam-b05

## Resumen

Dursun Anlam B05 es un modelo de embeddings en turco desarrollado por el usuario alperalnikizil y derivado de Bilge-embedding-1B de TÜBİTAK BİLGEM. Su función es la similitud semántica de frases: asigna la instrucción hablada por el usuario a la tarea más cercana dentro de la lista de trabajos de la aplicación Ayvacık Arılığı (un asistente de voz para apicultura). El modelo no ejecuta acciones por sí mismo: la tarea seleccionada se realiza siempre a través del flujo propio de la aplicación, con pasos de previsualización, confirmación y guardado.

Se distribuye en formato ONNX con cuantización de 4 bits (tamaño de repositorio de 0,9 GB), entrada de hasta 96 tokens y salida de un vector de 2048 dimensiones con pooling promedio y normalización L2 integrados. La relevancia actual radica en que es un ejemplo de modelo pequeño orientado a un dominio muy concreto (apicultura) y a inferencia en teléfono, con una métrica declarada sobre 8.709 frases de prueba: 89,36 % de acierto en primera predicción y 96,31 % en el top 3.

Está publicado con licencia bilge-community-1.0 y el autor indica explícitamente que no está aprobado, probado, certificado ni respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings derivado de Bilge-embedding-1B; la model card no detalla la arquitectura del transformer) |
| Parámetros totales | no disponible (el modelo base se denomina Bilge-embedding-1B; no se confirma el recuento exacto) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 96 tokens (entrada máxima) |
| Tipos de cuantización | 4 bits (archivo `dursun-anlam-b05-q4.onnx`); banco de búsqueda en 8 bits (`bilge-banka-v1.bin`) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License Agreement) |
| Formato de pesos | ONNX (`dursun-anlam-b05-q4.onnx`), más `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) de Bilge-embedding-1B de TÜBİTAK BİLGEM sobre frases de comando de apicultura, denominado internamente Bilge-B05. La model card no aporta detalles sobre la arquitectura interna del transformer, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La interfaz de inferencia está definida de forma explícita: entradas `input_ids` y `attention_mask` en int64, con el prefijo `Yönerge: Anlamsal olarak benzer metni getirin\nSorgu: ` y un máximo de 96 tokens; salida `embeddings` de forma [1, 2048], con pooling promedio y normalización L2 aplicados dentro del propio modelo. El repositorio incluye además un banco de búsqueda de 8 bits (`bilge-banka-v1.bin` y su tarjeta `bilge-banka-v1.json`) construido sobre la tabla de tareas `bilge-isler-v1.json`, que es el índice contra el que se compara el embedding de la consulta.

## Capacidades

- Generación de embeddings de frases en turco para similitud semántica.
- Emparejamiento de una instrucción hablada con la tarea más cercana de una lista cerrada de trabajos de la aplicación.
- Búsqueda vectorial sobre un banco de 8 bits incluido en el repositorio.
- Inferencia en teléfono gracias al formato ONNX y a la cuantización de 4 bits.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Asistente de voz para apicultura: el modelo recibe la transcripción de la orden del usuario y devuelve el embedding que se compara con el banco de tareas para seleccionar la acción más probable; la acción se ejecuta después mediante el flujo de la aplicación con previsualización, confirmación y guardado.
- Enrutado de comandos en aplicaciones móviles offline: al ser ONNX de 4 bits y 0,9 GB de repositorio, puede ejecutarse en el propio teléfono sin depender de un servidor, lo que es adecuado para entornos rurales con conectividad intermitente.
- Clasificación de intenciones en dominios cerrados: el mismo esquema (embedding + banco de tareas) sirve para cualquier aplicación con un conjunto finito de acciones, sustituyendo un clasificador supervisado por búsqueda semántica.
- Búsqueda semántica dentro de la aplicación: el vector de 2048 dimensiones normalizado permite recuperar la tarea o el registro más similar a una consulta en lenguaje natural.
- Filtrado y agrupación de transcripciones: al comparar embeddings de frases de prueba (8.709 en la evaluación declarada) se pueden detectar comandos no reconocidos o agrupar variantes de una misma orden.
- Prototipado rápido de interfaces de voz en turco: el prefijo de instrucción fijo y la salida ya normalizada simplifican la integración en pipelines de similitud sin postprocesado adicional.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Acierto en primera predicción (8.709 frases de prueba, banco de teléfono) | 89,36 % |
| Acierto en top 3 (mismo conjunto) | 96,31 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,9 GB y el peso del modelo está cuantizado a 4 bits, por lo que la huella de inferencia es del orden de cientos de MB, aunque no se confirma la cifra exacta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el autor indica que el modelo está pensado para funcionar en teléfono, lo que implica que cabe en hardware de consumo; no se especifican modelos concretos.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) para el archivo `dursun-anlam-b05-q4.onnx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dursun Anlam B05 | no disponible (derivado de Bilge-embedding-1B) | 96 tokens | 89,36 % top-1 / 96,31 % top-3 en 8.709 frases propias | bilge-community-1.0 | Hugging Face, ONNX 4 bits |
| Bilge-embedding-1B (modelo base) | 1B (según denominación) | no disponible | no disponible | licencia Bilge (según el modelo base) | no disponible en la información proporcionada |
| Alternativas de embeddings en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo especializado en un dominio muy estrecho (comandos de apicultura de una aplicación concreta); su rendimiento fuera de ese vocabulario no está evaluado.
- Ventana de entrada limitada a 96 tokens, lo que restringe consultas largas o con contexto extenso.
- Solo turco; no se declara soporte multilingüe.
- Las métricas declaradas (89,36 % top-1, 96,31 % top-3) proceden del conjunto de prueba del propio autor y no de un benchmark independiente.
- Licencia bilge-community-1.0: es necesario revisar sus términos antes de cualquier uso comercial o redistribución.
- El autor advierte de que el modelo derivado no está aprobado, probado, certificado ni respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM.
- El modelo no ejecuta acciones: solo empareja intenciones; la seguridad del flujo depende de las puertas de previsualización y confirmación de la aplicación.
- Riesgo de alucinación en el sentido de asignar una tarea incorrecta cuando la orden no pertenece al banco; no se documentan mecanismos de rechazo o umbral de confianza.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alperalnikizil/dursun-anlam-b05
- Licencia Bilge Community: https://bilge.gov.tr/license
