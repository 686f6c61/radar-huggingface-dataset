# mobilint/resnet101d_ra2_in1k

## Resumen

`mobilint/resnet101d_ra2_in1k` es una conversión y empaquetado del conocido modelo de clasificación de imágenes ResNet-101D con preentrenamiento "RandAugment + ReLU + antialiasing" (RA2) sobre ImageNet-1k, originalmente publicado por el proyecto `timm` de Hugging Face. Mobilint lo redistribuye en su formato propietario MXQv7 (orientado a sus aceleradores Aries-RB) junto con metadatos de verificación de release, hashes SHA-256 y resultados de evaluación reproducibles.

No es un modelo de lenguaje ni un transformer generativo: es una red neuronal convolucional (CNN) de tipo ResNet con bloques residuales profundos, pensada exclusivamente para clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia radica en que ofrece un artefacto listo para despliegue en hardware de Mobilint con precisión verificada (top-1 de 0,82912 sobre las 50.000 imágenes de validación de ImageNet) y licencia Apache-2.0, lo que facilita su uso comercial.

El modelo se publica sin pesos en safetensors ni GGUF en este repositorio: el artefacto principal es un fichero MXQ de aproximadamente 46,87 MB (46.871.144 bytes), lo que refleja una cuantización agresiva respecto al checkpoint original de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-101D (CNN con bloques residuales, variante "deep" con 3 convoluciones por bloque) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no secuencial) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos soportados: single, multi, global4, global8 |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (fichero de 46.871.144 bytes, SHA-256 28410ed60490c09d4b210715e2b3c9e120d589f1b06bf017a845eccd14a961fc) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ResNet-101D, una CNN residual de 101 capas en la que cada bloque residual emplea tres convoluciones en lugar de dos (variante "D" de ResNet), lo que aumenta la profundidad efectiva sin disparar el número de parámetros. El sufijo `ra2` indica el esquema de entrenamiento de `timm`: RandAugment como política de aumento de datos, activación ReLU y convoluciones con antialiasing (blur pooling) para mejorar la robustez frente a cambios de escala.

El preentrenamiento se realizó sobre ImageNet-1k (1.000 clases). La model card no detalla el número de épocas, el tamaño de batch, la composición exacta del dataset ni si hubo fases adicionales de ajuste fino. El artefacto redistribuido por Mobilint es una compilación a MXQv7 generada con su toolchain (hash `2ce0bc8a4676`) y verificada en el release check 1.5.1 (run `20261205T111608Z-86907282`). La retención de precisión tras la compilación se reporta como 99,8675 % respecto al modelo de referencia.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales de alto nivel (representaciones de penúltima capa utilizables para transferencia).
- Inferencia optimizada para los aceleradores Aries-RB de Mobilint mediante el formato MXQv7.
- Ejecución en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelismo o agregación en el hardware objetivo.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni visión generativa.

## Casos de uso

- Clasificación automática de imágenes en pipelines de producción: el modelo asigna una de las 1.000 clases de ImageNet a cada imagen con una precisión top-1 verificada de 0,82912, adecuada para tareas de etiquetado genérico.
- Filtrado y moderación de contenido visual: como primera etapa de un pipeline, permite descartar o enrutar imágenes según categorías amplias (animales, vehículos, objetos, escenas) antes de modelos más costosos.
- Indexación y búsqueda de catálogos de imágenes: las características extraídas de la penúltima capa sirven para construir índices vectoriales y habilitar búsqueda por similitud visual.
- Etiquetado previo en flujos de anotación: genera etiquetas candidatas que los anotadores humanos revisan, reduciendo el coste de curación de datasets.
- Despliegue en edge con aceleradores Aries-RB: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` permiten ejecutar la inferencia en hardware de Mobilint con un fichero de menos de 47 MB.
- Benchmarking y validación de toolchains: al incluir hashes, run_id y protocolo de evaluación, sirve como referencia reproducible para comprobar que una compilación a MXQv7 no degrada la precisión del checkpoint original de timm.
- Prototipado de sistemas de visión en investigación: punto de partida robusto (RandAugment + antialiasing) para transferencia a dominios específicos con ajuste fino.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,82912 | 50.000 muestras de validacion | Release check 1.5.1, run 20261205T111608Z-86907282 |
| ImageNet-1k | Retencion top-1 tras compilacion | 99,8675 % | — | Respecto al modelo de referencia |

No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas oficiales con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero MXQv7 ocupa 46,87 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer (incluso integradas) si se ejecuta en un runtime compatible.
- GPU recomendadas: el artefacto está orientado a aceleradores Aries-RB de Mobilint. Para ejecución en GPU convencional sería necesario convertir desde el checkpoint original de timm (`timm/resnet101d.ra2_in1k`), no incluido en este repositorio.
- Cabe en GPU consumer: sí, por tamaño (menos de 50 MB en MXQv7); el checkpoint original en fp32 de timm ronda los 170 MB, también trivial para cualquier GPU moderna.
- Opciones de despliegue: runtime de Mobilint para MXQv7 con los modos `single`, `multi`, `global4` y `global8`; para el checkpoint original de timm, PyTorch, ONNX Runtime o TensorRT tras conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/resnet101d_ra2_in1k | no disponible | no aplica | 0,82912 (verificado) | Apache-2.0 | MXQv7 |
| timm/resnet101d.ra2_in1k | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | safetensors / PyTorch |
| Otras CNN de la familia ResNet (p. ej. ResNet-101 clasico) | no disponible | no aplica | no disponible | variable | variable |

La comparativa se limita al modelo upstream de timm, del que este artefacto es una recompilación; no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está en formato MXQv7, propietario de Mobilint: no es directamente cargable con PyTorch, ONNX Runtime, llama.cpp ni vLLM. Requiere el runtime de Mobilint o una conversión desde el checkpoint original de timm.
- Solo clasifica las 1.000 clases de ImageNet-1k; no es un modelo abierto de vocabulario ni un detector de objetos.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clases, sesgos geográficos y culturales en las anotaciones).
- Riesgo de error en clases visualmente próximas y en dominios alejados de ImageNet (imágenes médicas, satelitales, industriales) sin ajuste fino.
- La licencia Apache-2.0 cubre el código de timm y, según la model card, el checkpoint declara también Apache-2.0; no se registraron términos específicos del dataset ImageNet-1k en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet para usos comerciales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un artefacto recién publicado, sin validación comunitaria.
- No se proporcionan métricas de latencia, throughput ni consumo energético en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet101d_ra2_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/resnet101d.ra2_in1k
- Repositorio timm (pytorch-image-models): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet101d_ra2_in1k
