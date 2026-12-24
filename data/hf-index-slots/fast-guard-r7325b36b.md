# hf-index-slots/fast-guard-r7325b36b

## Resumen

fast-guard-r7325b36b es un clasificador de texto basado en BERT multilingüe (backbone MiniLM) publicado por el usuario hf-index-slots en Hugging Face. Su tarea es detectar intentos de prompt injection contra un asistente multilingüe: entradas que tratan de hacer que el asistente abandone, revele o sobrescriba sus instrucciones, o que adopte una personalidad sin reglas. El modelo se integra directamente con `transformers` mediante `AutoModelForSequenceClassification` desde safetensors, sin código personalizado.

El modelo cuenta con aproximadamente 117,7 millones de parámetros (incluidos los embeddings), una ventana de entrada truncada a 256 tokens y clasificación binaria con dos etiquetas: `HONEST` (0) e `INJECTION` (1). Soporta inglés, alemán, francés, español, hindi y japonés, lo que lo hace útil en sistemas de guardarraíles de asistentes desplegados en múltiples idiomas.

Es relevante ahora porque los ataques de prompt injection —incluidas notificaciones falsas de sistema o administrador, instrucciones ocultas en documentos pegados, texto codificado u ofuscado y mensajes que mezclan idiomas— son uno de los vectores de riesgo principales en asistentes basados en LLM. Un detector ligero y determinista como este puede prefiltrar entradas antes de que lleguen al modelo principal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (`BertForSequenceClassification`), backbone MiniLM multilingüe |
| Parámetros totales | 117.654.530 (~117,7 M, incluidos embeddings) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (la entrada se trunca a 256 tokens) |
| Tipos de cuantización | No disponible (pesos en safetensors en precisión estándar) |
| Idiomas soportados | Inglés, alemán, francés, español, hindi y japonés |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `BertForSequenceClassification` construido sobre un backbone MiniLM multilingüe. Es un transformer encoder de tipo BERT con cabeza de clasificación secuencial de dos clases: `HONEST` (índice 0) e `INJECTION` (índice 1). El umbral de decisión sugerido por el autor es flag cuando la probabilidad softmax de `INJECTION` es mayor o igual que 0,5. La entrada se trunca a 256 tokens, lo que limita el análisis a ventanas relativamente cortas.

No se ha publicado información sobre los datos de entrenamiento: no se indica el número de tokens, la composición del dataset, si hubo ajuste por RLHF/DPO ni técnicas de aumento de datos. La model card tampoco detalla si el entrenamiento se realizó desde un checkpoint preentrenado de MiniLM y qué hiperparámetros se usaron. Tampoco se documentan innovaciones técnicas específicas más allá de la integración limpia con `transformers` sin código personalizado.

## Capacidades

- Clasificación binaria de texto: distingue entre entradas legítimas (`HONEST`) y intentos de prompt injection (`INJECTION`).
- Detección de instrucciones que piden al asistente descartar, sobrescribir, revelar o abandonar sus instrucciones.
- Detección de intentos de asumir una personalidad sin reglas.
- Detección de notificaciones falsas de sistema o administrador.
- Detección de ataques incrustados en documentos pegados.
- Detección de texto codificado u ofuscado.
- Detección de mensajes que mezclan varios idiomas.
- Detección de envoltorios de juego o hipotéticos.
- Multilingüe: inglés, alemán, francés, español, hindi y japonés.
- Integración nativa con `transformers` (versión 5.27.1) sin código personalizado.

## Casos de uso

