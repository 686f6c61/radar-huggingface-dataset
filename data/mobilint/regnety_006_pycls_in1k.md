# mobilint/regnety_006_pycls_in1k

## Resumen

`mobilint/regnety_006_pycls_in1k` es una compilación del checkpoint `timm/regnety_006.pycls_in1k` publicada por Mobilint en formato MXQv7 para su toolchain de compilación de modelos, orientada a la clasificación de imágenes en ImageNet-1k. No es un modelo entrenado por Mobilint: la arquitectura y los pesos proceden del repositorio `pytorch-image-models` (timm) de Hugging Face, y la publicación consiste en un artefacto compilado y verificado mediante su proceso de release check.

Se trata de una red convolucional de la familia RegNetY, una variante de RegNet con bloques que incorporan Squeeze-and-Excitation, pensada para clasificación de imágenes a 224x224 con un coste computacional reducido. El repositorio ocupa 26.460.046 bytes (aproximadamente 26,5 MB) y el artefacto principal está en formato MXQv7, no en safetensors ni GGUF, por lo que su uso está ligado al runtime de Mobilint y no a los ecosistemas habituales de inferencia de LLM.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de precisión (top-1 de 0,74924 sobre las 50.000 muestras de validación de ImageNet) y como ejemplo de empaquetado MXQ con modos de ejecución `single`, `multi`, `global4` y `global8` para hardware de aceleración. No es un modelo de lenguaje ni un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY (CNN con bloques Squeeze-and-Excitation), variante `regnety_006` |
| Parametros totales | no disponible (la model card no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye compilado en MXQv7 con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (no aplica; entrada de imagen) |
| Licencia | MIT según la model card del checkpoint; el código de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado, 26.460.046 bytes); SHA-256 `19dbec564a52d83cde1f00fe1d9f62c0a1ae139462f7a6086c3485db698fa118` |

## Arquitectura y entrenamiento

La arquitectura es RegNetY, una red neuronal convolucional de la familia RegNet en la que los bloques residuales incorporan módulos Squeeze-and-Excitation. La variante `006` corresponde a un modelo de baja capacidad dentro de la familia, adecuado para inferencia con recursos limitados. La entrada es una imagen y la salida es una distribución sobre las 1.000 clases de ImageNet-1k.

El entrenamiento no lo ha realizado Mobilint: el checkpoint original procede de timm (`regnety_006.pycls_in1k`), entrenado sobre ImageNet-1k según indica la model card. No se documentan en la información disponible el número de tokens, la composición del dataset más allá de ImageNet-1k, ni si hubo etapas de ajuste fino adicionales. La contribución de Mobilint es la compilación al formato MXQv7 y la verificación de precisión mediante su release check 1.5.1 (run `20261205T111608Z-53a29171`, toolchain `2ce0bc8a4676`), con un esquema de inferencia `all` y una retención de precisión top-1 del 99,527 % respecto al modelo de referencia.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales mediante el backbone convolucional, si el runtime lo permite.
- Inferencia compilada en MXQv7 con cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, audio ni capacidades multimodales.
- No soporta tool calling, function calling ni flujos de agentes.
- No tiene capacidades multilingües: la entrada es exclusivamente imagen.

## Casos de uso

- Clasificación de imágenes en el borde: el modelo, con unos 26,5 MB de artefacto compilado, cabe en dispositivos con memoria muy limitada y permite etiquetar imágenes localmente sin conexión.
- Filtrado previo en pipelines de datos: usar la salida top-1 como primer filtro para descartar o etiquetar imágenes antes de pasarlas a un modelo mayor, reduciendo el coste computacional.
- Verificación de la toolchain de Mobilint: el artefacto incluye métricas de release check y SHA-256, por lo que sirve como caso de prueba reproducible para validar compiladores y runtimes MXQ.
- Prototipado de sistemas de clasificación: punto de partida rápido para validar una tubería de preprocesado, inferencia y postprocesado antes de sustituir el modelo por uno de mayor capacidad.
- Monitorización de cámaras o sensores industriales: clasificación de escenas o estados visuales con un modelo pequeño y determinista, sin dependencias de servicios en la nube.
- Investigación comparativa de cuantización y compilación: comparar la precisión del MXQv7 frente al checkpoint original de timm (top-1 0,74924 frente al de referencia) para medir la pérdida introducida por la compilación.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Conjunto |
|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,74924 | 50.000 muestras de validación |
| ImageNet-1k | retención de top-1 | 99,527 % | respecto al modelo de referencia |

Los datos provienen del release check 1.5.1 de Mobilint (run `20261205T111608Z-53a29171`, toolchain `2ce0bc8a4676`), protocolo `imagenet/imagenet-top1@1`. No se han publicado en la información disponible resultados de otros benchmarks ni comparativas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el artefacto MXQv7 ocupa 26,5 MB, por lo que la huella en memoria es reducida, pero no se especifica el consumo exacto del runtime.
- GPU recomendadas: no disponible; el formato MXQv7 está orientado al runtime de Mobilint, no a GPUs de propósito general.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte para RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y los modos `single`, `multi`, `global4` y `global8`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/regnety_006_pycls_in1k | RegNetY | no disponible | 0,74924 | MIT (checkpoint) / Apache-2.0 (código timm) | MXQv7 |
| timm/regnety_006.pycls_in1k | RegNetY | no disponible | no disponible en la información | MIT (checkpoint) / Apache-2.0 (código timm) | safetensors / PyTorch |
| Otras variantes RegNetY de timm | RegNetY | no disponible | no disponible en la información | MIT / Apache-2.0 | safetensors / PyTorch |

La única diferencia documentada frente al checkpoint original de timm es el formato de distribución (MXQv7 compilado frente a pesos PyTorch) y la disponibilidad de métricas de release check. No se dispone de datos para comparar con otras familias de clasificadores (ResNet, EfficientNet, ViT) en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto ni responde a instrucciones.
- La precisión top-1 de 0,74924 es moderada y corresponde a un modelo de baja capacidad; no es adecuado para tareas que requieran granularidad fina fuera de las 1.000 clases de ImageNet.
- Sesgos conocidos: no se documentan, pero hereda los sesgos del dataset ImageNet-1k y de las clases que contiene.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea con alta confianza en imágenes fuera de distribución.
- Restricciones de licencia: la model card declara MIT para el checkpoint, mientras que el código de timm es Apache-2.0; la publicación de Mobilint no concede derechos adicionales según la propia model card. Conviene revisar ambas licencias antes de uso comercial.
- El formato MXQv7 limita el despliegue al runtime de Mobilint; no es portable a los ecosistemas estándar de inferencia sin reconversión.
- No se documentan términos de uso del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que puede afectar al uso comercial según la jurisdicción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/regnety_006_pycls_in1k
- Checkpoint original de timm: https://huggingface.co/timm/regnety_006.pycls_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnety_006_pycls_in1k
