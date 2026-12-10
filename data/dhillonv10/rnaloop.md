# dhillonv10/RNALoop

## Resumen

RNALoop es una familia de ocho modelos de lenguaje de ARN de pequeno tamano (entre 4,4M y 17,4M de parametros activos) desarrollados por dhillonv10 y publicados en Hugging Face. Su rasgo diferencial es el uso de profundidad recurrente con pesos compartidos: un nucleo comun de bloques transformer se aplica L veces, y L se elige en tiempo de inferencia, de modo que un unico checkpoint puede operar a distintas profundidades computacionales sin cambiar el numero de parametros. La familia varia el computo en test-time, no solo el tamano.

El modelo aborda la prediccion de efectos de variantes en ARN en regimen zero-shot, evaluandose contra el benchmark de aptitud mutacional de EVA (13 ensayos de ARN no codificante y 5 de ARNm). Se entrena desde cero sobre una muestra de OpenRNA v1 en un portatil Apple Silicon, con un coste total de unas 218 horas. Su interes actual radica en que replica de forma independiente la arquitectura looped transformer aplicada a ARN (introducida por Eco-RNA) sobre un benchmark distinto, con objetivo autorregresivo en lugar de enmascarado y con una capa feed-forward de mezcla de expertos.

La relevancia practica es doble: por un lado, demuestra que modelos de menos de 5M de parametros activos pueden igualar la metrica absoluta de referencia de EVA-21M; por otro, documenta resultados nulos controlados para dos mecanismos nuevos (routing consciente del bucle y estado de pares de bases), lo que aporta informacion util sobre que palancas arquitectonicas no funcionan en este regimen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con profundidad recurrente (pesos compartidos), prelude + nucleo compartido aplicado L veces + coda, MoE SwiGLU |
| Parametros totales | 15,0M a 30,0M segun miembro de la familia |
| Parametros activos | 4,4M a 8,8M segun miembro (MoE con 8 expertos, top-2) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de ARN, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio PyTorch, 0,7 GB) |

## Arquitectura y entrenamiento

La arquitectura sigue un esquema prelude (1 bloque) → nucleo compartido aplicado L veces → coda (1 bloque) → cabeza de salida con pesos atados. La salida del prelude se reinyecta en el estado en cada pasada. Los bloques son decoder-only con pre-RMSNorm, embeddings rotatorios posicionales (theta = 10^5) y feed-forward SwiGLU de mezcla de expertos con 8 expertos y top-2, con d_model 256, 8 cabezas y anchura FFN de 768, replicando la forma de bloque de EVA-21M. El control denso RNALoop-D6 carece de nucleo y usa seis bloques independientes.

El numero de bucles L se muestrea por paso de entrenamiento con distribucion log-uniforme entre 1 y 8; en inferencia puede pasarse cualquier L, aunque solo 1-8 estan en la distribucion de entrenamiento. Se prueban dos mecanismos adicionales: routing consciente del bucle (el router de expertos recibe un embedding aprendido del indice de bucle) y estado de pares de bases (cada posicion mantiene una softmax sobre socios upstream candidatos con separacion 4-67 mas un slot UNPAIRED). El entrenamiento se realizo desde cero sobre una muestra de OpenRNA v1 en un portatil Apple Silicon, con unas 218 horas totales para toda la familia. No se especifica el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Prediccion zero-shot de efectos de variantes en ARN mediante puntuacion de verosimilitud, sin fine-tuning.
- Modelado de lenguaje autorregresivo sobre secuencias de ARN.
- Razonamiento iterativo por refinamiento: la profundidad recurrente permite aplicar el mismo nucleo varias veces, lo que encaja con problemas de restriccion global como la estructura secundaria.
- Computo adaptativo en test-time: un mismo checkpoint puede ejecutarse a distintas L para ajustar coste y calidad.
- Mezcla de expertos con routing top-2 sobre 8 expertos.
- No soporta tool calling, function calling, agentes ni capacidades multilingues de lenguaje natural segun la informacion disponible.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Puntuacion de variantes en estudios de mutagénesis profunda: el modelo asigna verosimilitud a cada variante y su ranking se compara con la lectura medida mediante correlacion de Spearman, sin necesidad de reentrenar.
- Priorizacion de variantes en ARN no codificante (ribozimas, ARNt, aptameros): util para filtrar candidatos en pipelines de genetica antes de validacion experimental.
- Analisis de variantes en ARNm: la familia se evalua tambien en ensayos de ARNm, por lo que puede emplearse en estudios de expresion y estabilidad de transcritos.
- Validacion de edicion por saturacion en RNU4-2: RNALoop-4x-RP alcanza |Spearman| 0,307 en 435 variantes con funcion medida, por encima de ViennaRNA dG (0,237) y de RiNALMo-giga con 651M de parametros (0,189), lo que lo hace adecuado como puntuador ligero en este locus.
- Despliegue en entornos con recursos limitados: con 4,4M-8,8M de parametros activos cabe en CPU y en portatiles, lo que permite ejecutar cribados de variantes sin GPU dedicada.
- Investigacion en arquitecturas recurrentes: sirve como banco de pruebas reproducible para estudiar el efecto del computo en test-time en dominios biologicos.
- Comparacion de modelos de ARN en regimen zero-shot: al publicar resultados por ensayo, puede usarse como referencia en evaluaciones de modelos genomicos de mayor tamano.

