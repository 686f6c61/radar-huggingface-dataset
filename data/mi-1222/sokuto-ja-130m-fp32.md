# MI-1222/sokuto-ja-130m-fp32

## Resumen

sokuto-ja-130m-fp32 es un modelo de clasificación de texto en japonés desarrollado por MI-1222 como parte del proyecto sokuto, una infraestructura de inferencia local para lo que el autor denomina "Jev (System 1)", un sistema de decisión probabilística tipada. A diferencia de un modelo generativo, este modelo no produce texto: realiza un único forward pass sobre el backbone ModernBERT-ja para devolver decisiones tipadas (Choice / Score / Noul) con probabilidades calibradas.

El modelo se construye sobre sbintuitions/modernbert-ja-130m, un encoder de 130 millones de parámetros con 19 capas, dimensión oculta de 512, vocabulario de 102.401 tokens y una longitud máxima de secuencia de 8.192 tokens. La versión aquí descrita es la variante FP32, publicada como referencia de calibración frente a su homóloga cuantizada a INT8 (MI-1222/sokuto-ja-130m-int8), que es la recomendada para uso normal.

Su relevancia es acotada pero específica: sirve como línea base para medir el impacto de la cuantización INT8 en tareas de clasificación zero-shot en japonés, y como artefacto de despliegue ONNX para inferencia local sin dependencias de frameworks de deep learning pesados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo de nicho orientado al ecosistema propio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), exportado a ONNX |
| Parametros totales | 130M (aproximado, según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (máxima serie del backbone) |
| Tipos de cuantizacion | FP32 (esta versión); existe versión INT8 del mismo autor |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, 530.308.141 bytes) + tokenizer.json + config.json + calibration.json |

## Arquitectura y entrenamiento

El modelo emplea como backbone sbintuitions/modernbert-ja-130m, un encoder transformer de la familia ModernBERT adaptado al japonés. La arquitectura consta de 19 capas con dimensión oculta de 512, vocabulario de 102.401 tokens y soporte de secuencias de hasta 8.192 tokens. El modelo se exporta a ONNX con una verificación de fidelidad frente a PyTorch: el error absoluto máximo observado es de 1,14e-05 en 5 casos de prueba, todos superados.

No se dispone de información sobre el proceso de entrenamiento específico del cabezal de clasificación (número de tokens, composición del dataset, uso de RLHF/DPO). La model card únicamente indica que el modelo devuelve decisiones tipadas (Choice / Score / Noul) en un único forward pass, sin generación de texto, y que incluye un archivo `calibration.json` con parámetros de escalado de temperatura post-hoc (posterior temperature scaling) para calibrar las probabilidades. Dicho archivo contiene únicamente la tabla de temperaturas; los umbrales de gating (como el de detección OOD) no están incluidos y el servidor los suple con valores por defecto.

## Capacidades

- Clasificación de texto zero-shot en japonés mediante un único forward pass.
- Salida de decisiones tipadas: Choice (selección entre opciones), Score (puntuación) y Noul (abstención o rechazo).
- Probabilidades calibradas mediante escalado de temperatura post-hoc.
- Detección de fuera de distribución (OOD) mediante umbrales de gating, aunque estos no se incluyen en el artefacto y se aplican por defecto en el servidor.
- No realiza generación de texto.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo "thinking".
- No soporta visión ni audio.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Clasificación de documentos en japonés: el modelo puede asignar etiquetas a textos de hasta 8.192 tokens en un solo paso, adecuado para categorización de tickets, correos o artículos sin necesidad de generación.
- Filtrado y enrutamiento de consultas: dado un conjunto de opciones predefinidas, el modelo devuelve la opción más probable con probabilidad calibrada, útil para enrutar peticiones a distintos servicios o colas.
- Puntuación de relevancia o calidad: la modalidad Score permite ordenar o puntuar pares texto-etiqueta, aplicable a ranking de resultados o moderación de contenido.
- Abstención controlada en producción: la modalidad Noul permite que el modelo rechace responder cuando la confianza es baja, reduciendo falsos positivos en pipelines automatizados.
- Evaluación de cuantización: al ser la versión FP32 de referencia, sirve para medir la degradación introducida por la versión INT8 en tareas de clasificación, comparando salidas y calibración entre ambas.
- Despliegue local en entornos con recursos limitados: al ser un modelo de 130M en ONNX, puede ejecutarse en CPU o GPU de gama baja dentro de la infraestructura sokuto, sin necesidad de servidores de inferencia de gran escala.
- Investigación en calibración de modelos: el archivo `calibration.json` y la comparación FP32/INT8 permiten estudiar el efecto de la temperatura post-hoc en clasificadores japoneses pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX FP32 ocupa aproximadamente 530 MB, por lo que la inferencia requiere del orden de 1 GB de memoria (pesos más activaciones para secuencias de hasta 8.192 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no se requiere hardware de datacenter. Una RTX 4090 o A100 están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060). También puede ejecutarse en CPU.
- Opciones de despliegue: el modelo está pensado para el servidor sokuto (repositorio github.com/MI-1222/sokuto), que carga el directorio indicado en la variable `SOKUTO_MODEL_DIR`. Al ser ONNX, puede ejecutarse con ONNX Runtime. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que la velocidad de la versión FP32 puede no diferir significativamente de la INT8, y que para priorizar velocidad o tamaño de distribución conviene usar la INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sokuto-ja-130m-fp32 | 130M | 8.192 | Clasificación zero-shot (ja) | MIT | Hugging Face (0 descargas) |
| sokuto-ja-130m-int8 | 130M | 8.192 | Clasificación zero-shot (ja) | MIT | Hugging Face (versión recomendada por el autor) |
| sbintuitions/modernbert-ja-130m | 130M | 8.192 | Encoder base japonés | no disponible en la información proporcionada | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparación se limita a parámetros, contexto, tarea y licencia.

## Limitaciones y advertencias

- El modelo no genera texto; cualquier expectativa de generación es incorrecta.
- Solo soporta japonés; no está entrenado ni validado para otros idiomas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad en tareas downstream.
- El archivo `calibration.json` no incluye los umbrales de gating (OOD); el servidor aplica valores por defecto, lo que puede afectar al comportamiento de abstención en producción.
- La versión FP32 no mejora la precisión frente a la INT8 según el autor; su propósito es servir de referencia para medir el impacto de la cuantización. Para uso real se recomienda la INT8.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las decisiones tipadas pueden ser incorrectas si la distribución de entrada difiere de la de entrenamiento; de ahí la importancia de los umbrales OOD.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT permite uso comercial, pero se debe verificar también la licencia del modelo base sbintuitions/modernbert-ja-130m, que no se detalla en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación por parte de la comunidad.
- El modelo está acoplado al servidor sokuto para su uso previsto; no se documentan otras vías de integración.

## Enlaces

- Hugging Face: https://huggingface.co/MI-1222/sokuto-ja-130m-fp32
- Versión INT8: https://huggingface.co/MI-1222/sokuto-ja-130m-int8
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Repositorio sokuto: https://github.com/MI-1222/sokuto
