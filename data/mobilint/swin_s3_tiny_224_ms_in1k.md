# mobilint/swin_s3_tiny_224_ms_in1k

## Resumen
`mobilint/swin_s3_tiny_224_ms_in1k` es una exportación del modelo de clasificación de imágenes Swin Transformer v2 (variante Tiny, resolución 224) originalmente publicado por `timm` sobre el conjunto ImageNet-1k, empaquetado por Mobilint en su formato propietario MXQv7 con el objetivo de ejecutarse en su plataforma de inferencia Aries-RB. No es un modelo nuevo entrenado por Mobilint, sino una conversión del checkpoint `timm/swin_s3_tiny_224.ms_in1k` orientada a despliegue en hardware acelerado.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases de ImageNet con una arquitectura de visión jerárquica basada en ventanas desplazadas, lo que le permite manejar eficientemente imágenes de 224x224 píxeles con un coste computacional moderado. Su relevancia práctica reside en que incluye una verificación de lanzamiento con métricas reproducibles (top-1 de 0,82134 sobre 50.000 muestras de validación) y un artefacto cuantizado de aproximadamente 47 MB, adecuado para escenarios de inferencia en el borde.

La ficha se centra en el artefacto publicado por Mobilint. La información disponible es la de su model card, que no detalla arquitectura interna, datos de entrenamiento más allá de ImageNet-1k ni datos de benchmarks frente a terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Swin Transformer v2 (variante Tiny, resolución 224), según el nombre del checkpoint upstream `swin_s3_tiny_224.ms_in1k` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | MXQv7 (formato propietario de Mobilint) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | MIT (checkpoint); código de timm bajo Apache-2.0 |
| Formato de pesos | MXQv7; el repositorio incluye también artefactos ONNX según los tags |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Tamaño del artefacto | 47.371.765 bytes (SHA-256 `f759c41f3b2e6d4cf6ccc645702257ffea3a488e6d7d849ada35148e95541059`) |

## Arquitectura y entrenamiento
El checkpoint upstream es un Swin Transformer v2 Tiny con resolución de entrada 224x224, entrenado sobre ImageNet-1k según la model card. La arquitectura Swin emplea atención por ventanas desplazadas (shifted window attention) y una jerarquía de etapas que reduce progresivamente la resolución espacial, lo que reduce el coste respecto a un ViT estándar a igualdad de resolución. No se detallan en la información disponible el número exacto de parámetros, el número de tokens de entrenamiento, la composición del dataset más allá de ImageNet-1k, ni si se aplicó alguna técnica de ajuste fino o destilación.

La aportación de Mobilint es el empaquetado en MXQv7 y la verificación de lanzamiento. La model card indica que la compilación se realizó con `inference_scheme: "all"` y que el artefacto se evaluó con la release 1.5.1 (run `20261205T111608Z-8ad135d3`, toolchain `2ce0bc8a4676`) sobre las 50.000 muestras de validación de ImageNet. Se reporta un `retention_percent` de top-1 del 99,98 %, lo que indica que la conversión a MXQv7 conserva prácticamente la precisión del checkpoint de referencia.

## Capacidades
- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre imágenes de 224x224 píxeles (preprocesado estándar de ImageNet).
- Ejecución en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o despliegue en la plataforma Aries-RB.
- Exportación en ONNX, según los tags del repositorio.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni procesamiento de audio.
- No se documentan capacidades multilingües ni de visión-lenguaje.

## Casos de uso
- Clasificación de imágenes en el borde: el artefacto MXQv7 de ~47 MB y los modos `single`/`multi` permiten desplegar el modelo en dispositivos con recursos limitados para etiquetar imágenes en tiempo real sin depender de la nube.
- Filtrado y moderación de contenido visual: usar la salida de las 1.000 clases como señal preliminar para enrutar imágenes a revisión humana o a clasificadores especializados.
- Indexación y etiquetado automático de catálogos: generar etiquetas ImageNet para grandes volúmenes de imágenes en pipelines de procesamiento por lotes, aprovechando el modo `global8` para mayor paralelismo.
- Validación de pipelines de despliegue: la métrica de retención del 99,98 % y el SHA-256 publicado permiten usar el modelo como referencia para comprobar que una cadena de compilación (timm → MXQv7) no degrada la precisión.
- Benchmark de hardware de inferencia: al incluir top-1 reproducible sobre las 50.000 muestras de validación, sirve para medir throughput y latencia de la plataforma Aries-RB frente a otras configuraciones.
- Prototipado de visión por computador: sustituir un backbone más pesado por este Swin Tiny en tareas de clasificación o como extractor de características en etapas iniciales de un proyecto.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Conjunto |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,82134 | 50.000 muestras de validación |
| Retención tras conversión | Top-1 retention | 99,98 % | Respecto al checkpoint de referencia |

No se han publicado en la información disponible resultados adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa ~47 MB, por lo que el peso en memoria es reducido, pero no se documenta el pico de activaciones.
- GPU recomendadas: no disponible; el modelo está orientado a la plataforma Aries-RB de Mobilint, no a GPU de propósito general.
- Cabe en GPU de consumo: no confirmado; el tamaño del artefacto sugiere que sí cabría en cualquier GPU moderna, pero no hay datos de compatibilidad con CUDA.
- Opciones de despliegue: runtime de Mobilint (`mobilint`/Aries-RB) y, potencialmente, ONNX Runtime si se usa la exportación ONNX incluida en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/swin_s3_tiny_224_ms_in1k | no disponible | no aplica | 0,82134 (reportado) | MIT / Apache-2.0 (código) | Hugging Face (mobilint) |
| timm/swin_s3_tiny_224.ms_in1k | no disponible | no aplica | no disponible en esta ficha | MIT (checkpoint) | Hugging Face (timm) |
| Alternativas ViT/ConvNeXt Tiny | no disponible | no aplica | no disponible | variable | Hugging Face |

La comparativa se limita al modelo upstream de timm, del que este artefacto es una conversión. No se dispone de datos de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias
- El modelo está entrenado exclusivamente sobre ImageNet-1k; su rendimiento fuera de ese dominio de clases no está garantizado.
- No se documentan sesgos; al heredar el entrenamiento de ImageNet-1k, es previsible que presente los sesgos típicos de ese conjunto (representación desigual de categorías y contextos culturales).
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza: no se reportan métricas de calibración.
- La licencia del checkpoint es MIT, pero el código de timm es Apache-2.0 y el formato MXQv7 es propietario de Mobilint; el uso comercial del artefacto MXQv7 puede depender de las condiciones de la plataforma Aries-RB, no detalladas.
- La model card advierte de que la publicación no concede derechos adicionales sobre la licencia upstream.
- No hay información sobre el dataset terms de ImageNet-1k registrada en el onboarding.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto recién publicado y sin validación comunitaria.
- No se documentan requisitos de versión del runtime ni compatibilidad con frameworks estándar más allá de la mención a ONNX.

## Enlaces
- Hugging Face: https://huggingface.co/mobilint/swin_s3_tiny_224_ms_in1k
- Modelo upstream en timm: https://huggingface.co/timm/swin_s3_tiny_224.ms_in1k/blob/4404157f17b487733d0881776a13243b29c05cea/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/swin_s3_tiny_224_ms_in1k
