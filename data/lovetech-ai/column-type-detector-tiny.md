# lovetech-ai/column-type-detector-tiny

## Resumen

`lovetech-ai/column-type-detector-tiny` es un modelo de clasificación de tipos semánticos de columnas tabulares desarrollado por lovetech-ai. Recibe una tabla (lista de valores por columna, un DataFrame o un CSV) y devuelve, para cada columna, uno de 73 tipos finos (correo electrónico, código postal, precio, latitud, estado de pedido, etc.), una de 12 familias amplias, una puntuación de confianza y un embedding de 256 dimensiones. El modelo lee los valores de las celdas, las cabeceras (opcionales) y las columnas vecinas.

Se construye sobre el backbone `minishlab/potion-base-4M` y suma una cabeza de clasificación de dos capas MLP, con 6.742.260 parámetros de pesos totales. El paquete `int8` ONNX ocupa 6,8 MB y se ejecuta con `numpy`, `onnxruntime`, `tokenizers` y `huggingface_hub`, sin necesidad de PyTorch, aproximadamente en 7 ms para una tabla de 20 columnas en un hilo de CPU (14 ms incluyendo preprocesado).

Su relevancia práctica radica en que resuelve un problema que las librerías de dataframes no cubren: distinguir entre columnas numéricas que solo difieren semánticamente (códigos postales frente a años o códigos de barras) y hacerlo en 11 idiomas, con cabeceras ausentes y en entornos de borde o pipelines de alta volumetría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone tipo transformer (potion-base-4M) con cabeza de clasificación 2-layer MLP; exportado a ONNX |
| Parámetros totales | 6.742.260 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8, fp16, fp32 (ONNX) |
| Idiomas soportados | en, de, fr, es, pt, it, nl, pl, sv, tr, ko, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte del backbone `minishlab/potion-base-4M`, sobre el que se añade una cabeza de clasificación de dos capas MLP con el backbone congelado durante la evaluación en WDC SOTAB CTA-91 y VizNet (Sato-78 y Sherlock-78). La entrada es tabular: listas de valores de celda por columna, cabeceras opcionales y contexto de columnas vecinas, lo que permite procesar columnas de forma conjunta y usar información de vecindad.

No se especifica en la información proporcionada el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF/DPO. El repositorio se distribuye en formatos safetensors y ONNX (int8, fp16, fp32) para ejecución sin PyTorch en CPU o GPU mediante onnxruntime.

## Capacidades

- Clasificación semántica de columnas tabulares en 73 tipos finos y 12 familias amplias.
- Inferencia de esquema y anotación de tipos de columna en tablas con o sin cabeceras.
- Manejo de múltiples idiomas en valores de columna (en, de, fr, es, pt, it, nl, pl, sv, tr, ko).
- Rechazo de valores fuera del dominio conocido mediante la categoría `other` (AUROC 0,9205).
- Puntuación de confianza por columna y embedding de 256 dimensiones para tareas posteriores.
- Detección de valores ausentes y casos límite (evaluada en WDC SOTAB).
- Soporte para inferencia en CPU con ONNX Runtime y dependencias mínimas (sin PyTorch).
- Capacidad multilingüe evaluada en 11 idiomas.

## Casos de uso

