# ebowwa/moge-3-coreml

## Resumen

MoGe-3 Core ML es una conversión a formato Core ML del modelo MoGe-3 (Microsoft/MoGe), un sistema de estimación de geometría monocular que recupera geometría 3D a partir de una sola imagen en un único pase forward. El modelo devuelve un mapa de puntos métrico (point map), profundidad métrica, normales de superficie y campo de visión (FOV) de la cámara. La conversión la firma el usuario ebowwa y está pensada para ejecutarse en Apple Silicon mediante el framework Core ML.

El paquete incluye cuatro variantes según el backbone y la cuantización: ViT-G sin cuantizar (2,3 GB), ViT-L sin cuantizar (633 MB), ViT-L int8 (318 MB) y ViT-L int4 (160 MB). Se genera a partir del commit de release de MoGe-3 `303bcad` (18 de agosto de 2026) usando coremltools sobre un M1 Mac mini, sin modificar los pesos más allá de la cuantización indicada.

Es relevante para desarrolladores que necesiten inferencia de geometría 3D en local sobre hardware Apple (Mac con chip M-series), sin depender de CUDA ni de servicios en la nube. La licencia del modelo upstream es MIT/Apache-2.0 dual (Copyright Microsoft Corporation), y el repositorio incluye el texto de licencia byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (backbone ViT-G o ViT-L) para estimación de geometría monocular; conversión a Core ML |
| Parametros totales | no disponible (el repo no publica recuento de parámetros; tamaños de paquete: ViT-G 2,3 GB, ViT-L 633 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por imagen única, no de texto) |
| Tipos de cuantizacion | Sin cuantizar (ViT-G y ViT-L), int8 (ViT-L), int4 (ViT-L) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT (upstream MIT + Apache-2.0 dual, Copyright Microsoft Corporation) |
| Formato de pesos | Core ML `.mlpackage` (Manifest.json + Data/com.apple.CoreML/model.mlmodel + pesos) |

## Arquitectura y entrenamiento

MoGe-3 se describe en la model card como "Fine-Detail Monocular Geometry Estimation with Self-Guided Sparse Volumetric Refinement". La arquitectura subyacente es un transformer de visión (ViT) con backbone ViT-G o ViT-L, que en un único pase forward produce simultáneamente mapa de puntos métrico, profundidad métrica, normales de superficie y FOV de cámara. La innovación destacada es el refinamiento volumétrico disperso auto-guiado (self-guided sparse volumetric refinement), orientado a mejorar el detalle fino de la geometría estimada.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF/DPO (no procede en un modelo de visión). La conversión a Core ML se realizó con coremltools en un M1 Mac mini el 19 de agosto de 2026 a partir del árbol de trabajo del autor de MoGe-3; los paquetes se suben tal cual se convirtieron, sin modificar pesos más allá de la cuantización int8/int4 indicada.

## Capacidades

- Estimación de geometría 3D monocular a partir de una sola imagen en un único pase forward.
- Generación de mapa de puntos métrico (metric point map).
- Estimación de profundidad métrica (metric depth).
- Predicción de normales de superficie.
- Estimación del campo de visión (FOV) de la cámara.
- Ejecución nativa en Apple Silicon mediante Core ML (sin CUDA).
- Variantes con distintos compromisos tamaño/precisión: ViT-G completo, ViT-L, ViT-L int8 y ViT-L int4.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión, no de lenguaje).

## Casos de uso

