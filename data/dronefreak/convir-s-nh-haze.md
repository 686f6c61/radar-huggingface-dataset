# dronefreak/convir-s-nh-haze

## Resumen

ConvIR-S entrenado sobre NH-Haze es un modelo convolucional para deshazing (eliminación de niebla) de una sola imagen. Lo desarrolla Yuning Cui y el repositorio que nos ocupa es un espejo no oficial mantenido por el usuario dronefreak, que reproduce los pesos originales sin modificarlos y añade una evaluación independiente. El modelo resuelve el problema de restaurar imágenes capturadas en condiciones de niebla densa real, un escenario frecuente en conducción autónoma, vigilancia y teledetección.

La arquitectura es puramente convolucional: una U-Net de tres escalas con entradas y salidas múltiples, de solo 5,53 millones de parámetros. Se entrenó sobre el conjunto NH-Haze del reto NTIRE 2020, formado por 55 pares reales de imagen con niebla e imagen limpia capturados con una máquina de niebla. Es relevante ahora porque demuestra que una red convolucional bien diseñada, con muy pocos parámetros, sigue siendo competitiva frente a arquitecturas transformer en tareas de restauración de imagen.

El checkpoint alcanza 20,65 dB de PSNR y 0,806 de SSIM en las cinco imágenes de test de NH-Haze, cifras que coinciden con las publicadas por los autores. Su tamaño reducido y su licencia MIT lo hacen atractivo para despliegue en entornos con recursos limitados, aunque su generalización a otros tipos de niebla es limitada por el escaso conjunto de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvIR-S (U-Net convolucional de tres escalas, multi-entrada y multi-salida) |
| Parámetros totales | 5.533.097 (5,53 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y checkpoint original PyTorch (nhhaze-small.pkl) |

## Arquitectura y entrenamiento

ConvIR-S es una red puramente convolucional con estructura de U-Net a tres escalas. La imagen entra simultáneamente a resolución completa, a 1/2 y a 1/4, y la red predice un residuo en cada escala, devolviendo tres salidas (la última es la de resolución completa). El último bloque residual de cada etapa incorpora una capa de pooling profundo: las características se agrupan por factores de 8, 4 y 2 y pasan por núcleos multi-forma que combinan filtros cuadrados dependientes de la entrada con atención en franjas horizontales y verticales, separando contenido de baja y alta frecuencia. La variante small usa 4 bloques residuales por etapa, frente a 8 y 16 de las variantes base y large.

El entrenamiento se realizó sobre NH-Haze (NTIRE 2020), un conjunto de 55 pares reales de imagen con niebla y limpia generados con una máquina de niebla, dejando las imágenes 51 a 55 como test. No se documenta en la información disponible el número de tokens ni la composición detallada del dataset más allá de esas 55 parejas. No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de restauración de imagen. La innovación destacable es el diseño de pooling profundo con atención en franjas, que aporta capacidad de modelado global con un coste paramétrico muy bajo.

## Capacidades

- Deshazing de imágenes: restaura una imagen con niebla a una versión limpia, devolviendo la salida a resolución completa.
- Salidas multi-escala: genera resultados a 1/4, 1/2 y resolución completa; la última es la que se usa habitualmente.
- Restauración de imagen genérica: la arquitectura ConvIR es reutilizable para otras tareas de restauración (deraining, desnowing) con los checkpoints correspondientes.
- Procesamiento de imagen a imagen: pipeline `image-to-image` en Hugging Face.
- Uso en CPU y GPU: al ser un modelo de 5,53 M de parámetros, la inferencia es viable en ambos entornos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo exclusivamente visual.

## Casos de uso

- Deshazing en conducción autónoma: preprocesar fotogramas de cámaras de vehículo para mejorar la visibilidad en condiciones de niebla antes de pasarlos a módulos de detección o segmentación, aprovechando el bajo coste computacional del modelo.
- Vigilancia y videovigilancia: limpiar imágenes de cámaras de tráfico o seguridad en entornos con niebla densa para facilitar la identificación de matrículas o personas.
- Teledetección y drones: restaurar imágenes aéreas capturadas con niebla, un escenario habitual en fotografía con dron, donde el modelo puede integrarse en un pipeline de postprocesado por lotes.
- Preprocesado para modelos de visión: usar la salida deshazeada como entrada a clasificadores, detectores o modelos de captioning que rinden peor con niebla.
- Investigación en restauración de imagen: servir de baseline convolucional ligero para comparar con arquitecturas transformer en experimentos de dehazing.
- Despliegue en dispositivos con recursos limitados: al tener 5,53 M de parámetros, puede ejecutarse en GPUs de consumo o incluso en CPU para procesado offline de imágenes.
- Generación de datasets sintéticos limpios: usar la salida del modelo para crear pares aproximados de imagen con y sin niebla en tareas de aumento de datos.

## Benchmarks y rendimiento

Resultados en las imágenes 51-55 de NH-Haze (5 pares, resolución completa):

| Métrica | Reportado en README oficial | Medido en este espejo |
|---|---|---|
| PSNR (dB) | 20,65 | 20,65 |
| SSIM | 0,807 | 0,806 |

Comparativa de los espejos de ConvIR-S publicados por el mismo autor (PSNR/SSIM medidos con el código oficial de los autores):

| Repositorio | Entrenado en | Tarea | Parámetros | Test | PSNR / SSIM |
|---|---|---|---|---|---|
| convir-s-reside-its | RESIDE-ITS | dehazing | 5,53 M | SOTS indoor | 41,53 / 0,996 |
| convir-s-csd | CSD | desnowing | 5,53 M | CSD test | 38,43 / 0,988 |
| convir-s-dense-haze | Dense-Haze | dehazing | 5,53 M | Dense-Haze | 17,45 / 0,648 |
| convir-s-nh-haze (este) | NH-Haze | dehazing | 5,53 M | NH-Haze | 20,65 / 0,806 |
| convir-s-i-haze | I-Haze | dehazing | 5,53 M | I-Haze | 21,95 / 0,888 |
| convir-s-o-haze | O-Haze | dehazing | 5,53 M | O-Haze | 25,25 / 0,937 |

No se han publicado en la información disponible resultados de benchmarks estándar de visión (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo de restauración de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,53 M de parámetros en fp32 el modelo ocupa aproximadamente 22 MB de pesos, por lo que la VRAM necesaria la determina sobre todo la resolución de la imagen de entrada y los mapas de activación intermedios.
- GPU recomendadas: cualquier GPU moderna sirve; A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama baja como RTX 3060 o T4 son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 2-4 GB de VRAM para resoluciones habituales; también es viable en CPU para procesado offline.
- Opciones de despliegue: el código oficial vive en el repositorio de GitHub c-yn/ConvIR y se carga con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de imagen de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tarea | PSNR en su test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvIR-S (este, NH-Haze) | 5,53 M | Deshazing, NH-Haze | 20,65 dB | MIT | Hugging Face + GitHub oficial |
| ConvIR-S (RESIDE-ITS) | 5,53 M | Deshazing, SOTS indoor | 41,53 dB | MIT | Hugging Face + GitHub oficial |
| ConvIR-S (Dense-Haze) | 5,53 M | Deshazing, Dense-Haze | 17,45 dB | MIT | Hugging Face + GitHub oficial |
| ConvIR-S (O-Haze) | 5,53 M | Deshazing, O-Haze | 25,25 dB | MIT | Hugging Face + GitHub oficial |

No se dispone en la información proporcionada de datos de otros modelos de dehazing (como DehazeFormer, FocalNet o variantes transformer) para una comparación cruzada fiable; por tanto, la comparativa se limita a los distintos checkpoints de la misma familia ConvIR-S publicados por el mismo autor.

## Limitaciones y advertencias

- Generalización limitada: NH-Haze contiene solo 55 pares de una única configuración de máquina de niebla, por lo que el modelo puede rendir peor con otros tipos de niebla (nocturna, industrial, marítima) no representados en el entrenamiento.
- Riesgo de artefactos: como todo modelo de restauración, puede introducir artefactos o alucinar texturas en zonas muy degradadas; no hay garantía de fidelidad física de la escena restaurada.
- Sin datos de sesgo documentados: no se han publicado análisis de sesgos en la información disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación siempre que se conserve el aviso de copyright; conviene revisar la licencia del repositorio oficial c-yn/ConvIR para confirmar compatibilidad.
- Dependencia del código oficial: el modelo requiere clonar el repositorio de GitHub para cargar la arquitectura; no es un modelo autocontenido en transformers.
- Resolución de entrada: las dimensiones deben ser múltiplos de 32 (se aplica padding reflectante), lo que exige un paso de preprocesado en producción.
- Es un espejo no oficial: aunque los pesos son idénticos y la evaluación reproduce las cifras oficiales, no está mantenido por los autores originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/convir-s-nh-haze
- Dataset NH-Haze (espejo): https://huggingface.co/datasets/dronefreak/NTIRE-Haze
- Repositorio oficial de código: https://github.com/c-yn/ConvIR
- Paper (IEEE TPAMI 2024): https://ieeexplore.ieee.org/abstract/document/10571568
- Espejo ConvIR-S RESIDE-ITS: https://huggingface.co/dronefreak/convir-s-reside-its
- Espejo ConvIR-S CSD: https://huggingface.co/dronefreak/convir-s-csd
- Espejo ConvIR-S Dense-Haze: https://huggingface.co/dronefreak/convir-s-dense-haze
- Espejo ConvIR-S I-Haze: https://huggingface.co/dronefreak/convir-s-i-haze
- Espejo ConvIR-S O-Haze: https://huggingface.co/dronefreak/convir-s-o-haze
- Librería SSIM usada en la evaluación: https://github.com/VainF/pytorch-msssim
