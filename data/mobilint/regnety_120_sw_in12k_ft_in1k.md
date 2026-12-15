# mobilint/regnety_120_sw_in12k_ft_in1k

## Resumen

RegNetY-120-SW-IN12K-FT-IN1K es un modelo de clasificación de imágenes basado en la familia RegNetY (RegNet con bloques Squeeze-and-Excitation), originalmente implementado en la librería `timm` de Hugging Face. La variante `sw_in12k_ft_in1k` ha sido preentrenada con el esquema de pesos compartidos (SW, "shared weights") sobre el conjunto ImageNet-12K y posteriormente ajustada (fine-tuning) sobre ImageNet-1K. El modelo aquí publicado ha sido convertido por Mobilint al formato MXQv7 para su ejecución en el acelerador ARIES-RB.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue empaquetado para hardware específico (Mobilint ARIES-RB), con métricas verificadas de precisión top-1 de 0,85268 sobre las 50.000 muestras de validación de ImageNet. El modelo mantiene una retención del 99,85 % de la precisión top-1 respecto al checkpoint original de `timm`, lo que indica que la conversión a MXQv7 introduce una degradación mínima.

El repositorio ocupa 0,2 GB y el archivo MXQ tiene un tamaño exacto de 175.241.854 bytes. La licencia declarada es Apache-2.0, heredada del checkpoint original de `timm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (CNN con bloques Squeeze-and-Excitation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos soportados: single, multi, global4, global8 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (175.241.854 bytes); checkpoint original en `timm` en formato PyTorch |

## Arquitectura y entrenamiento

RegNetY es una red neuronal convolucional (CNN) cuya arquitectura fue descubierta mediante búsqueda automatizada de diseño (Neural Architecture Search) sobre el espacio de diseño RegNet. La variante "Y" incorpora bloques Squeeze-and-Excitation (SE) que recalibran los canales de características mediante atención global, mejorando la representación de dependencias entre canales. El sufijo `120` identifica una configuración concreta de ancho y profundidad dentro de la familia RegNet.

El entrenamiento sigue el esquema `sw_in12k_ft_in1k`: primero se preentrena con pesos compartidos (shared weights, SW) sobre ImageNet-12K (un conjunto de aproximadamente 12.000 clases derivado de ImageNet-21K), lo que aporta una representación visual muy rica; después se realiza un ajuste fino sobre ImageNet-1K (1.000 clases) para la tarea de clasificación estándar. La model card original de `timm` indica que el conjunto de datos de entrenamiento registrado es `imagenet-1k` para la fase de ajuste.

La conversión a MXQv7 realizada por Mobilint soporta cuatro modos de ejecución en el acelerador ARIES-RB: `single`, `multi`, `global4` y `global8`. La evaluación de release check 1.5.1 (run `20261205T111608Z-6788452c`, toolchain `2ce0bc8a4676`) reporta una precisión top-1 de 0,85268 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,85 % respecto al modelo de referencia.

## Capacidades

- Clasificación de imágenes en 1.000 clases (ImageNet-1K).
- Extracción de características visuales de alta calidad gracias al preentrenamiento sobre ImageNet-12K.
- Inferencia optimizada para el acelerador Mobilint ARIES-RB mediante el formato MXQv7.
- Ejecución en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües, al ser un modelo exclusivamente de visión.
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imágenes.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware ARIES-RB: el modelo está empaquetado en MXQv7 específicamente para este acelerador, lo que permite desplegar inferencia de clasificación de imágenes con precisión top-1 de 0,85268 sin necesidad de recompilar el modelo.
- Sistemas de control de calidad industrial: clasificación automática de defectos o categorías de producto en líneas de fabricación, aprovechando la arquitectura CNN de bajo coste computacional y la inferencia determinista del formato MXQ.
- Filtrado y moderación de contenido visual: clasificación de imágenes en categorías predefinidas para pipelines de moderación, donde la precisión top-1 del 85,27 % sobre ImageNet-1K ofrece un rendimiento competitivo para tareas de clasificación genérica.
- Organización y etiquetado automático de bibliotecas de imágenes: clasificación de grandes volúmenes de imágenes en 1.000 categorías para sistemas de gestión de activos digitales o archivos fotográficos.
- Extracción de características para modelos downstream: uso del modelo como backbone congelado para tareas de detección, segmentación o recuperación de imágenes, aprovechando el preentrenamiento sobre ImageNet-12K.
- Investigación en eficiencia de despliegue: comparación de los modos `single`, `multi`, `global4` y `global8` para estudiar el compromiso entre latencia, throughput y precisión en el acelerador ARIES-RB.
- Validación de pipelines de conversión: uso del modelo como referencia para verificar que la conversión de checkpoints `timm` a MXQv7 mantiene la precisión (retención del 99,85 % documentada).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1K (val, 50.000 muestras) | Top-1 accuracy | 0,85268 | Release check 1.5.1, run `20261205T111608Z-6788452c` |
| ImageNet-1K (val) | Retención top-1 | 99,85 % | Respecto al checkpoint original de `timm` |

No se han publicado resultados de benchmarks adicionales (por ejemplo, top-5 accuracy, throughput o latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo MXQ ocupa 175.241.854 bytes (aproximadamente 167 MB), lo que sugiere un requisito de memoria moderado, pero no se especifica el consumo real en el acelerador.
- GPU recomendadas: el modelo está empaquetado para el acelerador Mobilint ARIES-RB; no se documenta compatibilidad con GPUs convencionales (A100, H100, RTX 4090) en la información disponible.
- Cabe en consumer GPU: no disponible; el formato MXQv7 es propietario de Mobilint y no se indica soporte para GPUs de consumo.
- Opciones de despliegue: ejecución mediante la librería `mobilint` y el acelerador ARIES-RB; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este modelo de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/regnety_120_sw_in12k_ft_in1k | no disponible | no aplica (visión) | Top-1 ImageNet: 0,85268 | Apache-2.0 | Hugging Face (formato MXQv7) |
| timm/regnety_120.sw_in12k_ft_in1k | no disponible | no aplica (visión) | Top-1 ImageNet: referencia (retención 99,85 %) | Apache-2.0 | Hugging Face (PyTorch) |
| Otras variantes RegNetY de `timm` (por ejemplo, regnety_080, regnety_160) | no disponible | no aplica (visión) | no disponible | Apache-2.0 | Hugging Face (PyTorch) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría (por ejemplo, EfficientNet, ConvNeXt o ResNet) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre ImageNet, hereda los sesgos de dicho conjunto (sesgo geográfico, de representación de clases y de etiquetado).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución o ambiguas.
- Limitaciones de contexto o idioma: no aplica (modelo de visión sin capacidades lingüísticas); la clasificación se limita a las 1.000 clases de ImageNet-1K.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; la model card indica que "la licencia upstream sigue siendo aplicable; la publicación no otorga derechos adicionales". No se registraron términos de dataset en el onboarding.
- Caveat para producción: el formato MXQv7 es propietario de Mobilint y está ligado al acelerador ARIES-RB; el despliegue en otras plataformas requeriría reconvertir el checkpoint original de `timm`. Los modos `single`, `multi`, `global4` y `global8` pueden ofrecer distintos compromisos de rendimiento que no se detallan en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnety_120_sw_in12k_ft_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/regnety_120.sw_in12k_ft_in1k/tree/c548a7f861003ba92ffda37d3d1ab56abce71eb2
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta de archivo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnety_120_sw_in12k_ft_in1k