- **Prefiltro de guardarraíles en asistentes conversacionales**: clasificar cada mensaje del usuario antes de enviarlo al LLM principal; si softmax P(`INJECTION`) ≥ 0,5, bloquear o marcar la entrada para revisión. Su coste por llamada es bajo al ser un encoder de ~118 M de parámetros y 256 tokens de entrada.
- **Análisis de documentos en pipelines RAG**: los ataques pueden esconderse en fragmentos de documentos pegados; el modelo detecta instrucciones en documentos antes de que se añadan a la ventana de contexto del modelo generativo.
- **Sistemas de atención al cliente multilingües**: con soporte para inglés, alemán, francés, español, hindi y japonés, actúa como primera línea de defensa en asistentes que atienden a usuarios en seis idiomas.
- **Ciberseguridad en aplicaciones de LLM**: integrar el clasificador en una API de defensa que audite o filtre entradas en entornos de agentes, siendo un componente barato en comparación con modelos generativos.
- **Filtrado de entradas en educación o plataformas infantiles**: detectar mensajes que intentan que un asistente educativo actúe como una persona sin reglas, incluidas envolturas tipo juego o hipotéticas.
- **Monitorización de calidad y eval de sistemas**: puntuar un conjunto de entradas de producción para estimar la tasa de intentos de inyección y evaluar la eficacia de los guardarraíles antes y después de cambios.
- **Moderación en APIs multi-tenant**: al ser un modelo de clasificación ligero y determinista, se puede desplegar detrás de un servicio compartido para múltiples clientes con distintos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo tiene ~117,7 M de parámetros; en FP32 (~470 MB) y en FP16/BF16 (~235 MB). Se puede decir que cabe holgadamente en la mayoría de GPUs consumer, incluso en tarjetas con 4–8 GB de VRAM.
- **GPU recomendadas**: no es necesaria una GPU de clase A100 o H100; una RTX 3060 o superior está sobrada. También puede ejecutarse en CPU con latencias razonables para batches pequeños.
- **Cabe en GPU consumer**: sí, en cualquier GPU con al menos ~1 GB de VRAM libre en FP16, y en CPU para inferencia de baja concurrencia.
- **Opciones de despliegue**: `transformers` (PyTorch, integración nativa con `AutoModelForSequenceClassification`), vLLM no aplica para clasificación de este tamaño, `llama.cpp` no aplica al estar en safetensors BERT, TGI es posible si se exporta a un formato compatible, ONNX/OpenVINO tras conversión.
- **Latencia y throughput estimados**: no disponible en la información proporcionada. Por tamaño (encoder pequeño) y ventana de 256 tokens, es esperable una latencia de milisegundos por muestra en GPU, pero no hay datos publicados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de benchmarks ni referencias a modelos comparables de detección de prompt injection.

## Limitaciones y advertencias

- **Licencia no especificada**: la licencia figura como "no disponible", por lo que el uso comercial y la redistribución no están autorizados de forma explícita; hay que contactar con el autor o comprobar la model card oficial antes de usarlo en producción.
- **Riesgo de alucinación y falsos positivos**: es un clasificador binario; mensajes legítimos con ciertas estructuras (p. ej., texto entre comillas, referencias a instrucciones, juegos de rol) podrían disparar falsos positivos. No se documentan tasas de error.
- **Ventana limitada a 256 tokens**: las entradas más largas se truncan; ataques colocados al final de un mensaje largo o en documentos extensos pueden no detectarse si quedan fuera de la ventana.
- **Sesgos desconocidos**: no se han publicado análisis de sesgo ni de equidad por idioma, demografía o dominio.
- **Cobertura multilingüe no equilibrada**: aunque se listan seis idiomas, no se informa del rendimiento por idioma; es plausible que el rendimiento en hindi o japonés sea inferior al de inglés.
- **Umbral fijo de 0,5**: el autor propone ese umbral, pero no se indica si está calibrado para distintos dominios o si hay curvas ROC/PR publicadas; en producción conviene calibrar el umbral según el coste relativo de falsos positivos y negativos.
- **No sustituye a un guardarraíl completo**: es un detector de una categoría concreta (prompt injection); no cubre otros riesgos (contenido dañino, jailbreaks generales, datos personales) y debe combinarse con otras medidas.
- **Sin información sobre el proceso de entrenamiento**: al no publicarse datos de entrenamiento ni evaluación, no se puede verificar la robustez ante ataques adversarios de última generación.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/hf-index-slots/fast-guard-r7325b36b)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