- Reconstrucción 3D en local sobre Mac: un desarrollador puede ejecutar la variante ViT-L int8 (318 MB) en un Mac con chip M-series para obtener profundidad métrica y normales de una fotografía, sin GPU NVIDIA ni conexión a servicios cloud.
- Escaneo de interiores y documentación de espacios: el modelo devuelve profundidad métrica y mapa de puntos de una sola imagen, útil para generar borradores de planos o inventarios volumétricos a partir de fotografías de habitaciones. La model card advierte que la escala métrica por fotograma es ruidosa en secuencias, por lo que conviene usarlo en imágenes sueltas o resolver la escala por fotograma.
- Preprocesado para pipelines de visión por computador: las normales de superficie y el mapa de puntos sirven como entrada a etapas posteriores (detección, segmentación, renderizado) en aplicaciones de realidad aumentada o edición de imagen.
- Prototipado rápido en apps macOS/iOS: al estar en formato Core ML, se integra directamente en aplicaciones Apple mediante el framework Core ML, lo que facilita demos y prototipos sin infraestructura adicional.
- Estimación de FOV para calibración aproximada de cámara: el modelo predice el campo de visión, aprovechable en tareas de calibración inicial o metadatos automáticos de imágenes.
- Investigación y evaluación de modelos de geometría: las cuatro variantes permiten comparar el impacto de la cuantización int8/int4 frente a pesos completos en una misma máquina Apple Silicon.
- Generación de datos sintéticos y aumentación: el mapa de puntos y la profundidad permiten reproyectar imágenes o generar vistas sintéticas para entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (chips M-series); la conversión se realizó en un M1 Mac mini.
- VRAM/espacio en disco por variante: ViT-G 2,3 GB; ViT-L 633 MB; ViT-L int8 318 MB; ViT-L int4 160 MB (tamaños de paquete en disco; el consumo en memoria en inferencia no se detalla).
- GPU recomendadas: no aplica GPU NVIDIA; se ejecuta mediante Core ML en la GPU/Neural Engine de Apple Silicon.
- Cabe en hardware de consumo Apple: sí, todas las variantes; la int4 (160 MB) es la más ligera.
- Opciones de despliegue: framework Core ML y coremltools en macOS; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no procede para este formato).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoGe-3 Core ML (este) | no disponible (ViT-G / ViT-L) | no aplica (visión) | Core ML `.mlpackage` | MIT | Hugging Face (ebowwa/moge-3-coreml) |
| MoGe-2 Core ML (ebowwa/moge-2-vits-normal-coreml) | no disponible (ViT-S) | no aplica (visión) | Core ML | no disponible en la información | Hugging Face |
| Microsoft/MoGe (upstream) | no disponible | no aplica (visión) | PyTorch (repo GitHub) | MIT + Apache-2.0 | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cabeza `metric_scale` por fotograma es ruidosa: en mediciones del autor, las ratios de escala entre fotogramas adyacentes oscilaron entre 0,55 y 1,5 en un recorrido por una habitación, y fijar `fov_x` en inferencia no corrigió la dispersión.
- Los fotogramas individuales son autoconsistentes, pero la fusión multi-fotograma requiere resolver la escala por fotograma en lugar de aplicar una escala global.
- Las notas completas de estas mediciones (`FINDINGS_aug13_fan.md`) no se incluyen en el repositorio.
- Las variantes int8 e int4 pueden degradar la precisión geométrica frente a los pesos sin cuantizar; no se publican métricas de esa degradación.
- Modelo de visión: no procesa texto, no soporta instrucciones ni conversación; no aplica evaluación de sesgos lingüísticos.
- Riesgo de alucinación geométrica: como todo modelo de estimación monocular, puede producir geometría plausible pero incorrecta en escenas ambiguas, con oclusiones o texturas repetitivas; no se documentan métricas de error.
- Restricciones de licencia: MIT/Apache-2.0 dual (Copyright Microsoft Corporation); el repositorio incluye el texto de licencia byte a byte. Verificar los términos exactos antes de uso comercial.
- Dependencia de Apple Silicon y Core ML: no ejecutable en GPU NVIDIA ni en entornos Linux estándar sin conversión adicional.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la conversión procede de un árbol de trabajo del autor (no de un release oficial verificado).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ebowwa/moge-3-coreml
- Repositorio hermano (MoGe-2): https://huggingface.co/ebowwa/moge-2-vits-normal-coreml
- Código upstream: https://github.com/Microsoft/MoGe
- Mirror usado en la conversión: https://github.com/EasternJournalist/MoGe (commit `303bcad`)
- Página del proyecto MoGe-3: https://qft-333.github.io/moge3page/
- Paper: https://arxiv.org/abs/2607.17967
