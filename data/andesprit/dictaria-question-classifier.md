# Andesprit/dictaria-question-classifier

## Resumen

Dictaria question classifier es un modelo de clasificación de texto de seis clases que determina si el texto final de una transcripción de reunión constituye una pregunta completa (o una petición de información) que el interlocutor debería responder. Lo desarrolla Andesprit como componente del proyecto Dictaria, una aplicación que procesa transcripciones en directo en el dispositivo del usuario. El modelo no genera texto: recibe una ventana de hasta 96 tokens con las frases previas como contexto y emite una etiqueta para la última frase.

La arquitectura parte de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, un transformer encoder de 12 capas y unos 118 millones de parámetros, al que se le añade una cabeza de clasificación de 6 vías. Se ha afinado sobre datos sintéticos multilingües y se exporta a ONNX cuantizado a int8 por canal, con un peso de 118 MB que permite ejecución local en navegador mediante onnxruntime-web.

Su relevancia radica en el caso de uso: detección de preguntas en tiempo real durante reuniones, con baja tasa de falsos positivos y sin enviar texto a servidores externos. La revisión actual incorpora contexto conversacional, lo que eleva la precisión de veredicto al 95,3 % en el conjunto de prueba del autor y reduce los falsos positivos del 18,9 % al 2,1 % respecto a la revisión inicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L12) con cabeza de clasificación de 6 clases |
| Parametros totales | Aproximadamente 118 millones (modelo base MiniLM-L12) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 96 tokens de entrada (BOS + últimos 94 tokens + EOS) |
| Tipos de cuantizacion | int8 por canal (ONNX); pesos originales en el modelo base |
| Idiomas soportados | Ingles, espanol, frances, aleman, portugues |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 118 MB, int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en `paraphrase-multilingual-MiniLM-L12-v2`, con 12 capas y dimensión oculta de 384, al que se le sustituye la cabeza original por un clasificador lineal de 6 salidas. La entrada se trunca a 96 tokens: token BOS, los últimos 94 tokens de la transcripción hasta la frase evaluada y token EOS. La etiqueta predicha corresponde únicamente a la última frase; las anteriores actúan como contexto.

El entrenamiento combina 910 fragmentos sintéticos de 2 a 5 frases consecutivas de reunión (cada frase etiquetada, aproximadamente la mitad con versiones inacabadas) con los 3.400 fragmentos individuales de la primera revisión, todo en cinco idiomas y etiquetado por un modelo de IA. Las frases inacabadas se etiquetan como `fragment`. No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre etiquetas generadas automáticamente. La exportación a ONNX con cuantización int8 por canal es la innovación práctica clave para el despliegue en navegador.

## Capacidades

- Clasificación de la última frase de una transcripción en seis etiquetas: `question`, `request`, `social`, `rhetorical`, `statement`, `fragment`.
- Detección de preguntas reales que esperan respuesta, incluyendo peticiones de información sin forma interrogativa ("walk me through...", "cuéntame...").
- Distinción de preguntas retóricas, small talk, comprobaciones de comprensión y logística.
- Detección de habla inacabada o fragmentos cortados a mitad de pensamiento.
- Uso de contexto conversacional: las frases previas informan el veredicto de la última frase.
- Multilingüe en inglés, español, francés, alemán y portugués.
- Ejecución local en navegador con onnxruntime-web y en app de escritorio, sin envío de texto a servidores.
- Umbral operativo documentado: probabilidad conjunta de `question` + `request` mayor o igual a 0,5 se interpreta como "responder a esto".
- No soporta tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Detección de preguntas en reuniones en directo: el modelo se ejecuta en cada cambio del texto transcrito y señala cuándo el hablante ha terminado una pregunta que requiere respuesta, con 30 a 65 ms por comprobación en un worker de navegador.
- Asistentes de actas y resúmenes de reunión: permite marcar automáticamente los turnos con preguntas abiertas para generar listas de acciones o preguntas pendientes de respuesta.
- Subtitulado y transcripción accesible: resalta en tiempo real las interrogaciones en la interfaz, útil para personas con dificultades auditivas o en entornos ruidosos.
- Aplicaciones de escritorio con privacidad estricta: al ejecutarse en local con ONNX int8, encaja en productos donde el texto de la reunión no puede salir del dispositivo por requisitos de cumplimiento.
- Filtrado de ruido conversacional: descarta small talk, preguntas retóricas y fragmentos inacabados antes de activar módulos más costosos de respuesta o recuperación.
- Sistemas de moderación y análisis de interacción: detecta peticiones de información en conversaciones multilingües para enrutarlas a un humano o a un asistente.
- Integración web ligera: el modelo de 118 MB puede servirse junto a una aplicación web y ejecutarse con transformers.js sin infraestructura de GPU.

