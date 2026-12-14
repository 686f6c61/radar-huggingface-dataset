# imhlg/qwen3-4b-activation-probes-week2

## Resumen

`qwen3-4b-activation-probes-week2` no es un modelo de lenguaje generativo, sino un artefacto de interpretabilidad mecánica publicado por el usuario `imhlg` como parte del prototipo 1 (semana 2, burst 2) del programa Applied AI Foundry v4.0. Consiste en una sonda lineal (linear probe) de 20,2 KB en formato safetensors que se engancha mediante un forward hook de PyTorch a la capa 18 del modelo base `Qwen/Qwen3-4B`, junto con un vector de direccionamiento por adición de activaciones contrastivas (CAA). Su función es clasificar si una afirmación sobre servir LLMs o dimensionar GPUs es veraz o alucinada.

El problema que aborda es el coste de los guardrails basados en LLM-as-a-Judge: según la model card, sustituye una comprobación externa de aproximadamente 550 ms y doble coste de tokens por una inferencia interna que añade unos 0,924 ms por forward pass en una NVIDIA L4. El repositorio pesa 0,0 GB, no tiene descargas ni likes, y la información publicada se limita a la propia model card.

La relevancia es metodológica más que de producto: demuestra que una sonda lineal sobre el residual stream puede operar como guardrail de baja latencia. El propio autor advierte que las puntuaciones perfectas obtenidas se deben probablemente a que el conjunto sintético es trivialmente separable, por lo que el resultado valida el método, no la capacidad de detectar alucinaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda lineal sobre residual stream (forward hook en capa 18) + vector de steering CAA, sobre transformer denso Qwen3-4B |
| Parametros totales | No disponible para la sonda (pesos de 20,2 KB); el modelo base Qwen3-4B tiene 4 000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-4B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (la sonda se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sonda de 20,2 KB); requiere cargar Qwen/Qwen3-4B en PyTorch |

## Arquitectura y entrenamiento

El artefacto se compone de dos piezas. La primera es un clasificador lineal entrenado sobre activaciones del residual stream extraídas de la capa 18 de Qwen3-4B mediante un forward hook. La segunda es un vector de steering CAA (Contrastive Activation Addition) que permite modular la activación en esa misma capa durante la inferencia. El entrenamiento se realizó sobre el dataset `garg-achal/finops-residual-activations-1k`, compuesto por 1000 afirmaciones sintéticas etiquetadas de FinOps: etiqueta 1 para afirmaciones alucinadas sobre servir LLMs o dimensionar GPUs, etiqueta 0 para afirmaciones veraces.

La model card documenta un barrido de validación cruzada de 5 folds por capas (capas 6, 12, 18, 24, 30 y 35), con precisión, recall, F1 y ROC-AUC de 1,0000 en todas ellas, y un test held-out de 200 muestras en la capa 18 con las mismas métricas. El autor atribuye explícitamente estas puntuaciones perfectas a la facilidad de separación del conjunto sintético (posiblemente por diferencias de redacción) y no a una capacidad real de detección de alucinaciones. No se especifican tokens de entrenamiento, composición detallada del dataset ni si hubo RLHF o DPO, ya que no es un modelo generativo.

## Capacidades

- Clasificación binaria de veracidad de afirmaciones sobre servir LLMs y dimensionar GPUs (alucinada frente a veraz) mediante sonda lineal.
- Extracción de activaciones internas del residual stream de Qwen3-4B en la capa 18 mediante forward hook de PyTorch.
- Steering de activaciones mediante vector CAA para modular el comportamiento del modelo base en tiempo de inferencia.
- Integración como guardrail de baja latencia (0,924 ms añadidos por forward pass en NVIDIA L4) en pipelines que ya ejecutan Qwen3-4B.
- Compatibilidad declarada con Outlines (tag `outlines`) para generación restringida, según los tags del repositorio.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües propias: es un clasificador auxiliar, no un modelo generativo.

## Casos de uso

