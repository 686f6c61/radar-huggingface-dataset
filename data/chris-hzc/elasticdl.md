# chris-hzc/ElasticDL

## Resumen

ElasticDL es un conjunto de checkpoints de investigación publicados por chris-hzc en Hugging Face, orientados a robustez adversarial mediante *dictionary learning* sobre CIFAR-10 con una ResNet-18 y entrenamiento PGD-AT (adversarial training con Projected Gradient Descent). No es un modelo de lenguaje ni un modelo generativo de texto: es un experimento de visión por computador que compara el rendimiento de un mecanismo de *dictionary learning* vanilla frente a su variante "elástica" bajo ataques PGD-20.

El material disponible consiste en dos ficheros de pesos en formato `.t7` (Torch): `vanilla_dl-final.t7` y `elastic_dl-final.t7`. La model card reporta precisión *clean* de 83,28 % y 83,57 % respectivamente, y precisión bajo PGD-20 con norma L-infinity de 8/255 de 45,64 % y 53,22 %. La mejora en robustez adversarial del modelo "elástico" es de unos 7,6 puntos porcentuales sin pérdida de precisión *clean*.

Su relevancia es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes, sin pipeline declarado, sin licencia especificada y sin información sobre parámetros, contexto ni idiomas. Resulta útil únicamente como referencia reproducible para investigaciones sobre robustez adversarial y *dictionary learning*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 con modulo de dictionary learning (variantes vanilla y elastica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada 32x32x3 en CIFAR-10) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes) |
| Licencia | no disponible |
| Formato de pesos | Torch `.t7` (legacy Torch/Lua) |

## Arquitectura y entrenamiento

La model card identifica el backbone como una ResNet-18 aplicada a CIFAR-10, combinada con un componente de *dictionary learning* disponible en dos variantes: Vanilla DL y Elastic DL. El entrenamiento emplea PGD-AT (adversarial training con PGD), un esquema estándar de robustez adversarial en el que cada minibatch se genera con perturbaciones adversariales de forma end-to-end.

No se especifican en la información disponible el número de tokens equivalentes, la composición del dataset de entrenamiento (más allá de CIFAR-10), ni si se usó RLHF/DPO (no aplica a esta tarea). Tampoco se describe la innovación técnica concreta de la variante "elástica" más allá de su nombre y de los resultados reportados. La evaluación adversaria usa PGD-20 con norma L-infinity de 8/255 y tamaño de paso 2/255.

## Capacidades

- Clasificacion de imagenes a 32x32 en las 10 clases de CIFAR-10.
- Robustez adversarial frente a ataques PGD-20 (L-infinity 8/255).
- Variante "elastica" con mayor robustez que la vanilla (53,22 % vs 45,64 % en PGD-20).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.
- No soporta *thinking mode*, entrada de audio ni multimodalidad.

## Casos de uso

- Reproduccion de experimentos de robustez adversarial: cargar `elastic_dl-final.t7` y `vanilla_dl-final.t7` para validar la diferencia en precisión PGD-20 reportada en la model card.
- Punto de partida para investigación en *dictionary learning*: usar los checkpoints como baseline al comparar nuevas variantes de diccionarios en ResNet-18 sobre CIFAR-10.
- Evaluacion de defensas adversarias: emplear el modelo elástico como referencia defendida frente a ataques PGD-20 con L-infinity 8/255.
- Docencia en seguridad de modelos: ilustrar la brecha entre precisión *clean* (83,57 %) y precisión bajo ataque (53,22 %) en un caso reproducible.
- Estudio de transferencia de ataques: usar los dos checkpoints para medir transferibilidad entre modelos con la misma arquitectura pero distinta robustez.
- Analisis de degradación de rendimiento: comparar el coste en precisión *clean* al introducir mecanismos de defensa adversarial en una red convolucional de tamaño moderado.
- Integracion en pipelines de evaluacion offline: servir los checkpoints como artefactos de Torch para benchmarks de robustez en entornos de investigación.

## Benchmarks y rendimiento

| Modelo | Precisión clean (%) | PGD-20 L-inf 8/255 (%) |
|---|---|---|
| Vanilla DL | 83,28 | 45,64 |
| Elastic DL | 83,57 | 53,22 |

Los resultados proceden de la model card del autor (precisión en %, PGD-20 con tamaño de paso 2/255). No se han publicado en la información disponible resultados comparativos con otros modelos de la literatura.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (0,1 GB) se infiere que los checkpoints caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponibles; una ResNet-18 sobre CIFAR-10 (32x32) es ejecutable en cualquier GPU moderna, incluso integradas.
- Compatibilidad con GPU consumer: se espera sí, dado el tamaño reducido del modelo, aunque no hay especificación oficial.
- Opciones de despliegue: Torch/Lua legacy (`.t7`); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión clean | PGD-20 | Licencia |
|---|---|---|---|---|---|
| Elastic DL (chris-hzc) | no disponible | no disponible | 83,57 % | 53,22 % | no disponible |
| Vanilla DL (chris-hzc) | no disponible | no disponible | 83,28 % | 45,64 % | no disponible |
| Otras defensas adversariales CIFAR-10 | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de la literatura.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas, 0 likes y sin pipeline declarado; no está validado para producción.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución.
- Sin información sobre parámetros, arquitectura detallada de la variante "elástica" ni datos de entrenamiento.
- Solo clasifica CIFAR-10; no es un modelo de lenguaje ni tiene capacidades de razonamiento o generación.
- Riesgo de sobreajuste a los esquemas de ataque evaluados (PGD-20 L-inf 8/255); la robustez frente a otros ataques o normas no está documentada.
- El formato `.t7` corresponde a Torch/Lua legacy y puede requerir conversiones o herramientas específicas para su carga en frameworks actuales.
- Repositorio de 0,1 GB creado en diciembre de 2026; sin mantenimiento ni documentación adicional conocida.

## Enlaces

- Hugging Face: https://huggingface.co/chris-hzc/ElasticDL
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la búsqueda web disponible.
