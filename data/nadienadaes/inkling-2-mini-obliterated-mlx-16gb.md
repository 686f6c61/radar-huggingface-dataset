# NadieNadaEs/Inkling-2-Mini-OBLITERATED-MLX-16GB

## Resumen

Inkling-2-Mini-OBLITERATED-MLX-16GB es una build en formato MLX del modelo multimodal Inkling-2-Mini en su variante "abliterated" (con el alineamiento de seguridad reducido), empaquetada para su ejecución en Apple Silicon. El modelo original lo desarrolla thinkingmachines, mientras que la versión abliterated procede de OBLITERATUS y la conversión MLX de referencia de orcarouter; este repositorio concreto lo publica el usuario NadieNadaEs. Resuelve el problema de ejecutar un modelo de visión-lenguaje de 26.388.641.280 parámetros en Macs con memoria unificada, mediante una cuantización de precisión mixta que comprime la build hasta unos 15,8 GB.

La arquitectura subyacente es un transformer multimodal con configuración `inkling2_loop`, que incluye torre de visión, procesador de imágenes y plantilla de chat. La build emplea precisión mixta: los expertos enrutados se cuantizan principalmente a 4 bits, mientras que los módulos más sensibles conservan mayor precisión o BF16. El resultado es una build de inferencia cuantizada, no un reentrenamiento ni una nueva ablación: los pesos abliterated provienen de aguas arriba.

Es relevante ahora porque permite desplegar localmente en hardware de consumo Apple un modelo multimodal con contexto largo, algo que en BF16 requeriría mucha más memoria unificada. No obstante, al tratarse de una variante con el alineamiento de seguridad sustancialmente reducido, su uso debe limitarse a investigación, evaluación, red-teaming y trabajo creativo, con salvaguardas adicionales antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) con configuracion `inkling2_loop`; incluye torre de vision |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona "long-context configuration" sin cifra) |
| Tipos de cuantizacion | Precisión mixta: expertos enrutados principalmente 4 bits, modulos sensibles en mayor precision o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors nativos MLX (sharded), con tokenizer, chat template, image processor config y generation defaults |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo vision-lenguaje. La configuración `inkling2_loop` sugiere un mecanismo de bucle o recurrencia interna en el cómputo de capas, aunque la model card no detalla su funcionamiento. La build incluye la torre de visión completa, el procesador de imágenes y la plantilla de chat con un parámetro `reasoning_effort` que admite valores como "low", lo que indica la existencia de un modo de razonamiento configurable.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La variante abliterated reduce el alineamiento de seguridad respecto al modelo original, pero la model card no especifica la metodología de ablación empleada. Esta build concreta no reentrena ni reablitera: únicamente empaqueta los pesos abliterated en BF16 de la línea correspondiente mediante la conversión MLX publicada por OrcaRouter, aplicando precisión mixta para reducir el tamaño a unos 15,8 GB.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con torre de visión integrada.
- Razonamiento configurable mediante el parámetro `reasoning_effort` en la plantilla de chat.
- Configuración de contexto largo (sin cifra concreta publicada).
- Inferencia local en Apple Silicon mediante MLX y MLX-VLM.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineamiento y red-teaming: la variante abliterated permite estudiar el comportamiento de un modelo con el rechazo reducido, comparándolo con el base para analizar qué comportamientos emergen al eliminar las capas de seguridad. Es el uso principal declarado por el autor.
- Análisis de imágenes en local: al incluir torre de visión, puede describir, clasificar o extraer información de imágenes sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado en Mac: desarrolladores que trabajan en Apple Silicon pueden iterar sobre un modelo multimodal de 26.000 millones de parámetros sin depender de GPU dedicadas, gracias a la build MLX de 16 GB.
- Evaluación comparativa de cuantizaciones: sirve para medir la degradación de calidad entre la versión BF16 y esta build de precisión mixta a 4 bits en tareas concretas del host.
- Generación creativa sin restricciones: para escritura, guiones o contenido experimental donde el autor recomienda su uso, siempre con revisión humana.
- Docencia y demostraciones: permite mostrar el funcionamiento interno de un modelo multimodal grande en un portátil o Mac de sobremesa con memoria unificada suficiente.
- Experimentación con contexto largo: útil para probar recuperación de información en documentos extensos, validando el comportamiento real en el hardware concreto antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 16 GB de memoria unificada para cargar la build completa; se recomienda margen adicional para el contexto y las imágenes.
- Hardware objetivo: Macs con Apple Silicon y memoria unificada suficiente (la model card indica "sufficient unified memory").
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el formato MLX está diseñado para Apple Silicon.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 16 GB o más, sujeto a validación en el host concreto.
- Opciones de despliegue: MLX y MLX-VLM (versión con soporte de Inkling-2-Mini, commit `d998a62` o posterior), con `mlx==0.32.4`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-OBLITERATED-MLX-16GB | 26.388.641.280 | no disponible | safetensors MLX (4 bits mixto) | Apache-2.0 | Build para Apple Silicon; alineamiento reducido |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Modelo original con alineamiento completo |
| OBLITERATUS/Inkling-2-Mini-OBLITERATED | no disponible | no disponible | GGUF | no disponible | Variante abliterated en GGUF |
| orcarouter/Inkling-2-Mini-abliterated-MLX | no disponible | no disponible | safetensors MLX | no disponible | Conversión MLX de referencia |

## Limitaciones y advertencias

- Alineamiento de seguridad sustancialmente reducido respecto al modelo base: es una variante abliterated y puede producir contenido que el modelo original rechazaría.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de fidelidad para esta build.
- Idiomas soportados no documentados; el comportamiento multilingüe debe validarse empíricamente.
- Longitud de contexto no especificada con cifra; la model card advierte que el comportamiento en contexto largo y con imágenes debe validarse para cada host y carga de trabajo.
- La cuantización de precisión mixta a 4 bits en los expertos enrutados puede degradar la calidad frente al BF16; no hay benchmarks publicados que lo cuantifiquen.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor exige cumplir además la política de uso aceptable del modelo base y la legislación aplicable; conviene revisar dicha política antes de desplegar.
- Requiere una versión específica de MLX-VLM (commit `d998a62` o posterior) y `mlx==0.32.4`; otras versiones pueden no cargar el modelo correctamente.
- El repositorio tiene pocas descargas (171) y cero likes, sin validación comunitaria amplia; la procedencia está documentada pero la build no ha sido auditada de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NadieNadaEs/Inkling-2-Mini-OBLITERATED-MLX-16GB
- Modelo original abliterated: https://huggingface.co/OBLITERATUS/Inkling-2-Mini-OBLITERATED
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversión MLX de referencia: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated-MLX
- Repositorio MLX-VLM: https://github.com/Blaizzy/mlx-vlm