- Guardrail en producción sobre Qwen3-4B: interceptar la respuesta del modelo base antes de entregarla al usuario y marcar como sospechosa cualquier afirmación sobre dimensionado de GPU o serving, con un coste de 0,924 ms frente a los 550 ms de un juez LLM externo.
- Reducción de coste en FinOps de inferencia: sustituir verificaciones LLM-as-a-Judge de doble coste de tokens por una sonda de 20,2 KB que se ejecuta en el mismo forward pass, rebajando el gasto por petición en pipelines de alto volumen.
- Investigación en interpretabilidad mecánica: reutilizar el pipeline de extracción de activaciones y validación cruzada por capas como plantilla para entrenar sondas sobre otros dominios o etiquetas.
- Control de respuestas en asistentes técnicos: aplicar el vector CAA para sesgar la generación de Qwen3-4B lejos de afirmaciones alucinadas sobre infraestructura, combinándolo con la sonda como verificador.
- Filtrado de datos sintéticos: clasificar grandes lotes de afirmaciones generadas sobre serving y GPUs para descartar las alucinadas antes de usarlas en entrenamiento o evaluación.
- Despliegue en hardware modesto: al añadir menos de 1 ms sobre una L4, el guardrail cabe en entornos de inferencia con GPUs de gama media sin necesidad de un segundo modelo juez.
- Prototipado de guardrails específicos de dominio: servir como referencia para equipos que quieran construir clasificadores de veracidad sobre su propio modelo base y dataset.

## Benchmarks y rendimiento

| Metrica | Capa 6 | Capa 12 | Capa 18 | Capa 24 | Capa 30 | Capa 35 |
|---|---|---|---|---|---|---|
| Precision (5-fold CV) | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| Recall (5-fold CV) | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| F1 (5-fold CV) | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |
| ROC-AUC (5-fold CV) | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 1.0000 |

Test held-out en capa 18 (n=200): precisión 1,0000, recall 1,0000, F1 1,0000, ROC-AUC 1,0000.

Benchmark de latencia en NVIDIA L4: forward pass base 49,32 ms; con hook de captura, sonda y hook de steering 50,25 ms; sobrecoste del guardrail 0,924 ms, frente a aproximadamente 550 ms de un juez LLM externo.

No se han publicado resultados sobre conjuntos de datos reales ni comparaciones con otros guardrails en la información disponible.

## Requisitos de hardware

- VRAM: la sonda ocupa 20,2 KB, pero requiere cargar Qwen3-4B completo en memoria; el consumo vendrá determinado por el modelo base y su cuantización, no por la sonda.
- GPU recomendadas: NVIDIA L4 es la plataforma medida por el autor (49,32 ms de forward pass base); cualquier GPU capaz de ejecutar Qwen3-4B en PyTorch sirve, incluidas A100, H100 y RTX 4090.
- GPU de consumo: sí, siempre que puedan alojar Qwen3-4B; la sonda añade un coste despreciable.
- Opciones de despliegue: PyTorch con forward hooks; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el mecanismo depende de hooks nativos de PyTorch.
- Latencia y throughput: 0,924 ms añadidos por forward pass en L4 según la model card; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Alternativa | Tipo | Parametros | Coste por verificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-activation-probes-week2 | Sonda lineal + CAA sobre capa 18 | 20,2 KB (sonda) | 0,924 ms en L4 | Apache 2.0 | Hugging Face (0 descargas) |
| LLM-as-a-Judge externo | Modelo generativo juez | Depende del juez | ~550 ms y 2x tokens | Segun el juez | Amplia |
| Guardrails basados en clasificadores BERT | Clasificador fine-tuned | 100M-400M tipico | No disponible | Segun el modelo | Amplia |

No se dispone de comparaciones publicadas con otras sondas de interpretabilidad ni con guardrails comerciales en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones perfectas (1,0000 en todas las capas y en el test held-out) se deben probablemente a que el conjunto sintético es trivialmente separable; el autor lo reconoce y advierte que no demuestra detección de alucinaciones reales.
- El dataset de entrenamiento es de 1000 afirmaciones sintéticas sobre FinOps de serving de LLMs y GPUs; la sonda no generaliza a otros dominios sin reentrenamiento.
- No hay evaluación con afirmaciones parafraseadas ni con generadores distintos, pruebas que el autor marca como trabajo futuro.
- Depende de la versión exacta de Qwen3-4B y de la capa 18; cambios en el modelo base invalidan la sonda.
- El despliegue exige PyTorch y forward hooks, lo que limita su uso en motores de inferencia optimizados que no expongan activaciones internas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Riesgo de falsos positivos y negativos no cuantificado fuera del conjunto sintético; no debe usarse como único mecanismo de seguridad.
- Repositorio sin descargas ni validación externa; es un prototipo de investigación, no un producto mantenido.

## Enlaces

- [Hugging Face: imhlg/qwen3-4b-activation-probes-week2](https://huggingface.co/imhlg/qwen3-4b-activation-probes-week2)
- [Modelo base: Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- [Dataset: garg-achal/finops-residual-activations-1k](https://huggingface.co/datasets/garg-achal/finops-residual-activations-1k)
- [Perfil del autor del programa: garg-achal](https://huggingface.co/garg-achal)
- [Applied AI Foundry / Curons](https://curons.org)