## Benchmarks y rendimiento

Resultados del autor sobre 180 fragmentos de prueba escritos de forma independiente (363 finales de frase), evaluados a través del código de navegador con el modelo int8. La mitad se usó para seleccionar el modelo y se reporta sobre la otra mitad.

| Metrica | Primera revision | Revision actual |
|---|---|---|
| Veredicto correcto al final de frase, con contexto | 81,0 % | 95,3 % |
| Preguntas detectadas | 80,8 % | 90,4 % |
| Falsas alarmas | 18,9 % | 2,1 % |
| Se dispara de nuevo en la frase posterior a una pregunta | 45,5 % | 0,0 % |
| Frase inacabada tomada por pregunta | 29,6 % | 1,6 % |
| Veredicto correcto sin puntuación ni mayúsculas | 75,8 % | 88,2 % |
| 340 fragmentos individuales de la primera revision | 96,8 % | 96,5 % |

Por idioma, veredicto correcto con contexto: inglés 97,6 %, español 94,8 %, francés 94,8 %, alemán 95,1 %, portugués 93,7 %. Velocidad: 30 a 65 ms por comprobación en un worker de navegador (wasm, un hilo).

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal; el modelo corre en CPU mediante ONNX Runtime y onnxruntime-web.
- Memoria: el fichero int8 ocupa 118 MB; el repositorio completo, 0,3 GB.
- GPU recomendadas: no necesarias. Cualquier GPU compatible con CUDA puede acelerar ONNX Runtime, pero el diseño apunta a CPU.
- Cabe en GPU de consumo: sí, sin problema, aunque no es el escenario previsto.
- Despliegue: onnxruntime-web (navegador), ONNX Runtime (escritorio y servidor), transformers.js; también puede servirse como modelo ONNX genérico.
- Latencia: 30 a 65 ms por comprobación en navegador con wasm y un solo hilo; no se documenta throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Andesprit/dictaria-question-classifier | Aprox. 118 M (MiniLM-L12) | 96 tokens | Clasificacion de 6 clases para deteccion de preguntas | Apache 2.0 | Hugging Face, ONNX int8 |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | Aprox. 118 M | 128 tokens | Embeddings de frases multilingues | Apache 2.0 | Hugging Face |
| Modelos de clasificacion de intencion tipo BERT-base multilingue | Aprox. 178 M | 512 tokens | Clasificacion de intencion generica | Variable | Hugging Face |

La comparación directa con clasificadores de intención genéricos no está disponible en la información proporcionada, ya que no se han publicado métricas cruzadas. El modelo se distingue por su etiquetado específico de seis clases orientado a reuniones y por su empaquetado ONNX int8 para ejecución en navegador.

## Limitaciones y advertencias

- La mayoría de los fallos son preguntas reales clasificadas como small talk o como retóricas.
- No puede saber si un hablante está a punto de responder su propia pregunta.
- El fichero int8 produce probabilidades ligeramente distintas en onnxruntime y onnxruntime-web en textos límite; las métricas reportadas provienen de onnxruntime-web.
- Entrenado con habla sintética, no con transcripciones reales; los errores de reconocimiento de voz en reuniones reales pueden reducir la precisión.
- Solo se probaron los cinco idiomas indicados; el rendimiento en otros idiomas no está validado.
- La ventana de 96 tokens limita el contexto disponible a los últimos 94 tokens, insuficiente para conversaciones con referencias lejanas.
- El umbral de 0,5 para `question` + `request` es una decisión de la aplicación Dictaria, no una calibración universal; otros usos pueden requerir ajuste.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar avisos de licencia y atribución.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Andesprit/dictaria-question-classifier
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Repositorio de la primera revisión (commit `08d64712`): https://huggingface.co/Andesprit/dictaria-question-classifier/tree/08d64712
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Transformers.js: https://huggingface.co/docs/transformers.js