## Benchmarks y rendimiento

| Modelo | Parametros totales / activos | Media \|Spearman\| (13) | \|Spearman\| (7 verificados) | Spearman con signo (7 verificados) |
|---|--:|--:|--:|--:|
| RNALoop-1x-RP | 15,0M / 4,4M | 0,3043 | 0,3348 | +0,2420 |
| RNALoop-4x-RP | 30,0M / 8,8M | 0,2705 | 0,2613 | +0,2613 |
| RNALoop-2x | 20,0M / 5,8M | 0,2854 | 0,2877 | +0,2080 |
| RNALoop-2x-RP | 20,0M / 5,9M | 0,2695 | 0,2969 | +0,2219 |
| RNALoop-2x-P | 20,0M / 5,9M | 0,2425 | 0,2542 | +0,2542 |
| RNALoop-2x-R | 20,0M / 5,8M | 0,2328 | 0,2207 | +0,1252 |
| RNALoop-2xL2 | 20,0M / 5,8M | 0,2389 | 0,2164 | +0,1901 |
| RNALoop-D6 (denso) | 29,9M / 8,7M | 0,2041 | 0,1547 | +0,0826 |
| EVA-21M (publicado) | 21M / 6,5M | 0,2530 | 0,3338 | +0,3244 |
| Red sin entrenar | – | 0,1208 | 0,0794 | -0,0115 |

Resultados adicionales reportados: RNALoop-4x-RP supera al control denso de 6 capas en Spearman con signo por +0,126 (IC 95% emparejado +0,068 a +0,193) en 13 de 13 ensayos. Seis de siete miembros looped mejoran de L=1 a un pico en L=2-4 y luego decaen. En edicion por saturacion de RNU4-2 (435 variantes), RNALoop-4x-RP alcanza |Spearman| 0,307.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 15M-30M de parametros totales el modelo es muy ligero (del orden de decenas de MB en fp32), aunque la cifra exacta no se publica.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer es suficiente e incluso CPU.
- Cabe en GPU consumer: si, con holgura, dado el tamano reducido.
- Entrenamiento original: realizado en un portatil Apple Silicon, unas 218 horas para toda la familia.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio es PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Enfoque | \|Spearman\| (7 verificados) | Licencia | Disponibilidad |
|---|--:|---|--:|---|---|
| RNALoop-1x-RP | 15,0M / 4,4M | Looped transformer + MoE | 0,3348 | no disponible | Hugging Face |
| EVA-21M | 21M / 6,5M | Modelo de ARN de referencia | 0,3338 | no disponible | Publicado |
| RiNALMo-giga | 651M | Modelo de ARN de gran tamano | 0,189 (RNU4-2) | no disponible | Publicado |
| Evo2-7B | 7B | Modelo genomico de gran escala | superior en metrica absoluta (sin cifra) | no disponible | Publicado |

## Limitaciones y advertencias

- La ventaja sobre EVA-21M se limita a la metrica absoluta; en correlacion con signo EVA-21M sigue claramente por delante (+0,324 frente a +0,261 del mejor RNALoop).
- Solo EVA-1.4B y Evo2-7B superan a RNALoop en la metrica absoluta, pero son modelos de ordenes de magnitud mayores; la comparacion directa debe hacerse con EVA-21M.
- Los dos mecanismos nuevos (routing consciente del bucle y estado de pares de bases) no resuelven frente al nucleo looped simple: todos los intervalos emparejados incluyen cero, y el estado de pares de bases no aprende estructura secundaria. Son resultados nulos controlados.
- La mayoria de las diferencias entre miembros de la familia no son estadisticamente significativas en 13 ensayos; el ranking interno debe tratarse como aproximado.
- El modelo solo se ha entrenado con L entre 1 y 8; usar L fuera de ese rango queda fuera de la distribucion de entrenamiento.
- Licencia no disponible: no puede confirmarse el uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion en sentido estricto (es un modelo de secuencias biologicas) ni limitaciones de contexto o idioma.
- Entrenado sobre una muestra de OpenRNA v1, no sobre el corpus completo, lo que puede limitar la generalizacion.
- Desarrollado por un autor individual y con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhillonv10/RNALoop
- Paper de referencia Eco-RNA: arXiv 2610.13106
- Benchmark EVA: Huang et al., Nature Machine Intelligence 8:1697-1717, 2026
- Repositorio OpenRNA v1: no disponible en la informacion proporcionada
- Figuras de arquitectura y comparacion: figuras incluidas en el repositorio (fig01_architecture.webp, fig02_verified_field.webp)
- Informe detallado de resultados: report.md en el repositorio del modelo
