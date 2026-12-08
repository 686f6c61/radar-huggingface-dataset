# MaYiding/EventTwin

## Resumen

EventTwin v2.6 es un modelo de clasificación de pares (cross-encoder) especializado en determinar si dos menciones de eventos en chino se refieren a la misma instancia del mundo real, una tarea de coreferencia de eventos entre documentos orientada a la agrupación de noticias. Lo desarrolla MaYiding y se construye mediante ajuste fino con LoRA sobre Qwen/Qwen3-Reranker-4B, un decoder de 4.021.784.576 parámetros que puntúa la respuesta yes/no en el último token. El modelo no genera texto: emite la diferencia de logits `ld = logit(yes) − logit(no)`, que se enruta en tres vías (fusión automática, rechazo automático o escalado a revisión final) según umbrales publicados.

La relevancia de la versión 2.6 radica en que es una release de corrección: el autor detecta y corrige un fallo de función de pérdida presente en todas las versiones 4B anteriores (v2.0–v2.5), reetiqueta el benchmark con anotadores LLM independientes (gold v2) y añade un conjunto de calibración separado para fijar umbrales. Sobre gold v2 alcanza AUROC 0.9966 con entrada de longitud completa, frente a 0.9824 de v2.5, y reduce la tasa de escalado del 18,7% al 3,8% manteniendo el error de fusión en el 1,06%.

