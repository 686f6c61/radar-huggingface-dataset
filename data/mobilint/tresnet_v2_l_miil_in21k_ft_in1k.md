# mobilint/tresnet_v2_l_miil_in21k_ft_in1k

## Resumen

`tresnet_v2_l_miil_in21k_ft_in1k` es un modelo de clasificación de imágenes basado en la arquitectura TResNet V2-L, publicado por Mobilint a partir del checkpoint original de `timm` (`timm/tresnet_v2_l.miil_in21k_ft_in1k`). El modelo fue preentrenado en ImageNet-21k mediante aprendizaje multi-instancia (MIIL) y posteriormente ajustado fino en ImageNet-1k, lo que lo convierte en un backbone de clasificación de propósito general con un rendimiento sólido en la tarea de 1000 clases.

La relevancia de esta publicación concreta reside en el formato: Mobilint distribuye el checkpoint convertido a MXQv7, un formato propietario orientado a su acelerador ARIES-RB, junto con modos de inferencia predefinidos (`single`, `multi`, `global4`, `global8`). Esto permite desplegar el modelo en hardware de borde con latencia controlada sin necesidad de recompilar el grafo.

El modelo reporta una precisión top-1 de 0,83666 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,72 % respecto al checkpoint de referencia, lo que indica que la conversión a MXQ no degrada de forma apreciable la precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TResNet V2-L (CNN con bloques residuales y atención por espacio de canales) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 (checkpoint) y Apache-2.0 (codigo timm) |
| Formato de pesos | MXQv7 (50.808.181 bytes, SHA-256 `7b190b48156ec87539b5922441b871fe5202eace697f045e3965141e2bf30c56`) |

## Arquitectura y entrenamiento

TResNet V2-L es una red convolucional de la familia TResNet, diseñada por investigadores de Harvard y Mobileye como una evolución de ResNet que incorpora bloques con atención por espacio de canales (Space-to-Depth y Channel Attention) y una cabeza de clasificación más eficiente. El modelo se preentrenó en ImageNet-21k con el esquema MIIL (Multi-Instance Learning), que permite aprovechar etiquetas ruidosas o multi-etiqueta, y después se ajustó fino en ImageNet-1k.

La model card no detalla el número exacto de tokens ni la composición del dataset más allá de indicar `imagenet-1k` como datos de entrenamiento. Tampoco se documenta el uso de RLHF, DPO u otras técnicas de alineación, algo esperable en un modelo de visión. La innovación relevante en esta publicación es la conversión a MXQv7 con modos de ejecución `single`, `multi`, `global4` y `global8`, que permiten al compilador de Mobilint seleccionar el esquema de paralelismo o agregación según el acelerador ARIES-RB disponible.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de características visuales como backbone para tareas downstream (detección, segmentación, recuperación).
- Inferencia en acelerador ARIES-RB mediante el runtime de Mobilint, con modos `single`, `multi`, `global4` y `global8`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión-lenguaje; es un clasificador puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación automática de imágenes en producción: el modelo puede etiquetar imágenes en 1000 categorías con una precisión top-1 del 83,7 %, adecuado para pipelines de moderación de contenido o catalogación.
- Backbone para fine-tuning en dominios específicos: al estar preentrenado en ImageNet-21k y ajustado en ImageNet-1k, sirve como punto de partida para tareas de clasificación médica, industrial o agrícola con pocos datos.
- Despliegue en dispositivos de borde con ARIES-RB: el formato MXQv7 y los modos `global4`/`global8` permiten ejecutar el modelo en hardware de Mobilint con consumo reducido, útil en cámaras inteligentes o sistemas embebidos.
- Sistemas de inspección visual en línea de producción: la inferencia en acelerador dedicado permite clasificar piezas o defectos en tiempo real dentro de una cadena de fabricación.
- Filtrado y organización de grandes archivos de imágenes: el modelo puede procesar lotes de imágenes para etiquetarlas antes de almacenarlas o indexarlas.
- Benchmarking de hardware: al publicarse con métricas de retención y precisión verificadas, sirve para validar el rendimiento de nuevas versiones del toolchain de Mobilint o de futuros aceleradores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,83666 |
| ImageNet-1k | Retencion top-1 respecto al checkpoint de referencia | 99,72 % |

Datos de la release check 1.5.1, run `20261205T111608Z-7db6fa2b`, toolchain `2ce0bc8a4676`. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint MXQv7 ocupa 50,8 MB, por lo que el modelo es muy ligero en almacenamiento.
- GPU recomendadas: el modelo está empaquetado para el acelerador ARIES-RB de Mobilint; no se documenta compatibilidad con GPU NVIDIA o AMD en la informacion disponible.
- Cabe en GPU consumer: no disponible; el formato MXQv7 es propietario y no se indica si puede ejecutarse en CUDA.
- Opciones de despliegue: runtime de Mobilint con los modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes en MXQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tresnet_v2_l_miil_in21k_ft_in1k` (Mobilint, MXQv7) | no disponible | no aplica | 0,83666 | Apache-2.0 | Hugging Face (mobilint) |
| `timm/tresnet_v2_l.miil_in21k_ft_in1k` (checkpoint original) | no disponible | no aplica | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (timm) |
| Otras variantes TResNet V2 | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a las variantes de la misma familia porque la informacion proporcionada no incluye resultados de modelos alternativos de clasificación de imágenes. No se dispone de datos para comparar con EfficientNet, ConvNeXt u otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetado y representación de ese dataset.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede asignar clases incorrectas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: no aplica; el modelo solo procesa imágenes y devuelve etiquetas de las 1000 clases de ImageNet-1k.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el formato MXQv7 y el runtime de Mobilint pueden tener términos adicionales no recogidos en la model card; conviene revisar la licencia del toolchain.
- Caveat para producción: el modelo está empaquetado para ARIES-RB; no se documenta soporte en CUDA, ROCm ni CPU, por lo que su uso queda ligado al ecosistema de Mobilint salvo reconversión.
- La precisión top-1 reportada (0,83666) procede de una única release check; no se aportan intervalos de confianza ni evaluación en dominios distintos de ImageNet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/tresnet_v2_l_miil_in21k_ft_in1k
- Checkpoint original en timm: https://huggingface.co/timm/tresnet_v2_l.miil_in21k_ft_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tresnet_v2_l_miil_in21k_ft_in1k
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
