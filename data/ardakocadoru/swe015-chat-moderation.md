# ardakocadoru/swe015-chat-moderation

## Resumen

El modelo `ardakocadoru/swe015-chat-moderation` es un clasificador de texto binario para moderación de chat en turco, desarrollado por Arda Kocadoru como parte de un trabajo académico (SWE015, caso de uso 4). Se trata de un fine-tuning de BERTurk (`dbmdz/bert-base-turkish-cased`) sobre el corpus OffensEval-TR 2020, y distingue entre contenido limpio (`NOT`) y ofensivo (`OFF`). Su relevancia práctica radica en que se distribuye también en formato ONNX con cuantización dinámica INT8, lo que reduce el tamaño a 106 MB y la latencia a 27,9 ms por petición en un solo hilo de CPU, un perfil adecuado para moderación en tiempo real en infraestructura modesta.

El repositorio incluye además varias alternativas ligeras (lexicón por distancia de edición, tf-idf con regresión logística y modelos propios de word2vec con FFN y CNN) que sirven de línea base comparativa. El modelo principal, BERTurk fine-tuneado, alcanza un macro-F1 de 0,814 en el conjunto de test oficial de OffensEval-TR 2020 (3.528 tuits), frente a 0,769 del tf-idf y 0,654 del lexicón. La versión INT8 mantiene e incluso mejora ligeramente esa métrica (0,815), lo que la convierte en la variante servida por la aplicación de referencia.

Es importante subrayar que el modelo está entrenado sobre tuits y no sobre chat de videojuegos, por lo que los insultos velados o el lenguaje indirecto suelen escapársele. Es un modelo de nicho, monolingüe (turco) y con licencia CC-BY 2.0, pensado como componente de un pipeline de moderación más que como solución completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, fine-tuning para clasificación) |
| Parametros totales | no disponible (modelo base BERTurk base, ~110 M típicos; no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base BERTurk, típicamente 512 tokens; no confirmado) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX) e INT8 dinámica (ONNX) |
| Idiomas soportados | Turco (tr) |
| Licencia | CC-BY 2.0 |
| Formato de pesos | safetensors, ONNX, joblib (modelos auxiliares) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `dbmdz/bert-base-turkish-cased`, un encoder transformer BERT base con vocabulario y entrenamiento específicos para turco. Sobre esa base se añade una cabeza de clasificación binaria (`NOT` / `OFF`) y se ajusta con el corpus OffensEval-TR 2020 de Çağrı Çöltekin (LREC 2020, CC-BY 2.0), compuesto por tuits anotados. El conjunto de test oficial empleado para evaluar contiene 3.528 tuits. Cada carpeta del repositorio incluye un `meta.json` con el umbral de decisión ajustado sobre el split de validación, lo que indica que la clasificación final aplica un umbral calibrado y no un simple argmax.

La innovación técnica principal no está en la arquitectura, sino en el empaquetado y la optimización para despliegue: se ofrecen variantes ONNX FP32 e INT8 dinámica, esta última con un tamaño de 106 MB y una latencia media de 27,9 ms en un solo hilo de CPU (medido en un Ryzen 7 5700X, batch 1, 300 ejecuciones). No se documentan detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO; al ser una tarea de clasificación supervisada, no se espera RLHF.

## Capacidades

- Clasificación binaria de texto en turco: etiqueta `NOT` (limpio) u `OFF` (ofensivo).
- Moderación de contenido en tiempo real, con latencias compatibles con chat en vivo.
- Inferencia en CPU con la variante ONNX INT8 (27,9 ms por petición, un hilo).
- Despliegue en PyTorch (FP32) o en ONNX Runtime (FP32 e INT8).
- Umbral de decisión configurable por modelo mediante `meta.json`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Monolingüe: solo turco.

## Casos de uso

