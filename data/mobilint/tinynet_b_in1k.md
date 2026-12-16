# mobilint/tinynet_b_in1k

## Resumen

tinynet_b_in1k es un modelo de clasificación de imágenes de la familia TinyNet, originalmente entrenado en ImageNet-1k y publicado en el repositorio timm de Hugging Face. La versión analizada aquí es una conversión y empaquetado realizado por Mobilint en formato MXQv7 (dentro del directorio `aries-rb/`), orientado a su toolchain de compilación e inferencia sobre aceleradores Aries-RB. El checkpoint pesa unos 5,9 MB (5.925.326 bytes), lo que indica un modelo muy compacto pensado para despliegue en dispositivos de borde.

El modelo resuelve la tarea de clasificación de imágenes en 1.000 clases de ImageNet con una precisión top-1 de 0,7384 sobre las 50.000 muestras de validación, según la release check 1.5.1 de Mobilint. Su relevancia radica en que permite ejecutar clasificación de imágenes con un coste de memoria mínimo en hardware específico de Mobilint, manteniendo un 98,48 % de retención de precisión respecto al checkpoint original de timm.

La licencia declarada es Apache-2.0, tanto para el código de timm como para la model card del checkpoint, lo que facilita su uso comercial siempre que se respeten las condiciones de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyNet (CNN de la familia timm); detalles concretos de capas no disponibles |
| Parametros totales | no disponible (el artefacto MXQ ocupa 5.925.326 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; empaquetado en formato MXQv7 con modos `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (directorio `aries-rb/`); origen en timm/ONNX |

## Arquitectura y entrenamiento

TinyNet es una arquitectura convolucional de la colección de modelos de `pytorch-image-models` (timm). El checkpoint original fue entrenado sobre ImageNet-1k, el conjunto estándar de 1.000 clases con aproximadamente 1,28 millones de imágenes de entrenamiento. No se dispone en la información proporcionada de detalles sobre el número exacto de parámetros, la profundidad de la red, el uso de técnicas como destilación, aumento de datos o regularización, ni sobre si hubo fases de ajuste fino posteriores.

La versión publicada por Mobilint no es el checkpoint original en PyTorch, sino una compilación a MXQv7 generada por su toolchain (hash `2ce0bc8a4676`, release 1.5.1). El proceso de compilación admite cuatro esquemas de inferencia (`single`, `multi`, `global4`, `global8`) y la evaluación reportada corresponde al esquema `all`. La retención de precisión top-1 respecto al modelo de referencia es del 98,48 %, lo que sugiere una pérdida mínima por la conversión.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Soporte de varios modos de ejecución (`single`, `multi`, `global4`, `global8`) para adaptar el rendimiento al hardware disponible.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües, al ser un modelo exclusivamente de visión.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: con un artefacto de menos de 6 MB, el modelo puede ejecutarse en hardware embebido con recursos muy limitados para etiquetar imágenes localmente sin conexión.
- Filtrado y moderación de contenido visual: puede utilizarse como primera etapa para descartar o priorizar imágenes según su clase antes de pasar a modelos más costosos.
- Organización automática de galerías y archivos fotográficos: etiquetado de imágenes por categoría para indexación y búsqueda.
- Control de calidad en líneas de producción: clasificación de piezas o productos en imágenes industriales cuando las clases coincidan con las de ImageNet.
- Prototipado rápido en investigación: línea base ligera para experimentos de visión por computador antes de escalar a modelos mayores.
- Evaluación de toolchains de compilación: el modelo sirve como referencia para validar la fidelidad de la conversión a MXQv7 y medir la retención de precisión en el acelerador Aries-RB.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,7384 |
| Retencion respecto al modelo original | Top-1 accuracy | 98,48 % |

Los datos provienen de la release check 1.5.1 de Mobilint (run `20261205T111608Z-e5037e96`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto MXQv7 ocupa 5.925.326 bytes (aproximadamente 5,9 MB), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: el modelo está empaquetado para el acelerador Aries-RB de Mobilint; no se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; el formato MXQv7 está orientado a hardware específico y no se documenta ejecución en GPU convencional.
- Opciones de despliegue: toolchain de Mobilint con modos `single`, `multi`, `global4` y `global8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de clasificación de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento o licencia de alternativas de la misma familia TinyNet o de clasificadores ligeros equivalentes). No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse en ImageNet-1k, es esperable que herede los sesgos de etiquetado y representación de dicho conjunto.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de clasificación errónea en imágenes fuera de la distribución de ImageNet o con clases no representadas.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache-2.0, con atribución al código de timm y a la model card del checkpoint. La publicación de Mobilint no concede derechos adicionales.
- Caveats para producción: el formato MXQv7 y los modos de ejecución están ligados al toolchain y al acelerador Aries-RB de Mobilint; la portabilidad a otros entornos no está documentada. La precisión top-1 de 0,7384 es modesta frente a modelos de visión más grandes, por lo que conviene validar el rendimiento en el dominio concreto de aplicación. No se registraron términos del dataset de entrenamiento (imagenet-1k) en el onboarding, lo que puede afectar al uso comercial según el caso.