- Mapeo de CSV subidos a esquemas internos: el detector clasifica cada columna y permite mapearla automáticamente a campos esperados sin configuración manual, gracias a su salida por columna con tipo fino y familia.
- Etiquetado de catálogos de datos: en data catalogs o data lakes, el modelo puede anotar automáticamente tipos semánticos para miles de columnas en lotes, usando el embedding de 256 dimensiones para agrupación o búsqueda.
- Selección de reglas de validación por columna: al identificar tipos como correo, código postal o fecha, se pueden aplicar validadores específicos en pipelines de calidad de datos.
- Marcado de columnas con posibles datos personales: señalización de columnas tipo email, teléfono o dirección para revisión humana, como primera capa en cumplimiento de privacidad; el modelo puede fallar en algunos casos por lo que no debe ser la única comprobación.
- Enriquecimiento de pipelines de ingesta de alta volumetría: con 6,8 MB en int8 y ~7 ms por tabla de 20 columnas en un hilo de CPU, es adecuado para procesar lotes masivos en entornos sin GPU.
- Despliegue en borde y herramientas de línea de comandos: su tamaño reducido y dependencias mínimas permiten ejecutarlo en dispositivos con recursos limitados o dentro de utilidades CLI de preprocesado.
- Inferencia de cabeceras ausentes: el modelo mantiene respuestas consistentes en tablas sin cabeceras (por ejemplo, tablas en alemán con y sin cabeceras), útil al procesar exportaciones sin metadatos.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| Sealed RealTableType-Eval Test (652 tablas reales, 7.939 columnas, Core-73) | Fine-73 Macro-F1 (FP16 ONNX) | 0,6677 |
| Sealed RealTableType-Eval Test | Fine-73 Micro-F1 (FP16 ONNX) | 0,7184 |
| Sealed RealTableType-Eval Test | Fine-73 Macro-F1 (INT8 ONNX) | 0,6622 |
| Sealed RealTableType-Eval Test | Coarse-12 Micro-F1 | 0,8243 |
| Sealed RealTableType-Eval Test | Open-World `other` Rejection AUROC | 0,9205 |
| Sealed RealTableType-Eval Test | Real-World ECE (T=1.0, FP16/INT8 ONNX) | 0,0932 |
| WDC SOTAB CTA-91 Test (15.040 columnas, 91 tipos Schema.org) | Test All Micro-F1 | 0,8426 |
| WDC SOTAB CTA-91 Test | Test All Macro-F1 | 0,8173 |
| WDC SOTAB CTA-91 Test | Missing Values Micro-F1 | 0,8504 |
| WDC SOTAB CTA-91 Test | Corner Cases Micro-F1 | 0,8007 |
| WDC SOTAB CTA-91 Test | Format Heterogeneity Macro-F1 | 0,9429 |
| VizNet Sato-78 5-Fold CV (32.265 tablas, 72.892 columnas, 78 tipos DBpedia) | 5-Fold CV Micro-F1 | 0,9178 |
| VizNet Sato-78 5-Fold CV | 5-Fold CV Macro-F1 | 0,7148 |
| VizNet Sherlock-78 Test (137.353 columnas, modo columna única) | Test Micro-F1 | 0,8259 |
| VizNet Sherlock-78 Test | Test Macro-F1 | 0,7896 |

## Requisitos de hardware

- VRAM para inferencia: mínima; el paquete `int8` ONNX ocupa 6,8 MB y el repo total 0,1 GB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requiere GPU; funciona en CPU con ONNX Runtime. Cualquier GPU compatible con onnxruntime es suficiente (no se especifican modelos concretos).
- Cabe en consumer GPU: sí, en cualquier GPU consumer, y también en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), con dependencias `numpy`, `onnxruntime`, `tokenizers`, `huggingface_hub`; se descarga con `hf download`.
- Latencia y throughput: aproximadamente 7 ms para una tabla de 20 columnas en un hilo de CPU, o 14 ms incluyendo preprocesado (según la model card).

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño paquete | Rendimiento RealTableType-Eval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lovetech-ai/column-type-detector-tiny | 6,742,260 | 6,8 MB (int8 ONNX) | 71,7 % tipo exacto, 82,4 % familia | Apache 2.0 | Hugging Face |
| lovetech-ai/column-type-detector-base | no disponible (≈3× mayor) | no disponible | ≈1 punto más preciso que tiny (dato del autor) | Apache 2.0 | Hugging Face |
| minishlab/potion-base-4M (backbone) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinación en la clasificación: la precisión sobre tipos finos es del 71,7 % (micro-F1 0,7184); un 28 % de columnas pueden etiquetarse incorrectamente, por lo que no debe considerarse fiable sin validación en usos críticos.
- Confianza no calibrada perfectamente: el ECE real es 0,0932, lo que implica que las puntuaciones de confianza pueden estar descalibradas y no deben interpretarse como probabilidades exactas.
- No usarlo como única comprobación para datos personales: la model card advierte explícitamente de que puede omitir columnas, por lo que debe combinarse con otras verificaciones.
- Cobertura limitada de tipos: solo se contemplan 73 tipos finos; columnas fuera de ese conjunto se reclasifican como `other`, con una AUROC de rechazo de 0,9205, lo que deja margen de error.
- Evaluación con backbone congelado: los resultados en WDC SOTAB y VizNet se obtuvieron con backbone congelado y una cabeza de dos capas MLP, por lo que el rendimiento en otros dominios puede diferir.
- Desempeño variable por tarea: Macro-F1 en VizNet Sato-78 es 0,7148 frente a Micro-F1 0,9178, lo que indica que las clases con menos ejemplos se clasifican peor.
- Licencia Apache 2.0 permite uso comercial, con las obligaciones estándar de atribución y declaración de cambios.
- Idiomas cubiertos: 11 idiomas; no se garantiza cobertura fuera de ese conjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/column-type-detector-tiny
- Modelo base: https://huggingface.co/minishlab/potion-base-4M
- Modelo hermano (base): https://huggingface.co/lovetech-ai/column-type-detector-base
- Referencia arxiv 2310.18208: https://arxiv.org/abs/2310.18208
- Referencia arxiv 2104.01785: https://arxiv.org/abs/2104.01785
