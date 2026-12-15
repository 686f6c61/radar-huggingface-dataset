# mobilint/seresnext26ts_ch_in1k

## Resumen

`mobilint/seresnext26ts_ch_in1k` es una conversión a formato MXQ del modelo de clasificación de imágenes SE-ResNeXt-26-TS (canalizado, variante `ch_in1k`), originalmente publicado por el proyecto `timm` (PyTorch Image Models) de Hugging Face y entrenado sobre ImageNet-1k. El modelo lo redistribuye Mobilint dentro de su catálogo `mblt-model-arxiv`, orientado a la ejecución de redes de visión en su acelerador Aries-RB mediante el runtime `mobilint`.

Se trata de una CNN de la familia ResNeXt con bloques Squeeze-and-Excitation y una arquitectura "channel-last" optimizada para throughput en hardware dedicado, no de un modelo generativo. Su interés práctico reside en que es un checkpoint pequeño (17,3 MB en MXQv7), con licencia Apache-2.0 y una precisión top-1 verificada de 0,77632 sobre las 50.000 imágenes de validación de ImageNet, lo que lo convierte en una opción de bajo coste para tareas de clasificación de imágenes en producción o en el borde.

La ficha documenta la conversión de Mobilint; el modelo original y su procedencia técnica deben consultarse en el repositorio de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNeXt-26-TS (CNN ResNeXt con bloques Squeeze-and-Excitation, variante channel-last `ch`) |
| Parametros totales | no disponible (el repo ocupa 17.324.753 bytes en MXQv7) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario de Mobilint; modos de ejecución `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (código de `timm` Apache-2.0; la model card del checkpoint declara Apache-2.0) |
| Formato de pesos | MXQv7 (formato de Mobilint); el checkpoint original de `timm` está en formato PyTorch/safetensors |
| Dataset de entrenamiento | ImageNet-1k |
| Resolución de entrada | no disponible |
| SHA-256 del artefacto | `ebbcd154b808d92d5bd9e1c76696d533a11183fc3b6e34c98b13b42b9d297af2` |

## Arquitectura y entrenamiento

El modelo es un SE-ResNeXt-26-TS: una red convolucional de la familia ResNeXt con cardinalidad reducida y bloques Squeeze-and-Excitation que recalibran los canales mediante atención global. La variante `ts` (tiny/small de la familia ResNeXt de `timm`) reduce el coste computacional frente a ResNeXt-50/101 manteniendo el esquema de agregación por grupos. El sufijo `ch` indica que el checkpoint está en formato channel-last, y `in1k` que fue entrenado sobre las 1.000 clases de ImageNet-1k.

El entrenamiento original corresponde a `timm/seresnext26ts.ch_in1k`; no se dispone en la información proporcionada de detalles sobre número de tokens/épocas, aumentos de datos, recetas de optimización ni uso de técnicas como destilación o label smoothing. La conversión de Mobilint no modifica el entrenamiento: empaqueta los pesos en MXQv7 para su ejecución en el acelerador Aries-RB, con cuatro modos de ejecución soportados (`single`, `multi`, `global4`, `global8`) y verificación de retención de precisión (99,16 % de la precisión top-1 respecto al modelo de referencia).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (backbone convolucional) para tareas downstream.
- Inferencia en el acelerador Aries-RB de Mobilint mediante el runtime `mobilint`.
- Ejecución en cuatro modos de paralelismo/escala (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües, visión generativa, audio ni modo de razonamiento.

## Casos de uso

- Clasificación de imágenes en el borde: el modelo ocupa 17,3 MB en MXQv7 y está pensado para ejecutarse en el acelerador Aries-RB, lo que permite desplegar clasificación de 1.000 clases en dispositivos con recursos limitados sin depender de la nube.
- Filtrado y moderación de contenido visual: como clasificador ImageNet-1k puede usarse como primera etapa para etiquetar y filtrar imágenes en pipelines de moderación, derivando a revisión humana las categorías sensibles.
- Etiquetado automático de catálogos: en comercio electrónico o gestión de activos digitales, el modelo asigna etiquetas de las 1.000 clases de ImageNet para organizar y buscar imágenes sin intervención manual.
- Backbone para transfer learning: al ser una CNN de `timm` con licencia Apache-2.0, puede servir como extractor de características congelado o fine-tuneado para tareas específicas de dominio (detección de defectos, clasificación médica, etc.).
- Control de calidad en líneas de producción: integrado en cámaras industriales, clasifica piezas o productos en categorías predefinidas con latencia baja al ejecutarse en hardware dedicado.
- Investigación en eficiencia de modelos: el artefacto incluye métricas de retención de precisión (99,16 %) y modos de ejecución, lo que lo hace útil para estudiar el impacto de la cuantización/compilación en aceleradores específicos.
- Clasificación previa en pipelines de visión por computador: como etapa rápida de cribado antes de modelos más pesados (detección, segmentación), reduciendo el coste computacional total.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,77632 | Release check 1.5.1, run `20261205T111608Z-95545084`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retención de top-1 | 99,1595 % | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 17,3 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer, pero no se especifican requisitos de memoria del runtime.
- GPU recomendadas: el modelo está orientado al acelerador Aries-RB de Mobilint; no se documentan GPU NVIDIA/AMD compatibles.
- Cabe en GPU consumer: sí por tamaño (17,3 MB), aunque la ejecución requiere el runtime `mobilint` y, presumiblemente, hardware Aries-RB; no se confirma soporte en GPUs convencionales.
- Opciones de despliegue: runtime `mobilint` (librería declarada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/seresnext26ts_ch_in1k` | no disponible (17,3 MB MXQv7) | no aplica | ImageNet top-1 0,77632 | Apache-2.0 | Hugging Face (repo `mobilint`) |
| `timm/seresnext26ts.ch_in1k` | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (`timm`) |
| Otras CNN ImageNet-1k de `timm` (ResNet-50, EfficientNet-B0) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 (código) | Hugging Face (`timm`) |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto ni tiene capacidades lingüísticas, de razonamiento o de tool calling.
- Solo reconoce las 1.000 clases de ImageNet-1k; cualquier categoría fuera de ese conjunto se mapeará a la clase más cercana, con el consiguiente riesgo de etiquetado incorrecto.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clase, sesgos demográficos y culturales en las anotaciones).
- La precisión top-1 de 0,77632 implica un 22,4 % de errores top-1; no es adecuado para tareas que requieran alta precisión sin verificación posterior.
- El formato MXQv7 y el runtime `mobilint` son propietarios: la portabilidad a otros frameworks o aceleradores no está garantizada y requiere reconversión desde el checkpoint original de `timm`.
- La licencia Apache-2.0 cubre el código de `timm` y la model card del checkpoint; no se registró una comprobación de términos del dataset (ImageNet-1k) en el onboarding, por lo que el uso comercial debe verificar las condiciones de ImageNet.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado sin validación comunitaria.
- No se documentan requisitos de memoria, latencia ni throughput, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/seresnext26ts_ch_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/seresnext26ts.ch_in1k/tree/54b09b43fc8eebae904c64d03722f0ecb88d9362
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Model card original en `timm`: https://huggingface.co/timm/seresnext26ts.ch_in1k/blob/54b09b43fc8eebae904c64d03722f0ecb88d9362/README.md
- Carpeta del artefacto en `mblt-model-arxiv`: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/seresnext26ts_ch_in1k