- Moderación de chat en vivo en comunidades turcas: el modelo clasifica cada mensaje como limpio u ofensivo en menos de 30 ms en CPU, lo que permite filtrar o marcar mensajes en tiempo real sin GPU.
- Pre-filtro en pipelines de moderación: al ser ligero (106 MB en INT8), puede actuar como primera etapa que descarta mensajes claramente limpios y deriva solo los dudosos a un modelo o revisor humano más costoso.
- Despliegue en entornos con recursos limitados: la variante ONNX INT8 cabe en un servidor pequeño o incluso en un contenedor con poca memoria, sin necesidad de GPU.
- Investigación y docencia sobre moderación de contenido: el repositorio incluye líneas base (lexicón, tf-idf, word2vec+FFN, word2vec+CNN) que permiten reproducir y comparar enfoques con métricas y latencias documentadas.
- Análisis de toxicidad en redes sociales turcas: el modelo puede procesar lotes de tuits para cuantificar la prevalencia de lenguaje ofensivo, aunque con la cautela de que fue entrenado sobre tuits y no sobre otros dominios.
- Integración en aplicaciones de chat con backend Python: la aplicación de referencia (`python app.py`) descarga solo los ficheros que sirve (~135 MB) y demuestra un patrón de integración directa con ONNX Runtime.
- Evaluación comparativa de técnicas de moderación: sirve como punto de referencia BERT frente a enfoques clásicos en turco, con macro-F1 y latencia medidas de forma homogénea.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test oficial de OffensEval-TR 2020 (3.528 tuits), con umbral ajustado en validación y latencia medida en un Ryzen 7 5700X (batch 1, 300 ejecuciones, 1 hilo de CPU):

| Modelo | Macro-F1 (test) | Tamano | Latencia media (1 hilo CPU) |
|---|---|---|---|
| Lexicón por distancia de edición | 0,654 | 0,003 MB | 0,53 ms |
| tf-idf + regresión logística | 0,769 | 2,2 MB | 1,7 ms |
| word2vec propio + FFN | 0,689 | 11,8 MB | 0,3 ms |
| word2vec propio + CNN 1D | 0,728 | 11,8 MB | 0,6 ms |
| BERTurk fine-tuned, PyTorch FP32 | 0,814 | 422 MB | 81,7 ms |
| BERTurk ONNX FP32 | 0,814 | 422 MB | 54,4 ms |
| BERTurk ONNX INT8 dinámica (servida) | 0,815 | 106 MB | 27,9 ms |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos no aplican a un clasificador de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la variante ONNX INT8, que está pensada para CPU; la variante PyTorch FP32 puede ejecutarse en CPU o en GPU con muy poca memoria (el modelo ocupa 422 MB en disco).
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede ejecutar la variante FP32 sin problemas, pero el diseño apunta a CPU.
- Cabe en GPU consumer: sí, con holgura, incluso en GPUs de gama baja; también en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado, variante INT8), PyTorch, y los modelos auxiliares vía joblib. No se documenta soporte explícito para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: 27,9 ms por petición en INT8 ONNX con un hilo de CPU; 54,4 ms en FP32 ONNX; 81,7 ms en PyTorch FP32. No se documenta throughput agregado ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (OffensEval-TR 2020) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swe015-chat-moderation (BERTurk INT8) | no disponible (~110 M típicos) | no disponible | 0,815 | CC-BY 2.0 | Hugging Face |
| swe015-chat-moderation (tf-idf) | no aplica | no aplica | 0,769 | CC-BY 2.0 | Hugging Face |
| swe015-chat-moderation (lexicón) | no aplica | no aplica | 0,654 | CC-BY 2.0 | Hugging Face |
| dbmdz/bert-base-turkish-cased (base, sin fine-tuning) | ~110 M típicos | no disponible | no aplica (no es clasificador) | MIT | Hugging Face |

No se dispone de datos de otros clasificadores de moderación en turco comparables en la información proporcionada; la comparativa se limita a las variantes internas del propio repositorio y al modelo base.

## Limitaciones y advertencias

- Entrenado sobre tuits, no sobre chat de videojuegos: los insultos velados o el lenguaje indirecto suelen no detectarse, según advierte el propio autor.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos negativos y falsos positivos en la clasificación; el umbral debe calibrarse por dominio.
- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse sobre tuits turcos, puede reflejar sesgos del corpus de origen.
- Limitación de idioma: solo turco; no funciona correctamente en otros idiomas.
- Limitación de contexto: no se documenta la longitud máxima, pero al derivar de BERT base es probable que esté limitada (típicamente 512 tokens); los mensajes largos podrían truncarse.
- Restricciones de licencia: CC-BY 2.0 permite uso comercial con atribución; el modelo base es MIT, pero conviene revisar ambas licencias en producción.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; es un artefacto académico sin validación externa ni mantenimiento documentado.
- El tamaño del repo es de 1,0 GB porque incluye todas las variantes; la aplicación descarga solo ~135 MB, pero un despliegue manual debe seleccionar los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ardakocadoru/swe015-chat-moderation
- Repositorio de código y aplicación: https://github.com/ardakocadoru/swe015-chat-moderation
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset OffensEval-TR 2020 (referencia): Çağrı Çöltekin, *A Corpus of Turkish Offensive Language on Social Media*, LREC 2020 (no se proporciona URL directa en la información disponible)
