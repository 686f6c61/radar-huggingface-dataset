# mobilint/LeViT_192

## Resumen

LeViT_192 es una variante cuantizada del modelo de clasificación de imágenes LeViT-192 de la familia Vision Transformer (ViT) con arquitectura híbrida convolucional-atencion, publicada por Mobilint en formato MXQ v7 para su despliegue en aceleradores ARIES-RB. El modelo base procede de `timm/levit_192.fb_dist_in1k`, entrenado por Meta AI con destilación de un RegNetY-16GF y preentrenado en ImageNet-1k (1.000 clases).

El repositorio no contiene los pesos originales en safetensors ni GGUF, sino un artefacto MXQ de 15.133.289 bytes (aproximadamente 15 MB) validado mediante un release check de la versión 1.5.1 del toolchain de Mobilint. Sobre el conjunto de validación completo de ImageNet (50.000 muestras) alcanza un top-1 accuracy de 0,79688, con una retención del 99,78 % respecto al modelo de referencia.

Es relevante porque muestra el flujo de cuantización y empaquetado de Mobilint para modelos de visión en sus NPU ARIES-RB, con modos de ejecución `single`, `multi`, `global4` y `global8`, y porque permite evaluar la pérdida de precisión introducida por la cuantización en un modelo compacto de ~19 M de parámetros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer híbrido convolucional-atencion (LeViT) |
| Parametros totales | Aproximadamente 19 M (modelo base LeViT-192; no se detalla el recuento tras cuantización) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de imágenes; entrada de 224x224 píxeles en el modelo base) |
| Tipos de cuantizacion | MXQ v7 (formato propietario de Mobilint); no se especifica el esquema numérico interno |
| Idiomas soportados | No aplica (clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQ v7 (artefacto `aries-rb/`), 15.133.289 bytes, SHA-256 `127d1b44c7b66661b2c3264fde8406f41f9439de1c52ae48c5debc579b7b5897` |

## Arquitectura y entrenamiento

LeViT (Light Vision Transformer) combina capas convolucionales para reducir la resolución espacial al inicio de la red con bloques de atención multi-cabeza con pocas cabezas y dimensión reducida, lo que permite un coste computacional mucho menor que un ViT estándar manteniendo buena precisión. LeViT-192 corresponde a la variante intermedia de la familia (192 canales en las etapas de atención) y se entrenó mediante destilación de conocimiento desde un RegNetY-16GF en ImageNet-1k, con data augmentation y regularización propias del recetario de `timm`.

La versión publicada por Mobilint es el resultado de compilar y cuantizar ese modelo base al formato MXQ v7 para el runtime `mobilint` sobre el acelerador ARIES-RB. El release check 1.5.1 (run `20261205T091500Z-b01dc26d`, toolchain `2ce0bc8a4676`) evalúa el artefacto en el conjunto de validación completo de ImageNet y reporta una retención del 99,78 % en top-1 accuracy, es decir, una degradación inferior al 0,25 % respecto al modelo flotante de referencia. El artefacto admite cuatro modos de compilación: `single`, `multi`, `global4` y `global8`.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada en aceleradores ARIES-RB de Mobilint mediante el runtime `mobilint`.
- Ejecución en cuatro modos de compilación (`single`, `multi`, `global4`, `global8`) que ajustan el esquema de paralelismo o agrupación de la inferencia.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de razonamiento ni visión generativa: es exclusivamente un clasificador.

## Casos de uso

- Clasificación de imágenes en el borde (edge): el artefacto de ~15 MB cabe en memoria de un NPU ARIES-RB y permite etiquetar imágenes en tiempo real en dispositivos con recursos limitados.
- Filtrado y organización automática de bibliotecas de imágenes: clasificar fotos en las 1.000 categorías de ImageNet para indexar, etiquetar o enrutar contenido en pipelines de gestión documental.
- Preprocesado para sistemas de visión mayores: usar las predicciones top-k como señal auxiliar o etapa de filtrado previa a un modelo más pesado (detección, segmentación o VLM).
- Validación de pipelines de cuantización: comparar el top-1 accuracy del artefacto MXQ (0,79688) frente al modelo `timm` de referencia para medir la pérdida introducida por la cuantización antes de desplegar otros modelos en la misma toolchain.
- Benchmarking de hardware ARIES-RB: emplear el modelo como carga de trabajo estándar para medir latencia y throughput de los modos `single`, `multi`, `global4` y `global8` en el acelerador.
- Control de calidad industrial: clasificación de piezas o productos en líneas de inspección donde las categorías coinciden con clases genéricas de ImageNet o se ha hecho fine-tuning sobre el modelo base.
- Investigación en eficiencia de modelos de visión: servir como punto de comparación reproducible (hash de toolchain y de datos de evaluación documentados) en estudios sobre cuantización de ViT ligeros.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,79688 | Release check 1.5.1, run `20261205T091500Z-b01dc26d` |
| Retención frente al modelo base | Top-1 accuracy | 99,777 % | Respecto a `timm/levit_192.fb_dist_in1k` |

No se han publicado en la información disponible resultados de latencia, throughput ni comparativas con otros modelos cuantizados.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto MXQ ocupa 15.133.289 bytes (~15 MB), por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no aplica; el formato MXQ v7 está pensado para el acelerador ARIES-RB de Mobilint y su runtime `mobilint`.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecución en CUDA, ROCm ni Metal.
- Opciones de despliegue: runtime `mobilint` sobre ARIES-RB. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y el formato MXQ no es estándar).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/LeViT_192 (MXQ) | ~19 M (base) | 224x224 | 0,79688 | Apache 2.0 | MXQ v7 |
| timm/levit_192.fb_dist_in1k | ~19 M | 224x224 | No disponible en la ficha (referencia del 99,78 % de retención) | Apache 2.0 | safetensors / PyTorch |
| Otras variantes LeViT (128, 256, 384) | 9 M – 39 M | 224x224 | No disponible en la información | Apache 2.0 | safetensors / PyTorch |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa se limita al artefacto MXQ.

## Limitaciones y advertencias

- El artefacto está acoplado al runtime `mobilint` y al acelerador ARIES-RB; no es portable a otras pilas de inferencia sin reconversión.
- Solo clasifica en las 1.000 clases de ImageNet-1k; no admite prompts, texto ni categorías arbitrarias sin fine-tuning.
- La cuantización introduce una degradación mínima pero medible (retención del 99,78 % en top-1), que puede ampliarse en dominios fuera de ImageNet.
- No se documentan sesgos específicos del modelo cuantizado; los sesgos del modelo base (derivados de ImageNet y de la destilación desde RegNetY-16GF) se heredan.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí de clasificaciones erróneas confiadas en imágenes fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero el formato MXQ y el runtime asociado pueden estar sujetos a condiciones adicionales de Mobilint no detalladas en la model card.
- El repositorio tiene un tamaño declarado de 0,0 GB y 13 descargas, lo que sugiere que el artefacto puede no estar incluido en el snapshot o que la métrica de tamaño está redondeada; conviene verificar la descarga antes de integrarlo en producción.
- No se especifican requisitos de versión del runtime `mobilint` ni del toolchain (`2ce0bc8a4676`) para reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/LeViT_192
- Modelo base en timm: https://huggingface.co/timm/levit_192.fb_dist_in1k
- Repositorio de pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/LeViT_192
