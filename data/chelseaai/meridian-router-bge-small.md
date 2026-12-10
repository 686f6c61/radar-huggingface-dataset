# chelseaai/meridian-router-bge-small

## Resumen

meridian-router-bge-small es un clasificador de texto especializado que asigna mensajes de clientes a una de ocho colas de atención (equipaje, cancelación, fuera de alcance, disputa de pago, reserva, reembolso, queja de servicio y visado). Lo desarrolla chelseaai y se construye sobre el encoder BAAI/bge-small-en-v1.5, cuyos pesos permanecen congelados, al que se añade una cabeza de regresión logística empaquetada como un único modelo de SentenceTransformer que devuelve ocho logits por mensaje.

El modelo resuelve un problema acotado pero crítico en operaciones de soporte: el enrutamiento determinista y de baja latencia de mensajes entrantes. Con 33,36 millones de parámetros y un repositorio de 0,1 GB, está pensado para desplegarse en CPU o GPU modesta, integrarse en pipelines de triaje y servir como primera etapa antes de modelos generativos más costosos.

Su relevancia actual radica en la comparación publicada contra alternativas generativas y encoders mayores sobre el mismo conjunto de prueba: alcanza un 97,0 % de accuracy y un macro F1 de 0,970 en el split de test de Meridian triage, por encima de ModernBERT-base (92,5 %), LFM2.5-Encoder-230M (92,5 %) y Qwen3-Embedding-0.6B (93,5 %), y muy por encima de modelos generativos sin entrenamiento como Qwen3-1.7B en Q4_K_M (76,0 %). La licencia MIT facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (bge-small-en-v1.5) congelado + cabeza de regresión logística |
| Parametros totales | 33.360.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (el texto se trunca antes de codificar) |
| Tipos de cuantizacion | no se publica build int8; se midió una variante int8 con `quantize_dynamic` (no distribuida) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (vía sentence-transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT de tipo bge-small-en-v1.5 con 384 dimensiones de embedding, cuyos pesos se mantienen congelados, seguido de una cabeza de regresión logística que produce ocho logits, uno por cola. El conjunto completo se serializa como un modelo de SentenceTransformer, de modo que `encode` devuelve directamente los ocho logits. El modelo no almacena los nombres de las etiquetas, por lo que el orden de índices debe gestionarse externamente.

El entrenamiento utilizó el dataset chelseaai/meridian-triage: 800 mensajes de entrenamiento, 200 de calibración y 200 de test, divididos por escenario para que las variantes de un mismo escenario permanezcan juntas. La cabeza se ajustó sobre embeddings congelados; no se aplicó RLHF ni DPO. La calibración es un detalle técnico destacable: dividir los logits por una temperatura de 0,253 y aplicar softmax reduce el error de calibración esperado (10 bins) de 0,440 a 0,029. Los mensajes del dataset son sintéticos, generados por Claude Haiku a partir de descripciones de rutas.

## Capacidades

- Clasificación de texto en ocho categorías fijas de triaje de soporte al cliente.
- Salida de logits crudos por mensaje, convertibles a probabilidades mediante temperatura 0,253 y softmax.
- Enrutamiento determinista y de baja latencia sobre textos de 8 a 51 palabras.
- Manejo de mensajes vacíos: devuelve logits finitos y la etiqueta `out_of_scope`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés; no se ha entrenado con otros idiomas.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica cada mensaje entrante en una de las ocho colas en una sola pasada, con 30,6 ms de mediana en CPU de portátil en float32, lo que permite procesar colas de entrada en tiempo casi real sin GPU.
- Enrutamiento previo a un LLM generativo: se usa como primera etapa barata que descarta la mayoría de mensajes antes de invocar un modelo mayor, reduciendo coste por token y latencia en pipelines de atención.
- Clasificación por lotes de históricos: al ser un encoder de 33 millones de parámetros, puede procesar grandes volúmenes de mensajes archivados en CPU para etiquetar y analizar la distribución de motivos de contacto.
- Detección de mensajes fuera de alcance: la cola `out_of_scope` permite derivar consultas ajenas al negocio antes de que consuman recursos de agentes humanos.
- Filtro de confianza en producción: combinando los logits calibrados con un umbral de confianza, se pueden derivar a revisión humana los casos dudosos; el modelo está calibrado para que la probabilidad softmax sea interpretable.
- Prototipado rápido de routers internos: al estar empaquetado como SentenceTransformer y ser compatible con text-embeddings-inference y endpoints, se despliega con pocas líneas de código en infraestructura existente.
- Clasificación con pocos datos: según la model card, una cabeza logística sobre el mismo encoder entrenada con solo 8 mensajes etiquetados por cola alcanza de media un 90,2 % en test, lo que sirve de referencia para adaptar el enfoque a nuevos dominios.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de Meridian triage (200 mensajes, 40 escenarios):

| Modelo | Configuracion | Aciertos | Accuracy | Wilson 95% | Cluster 95% | Macro F1 |
|---|---|---|---|---|---|---|
| meridian-router-bge-small | encoder congelado, cabeza logística | 194 | 97,0% | 93,6% a 98,6% | 93,5% a 99,5% | 0,970 |
| meridian-router-qwen3.5-0.8b | decoder congelado, cabeza logística | 181 | 90,5% | 85,6% a 93,8% | 86,0% a 94,5% | no disponible |
| ModernBERT-base | encoder congelado, cabeza logística | 185 | 92,5% | 88,0% a 95,4% | 88,5% a 96,0% | no disponible |
| LFM2.5-Encoder-230M | encoder congelado, cabeza logística | 185 | 92,5% | 88,0% a 95,4% | 86,5% a 97,5% | no disponible |
| Qwen3-Embedding-0.6B (no publicado) | embedding congelado, cabeza logística | 187 | 93,5% | 89,2% a 96,2% | 88,5% a 97,5% | no disponible |
| Kev-0.8B (no publicado) | Qwen3.5-0.8B-Base con LoRA y pointer head | 185 | 92,5% | 88,0% a 95,4% | 86,5% a 97,0% | no disponible |
| Qwen3-1.7B, Q4_K_M | generativo, sin entrenamiento | 152 | 76,0% | 69,6% a 81,4% | no calculado | no disponible |
| Qwen3-0.6B, F16 | generativo, sin entrenamiento | 82 | 41,0% | 34,4% a 47,9% | no calculado | no disponible |
| Una cola fija | sin modelo | 25 | 12,5% | 8,6% a 17,8% | no calculado | no disponible |

En validación cruzada agrupada de 5 folds sobre 1.200 mensajes: 1.129 aciertos, 94,1 % de accuracy (Wilson 92,6 % a 95,3 %; cluster 92,0 % a 95,9 %), macro F1 de 0,941. La cola más débil en test es `refund_claim`, con recall del 88,0 % y precisión del 95,7 %. El modelo empaquetado y el script que ajustó la cabeza coinciden en 0 de 200 mensajes de discrepancia. No existe benchmark público de esta cabeza fuera del split Meridian.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float32 (33,36 millones de parámetros); el repositorio ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: sentence-transformers (probado con 3.4.1 y 6.3.0), text-embeddings-inference y endpoints compatibles.
- Latencia medida: 30,6 ms de mediana en CPU de portátil en float32; la variante int8 no publicada tardó 48,5 ms de mediana, más lenta que float32.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en Meridian test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meridian-router-bge-small | 33,36 M | 256 tokens | 97,0% | MIT | Hugging Face |
| ModernBERT-base | no disponible | no disponible | 92,5% | no disponible | no disponible |
| LFM2.5-Encoder-230M | 230 M | no disponible | 92,5% | no disponible | no disponible |
| Qwen3-Embedding-0.6B | 600 M | no disponible | 93,5% | no disponible | no disponible |

Las comparaciones proceden exclusivamente del split Meridian y de la model card; los intervalos cluster de todos los modelos que entrenan cabeza se solapan con los de este modelo, por lo que 40 escenarios de test no bastan para ordenarlos con rigor. Los modelos generativos Qwen3 sin entrenamiento quedan muy por debajo: el mejor de ellos termina su intervalo Wilson en 81,4 %, por debajo del 93,6 % donde empieza el de este modelo.

## Limitaciones y advertencias

- Solo inglés; todos los mensajes del dataset están en inglés.
- Los datos son sintéticos, generados por Claude Haiku; ninguna persona ha revisado el split de test.
- El split de test contiene 40 escenarios de 5 variantes cada uno; la muestra efectiva es cercana a 40, no a 200, y el intervalo Wilson no lo corrige.
- La cabeza solo conoce las ocho colas de Meridian; mensajes de otros negocios reciben igualmente una de esas etiquetas.
- Un mensaje vacío devuelve logits finitos y la etiqueta `out_of_scope`.
- El texto se trunca a 256 tokens; los mensajes del dataset van de 8 a 51 palabras.
- Un ataque de sustitución de palabras por sinónimos con vectores de palabras cambió la cola principal en 120 de 180 mensajes atacados (66,7 %, Wilson 59,5 % a 73,1 %), lo que indica fragilidad ante variaciones léxicas.
- La variante int8 medida obtuvo 190 de 200 aciertos frente a 194 en float32 y fue más lenta en CPU; no se publica build int8.
- No existe benchmark público de esta cabeza; todas las cifras provienen del split Meridian.
- Riesgo de alucinación no aplica como tal al ser un clasificador, pero sí el riesgo de asignación errónea de cola ante entradas fuera de distribución.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chelseaai/meridian-router-bge-small
- Dataset de triaje: https://huggingface.co/datasets/chelseaai/meridian-triage
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
