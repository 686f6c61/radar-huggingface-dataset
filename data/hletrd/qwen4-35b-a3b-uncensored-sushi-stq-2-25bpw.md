# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw

## Resumen

`hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw` es una cuantizacion de 2,25 bits por peso (metodo STQ, "Sushi") del modelo base `Qwen/Qwen4-35B-A3B`, un modelo de mezcla de expertos (MoE) de la familia Qwen4. La ficha la publica el usuario `hletrd` en Hugging Face, con acceso restringido (gated) y licencia Apache 2.0. El nombre indica que el modelo base ha sido modificado con tecnicas de "abliteration" o "uncensored", es decir, se ha reducido la tendencia al rechazo en las respuestas.

El interes de esta variante es la combinacion de un MoE de 35.000 millones de parametros totales con una cuantizacion extremadamente agresiva (2,25 bpw) orientada a Apple Silicon (`apple-silicon`), lo que permite ejecutar modelos de esa escala en hardware de consumo con memoria unificada limitada. El pipeline declarado es `image-text-to-text`, por lo que el modelo base incluye capacidades multimodales de vision.

La informacion disponible en la ficha de Hugging Face es escasa: no se publican idiomas soportados, datos de arquitectura detallados, contextos ni resultados de benchmarks. Esta ficha refleja exclusivamente los datos disponibles y marca como "no disponible" todo lo que no figure en ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`qwen4_moe`), tipo transformer de mezcla de expertos |
| Parametros totales | ~35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B, sin confirmar en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | STQ ("Sushi") a 2,25 bpw; etiqueta `8-bit` en metadatos |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B`, un MoE de aproximadamente 35.000 millones de parametros totales con un subconjunto activo reducido por token (el sufijo A3B apunta a ~3B activos, dato no verificado en la informacion disponible). La etiqueta `qwen4_moe` confirma una arquitectura de mezcla de expertos, y el pipeline `image-text-to-text` indica que el modelo base integra un componente de vision que permite entrada de imagenes junto con texto.

Esta variante concreta no ha sido entrenada desde cero: es una cuantizacion post-entrenamiento en formato STQ (Sushi) de 2,25 bits por peso, aplicada sobre un modelo base que, segun los tags (`uncensored`, `abliterated`), parece haber pasado por tecnicas de abliteracion para eliminar direcciones de rechazo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. La cuantizacion STQ a 2,25 bpw es un metodo de baja precision que comprime los pesos de forma agresiva, lo que explica que el repositorio ocupe 54,0 GB a pesar de la reduccion de precision.

## Capacidades

- Generacion de texto conversacional y multimodal: el pipeline `image-text-to-text` indica soporte de entrada de imagen junto con texto.
- Razonamiento y resolucion de tareas multi-paso, segun la categoria de modelos MoE de la familia Qwen4 (no verificado con benchmarks en la informacion disponible).
- Generacion de codigo y matematicas: no disponible (no consta en la ficha).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Comportamiento "uncensored": el tag `abliterated` indica que se ha reducido el rechazo a solicitudes, sin garantia de calidad ni de seguridad.
- Capacidad especial: cuantizacion STQ de 2,25 bpw orientada a Apple Silicon (`apple-silicon`).

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: la cuantizacion a 2,25 bpw y las etiquetas `apple-silicon`/`sushi` indican que la version esta pensada para equipos Mac con memoria unificada, donde un MoE de 35B en formato comprimido puede caber en RAM unificada sin GPU dedicada.
- Prototipado de aplicaciones de vision-lenguaje: al ser `image-text-to-text`, puede usarse en pruebas de generacion de descripciones, preguntas sobre imagenes o extraccion de informacion visual en entornos de desarrollo con recursos limitados.
- Investigacion sobre cuantizacion extrema: util para evaluar la degradacion de calidad de un MoE al comprimir a 2,25 bpw frente a versiones de 4-8 bits, comparando perplejidad o calidad de respuestas.
- Asistentes conversacionales con menor tendencia al rechazo: el objetivo de la abliteracion es obtener respuestas mas directas en dominios donde el modelo base tiende a rechazar; util en investigacion sobre seguridad y alineacion.
- Despliegue en entornos de privacidad: al ejecutarse localmente en Apple Silicon, el modelo no envia datos a la nube, lo que es adecuado para pruebas con datos sensibles que no pueden salir del dispositivo.
- Experimentos de agentes con modelos MoE comprimidos: para validar si el modelo mantiene la coherencia en tareas multi-paso pese a la cuantizacion agresiva (requiere validacion propia, no hay benchmarks publicados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 54,0 GB en safetensors a 2,25 bpw; como referencia, la cuantizacion de 2,25 bits por peso implica que la memoria necesaria para cargar los pesos ronda la decena de GB (estimacion orientativa, no verificada; no se dispone de tabla oficial de VRAM).
- GPU recomendadas: no disponible en la informacion.
- Cabe en GPU de consumo: no confirmado; las etiquetas `apple-silicon` y `sushi` apuntan a memoria unificada de Apple Silicon como destino principal, no a GPU de consumo dedicada.
- Opciones de despliegue: no se listan backends concretos (vLLM, llama.cpp, Ollama, TGI). Dado el formato safetensors y la cuantizacion STQ, se requiere un runtime que soporte STQ; no consta cual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables ni datos de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw` | ~35B totales (segun nombre, sin verificar) | No disponible | Apache 2.0 | Gated en Hugging Face, 293 descargas, 0 likes |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion a 2,25 bpw es extremadamente agresiva y puede degradar de forma notable la coherencia, el razonamiento y la fidelidad de las respuestas; no hay benchmarks que cuantifiquen esa perdida.
- El modelo esta modificado con tecnicas de "uncensored"/"abliterated", lo que puede eliminar salvaguardas de seguridad y aumentar el riesgo de contenido nocivo; quien lo use en produccion debe asumir esta responsabilidad.
- Riesgo de alucinacion: no medido en la informacion disponible; la baja precision incrementa este riesgo en razonamiento y hechos.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (`Qwen/Qwen4-35B-A3B`) puede tener condiciones propias que no constan en esta ficha.
- La ficha es de acceso restringido (gated): hay que aceptar condiciones en Hugging Face para descargarla.
- Los parametros totales indicados provienen del nombre del modelo y del recuento de parametros sin verificar; no deben usarse para inferir tamano de pesos ni VRAM.
- No hay datos de entrenamiento, idiomas ni benchmarks; esta variante no esta validada para entornos de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en los metadatos de la ficha)
