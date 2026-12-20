# dxl01/epinet

## Resumen

EpiNet es una familia de codificadores neuronales de glifos de epigrafía china antigua (escritura de sello o *zhuanshu*, escritura de bronce o *jinwen* y *guwen* arcaico) desarrollados por el usuario dxl01. El modelo resuelve la recuperación de glifos entre libros históricos distintos (*cross-book retrieval*), un problema de paleografía donde la variación de estilo, soporte y degradación física hace que las técnicas clásicas de visión por computador fallen.

La familia incluye dos arquitecturas ultraligeras entrenadas de extremo a extremo en `tinygrad`: RepVGG-Tiny (1,48 M de parámetros, 1,50 MB en int8) y ConvNeXtV2-Micro (1,83 M de parámetros, 1,87 MB en int8). Ambas producen embeddings de 128 dimensiones (con una rebanada Matryoshka de 64 dimensiones) y se despliegan sin dependencias de Python mediante `epigraphy-kit` en Rust puro, con latencias de 5,5 a 7,8 ms por glifo en un solo núcleo de CPU.

Su relevancia actual radica en que demuestra que un codificador de características de imagen puede ejecutarse en el borde (edge) con menos de 2 MB de pesos, manteniendo un rendimiento superior a modelos genéricos mucho mayores como DINOv2-S/14 en la tarea específica de recuperación de glifos arcaicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepVGG-Tiny (12 convoluciones 3x3 sin ramas tras plegado) y ConvNeXtV2-Micro (convolución separable 7x7 + GRN) |
| Parametros totales | 1,48 M (RepVGG-Tiny); 1,83 M (ConvNeXtV2-Micro); 3,31 M (ensamblado de dos modelos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de extracción de características de imagen, no de texto) |
| Tipos de cuantizacion | int8 simétrico por canal de salida (paridad coseno 0,99976 / 0,99988 frente a FP32) |
| Idiomas soportados | zh, ja (glifos CJK históricos) |
| Licencia | mitnc-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (int8); índices preconstruidos en formatos propietarios `.epin` y `.epidx` |

## Arquitectura y entrenamiento

La entrada es un tensor geométrico de 4 canales de 64x64 píxeles: máscara, esqueleto suavizado de 1 píxel, campo de distancia con signo L∞ y decaimiento de frontera. El tallo convolucional usa stride 1 con kernels de 3x3 (no el stride 4 típico de ImageNet) para preservar trazos arcaicos de un solo píxel. Tras el backbone se aplica un pooling de cuadrantes con signo (1x1 y 2x2, promedio y máximo), seguido de `BNNeck1d` y normalización L2 que produce un embedding de 128 dimensiones con una rebanada Matryoshka de 64 dimensiones.

El entrenamiento combina varias cabezas de aprendizaje métrico que se descartan en inferencia: Sub-Center CosFace con margen dinámico para colas largas (0,18 a 0,32) y calentamiento de margen, Matryoshka Representation Learning (64 y 128 dimensiones), SupCon PK entre libros con peso positivo doble y enmascaramiento de negativos por alias de `image_group_id`, una cabeza multi-etiqueta de 830 componentes IDS CJKVI con pérdida asimétrica (ASL) y una cabeza de 12 clases para el diseño top-level IDC. Se añade un simulador de degradación física de tres niveles (erosión y sangrado anisotrópico, pérdida de estampado multioctava, deformaciones elásticas, sangrado de líneas de borde y CutOut) y pesos EMA de Polyak. La exportación a borde pliega las ramas de RepVGG con paridad coseno de 1,000000 y aplica cuantización int8 simétrica.

## Capacidades

- Extracción de características de imagen para glifos CJK históricos (escritura de sello, bronce y *guwen*).
- Recuperación cross-book de glifos entre libros de madera grabada distintos, con embeddings normalizados L2 de 128 dimensiones.
- Representaciones Matryoshka: rebanada de 64 dimensiones con pérdida mínima de rendimiento (59,0 % R@1 en CrossBook-600 frente a 61,83 % del modelo completo).
- Codificación de componentes IDS CJKVI (830 etiquetas) y clasificación de diseño top-level IDC (12 clases) como cabezas auxiliares durante el entrenamiento.
- Inferencia en CPU pura sin Python ni PyTorch, con implementación en Rust (`epigraphy-kit`) y en navegador (JavaScript).
- Fusión híbrida con el índice estructural sin entrenamiento EPIDX004 (FGW/Chamfer) para mejorar el MRR en casos de degradación física.
- No dispone de capacidades de generación de texto, razonamiento, tool calling ni agentes.

## Casos de uso

- Digitalización de fondos bibliográficos de paleografía china: el modelo permite indexar y buscar glifos en colecciones de libros de madera grabada escaneados, identificando la misma grafía entre ediciones distintas gracias a su entrenamiento cross-book con libros de prueba estrictamente disjuntos.
- Asistencia a investigadores en transcripción de inscripciones: dado un glifo recortado de una inscripción en bronce o sello, el sistema recupera los candidatos más cercanos en un índice de 133.879 glifos deduplicados con 12.895 entradas Unicode, reduciendo el tiempo de identificación manual.
- Despliegue en dispositivos de borde sin conexión: con pesos de 1,50 a 1,87 MB en int8 y 5,5 a 7,8 ms por glifo en un núcleo de CPU, el modelo cabe en dispositivos con recursos limitados para trabajo de campo en museos o archivos.
- Aplicaciones web de consulta epigráfica: la implementación en JavaScript permite ejecutar la codificación directamente en el navegador del usuario sin servidor, útil para herramientas públicas de consulta de glifos.
- Clasificación y agrupación de glifos degradados: el simulador de degradación física y la métrica PhysDeg-300 permiten usar el modelo en escenarios reales de estampados secos con pérdida de tinta, erosión y deformaciones elásticas.
- Integración en pipelines de investigación con Rust: `epigraphy-kit` ofrece una API en Rust puro sin dependencias de Python, adecuada para servicios de larga duración en servidores de archivo con requisitos mínimos de mantenimiento.
- Generación de índices de búsqueda offline: los índices preconstruidos (`.epin` de 18,5 MB para 133.879 glifos) permiten distribuir una galería completa de consulta junto con el modelo en un paquete de menos de 40 MB.

