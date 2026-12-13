# julienkay/FBCNN-gguf

## Resumen

FBCNN-gguf es una conversión no oficial al formato GGUF del modelo de color de FBCNN ("Towards Flexible Blind JPEG Artifacts Removal", ICCV 2021), desarrollado originalmente por Jiaxi Jiang, Kai Zhang y Radu Timofte. El modelo resuelve la eliminación de artefactos de compresión JPEG y de bloqueo en imágenes, una tarea de restauración de imagen a imagen. La conversión la mantiene julienkay para su uso dentro de Crisp, una herramienta de escalado de texturas del ecosistema Unity que ejecuta el modelo sobre Unity Inference Engine.

El modelo no es un LLM ni un modelo generativo de texto: es una red convolucional de imagen a imagen de aproximadamente 72,4 millones de parámetros. Su relevancia actual radica en que permite limpiar artefactos de compresión en texturas antes de reescalarlas, un paso previo habitual en pipelines de mejora de assets en videojuegos y gráficos en tiempo real. La conversión a GGUF con cuantización Q5_K reduce el peso a 47,5 MiB, lo que lo hace viable en entornos con recursos limitados.

La ficha describe una conversión de pesos, no un modelo entrenado desde cero: los pesos originales son de FBCNN y la licencia Apache-2.0 del proyecto original se mantiene. El archivo contiene únicamente pesos; la topología de la red se construye en código dentro de Crisp, sin el padding de entrada del FBCNN original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de imagen a imagen (FBCNN, variante color) |
| Parametros totales | 72.380.548 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Q5_K para pesos de convolucion, transpuesta y lineal; F16 para `m_head`, `m_tail`, sesgos y pesos que el padding agrandaria mas de 1,5 veces |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `fbcnn_color-Q5_K.gguf`, 47,5 MiB) |

## Arquitectura y entrenamiento

FBCNN es una red convolucional diseñada para la eliminación flexible y ciega de artefactos JPEG. La variante "color" procesa imágenes RGB en el rango [0, 1] con forma [1, 3, H, W], donde H y W deben ser múltiplos de 8, y devuelve la imagen limpia con la misma forma [1, 3, H, W]. El modelo original incluye un mecanismo de estimación de calidad JPEG que permite ajustar el grado de restauración, aunque en esta conversión el grafo se construye en código dentro de Crisp y no incluye el padding de entrada del FBCNN original.

Los pesos de esta conversión provienen de `fbcnn_color.pth` de las releases oficiales de FBCNN y se convierten mediante `tools/export_gguf.py`. Los tensores conservan sus nombres de PyTorch y la forma original se guarda en la metadata `crisp.shape.<name>`. Cada tensor se representa como una matriz con shape[0] filas, con relleno de ceros hasta bloques completos del tipo de cuantización. Los pesos de convolución, convolución transpuesta y capas lineales usan Q5_K, cuantizados con el cuantizador de referencia de ggml en `tools/kquants.py`. No se dispone de información sobre el dataset de entrenamiento original ni sobre el uso de RLHF/DPO, al tratarse de un modelo de visión.

## Capacidades

- Eliminación de artefactos de compresión JPEG y de bloqueo en imágenes RGB.
- Restauración de imagen a imagen con entrada y salida de misma resolución (H y W múltiplos de 8).
- Procesamiento de texturas antes de reescalado en pipelines de mejora de assets.
- Integración con Unity Inference Engine a través de la herramienta Crisp.
- Ejecución en formato GGUF cuantizado Q5_K con peso reducido (47,5 MiB).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de texto).
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Limpieza de texturas en videojuegos: antes de aplicar un upscaler como Real-ESRGAN, se pasa la textura por FBCNN con `RemoveCompression = true` para eliminar artefactos JPEG y de bloqueo, evitando que el reescalado amplifique dichos artefactos.
- Restauración de assets heredados: texturas antiguas comprimidas con JPEG de baja calidad pueden recuperarse antes de reutilizarlas en un proyecto nuevo.
- Preprocesado en pipelines de mejora de imágenes: el modelo actúa como etapa de denoising de compresión previa a otras operaciones de imagen a imagen.
- Mejora de capturas y material gráfico comprimido: imágenes descargadas o capturadas con compresión agresiva pueden limpiarse antes de su uso en documentación o demos.
- Integración en herramientas de autor dentro de Unity: mediante el paquete Doji.AI.Crisp y `UpscaleSettings.RemoveCompression`, el modelo se ejecuta en el propio editor o runtime.
- Prototipado en entornos con recursos limitados: el tamaño de 47,5 MiB permite incluirlo en builds o entornos donde un modelo de restauración de mayor tamaño no cabría.
- Procesamiento por lotes de texturas en pipelines de CI de assets: al ser un modelo pequeño y determinista, puede automatizarse la limpieza de un conjunto de texturas antes del empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 47,5 MiB, por lo que el consumo es bajo y depende de la resolución de la imagen (H × W múltiplos de 8).
- GPU recomendadas: no disponible; al ejecutarse sobre Unity Inference Engine, es compatible con el hardware que soporte dicho runtime.
- Cabe en GPU de consumo: previsiblemente sí, dado el reducido tamaño de pesos, aunque no se especifican modelos concretos.
- Opciones de despliegue: Unity Inference Engine a través de la herramienta Crisp; el formato GGUF también es legible por herramientas compatibles con GGUF, aunque la topología `fbcnn` debe construirse en código.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FBCNN-gguf (esta ficha) | 72.380.548 | no aplica | no disponible | Apache-2.0 | GGUF en Hugging Face |
| julienkay/FBCNN-onnx | no disponible | no aplica | no disponible | Apache-2.0 | ONNX con pesos float16 |
| FBCNN original (jiaxi-jiang/FBCNN) | no disponible | no aplica | no disponible | Apache-2.0 | Pesos PyTorch en releases de GitHub |

## Limitaciones y advertencias

- Es una conversión no oficial: el autor no es el autor original del modelo y no garantiza paridad exacta con FBCNN.
- El archivo contiene solo pesos; la red se construye en código dentro de Crisp y no incluye el padding de entrada del FBCNN original.
- La entrada debe ser RGB en [0, 1] con H y W múltiplos de 8; otras formas pueden fallar o requerir recorte.
- La cuantización Q5_K introduce una pérdida de precisión respecto a los pesos originales en float; no se han publicado métricas de degradación.
- No hay información sobre sesgos, alucinación o cobertura idiomática por tratarse de un modelo de imagen.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los términos del proyecto FBCNN original.
- No se dispone de datos de benchmarks ni de latencia para evaluar su idoneidad en producción a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/julienkay/FBCNN-gguf
- Versión ONNX: https://huggingface.co/julienkay/FBCNN-onnx
- Repositorio original FBCNN: https://github.com/jiaxi-jiang/FBCNN
- Herramienta Crisp: https://github.com/julienkay/tools.doji.crisp
- Script de exportación GGUF: https://github.com/julienkay/tools.doji.crisp/blob/master/tools/export_gguf.py
- Cuantizador K-quants: https://github.com/julienkay/tools.doji.crisp/blob/master/tools/kquants.py
- Documentación de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@2.6/manual/index.html
