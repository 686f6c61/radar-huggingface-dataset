# mobilint/xception41p_ra3_in1k

## Resumen

`mobilint/xception41p_ra3_in1k` es una conversión y validación del modelo de clasificación de imágenes Xception41p con pesos `ra3_in1k` de la librería `timm` (pytorch-image-models), publicada por Mobilint en formato MXQv7 para su toolchain de compilación e inferencia. El modelo original está entrenado sobre ImageNet-1K y realiza clasificación de imágenes en 1.000 categorías. Mobilint no entrena el modelo: reproduce el checkpoint de `timm`, lo compila a su formato propietario y publica una evaluación reproducible sobre el conjunto de validación completo de ImageNet (50.000 muestras).

La relevancia de esta ficha es acotada: no es un modelo nuevo ni un avance de investigación, sino un artefacto de despliegue. Su interés radica en que documenta una precisión top-1 de 0,81872 sobre ImageNet val (50.000 muestras) con una retención del 99,87 % respecto al modelo de referencia, junto con el hash SHA-256 del binario y el identificador de la ejecución de validación. Para desarrolladores que despliegan clasificadores de imagen en hardware de Mobilint (plataforma `aries-rb`), este repositorio ofrece un artefacto listo para usar con métricas verificables; para el resto, el punto de partida natural es el checkpoint original de `timm`.

El repositorio ocupa 0,0 GB según Hugging Face, con un binario MXQ de 30.180.334 bytes (aproximadamente 30 MB), lo que indica pesos cuantizados o comprimidos respecto a los ~83 MB de un checkpoint Xception41 en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Xception (red convolucional con convoluciones separables en profundidad), variante 41p |
| Parametros totales | no disponible (el checkpoint MXQ ocupa 30.180.334 bytes; el número de parámetros no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen) |
| Tipos de cuantizacion | no disponible (formato MXQv7; no se declara el esquema de cuantización) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet-1K en inglés) |
| Licencia | Apache-2.0 (código de timm y model card del checkpoint) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); el upstream en `timm` usa pesos PyTorch |

## Arquitectura y entrenamiento

Xception es una red convolucional que sustituye las convoluciones estándar por convoluciones separables en profundidad (*depthwise separable convolutions*), inspirada en Inception pero con los bloques de convolución factorizados. La variante `41p` de `timm` corresponde a una configuración concreta de profundidad y canales dentro de la familia Xception. El modelo realiza una única tarea: clasificación de imagen en las 1.000 clases de ImageNet-1K, con una entrada de imagen y una salida de 1.000 logits.

El entrenamiento upstream se documenta en la model card de `timm` como ImageNet-1K (`imagenet-1k`). La nomenclatura `ra3_in1k` hace referencia a la receta de aumento de datos y regularización de `timm` aplicada al entrenamiento sobre ImageNet-1K; los detalles exactos de hiperparámetros, número de épocas y composición del dataset no se reproducen en la información disponible. No se documenta RLHF, DPO ni ninguna técnica de ajuste por preferencias, algo esperable en un clasificador de visión. La innovación relevante de esta publicación no está en la arquitectura sino en el pipeline de compilación: el modelo se compila a MXQv7 con esquema de inferencia `all` y se valida con los modos de ejecución `single`, `multi`, `global4` y `global8` de la toolchain de Mobilint (release 1.5.1, toolchain `2ce0bc8a4676`).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K.
- Inferencia en cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`.
- Ejecución sobre la plataforma `aries-rb` de Mobilint mediante la librería `mobilint`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: las etiquetas de salida son las clases de ImageNet-1K en inglés.
- No dispone de modo de razonamiento (*thinking*) ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Mobilint: el artefacto MXQv7 está compilado y validado para la plataforma `aries-rb`, por lo que puede desplegarse directamente con la librería `mobilint` sin conversión adicional, con una precisión top-1 verificada de 0,81872 sobre ImageNet val.
- Etiquetado automático de catálogos de producto: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen, útil como paso de pre-etiquetado en pipelines de gestión de inventario o moderación de contenido antes de revisión humana.
- Filtrado y enrutado de imágenes en pipelines de datos: como clasificador ligero de ~30 MB, puede ejecutarse como etapa previa para descartar o enrutar imágenes por categoría antes de pasarlas a modelos más costosos.
- Validación de regresión en despliegues de visión: la model card incluye el hash SHA-256 del binario, el identificador de ejecución y la métrica de retención (99,87 %), lo que permite usar el modelo como referencia para comprobar que una actualización de toolchain no degrada la precisión.
- Benchmark de hardware de inferencia: los cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) permiten medir latencia y throughput en distintas configuraciones de paralelismo sobre el mismo artefacto.
- Prototipado de sistemas de búsqueda visual: los 1.000 logits de salida pueden emplearse como representación semántica gruesa para indexar o recuperar imágenes por categoría en aplicaciones de búsqueda interna.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras | Notas |
|---|---|---|---|---|
| Top-1 accuracy | 0,81872 | ImageNet val | 50.000 | Release check 1.5.1, run `20261205T111608Z-d660745a` |
| Retención top-1 | 99,8658 % | ImageNet val | 50.000 | Respecto al modelo de referencia |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | 50.000 | — |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El binario MXQ ocupa 30.180.334 bytes (~30 MB), por lo que el requisito de memoria es reducido, pero no se declara la VRAM necesaria.
- GPU recomendadas: no disponible. El modelo está empaquetado para la plataforma `aries-rb` de Mobilint, no para GPU de propósito general.
- Compatibilidad con GPU de consumo: no disponible. No se documenta ejecución sobre RTX 4090, RTX 3090 u otras GPU de consumo.
- Opciones de despliegue: librería `mobilint` con el artefacto MXQv7 de la carpeta `aries-rb/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/xception41p_ra3_in1k` | no disponible (~30 MB en MXQ) | no aplica | 0,81872 (50.000 muestras) | Apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/xception41p.ra3_in1k` | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face, pesos PyTorch |
| Otras variantes Xception de `timm` | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face |

La comparación se limita al checkpoint upstream de `timm`, del que este repositorio es una conversión. No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica en las 1.000 clases de ImageNet-1K; cualquier imagen fuera de ese vocabulario se asignará igualmente a una de esas clases, con riesgo de etiquetado incorrecto.
- Riesgo de alucinación en el sentido de falsos positivos: un clasificador siempre devuelve una clase, incluso con confianza baja; en producción conviene aplicar umbrales sobre la probabilidad de salida.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible. Los sesgos heredados de ImageNet-1K (desequilibrio de clases, sesgos geográficos y culturales en las anotaciones) son aplicables al modelo upstream.
- La licencia Apache-2.0 cubre el código de `timm` y la model card del checkpoint; no se registró un hallazgo sobre los términos del dataset de entrenamiento (ImageNet-1K), por lo que el uso comercial debe evaluarse también frente a los términos de ImageNet.
- El formato MXQv7 y la librería `mobilint` son específicos de la plataforma `aries-rb`; el modelo no es portable a otros runtimes sin reconversión desde el checkpoint de `timm`.
- No se declara el esquema de cuantización del binario MXQ, por lo que no puede asumirse una precisión numérica concreta más allá de la métrica top-1 reportada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación de despliegue reciente y sin adopción pública documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/xception41p_ra3_in1k
- Checkpoint upstream en `timm`: https://huggingface.co/timm/xception41p.ra3_in1k/tree/39c1434e60cd96017b21dd204b26df2716f24136
- Model card upstream: https://huggingface.co/timm/xception41p.ra3_in1k/blob/39c1434e60cd96017b21dd204b26df2716f24136/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/xception41p_ra3_in1k
