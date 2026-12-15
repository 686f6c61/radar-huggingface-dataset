# mobilint/resnext26ts_ra2_in1k

## Resumen

`mobilint/resnext26ts_ra2_in1k` es una conversión y validación del conocido clasificador de imágenes ResNeXt-26-TS con el esquema de entrenamiento `ra2_in1k` (Revisiting ResNets, entrenado sobre ImageNet-1k) que la empresa Mobilint publica en formato MXQv7 para su plataforma de aceleración NPU «aries-rb». No es un modelo entrenado desde cero por Mobilint: el checkpoint de origen es el de `timm` (`timm/resnext26ts.ra2_in1k`), y lo que aporta este repositorio es el artefacto compilado, los modos de ejecución soportados y una reevaluación reproducible sobre las 50 000 imágenes de validación de ImageNet.

Se trata de una CNN pura (familia ResNeXt con bloques agrupados y arquitectura «TS», de *tiered sharing*) orientada a clasificación de imágenes de 1000 clases. El interés práctico está en que permite desplegar un clasificador de ~10 M de parámetros en hardware NPU de bajo consumo con modos de paralelismo (`single`, `multi`, `global4`, `global8`) y con una precisión top-1 medida de 0,76434, reteniendo el 99,06 % de la precisión del modelo de referencia.

Es relevante ahora porque Mobilint está publicando de forma sistemática su catálogo `mblt-model-arxiv` con checks de release trazables (hash de toolchain, run ID, SHA-256 del artefacto), lo que facilita auditar conversiones de modelos de visión para producción en el borde.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNeXt-26-TS (bloques agrupados, variante «tiered sharing»), esquema de entrenamiento `ra2_in1k` (Revisiting ResNets) |
| Parametros totales | no disponible (el artefacto MXQv7 pesa 16 804 032 bytes; el ResNeXt-26-TS de timm ronda los ~10 M, pero el dato exacto no se declara en la información disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible explícitamente; el artefacto se distribuye en formato MXQv7 (16,8 MB), compatible con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 (código timm Apache-2.0; la model card del checkpoint declara apache-2.0) |
| Formato de pesos | MXQv7 (artefacto propio de Mobilint para aries-rb); el checkpoint upstream de timm es PyTorch/safetensors, no incluido aquí |

## Arquitectura y entrenamiento

El modelo es un ResNeXt-26-TS, es decir, una red convolucional residual con convoluciones agrupadas (grouped convolutions) y una variante de arquitectura «TS» (*tiered sharing*) que reduce el coste computacional compartiendo parámetros entre etapas. El esquema `ra2_in1k` corresponde a la receta de entrenamiento «Revisiting ResNets» de Ross Wightman / timm, que aplica mejoras de aumento de datos y regularización (RandAugment, mixup/cutmix, *stochastic depth*, *label smoothing*) sobre ImageNet-1k. No hay información sobre RLHF, DPO ni datos adicionales: el único conjunto de entrenamiento declarado es ImageNet-1k.

La contribución específica de este repositorio es la conversión al formato MXQv7 de Mobilint y su validación en la plataforma aries-rb. La model card documenta un *release check* 1.5.1 (run `20261205T111608Z-910b5481`, toolchain hash `2ce0bc8a4676`) con esquema de inferencia `all` y cuatro modos de ejecución soportados: `single`, `multi`, `global4` y `global8`. El artefacto tiene SHA-256 `bfcf5382d7d4bf11b88022d208d102c9c55fac3790d4e0037aac1047bc6cf41a` y un tamaño de 16 804 032 bytes.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (top-1 medido de 0,76434 sobre 50 000 muestras).
- Inferencia en NPU aries-rb mediante la librería `mobilint`, con modos de paralelismo `single`, `multi`, `global4` y `global8`.
- Extracción de características de imagen (uso como backbone congelado) si la herramienta de despliegue lo permite; no se documenta explícitamente en la información disponible.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador de visión puro.
- No se documentan modos especiales como *thinking mode*, audio o vídeo.

## Casos de uso

- Clasificación de imágenes en el borde con NPU aries-rb: el artefacto MXQv7 está compilado para esa plataforma y permite ejecutar inferencia de un ResNeXt-26-TS (~16,8 MB) en dispositivos de bajo consumo, con modos `single`/`multi`/`global4`/`global8` según el número de núcleos o particiones disponibles.
- Filtrado y moderación de contenido visual en pipelines de subida: el modelo clasifica las 1000 categorías de ImageNet y puede usarse como primera etapa para etiquetar o descartar imágenes antes de un modelo más costoso.
- Etiquetado automático de datasets de imagen: con una precisión top-1 del 76,4 % en ImageNet, sirve para preetiquetar grandes volúmenes y reducir el trabajo manual de anotación.
- Clasificación de productos en catálogos de comercio electrónico: las categorías de ImageNet cubren muchos objetos cotidianos (animales, vehículos, utensilios, ropa), lo que permite un mapeo inicial a taxonomías de producto.
- Backbone congelado para *transfer learning* ligero: al ser una CNN pequeña y con licencia Apache-2.0, puede congelarse y entrenar una cabeza lineal para tareas específicas de clasificación con pocos datos.
- Verificación de regresión en pipelines de conversión de modelos: el repositorio incluye un *release check* reproducible con hashes y precisión medida, útil como referencia para validar que una nueva conversión MXQ no degrada la precisión (retención del 99,06 %).
- Clasificación en sistemas de visión embebida (robótica, cámaras inteligentes, inspección industrial) donde el presupuesto de cómputo y memoria es reducido y se prefiere una CNN frente a un transformer de visión.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50 000 muestras) | Top-1 accuracy | 0,76434 | Release check 1.5.1, run `20261205T111608Z-910b5481`, toolchain `2ce0bc8a4676` |
| ImageNet-1k (val, 50 000 muestras) | Retención top-1 | 99,0565 % | Respecto al modelo de referencia tras la conversión MXQv7 |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- El artefacto está pensado para la plataforma NPU aries-rb de Mobilint, con la librería `mobilint`; no se documentan requisitos de VRAM en GPU convencional.
- Tamaño del artefacto MXQv7: 16 804 032 bytes (~16,8 MB), lo que indica un modelo muy ligero, apto para dispositivos con memoria limitada.
- Modos de ejecución soportados: `single`, `multi`, `global4`, `global8` (paralelismo según recursos de la NPU).
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) ni si cabe en GPU de consumo; la información disponible solo cubre la plataforma aries-rb.
- Opciones de despliegue: librería `mobilint` sobre aries-rb. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnext26ts_ra2_in1k (este) | no disponible (~10 M estimados, no declarado) | no aplica (visión) | Top-1 0,76434 en ImageNet-1k (val 50k) | Apache-2.0 | Hugging Face, formato MXQv7 para aries-rb |
| timm/resnext26ts.ra2_in1k | no disponible en la información | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (checkpoint PyTorch de origen) |
| Otras CNN de visión de tamaño similar (ResNet-50, EfficientNet-B0, etc.) | no disponible en la información | no aplica | no disponible en la información | variable | no disponible |

