# fastforks/wd-tagger

## Resumen

`fastforks/wd-tagger` es una réplica de solo tarjeta (sin pesos alojados) que empaqueta los taggers de imágenes anime de SmilingWolf, conocidos como WD Tagger v3. El repositorio define el contrato de carga, los hashes SHA-256 de verificación y las recetas de ejecución para cuatro variantes de backbone —ViT, ViT-Large, ConvNeXt y EVA-02-Large— entrenadas sobre Danbooru para clasificación multi-etiqueta de 10 861 etiquetas.

El modelo resuelve la anotación automática de ilustraciones anime: dado un único RGB, devuelve logits de clasificación multi-etiqueta sobre el vocabulario de etiquetas de Danbooru. Es relevante para pipelines de catalogación de datasets, filtrado de contenido y etiquetado previo a entrenamiento de modelos de difusión, donde se necesita cobertura de etiquetas amplia y baja latencia.

Las variantes cubren un rango de coste computacional de 3 a 13 ms por imagen en GPU de consumo (RTX 5060 Ti 16 GB, fp16, backend `kernels`), con picos de memoria de 249 a 675 MiB, lo que permite desplegar incluso la variante grande en tarjetas de gama media.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), ViT-Large, ConvNeXt y EVA-02-Large (timm) para clasificación multi-etiqueta |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija 448x448, redimensionado por lado corto y recorte central) |
| Tipos de cuantización | fp16 y fp32 (según el protocolo de benchmarks); no se documentan GGUF ni int8/int4 |
| Idiomas soportados | no disponible (etiquetas de Danbooru, mayoritariamente en inglés) |
| Licencia | Apache-2.0 (código y pesos de las variantes; uso comercial permitido) |
| Formato de pesos | safetensors (alojados por el autor original en SmilingWolf); exportación a ONNX y motor TensorRT en benchmarks |

## Arquitectura y entrenamiento

Las cuatro variantes son clasificadores de imagen multi-etiqueta construidos sobre backbones `timm`: `wd-vit-tagger-v3` (ViT base), `wd-vit-large-tagger-v3` (ViT-Large), `wd-convnext-tagger-v3` (ConvNeXt) y `wd-eva02-large-tagger-v3` (EVA-02-Large). La entrada es una única imagen RGB redimensionada de modo que el lado corto mida 448 píxeles y recortada al centro a 448x448; la salida son logits sobre el vocabulario de 10 861 etiquetas.

El entrenamiento proviene de Danbooru, con ilustraciones anime y sus etiquetas comunitarias; los WD taggers se entrenan con identificadores de imagen hasta 7 220 105. La tarjeta no documenta el número de tokens ni la composición detallada del dataset, ni si hubo fases de ajuste con RLHF/DPO (poco habitual en clasificación). La contribución técnica del repositorio `fastforks` no es el modelo en sí, sino la verificación de integridad mediante SHA-256, el soporte de dos backends (`portable` y `kernels`) y la comparación reproducida de rendimiento frente al código original y a TensorRT. La tarjeta incluye además una advertencia sobre las cadenas de licencia del código original, que se registran tal cual y deben revisarse antes de cualquier uso distinto de la investigación.

## Capacidades

- Clasificación multi-etiqueta de imágenes sobre 10 861 etiquetas de Danbooru (anime).
- Etiquetado automático de ilustraciones con vocabulario comunitario (personajes, atributos, escenas, contenido).
- Ejecución en dos backends: `portable` y `kernels` (kernels optimizados en `fastforks/kernel-libs`).
- Exportación a ONNX y compilación a motor TensorRT (documentado en los benchmarks).
- Compatibilidad con `torch.compile`.
- No soporta generación de texto, tool calling, agentes, visión conversacional, audio ni capacidades multilingües más allá de las etiquetas del dataset.
- No dispone de modo thinking ni de salidas estructuradas más allá de la lista de logits.

## Casos de uso

- Catalogación de datasets de ilustraciones anime: procesar lotes de imágenes con la variante `wd-vit-tagger-v3` (3,46 ms/imagen en `kernels`, 235 MiB asignados) para poblar índices de búsqueda por etiqueta antes de entrenar modelos de difusión.
- Filtrado de contenido en plataformas de fan art: usar `wd-eva02-large-tagger-v3` (mayor coste, 12,9 ms/imagen) para aplicar umbrales sobre etiquetas sensibles antes de la publicación.
- Enriquecimiento de metadatos en una galería o CMS: extraer etiquetas automáticamente para autocompletar formularios y mejorar la búsqueda semántica.
- Análisis de sesgo de dataset: cuantificar la distribución de etiquetas (por ejemplo, proporción de personajes femeninos o de contenido explícito) en un corpus de 100 000 imágenes con `wd-convnext-tagger-v3`, que ofrece 3,10 ms/imagen y 249 MiB de pico.
- Control de calidad previo a anotación humana: pre-etiquetar lotes y priorizar la revisión manual de las imágenes con menor confianza en las etiquetas clave.
- Integración en un servidor de inferencia de baja latencia: exportar a TensorRT (3,10 ms/imagen en ConvNeXt, 11,2 ms en ViT-Large) o usar el backend `kernels` con primera llamada de 0,03 a 0,05 s, adecuado para APIs de clasificación por lotes pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (precisión, F1, mAP) en la información disponible. Los datos publicados son medidas de latencia, memoria y arranque sobre una RTX 5060 Ti 16 GB (sm_120) con entrada de 448x448:

| Modelo | Original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleración `kernels` vs. original | Memoria pico asignada/reservada (MiB, `kernels`) |
|---|---|---|---|---|---|
| `wd-convnext-tagger-v3` | 15,3 | 4,77 | 3,10 | 3,1x | 249 / 276 |
| `wd-eva02-large-tagger-v3` | 84,4 | 18,4 | 12,9 | 2,1x | 675 / 784 |
| `wd-vit-large-tagger-v3` | 76,8 | 13,1 | 11,2 | 1,8x | 667 / 682 |
| `wd-vit-tagger-v3` | 19,0 | 4,15 | 3,46 | 1,7x | 235 / 262 |

Tiempos de arranque y primera llamada (backend `kernels`): carga de 1,43 a 1,93 s y primera llamada de 0,03 a 0,05 s. Con `torch.compile` los tiempos quedan en 4,45 ms (ConvNeXt), 15,7 ms (EVA-02-Large), 13,3 ms (ViT-Large) y 5,33 ms (ViT), con preparación en frío de 9,55 a 22,4 s. TensorRT en fp16 reproduce aproximadamente los tiempos del backend `kernels` (3,10 ms en ConvNeXt, 11,2 ms en ViT-Large), con construcción de motor de 18,8 a 39,7 s.

## Requisitos de hardware

- VRAM estimada: 235–675 MiB de memoria asignada en inferencia (fp16) según variante y backend; 0,2–0,7 GiB de pico en pruebas con `portable`.
- GPU recomendadas: cualquier GPU con soporte CUDA; los datos de referencia se midieron en una RTX 5060 Ti 16 GB (sm_120). Para lotes grandes y mayor throughput, A100 o H100 son adecuadas pero no están medidas en la información disponible.
- ¿Cabe en GPU de consumo? Sí: todas las variantes caben holgadamente en tarjetas de 8 GB o incluso 4 GB en fp16. La variante EVA-02-Large es la más exigente (≈0,7 GiB asignados; 1,28 GiB con motor TensorRT).
- Opciones de despliegue: `fastforks` con backends `portable` y `kernels`, PyTorch con `torch.compile`, exportación ONNX y TensorRT. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son modelos de visión, no de texto).
- Latencia: 3,10–12,9 ms por imagen con `kernels` en fp16 según variante; la primera llamada tras la carga es de 0,03–0,05 s.
- Throughput estimado: no disponible explícitamente; a partir de la latencia se pueden inferir aproximadamente 77–322 imágenes por segundo por GPU en las cuatro variantes, sin considerar batching.

## Comparativa con modelos similares

| Modelo | Backbone | Entrada | Etiquetas | Latencia `kernels` (ms) | Memoria pico (MiB) | Licencia |
|---|---|---|---|---|---|---|
| `wd-convnext-tagger-v3` | ConvNeXt | 448x448 | 10 861 | 3,10 | 249 | Apache-2.0 |
| `wd-eva02-large-tagger-v3` | EVA-02-Large | 448x448 | 10 861 | 12,9 | 675 | Apache-2.0 |
| `wd-vit-large-tagger-v3` | ViT-Large | 448x448 | 10 861 | 11,2 | 667 | Apache-2.0 |
| `wd-vit-tagger-v3` | ViT base | 448x448 | 10 861 | 3,46 | 235 | Apache-2.0 |

Las cuatro variantes comparten vocabulario, formato y licencia, y difieren en coste y capacidad del backbone. No se dispone de datos de precisión para ordenarlas en calidad, por lo que la elección práctica se hará por presupuesto de latencia y memoria. No se han documentado comparaciones con otros taggers fuera de la familia WD.

## Limitaciones y advertencias

- El repositorio no contiene pesos: la inferencia depende de descargar los ficheros de SmilingWolf y verificar su SHA-256.
- No se han publicado métricas de calidad (precisión, F1, mAP); no es posible evaluar su rendimiento frente a alternativas sin medirlo uno mismo.
- El vocabulario está limitado a 10 861 etiquetas de Danbooru, sesgado hacia ilustraciones anime y contenido de la comunidad que anotó el dataset; puede fallar en estilos, personajes o dominios no representados.
- Los sesgos del dataset de Danbooru (predominancia de cierto tipo de contenido, etiquetas comunitarias ruidosas) se trasladan al modelo.
- No se documenta calibración de probabilidades; las etiquetas requieren umbrales ajustados por caso de uso.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero la tarjeta advierte de que las cadenas de licencia del código original se registraron tal cual y deben revisarse antes de cualquier uso más allá de la investigación.
- Entrada fija de 448x448: imágenes con detalles diminutos o texto pueden perder información tras el redimensionado y el recorte central.
- No es un modelo generativo ni conversacional: no acepta instrucciones en lenguaje natural ni puede razonar sobre la imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/wd-tagger
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original (timm, commit `0df212b369a5`): https://github.com/huggingface/pytorch-image-models
- Pesos: https://huggingface.co/SmilingWolf/wd-convnext-tagger-v3
- Pesos: https://huggingface.co/SmilingWolf/wd-eva02-large-tagger-v3
- Pesos: https://huggingface.co/SmilingWolf/wd-vit-large-tagger-v3
- Pesos: https://huggingface.co/SmilingWolf/wd-vit-tagger-v3
- Evidencia de licencia: https://huggingface.co/SmilingWolf/wd-vit-tagger-v3/blob/7f6b584d0bd3f55c4531f14ba3d4761b2bccdc0f/README.md
- Hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/wd_tagger/card.toml
- Metodología de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
