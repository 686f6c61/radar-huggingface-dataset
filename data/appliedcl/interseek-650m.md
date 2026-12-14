# appliedCL/interseek-650m

## Resumen

InterSeek 650M es un modelo de predicción de interacciones proteína-proteína (PPI) desarrollado por appliedCL. Se trata de un ajuste fino supervisado del modelo de lenguaje de proteínas ESM-2 de 650 millones de parámetros (biohub/esm2_t33_650M_UR50D), al que se le añade una cabeza de interacción específica denominada InterSeek. El modelo recibe dos secuencias de aminoácidos y devuelve una puntuación sigmoide que indica la probabilidad de que ambas proteínas interactúen.

El problema que resuelve es la detección computacional de pares de proteínas que físicamente se unen, una tarea central en biología de sistemas, descubrimiento de fármacos y análisis de redes de interacción. A diferencia de los ESM-2 originales, que son modelos de lenguaje enmascarado, este checkpoint incorpora una arquitectura de puntuación de pares que combina la representación CLS con la diferencia absoluta y el producto elemento a elemento de las representaciones medias de cada cadena.

La relevancia actual del modelo reside en su enfoque de ventana empaquetada (hasta 2.196 tokens empaquetados y dos ventanas seleccionadas por orden de secuencia), que permite procesar proteínas largas sin truncar de forma agresiva. Está publicado bajo licencia MIT y el repositorio ocupa 2,6 GB, con pesos en safetensors y dependencia de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (33 capas, hidden size 1.280, 20 cabezas de atencion) con cabeza de interaccion chain-pair |
| Parametros totales | 651.097.047 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.196 tokens empaquetados; hasta dos ventanas seleccionadas por orden de secuencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo parte del backbone ESM-2 de 650M (33 capas, dimensión oculta 1.280, 20 cabezas de atención) y le añade una cabeza de interacción chain-pair con dropout de 0,1. La puntuación se construye combinando la representación CLS con la diferencia absoluta y el producto elemento a elemento de las representaciones medias de cada cadena. El modelo evalúa cada par en ambos órdenes de secuencia, agrupa las puntuaciones de las ventanas seleccionadas por orden y las promedia antes de aplicar una sigmoide.

El entrenamiento consistió en un ajuste fino supervisado con modelado de lenguaje enmascarado sobre 129.976 pares del conjunto Bernett/HIPPIE Intra1, con 59.260 pares Intra0 para validación. El checkpoint seleccionado corresponde a la actualización 1.016, elegido por precisión media (average precision) en validación. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO, dado que es un modelo biológico y no conversacional.

## Capacidades

- Puntuación binaria de interacción proteína-proteína a partir de dos secuencias de aminoácidos.
- Evaluación en ambos órdenes de secuencia (A-B y B-A) con promedio de puntuaciones.
- Procesamiento de proteínas largas mediante ventanas empaquetadas de hasta 2.196 tokens y dos ventanas seleccionadas por orden.
- Puntuación sigmoide por par, útil para ranking de candidatos.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo conversacional ni multilingüe en el sentido de lenguaje natural.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Descubrimiento de dianas terapéuticas: el modelo puntúa pares de proteínas candidatas para priorizar interacciones que merezcan validación experimental, reduciendo el espacio de búsqueda en estudios de interactómica.
- Análisis de redes de interacción proteína-proteína: integrado en pipelines que construyen grafos de interactoma, el modelo permite anotar aristas candidatas con una puntuación ordenable.
- Filtrado previo a experimentos de co-inmunoprecipitación: se pueden puntuar listas de pares sospechosos antes de diseñar validaciones húmedas, ahorrando coste experimental.
- Anotación funcional de proteínas no caracterizadas: al comparar una proteína de función desconocida contra un conjunto de proteínas conocidas, las puntuaciones altas sugieren posibles socios funcionales.
- Análisis de variantes y mutaciones: evaluar cómo cambia la puntuación de interacción al introducir mutaciones puntuales en una de las cadenas, como cribado computacional previo.
- Integración en bases de datos biológicas: procesar por lotes pares de secuencias para enriquecer bases de datos de interacciones con puntuaciones computacionales reproducibles.
- Docencia e investigación metodológica: servir como referencia reproducible de ajuste fino de ESM-2 para tareas de pares, con código de inferencia y pesos abiertos.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Pares | AUROC | Average precision (AP) |
|---|---:|---:|---:|
| Bernett human Intra2 | 52.048 | 0,7081 | 0,7037 |

Los resultados corresponden a una única semilla y no constituyen una comparación emparejada con otros métodos, según indica el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,6 GB solo para pesos, más memoria de activaciones según longitud de secuencia y tamaño de lote.
- En fp16 o bf16 los pesos ocupan alrededor de 1,3 GB, lo que permite inferencia en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para lotes pequeños (RTX 3060, RTX 4060, RTX 4090); A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en fp16/bf16 con lotes moderados.
- Opciones de despliegue: el autor proporciona paquete `interseek` (versión 0.4.0) con script `predict.py` y soporte de dispositivo automático (`--device cpu` o GPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo biológico con cabeza personalizada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| InterSeek 650M | 651.097.047 | 2.196 tokens empaquetados | PPI binaria | MIT | Hugging Face |
| ESM-2 650M (base) | 650M | 1.024 tokens (estandar) | MLM de proteinas | MIT | Hugging Face |
| Otros predictores PPI | no disponible | no disponible | PPI | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros predictores de PPI en la información proporcionada.

## Limitaciones y advertencias

- El benchmark utiliza pares positivos y negativos muestreados y no establece unión experimental real.
- Las puntuaciones no son probabilidades calibradas de unión física; el autor lo indica explícitamente.
- El modelo evalúa un número acotado de ventanas de secuencia, por lo que regiones de proteínas largas pueden no ser observadas.
- Los resultados son de una única semilla y no constituyen una comparación emparejada con otros métodos.
- Riesgo de sesgo derivado del conjunto de entrenamiento Bernett/HIPPIE, centrado en interacciones humanas; el rendimiento en otras especies o tipos de interacción no está caracterizado.
- No es un modelo de lenguaje natural: no debe usarse para generación de texto, código ni tareas conversacionales.
- Aunque la licencia es MIT, el uso en producción requiere validación experimental independiente antes de tomar decisiones biomédicas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appliedCL/interseek-650m
- Modelo base ESM-2 650M: https://huggingface.co/facebook/esm2_t33_650M_UR50D
- Repositorio del paquete InterSeek: https://github.com/appliedCL/interseek
- Paper ESM-2 (Lin et al., Science 2023): https://doi.org/10.1126/science.ade2574
- Benchmark Bernett et al.: https://doi.org/10.1093/bib/bbae076
- Secuencias corregidas (Figshare v4): https://doi.org/10.6084/m9.figshare.21591618.v4