La única comparación directa documentada es con el checkpoint upstream de timm, del que este repositorio es una conversión; la retención de precisión declarada es del 99,06 %. No hay datos suficientes en la información proporcionada para comparar con alternativas de terceros.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1000 clases de ImageNet-1k: no reconoce categorías fuera de ese vocabulario ni genera texto o descripciones.
- Riesgo de sesgo heredado de ImageNet-1k: el conjunto de entrenamiento tiene desequilibrios conocidos de representación geográfica y cultural, y el modelo puede fallar en dominios alejados de las fotos de ImageNet (imágenes médicas, satelitales, documentos, etc.).
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución; no hay mecanismo de abstención documentado.
- La licencia Apache-2.0 permite uso comercial, pero la model card advierte de que la publicación no concede derechos adicionales sobre el código de timm y que no se registró una revisión de términos del dataset de entrenamiento (ImageNet-1k); conviene revisar los términos de ImageNet antes de un uso comercial.
- El artefacto está compilado para la plataforma aries-rb de Mobilint; no es directamente ejecutable en GPU convencional sin reconvertir al checkpoint original de timm.
- No se documentan requisitos de VRAM, latencia ni throughput, por lo que la planificación de capacidad en producción requiere medir en el hardware objetivo.
- La fecha de creación del repositorio (2026-12-15) y el run ID del release check son los únicos datos de trazabilidad; no hay histórico de versiones ni issues públicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnext26ts_ra2_in1k
- Checkpoint upstream de timm: https://huggingface.co/timm/resnext26ts.ra2_in1k
- README upstream de timm: https://huggingface.co/timm/resnext26ts.ra2_in1k/blob/2f8b8a51a36c54d7819780d85862ea6768040811/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Catálogo mblt-model-arxiv (carpeta del modelo): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnext26ts_ra2_in1k
