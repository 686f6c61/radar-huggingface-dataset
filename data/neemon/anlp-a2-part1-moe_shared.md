# neemon/anlp-a2-part1-moe_shared

## Resumen

`neemon/anlp-a2-part1-moe_shared` es un transformer decoder-only con arquitectura de mezcla de expertos (MoE) entrenado desde cero para la asignatura Advanced NLP del IIIT-H (Monsoon 2026). El modelo combina un experto compartido siempre activo con tres expertos enrutados mediante top-1 routing, lo que da un total de 41,6 millones de parametros de los cuales 33,2 millones se activan por token. Su tarea principal es la traduccion automatica entre ingles, vietnamita y japones.

Con una ventana de contexto de solo 256 tokens y un vocabulario de 32 000 entradas, se trata de un modelo de investigacion y docencia, no de un modelo listo para produccion. Aun asi, resulta relevante como referencia reproducible de una arquitectura MoE de escala reducida: el checkpoint, el tokenizador y los resultados de evaluacion estan publicados bajo licencia MIT, lo que facilita su uso como linea base en experimentos de enrutamiento de expertos y en comparaciones de eficiencia parametro-activo frente a parametro-total.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE (1 experto compartido + 3 expertos enrutados, top-1) |
| Parametros totales | 41 603 584 |
| Parametros activos | 33 198 592 por token |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, vi, ja |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, checkpoint en un dict con claves `model` y `config`) |

Detalles adicionales de configuracion:

| Parametro | Valor |
|---|---|
| `d_model` | 512 |
| `n_layers` | 8 |
| `n_heads` | 8 |
| `n_kv_heads` | 8 |
| `vocab_size` | 32 000 |
| `d_ff` | 512 |
| `n_routed_experts` | 3 |
| `n_shared_experts` | 1 |
| `top_k` | 1 |
| Normalizacion | RMSNorm |
| Parametros de feed-forward (total / activos) | 16 809 984 / 8 404 992 |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con atencion multi-cabeza estandar (8 cabezas de query y 8 de key/value, sin GQA) y normalizacion RMSNorm. La innovacion principal reside en la capa de feed-forward: en lugar de una FFN densa, cada bloque usa un modulo MoE con un experto compartido que se activa siempre y tres expertos enrutados de los que solo se selecciona uno por token (top-1). Esto reduce el coste computacional por token a aproximadamente el 80 % del total de parametros (33,2 M de 41,6 M) manteniendo una capacidad total mayor que la de una FFN densa equivalente.

El entrenamiento se realizo desde cero ("from-scratch") como parte de la asignatura Advanced NLP del IIIT-H. La model card reporta 33 393 292 tokens objetivo puntuados durante el entrenamiento, una mejor perdida de validacion de 2,0135 y una perplejidad de validacion de 7,49. No se detalla la composicion del dataset, el numero total de tokens procesados ni si se aplicaron tecnicas de ajuste como RLHF o DPO; esos datos figuran como no disponibles. El codigo de arquitectura, entrenamiento y evaluacion reside en el repositorio de la asignatura, no en el repositorio de Hugging Face.

## Capacidades

- Traduccion automatica entre ingles, vietnamita y japones (direcciones vi->en y ja->en evaluadas explicitamente; el resto de direcciones no se detalla).
- Generacion de texto autoregresiva en los tres idiomas del modelo.
- Modelado de lenguaje con ventana de contexto corta (256 tokens).
- Enrutamiento condicional por token mediante MoE con experto compartido, lo que permite estudiar el comportamiento de los expertos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Linea base academica para experimentos de MoE: el checkpoint permite reproducir el entrenamiento y comparar variantes de enrutamiento (top-1 frente a top-2, numero de expertos, experto compartido si o no) en un entorno de bajo coste computacional.
- Traduccion de frases cortas vi->en y ja->en: con BLEU de 34,42 y 24,81 respectivamente, el modelo es adecuado para traduccion de enunciados breves (menos de 256 tokens) en tareas de evaluacion o prototipado.
- Estudio de eficiencia parametro-activo: la relacion 33,2 M activos / 41,6 M totales permite medir el ahorro computacional real del enrutamiento top-1 frente a un transformer denso de tamano comparable.
- Analisis de especializacion de expertos: al disponer de un experto compartido y tres enrutados, se puede instrumentar el router para estudiar que tokens o idiomas se asignan a cada experto.
- Docencia y formacion: el modelo sirve como ejemplo completo y reproducible de un pipeline de entrenamiento desde cero (tokenizador compartido, checkpoint, metricas de validacion y test).
- Evaluacion de tecnicas de cuantizacion: con 41,6 M de parametros, el modelo cabe en cualquier GPU consumer y permite comparar precisiones (fp32, fp16, int8) sin infraestructura dedicada.
- Prototipado de traduccion multilingue en entornos sin GPU: al ser un modelo pequeno, puede ejecutarse en CPU para pruebas de integracion de pipelines de traduccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de test):

| Metrica | Valor |
|---|---:|
| Perplejidad (ambas direcciones) | 9,58 |
| BLEU vi->en | 34,42 |
| BLEU ja->en | 24,81 |
| BLEU medio | 29,61 |
| Mejor perdida de validacion | 2,0135 |
| Mejor perplejidad de validacion | 7,49 |
| Tokens objetivo puntuados en entrenamiento | 33 393 292 |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 166 MB en fp32 (41,6 M parametros x 4 bytes), unos 83 MB en fp16 y alrededor de 42 MB en int8, sin contar el tokenizador ni el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas resultan sobredimensionadas.
- Cabe en GPU consumer y tambien en CPU: con 41,6 M de parametros, la inferencia en CPU es viable para frases cortas.
- Opciones de despliegue: el checkpoint se carga con PyTorch (`torch.load`) y el tokenizador con la libreria `tokenizers`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al estar en formato `model.pt` con un dict personalizado (`model` y `config`), seria necesario convertir los pesos a safetensors o GGUF para usar esos runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A modo de referencia estructural (sin datos de rendimiento comparables):

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `neemon/anlp-a2-part1-moe_shared` | 41,6 M | 33,2 M (top-1) | 256 | MIT | Hugging Face |
| Transformer denso equivalente (referencia) | ~41,6 M | 41,6 M | no disponible | no disponible | no disponible |
| Otros modelos MoE de la asignatura | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy corta (256 tokens): no apta para documentos largos ni conversaciones multi-turno extensas.
- Entrenada con solo 33,4 M de tokens objetivo, muy por debajo de los regimenes habituales de modelos de traduccion; el riesgo de alucinacion y de traducciones inexactas en dominios especializados es alto.
- Cobertura linguistica limitada a en, vi y ja; no se documenta el rendimiento en otras direcciones distintas de vi->en y ja->en.
- Modelo de investigacion y docencia: no ha pasado por evaluaciones de seguridad, sesgos ni robustez en produccion.
- No se documenta el dataset de entrenamiento, por lo que no se pueden evaluar sesgos de dominio ni licencias de los datos subyacentes.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El checkpoint usa `torch.load` con `weights_only=False`, lo que implica ejecutar codigo arbitrario al cargarlo; debe verificarse la procedencia antes de usarlo en entornos no confiables.
- No se documenta compatibilidad con runtimes de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que anade trabajo de conversion para despliegues.
- El tokenizador es compartido entre todos los modelos de la asignatura; puede no estar optimizado para los idiomas concretos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/neemon/anlp-a2-part1-moe_shared
- Repositorio de la asignatura (arquitectura, entrenamiento y evaluacion): no disponible en la informacion proporcionada
- Paper: no disponible
- Blog o demo: no disponible