El modelo está pensado exclusivamente para chino, se distribuye con licencia Apache 2.0 y pesos safetensors en formato transformers, y su interfaz práctica es una función de puntuación por pares más un fichero de configuración de umbrales (`eventtwin.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-Reranker-4B) como cross-encoder de puntuación yes/no |
| Parametros totales | 4.021.784.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `max_length=1152` tokens en el protocolo de inferencia publicado; entrenamiento con `max_len=768` |
| Tipos de cuantizacion | no disponible (el autor publica pesos en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Reranker-4B y lo adapta como cross-encoder de pares: recibe dos marcos de mención de evento estructurados (tipo, fase, sujeto, objeto, acción, alcance, tiempo, más etiqueta de tipo, marca temporal y cita de evidencia) y produce dos logits en la posición final, de los que se toma la diferencia `ld`. El ajuste se realiza con LoRA de rango 32 y alpha 64 sobre las proyecciones q/k/v, con R-Drop a 2.0, EMA, label smoothing de 0.05, recorte de etiquetas suaves en [0.05, 0.95], learning rate 1e-4, una época y longitud máxima de 768. La pérdida es `BCEWithLogits(ld, y)` en modo `ce`, que corrige el doble sigmoid del decoder presente en v2.0–v2.5.

El conjunto de entrenamiento contiene 63.563 muestras (EventTwin-Data v2.6). Se sustituyen los pares cortos de v2.5 por marcos en formato de despliegue con evidencia completa, etiqueta de tipo y tiempo ISO; se eliminan 761 filas idénticas a pares de evaluación; y se reetiquetan 1.465 filas con anotación de agente (Opus y Sonnet en doble ciego, con GLM como tercer voto en desacuerdos). La denominada X protocol restringe esas reetiquetas a filas cuyas dos menciones no aparecen en ningún par de evaluación, de modo que la mejora solo puede venir de generalización. Finalmente se aplica un model soup: dos semillas (20261012 y 20261013) se fusionan tras combinar el LoRA y se promedian parámetro a parámetro, publicándose los pesos completos promediados.

## Capacidades

- Juicio de coreferencia de eventos entre documentos en chino: decide si dos menciones designan la misma instancia real (criterio A: solo SAME_INSTANCE cuenta como mismo evento).
- Salida de score continuo `ld` y probabilidad calibrada `p = sigmoid(ld / T)` con `T = 0.5045`.
- Enrutamiento en tres vías mediante umbrales publicados: fusión automática, rechazo automático y escalado a revisión final.
- Puntuación por pares con entrada de longitud completa, sin truncado por caracteres.
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto libre; es un clasificador de pares.
- Capacidad multilingüe limitada al chino; no se documenta soporte de otros idiomas.
- Compatible con text-embeddings-inference y endpoints según los tags del repositorio.

## Casos de uso

- Agrupación de noticias por evento: el modelo puntúa pares de menciones extraídas de distintos artículos y fusiona automáticamente el 94,7% de los pares verdaderamente iguales con el umbral por defecto, lo que permite construir clústeres de cobertura informativa sin intervención manual en la mayoría de los casos.
- Deduplicación de un feed de noticias en producción: con una tasa de fusión errónea del 1,06% y un escalado del 3,8%, el sistema puede eliminar duplicados de forma agresiva y derivar solo el residuo dudoso a revisión, reduciendo coste operativo frente a versiones anteriores que escalaban el 18,7%.
- Detección de seguimiento de historias: al distinguir entre fases distintas de un mismo proceso, el modelo evita fusionar hitos sucesivos de una noticia en curso, lo que sirve para encadenar actualizaciones de un mismo tema sin colapsarlas.
- Moderación y control de calidad de bases de datos de eventos: sirve para auditar si dos registros estructurados de una base de datos de eventos corresponden al mismo hecho, usando el score `ld` como medida de confianza y los umbrales conservadores (fusión errónea ≤0,6%) cuando el coste del falso positivo es alto.
- Enriquecimiento de sistemas de recuperación de información: como reranker de pares de eventos en un pipeline de búsqueda, reordenando candidatos recuperados por similitud vectorial y aplicando el umbral de rechazo para descartar falsos candidatos.
- Construcción de líneas temporales de eventos: al separar instancias distintas y fases, permite agrupar menciones por instancia real y ordenarlas por tiempo ISO, útil para generar cronologías de un suceso a partir de múltiples fuentes.
- Investigación en coreferencia de eventos: el modelo y su conjunto de datos v2.6 con protocolo X permiten reproducir experimentos de coreferencia entre documentos con etiquetas de agente y umbrales calibrados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre gold v2 (criterio A, entrada de longitud completa, umbrales fijados en el conjunto de calibración con FM ≤1% y miss ≤1%):

| Metrica | v2.3 (v26) | v2.5 (v32) | v2.6 |
|---|---|---|---|
| AUROC criterio A | 0.9864 | 0.9824 | 0.9966 |
| AUROC criterio B | 0.9945 | 0.9916 | 0.9968 |
| Fusión errónea / omisión | 0.79% / 0.41% | 1.46% / 1.63% | 1.06% / 1.22% |
| Tasa de escalado | 19.4% | 18.7% | 3.8% |
| Fusión automática de pares iguales | 43.7% | 44.9% | 94.7% |
| ECE (T ajustada en calibración) | 0.297 | 0.037 | 0.011 |

Diferencia pareada con bootstrap estratificado: v2.6 − v2.5 = +0.0143 [+0.0079, +0.0216]; v2.6 − v2.3 = +0.0103 [+0.0047, +0.0167]. Validación cruzada estratificada de 300 repeticiones (mitad calibración, mitad test) con objetivo del 1%: FM 1,03%, fusión automática 93,2%, escalado 3,9%. Umbrales por defecto: `auto_merge = −0.28125` (p 0.364) y `auto_reject = −1.8359375` (p 0.026); modo conservador: `auto_merge = +0.422` (p 0.698) con el mismo `auto_reject`, FM 0,79% y fusión automática 91,0%.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8 GB solo para pesos (4,02 mil millones de parámetros), más memoria de activaciones y caché KV para secuencias de hasta 1152 tokens; en la práctica se recomienda al menos 12–16 GB para lotes pequeños.
- GPU recomendadas: A100, H100 o L40S para lotes grandes y throughput alto; RTX 4090 o RTX 3090 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB o más en bfloat16; con 12 GB conviene reducir el tamaño de lote.
- Opciones de despliegue: transformers (protocolo publicado en la model card), text-embeddings-inference y endpoints compatibles según los tags; no se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponible; el autor remite a `inference_v2_6.py` para inferencia por lotes sin publicar cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EventTwin v2.6 | 4,02 B | 1152 tokens (protocolo) | Coreferencia de eventos en chino | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-4B (base) | 4 B | no disponible | Reranking genérico de documentos | no disponible en la informacion | Hugging Face |
| Versiones previas EventTwin v2.3 / v2.5 | 4 B | 200 caracteres por lado (truncado) | Coreferencia de eventos en chino | Apache 2.0 | Etiquetas del mismo repositorio |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo chino: no se documenta soporte de otros idiomas; su uso en textos multilingües no está validado.
- El benchmark gold v2 está anotado por agentes LLM independientes, no por anotadores humanos; el propio autor lo advierte.
- Los umbrales publicados solo son válidos bajo el protocolo exacto: entrada de longitud completa sin truncado, plantilla de Qwen3-Reranker, padding a la izquierda, `max_length=1152`, `add_special_tokens=False` y diferencia de logits en la última posición.
- Los conjuntos de calibración y evaluación son muestras estratificadas de una base de producción con sobrerrepresentación de casos difíciles; la distribución real en producción difiere, por lo que el autor recomienda revisar los umbrales por muestreo de clústeres tras el despliegue.
- Riesgo de fusión errónea del 1,06% en el modo por defecto, concentrado en relaciones estructurales (subeventos, variantes de fase, subeventos hermanos); no se detectaron fusiones de eventos no relacionados en la evaluación.
- La probabilidad calibrada es baja en apariencia (0,364 en el umbral de fusión) porque la tasa de fusión errónea se calcula sobre todos los negativos; no debe interpretarse como probabilidad intuitiva de acierto.
- El modelo no genera explicaciones ni texto: solo emite un score; cualquier justificación debe construirse externamente.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3-Reranker-4B antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaYiding/EventTwin
- Conjunto de datos: https://huggingface.co/datasets/MaYiding/EventTwin-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Script de inferencia: https://github.com/MaYiding/EventTwin/blob/main/inference_v2_6.py
- Repositorio GitHub: https://github.com/MaYiding/EventTwin