## Benchmarks y rendimiento

Evaluados en EpiBench sobre tres libros históricos no vistos (`TE00002`, `TE00004`, `TE00005`) frente a una galería de 133.879 glifos:

| Metodo | CB-600 R@1 | CB-600 R@20 | CB-600 MRR | TE00002 | TE00004 | TE00005 | PD-300 R@1 | PD-300 MRR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| DINOv2-S/14 (22M, zero-shot) | 20,8% | — | — | — | — | — | — | — |
| EPIDX004 v0.17.1 (sin modelo) | 40,00% | 71,67% | 0,4930 | 58,5% | 29,0% | 32,5% | 11,33% | 0,1761 |
| RepVGG-Tiny (1,50 MB int8) | 56,83% | 87,17% | 0,6722 | 67,5% | 56,0% | 47,0% | 30,67% | 0,3784 |
| ConvNeXtV2-Micro (1,87 MB int8) | 58,17% | 88,17% | 0,6831 | 68,5% | 56,5% | 49,5% | 31,00% | 0,3845 |
| Ensamblado 2 modelos (3,37 MB) | 61,83% | 89,33% | 0,7083 | 70,0% | 62,5% | 53,0% | 33,33% | 0,4167 |
| Hibrido 2 modelos + EPIDX004 | 61,50% | 89,17% | 0,7090 | 69,0% | 62,5% | 53,0% | 33,00% | 0,4196 |

La significación estadística frente a EPIDX004 se reporta con p = 0,0001 mediante test de permutación de signos emparejado de 10.000 iteraciones.

## Requisitos de hardware

- VRAM estimada: menos de 10 MB para el modelo en int8; los índices preconstruidos ocupan 18,5 MB (`.epin`) o 99 MB (`.epidx`).
- GPU: no requiere GPU; el diseño está orientado a CPU. No se publican requisitos de GPU.
- Cabe en cualquier CPU moderna: latencia de 5,48 ms (RepVGG-Tiny) y 7,81 ms (ConvNeXtV2-Micro) por glifo en un solo núcleo.
- Opciones de despliegue: `epigraphy-kit` en Rust puro (sin dependencias de Python), ejecución en navegador vía JavaScript, y el modelo entrenado en `tinygrad` (los pesos safetensors pueden cargarse con tinygrad o convertirse a otros formatos).
- Latencia y throughput: 5,5 a 7,8 ms por glifo en un núcleo; 13,3 ms para el ensamblado de dos modelos; aproximadamente 160 ms para la fusión híbrida con EPIDX004.

## Comparativa con modelos similares

| Modelo | Parametros | Tamaño en disco | CB-600 R@1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| EpiNet RepVGG-Tiny | 1,48 M | 1,50 MB (int8) | 56,83% | mitnc-1.0 | Hugging Face |
| EpiNet ConvNeXtV2-Micro | 1,83 M | 1,87 MB (int8) | 58,17% | mitnc-1.0 | Hugging Face |
| DINOv2-S/14 (zero-shot) | 22 M | no disponible | 20,8% | Apache 2.0 | Hugging Face |
| EPIDX004 v0.17.1 (sin modelo) | 0 (algoritmo) | 99 MB (índice) | 40,00% | no disponible | Hugging Face |

EpiNet supera a DINOv2-S/14 (más de 10 veces mayor) en 36 puntos de R@1 en la tarea específica, y supera al índice estructural sin modelo EPIDX004 en 16,8 puntos de R@1 con un coste de almacenamiento 66 veces menor.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en glifos CJK históricos; no es un modelo de propósito general y no debe usarse para otras tareas de visión.
- Solo soporta chino y japonés (glifos CJK); no cubre otros sistemas de escritura.
- La licencia mitnc-1.0 está etiquetada como "other" en Hugging Face; es necesario revisar el archivo LICENSE del repositorio antes de uso comercial, ya que las condiciones exactas no están detalladas en la información disponible.
- El rendimiento en degradación física (PhysDeg-300 R@1 de 30,67% a 33,33%) es notablemente inferior al de recuperación limpia (56,83% a 61,83%), lo que indica sensibilidad a estampados secos muy degradados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación independiente por parte de la comunidad.
- Los índices preconstruidos dependen del dataset ROIS-DS CODH y de la galería de 36 libros; su uso fuera de ese corpus requiere reconstruir los índices.
- No se han publicado resultados de benchmarks en la información disponible para tareas fuera de EpiBench.

## Enlaces

- Hugging Face: https://huggingface.co/dxl01/epinet
- Repositorio `epigraphy-kit`: https://github.com/dx-li/epigraphy-kit
- Librería `tinygrad`: https://github.com/tinygrad/tinygrad
- Demo en Space: https://huggingface.co/spaces/dxl01/epigraphy-kit
