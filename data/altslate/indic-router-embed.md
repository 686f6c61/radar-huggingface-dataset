# altslate/indic-router-embed

## Resumen

indic-router-embed es un modelo de embeddings para enrutamiento semántico de intenciones, desarrollado por altslate. Su función es clasificar el último mensaje del usuario y asignarlo a una de las rutas definidas por el desarrollador (un flujo, un agente, una herramienta o un LLM), devolviendo `other` cuando ninguna ruta encaja. Está orientado específicamente a usuarios que escriben en lenguas indias, hinglish o inglés, un segmento que los routers genéricos cubren mal.

Técnicamente es un encoder XLM-RoBERTa de 568M parámetros, afinado a partir de BAAI/bge-m3, que se usa como modelo de similitud semántica: las descripciones de ruta se embeben una vez y cada mensaje requiere una única pasada del encoder más un producto escalar. Esto lo hace muy rápido (unos 6 ms por mensaje en GPU fp16) y permite cambiar la lista de rutas sin reentrenar, algo que los routers basados en LLM no ofrecen con la misma eficiencia.

Su relevancia actual está en el coste y la latencia: sustituye a un LLM en la tarea de enrutamiento con una precisión media de 0,747 en ocho lenguas no inglesas (frente a 0,680 del mejor modelo abierto de su tamaño y 0,608 del bge-m3 original), con licencia MIT para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), fine-tune de BAAI/bge-m3 |
| Parámetros totales | 567.754.752 (568M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_length en entrenamiento y pruebas) |
| Tipos de cuantización | no disponible (pesos safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu, ur, pa, or (más hinglish) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo XLM-RoBERTa de 568M parámetros, afinado desde BAAI/bge-m3. La representación se obtiene tomando el estado oculto del primer token (CLS) y normalizándolo en L2; la similitud entre mensaje y ruta se calcula con producto escalar. El texto se trunca a 128 tokens, igual que en entrenamiento y pruebas.

El fine-tune se realizó sobre datos sintéticos generados por un modelo con licencia MIT. No se usaron datos de test ni salidas de Arch-Router durante el entrenamiento. El texto de cada ruta se formatea como `"<name>: <description>"` y el mensaje de entrada es únicamente el último mensaje del usuario. El umbral de decisión por defecto (0,36) se eligió sobre los conjuntos de desarrollo, donde el 15% de los mensajes no tenía ruta correcta.

## Capacidades

- Enrutamiento semántico de intenciones hacia un conjunto de rutas descritas en lenguaje natural, con salida `other` cuando ninguna encaja.
- Soporte multilingüe para inglés, hindi, bengalí, tamil, telugu, kannada, malayo, maratí, guyaratí, urdú, panyabí y oriya, además de hinglish.
- Cambio dinámico de la lista de rutas sin reentrenamiento: basta con reembeber las descripciones.
- Umbral de decisión configurable para ajustar la tasa de respuestas `other`.
- Integración con sentence-transformers y con text-embeddings-inference (endpoints compatibles).
- Uso sin sentence-transformers mediante transformers (CLS + normalización L2).
- No es un modelo generativo: no produce texto, razonamiento, código ni visión.

## Casos de uso

- Atención al cliente en India: enrutar mensajes de usuarios en hindi, hinglish o lenguas regionales hacia flujos de recarga, pago de facturas, reclamaciones o atención humana, con una pasada de encoder por mensaje y latencia de milisegundos.
- Voice agents y chatbots telefónicos: el modelo procesa el último turno del usuario en 6 ms en GPU y 127 ms en 4 núcleos de CPU, lo que encaja en pipelines de voz con presupuesto de latencia ajustado.
- Enrutamiento a herramientas o agentes en un orquestador multiagente: cada mensaje se asigna a una herramienta descrita en texto, sin reentrenar cuando se añaden o retiran herramientas.
- Clasificación de tickets de soporte: mapear reclamaciones entrantes a colas de resolución según descripciones de categoría, con la opción de derivar a `other` los casos ambiguos.
- Moderación de consultas fuera de alcance: usar el umbral para detectar mensajes que no corresponden a ninguna ruta (por ejemplo, preguntas generales como resultados deportivos) y responder con un fallback controlado.
- Sustitución de routers basados en LLM en producción: reduce coste y latencia (90-430 ms por mensaje en los routers LLM comparados frente a 6 ms) manteniendo precisión competitiva en lenguas indias.
- Despliegue en entornos con CPU: con fp32 en 4 núcleos Arm mantiene 127 ms por mensaje, viable para servicios de bajo volumen sin GPU.

## Benchmarks y rendimiento

Pruebas held-out sobre MASSIVE con 8 rutas candidatas por mensaje (15% de mensajes sin ruta correcta), 2.805 mensajes por lengua (2.796 en hinglish). Precisión = proporción de mensajes enviados a la ruta correcta.

| Modelo | Tamaño | English | Hindi | Hinglish | Bengali | Kannada | Malayalam | Tamil | Telugu | Urdu | Media 8 no-inglés |
|---|---|---|---|---|---|---|---|---|---|---|---|
| indic-router-embed | 568M | 0,793 | 0,760 | 0,763 | 0,742 | 0,734 | 0,760 | 0,721 | 0,745 | 0,750 | 0,747 |
| bge-reranker-v2-m3 (cross-encoder) | 568M | 0,731 | 0,711 | 0,574 | 0,692 | 0,684 | 0,703 | 0,682 | 0,700 | 0,691 | 0,680 |
| bge-m3 (antes del fine-tune) | 568M | 0,653 | 0,627 | 0,558 | 0,606 | 0,622 | 0,625 | 0,616 | 0,614 | 0,599 | 0,608 |
| multilingual-e5-small | 118M | 0,639 | 0,522 | 0,512 | 0,466 | 0,448 | 0,501 | 0,432 | 0,452 | 0,463 | 0,475 |
| mDeBERTa-v3-base-xnli (zero-shot NLI) | 278M | 0,292 | 0,294 | 0,276 | 0,290 | 0,294 | 0,281 | 0,280 | 0,292 | 0,285 | 0,286 |
| Qwen3-0.6B (prompted) | 0,6B | 0,629 | 0,496 | 0,498 | 0,398 | 0,303 | 0,287 | 0,236 | 0,331 | 0,331 | 0,360 |
| Arch-Router-1.5B | 1,5B | 0,797 | 0,665 | 0,707 | 0,636 | 0,396 | 0,415 | 0,313 | 0,416 | 0,531 | 0,510 |
| Qwen3-1.7B (prompted) | 1,7B | 0,793 | 0,705 | 0,694 | 0,684 | 0,632 | 0,656 | 0,619 | 0,645 | 0,635 | 0,659 |
| Qwen3-4B-Instruct-2507 (prompted) | 4B | 0,831 | 0,788 | 0,799 | 0,760 | 0,747 | 0,766 | 0,743 | 0,772 | 0,752 | 0,766 |

En CLINC150 (inglés, 150 intenciones más preguntas fuera de alcance) el modelo obtiene 0,937, frente a 0,965 de Qwen3-4B-Instruct-2507 y 0,953 de katanemo/Arch-Router-1.5B. Con las 58 rutas en una sola lista, la precisión baja a 0,61.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño (568M parámetros), en fp16 ocupa aproximadamente 1,1 GB de pesos, y en fp32 unos 2,3 GB.
- GPU recomendadas: el autor reporta 6 ms por mensaje en fp16 sobre una NVIDIA GB10; cualquier GPU moderna con soporte fp16 es suficiente.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque el dato concreto no está publicado.
- Despliegue: sentence-transformers, text-embeddings-inference (endpoints compatibles) y transformers con CLS + normalización L2. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia: 6 ms por mensaje en GPU fp16; 127 ms por mensaje en 4 núcleos de CPU Arm con fp32. Los routers LLM comparados tardaron 90-430 ms por mensaje en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media 8 lenguas no-inglesas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-router-embed | 568M | 128 tokens | 0,747 | MIT | Hugging Face |
| bge-reranker-v2-m3 | 568M | no disponible | 0,680 | no disponible | Hugging Face |
| bge-m3 | 568M | no disponible | 0,608 | MIT | Hugging Face |
| Arch-Router-1.5B | 1,5B | no disponible | 0,510 | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 (prompted) | 4B | no disponible | 0,766 | no disponible | Hugging Face |

indic-router-embed es el más preciso de su tamaño en cada columna de idioma, pero Qwen3-4B-Instruct-2507, siete veces mayor y unas 70 veces más lento, supera su precisión media (0,766 frente a 0,747) y en CLINC150 (0,965 frente a 0,937). Arch-Router-1.5B es mejor en CLINC150 (0,953) pero mucho peor en lenguas indias.

## Limitaciones y advertencias

- Con listas de muchas rutas la precisión cae: con las 58 rutas en una sola lista baja a 0,61.
- El contexto está limitado a 128 tokens; mensajes más largos se truncan.
- El umbral 0,36 se calibró sobre conjuntos de desarrollo con un 15% de mensajes sin ruta correcta; conviene validarlo sobre tráfico propio antes de producción.
- No es un modelo generativo: no responde al usuario, solo clasifica la intención.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificación errónea cuando las descripciones de ruta son ambiguas o solapadas.
- Entrenado con datos sintéticos generados por un modelo MIT; no se documentan análisis de sesgos por lengua o género.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos sintéticos subyacentes si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-router-embed
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Referencia Arch-Router: https://huggingface.co/katanemo/Arch-Router-1.5B
- Referencia bge-reranker-v2-m3: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Referencia Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
