# anguoyang/siglip2-qcs6490

## Resumen

`anguoyang/siglip2-qcs6490` no es un modelo entrenado desde cero, sino una ficha de medición independiente del encoder de imagen SigLIP2 de Google (`google/siglip2-base-patch16-224`) ejecutado sobre el SoC Qualcomm QCS6490 en la placa Dragonwing RB3 Gen 2 Vision Kit. El autor (anguoyang) publica el resultado de perfilado en fp32 ONNX con el runtime QNN de Qualcomm AI Hub, como parte de un barrido de 28 modelos en 14 categorías ejecutado con un harness uniforme.

El dato central es un tiempo de inferencia estimado de 477,0 ms para una entrada de 1 × 3 × 224 × 224 píxeles que produce un embedding de imagen de 1 × 768 dimensiones. La ficha compara este valor con la entrada de `perf.yaml` (versión 0.66.0) del upstream, que reporta 18,5 ms en W8A16 con ONNX Runtime y 412 de 419 capas en NPU; el autor señala que la diferencia de aproximadamente 26x es el coste esperado de fp32 frente a W8A16 y que ambas cifras no son directamente comparables.

La relevancia de esta ficha es de carácter práctico para quien despliega modelos de visión en hardware edge de Qualcomm: ofrece un punto de referencia fp32 reproducible (con IDs de job de compilación y perfilado) para calibrar expectativas antes de aplicar cuantización. La ficha no publica pesos ni artefactos compilados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de imagen SigLIP2 (base, patch16, resolución 224), exportado a ONNX de un solo grafo |
| Parametros totales | no disponible (el ONNX exportado ocupa 371.694.443 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32 (medido en esta ficha); W8A16 reportado en el `perf.yaml` upstream |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (licencia del modelo upstream; la ficha solo publica mediciones) |
| Formato de pesos | ONNX (exportado desde `qai-hub-models` 0.66.0, definición `siglip2` image encoder); no se distribuyen pesos en este repositorio |

## Arquitectura y entrenamiento

El componente medido es el encoder de imagen de SigLIP2 en su variante base con patch de 16 y entrada de 224 × 224, que produce un embedding de 768 dimensiones. La ficha no describe la arquitectura interna ni el proceso de entrenamiento del modelo upstream: se limita a documentar el pipeline de exportación y perfilado. El ONNX se exportó desde la definición `siglip2` de `qai-hub-models` 0.66.0 y se compiló con las opciones por defecto de AI Hub (sin cuantización explícita), generando un grafo único.

El método de medición es un perfilado de grafo único mediante la API de Qualcomm AI Hub (`submit_inference_job(..., profile=True)`), tomando el campo `execution_summary.estimated_inference_time` del job de perfilado. El autor advierte explícitamente que se trata de una estimación por grafo y no de una latencia end-to-end de aplicación. Los IDs de job publicados son `jp084jjn5` (compilación) y `jp3ln97np` (perfilado), con fecha de medición 2026-11-21 y publicación de la ficha 2026-11-24.

## Capacidades

- Extracción de embeddings de imagen: genera un vector de 768 dimensiones a partir de una imagen RGB de 224 × 224.
- Recuperación multimodal imagen-texto: al ser el encoder de imagen de SigLIP2, está pensado para emparejarse con el encoder de texto de la familia SigLIP2 en tareas de búsqueda y clasificación zero-shot.
- Clasificación zero-shot de imágenes mediante similitud de embeddings con etiquetas textuales.
- Ejecución en hardware edge Qualcomm: el artefacto está orientado al SoC QCS6490 (Dragonwing RB3 Gen 2) mediante el runtime QNN.
- No se documentan en la ficha capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda visual en dispositivos edge: indexar embeddings de 768 dimensiones generados en el QCS6490 para recuperación de imágenes por similitud en una placa RB3 Gen 2, sin depender de la nube.
- Clasificación zero-shot en cámara industrial: usar el encoder para comparar el embedding de cada frame con embeddings de texto de etiquetas predefinidas y disparar alertas de defectos en línea de producción.
- Filtrado previo en pipelines de visión: emplear el modelo como extractor de características ligero antes de un modelo mayor, aprovechando que el QCS6490 integra NPU y GPU en un único SoC.
- Benchmarking y planificación de despliegue: utilizar la cifra de 477,0 ms en fp32 como línea base para decidir si compensa aplicar cuantización W8A16 (referencia upstream de 18,5 ms) antes de integrar el encoder en una aplicación.
- Validación de latencia en prototipos: el método de perfilado por grafo con IDs de job reproducibles permite auditar el rendimiento antes de comprometer un diseño de producto.
- Selección de hardware para visión embebida: comparar el coste en fp32 frente a alternativas cuantizadas en el mismo SoC para dimensionar el presupuesto de tiempo por frame en aplicaciones de menos de 2 fps.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado (fp32 ONNX, QNN) | 477,0 ms (476.958 µs) |
| Entrada | 1 × 3 × 224 × 224 imagen |
| Salida | 1 × 768 embedding de imagen |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precision | fp32 ONNX, opciones por defecto de AI Hub (sin cuantización explícita) |
| Fecha de medición | 2026-11-21 |
| Referencia upstream W8A16 (perf.yaml 0.66.0) | 18,5 ms, ONNX Runtime, 412 de 419 capas en NPU |
| Diferencia fp32 frente a W8A16 | aproximadamente 26x |

No se han publicado resultados de benchmarks de calidad (precisión, recall, MMLU u otros) en la información disponible. La única comparación numérica es la del tiempo de inferencia frente a la entrada W8A16 del `perf.yaml` upstream, que el autor califica de no directamente comparable.

## Requisitos de hardware

- Dispositivo objetivo: Dragonwing RB3 Gen 2 Vision Kit con SoC Qualcomm QCS6490.
- VRAM estimada para inferencia: no disponible en la información proporcionada; el ONNX exportado ocupa 371.694.443 bytes.
- GPU recomendadas: no aplica como requisito de escritorio; el despliegue documentado es sobre el SoC QCS6490 con runtime QNN.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Qualcomm AI Hub (compilación y perfilado), runtime QNN; el upstream menciona ONNX Runtime para la variante W8A16.
- Latencia estimada: 477,0 ms por grafo en fp32; 18,5 ms en W8A16 según el `perf.yaml` upstream.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en QCS6490 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SigLIP2 image encoder (esta ficha, fp32 ONNX) | no disponible (ONNX de 371.694.443 bytes) | no aplica (visión) | 477,0 ms por grafo | Apache-2.0 (upstream) | Solo mediciones; sin pesos |
| SigLIP2 image encoder (W8A16, perf.yaml 0.66.0) | no disponible | no aplica (visión) | 18,5 ms, ONNX Runtime, 412/419 capas en NPU | Apache-2.0 (upstream) | Referencia upstream |
| Otros modelos del barrido qcs-model-zoo | no disponible | no disponible | no disponible en esta ficha | no disponible | Repositorio público del autor |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La ficha no contiene pesos ni artefactos compilados: solo publica números medidos y el método, por lo que no es directamente desplegable.
- El tiempo de 477,0 ms es una estimación por grafo (`execution_summary.estimated_inference_time`), no una latencia end-to-end de aplicación; no incluye preprocesado, postprocesado ni transferencias.
- La comparación con los 18,5 ms del `perf.yaml` upstream no es válida en términos de calidad: fp32 y W8A16 tienen costes y precisiones distintos.
- La medición corresponde a un único dispositivo (RB3 Gen 2, QCS6490) y a una fecha concreta (2026-11-21); no hay datos de variabilidad entre ejecuciones.
- La licencia Apache-2.0 corresponde al modelo upstream; la ficha en sí solo publica mediciones, sin aclarar términos de reutilización de los datos.
- No hay información sobre sesgos, riesgo de alucinación (no aplica a un encoder), cobertura de idiomas ni restricciones de uso comercial más allá de la licencia upstream.
- Al ser un encoder de visión, no soporta generación de texto ni razonamiento; su uso está limitado a extracción de características y tareas de similitud.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/anguoyang/siglip2-qcs6490
- Repositorio de la colección medida: https://github.com/anguoyang/qcs-model-zoo
- Repositorio del barrido completo: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación e integración: https://forwarddeployedge.com/solutions/evaluation/
- Modelo upstream: https://huggingface.co/google/siglip2-base-patch16-224
