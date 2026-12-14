# istitov/Qwen3.8-27B-llmfan46-v2-Heretic-NPU2

## Resumen

Qwen3.8-27B-llmfan46-v2-Heretic-NPU2 es una conversion no oficial del modelo Qwen3.8-27B (27.000 millones de parametros, arquitectura densa con cabeza de prediccion multi-token) realizada por el usuario istitov para ejecutarse exclusivamente en las NPU AMD XDNA 2 (Ryzen AI 300 en adelante) mediante el runtime FastFlowLM. El modelo parte de la version "Heretic" de llmfan46, que modifica los pesos mediante ablacion de rango arbitrario para reducir los rechazos del modelo original sin reentrenamiento, y anade una cabeza MTP (multi-token prediction) que actua como borrador en decodificacion especulativa.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en local sobre un portatil con Ryzen AI, sin GPU dedicada ni servicios en la nube, gracias a la cuantizacion Q4NX (18,1 GB de descarga) y a los kernels precompilados para la NPU. No es un GGUF: no carga en Transformers, llama.cpp ni Ollama, y requiere FastFlowLM 1.0.15 o superior en Linux. El contexto por defecto es de 4.096 tokens, con 8.192 probados y hasta 16.377 documentados por FastFlowLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza de prediccion multi-token (MTP) |
| Parametros totales | 27B (27.000 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens por defecto; 8.192 probados; hasta 16.377 documentados en FastFlowLM 1.0.13+ |
| Tipos de cuantizacion | Q4NX (formato propietario de FastFlowLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (no GGUF, no safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parametros con una cabeza MTP que predice varios tokens futuros simultaneamente, lo que permite decodificacion especulativa: la cabeza propone tokens candidatos y el modelo principal los verifica. En esta conversion la cabeza MTP se conserva y, desde FastFlowLM 1.0.14, los borradores se validan con muestreo especulativo estandar, de modo que la salida muestreada sigue la distribucion del modelo.

La modificacion "Heretic" (version 2.2.0.dev0) aplica ablacion de rango arbitrario sobre los pesos para suprimir rechazos, sin reentrenamiento. Segun las cifras de llmfan46, la divergencia KL respecto al modelo original es de 0,0037 (frente a 0,0244 de su build Ultra anterior), y los rechazos bajan a 9/100 frente a 100/100 del Qwen3.8 original. Esta conversion solo recuantiza y reempaqueta: no se entreno nada. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat Qwen3.8 propia de FastFlowLM.
- Entrada multimodal de texto e imagen (pipeline image-text-to-text).
- Modo de razonamiento: el registro de FastFlowLM lo marca como modelo con etiquetas think.
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Reduccion de rechazos en dominios sensibles (seguridad, medicina, derecho, ficcion), segun el autor del modelo base.
- Capacidades de codigo, matematicas y tool calling: no verificadas en esta ficha; se remite a las cards de llmfan46 y Qwen.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en portatil Ryzen AI: el modelo se ejecuta en la NPU XDNA 2 sin GPU ni nube, adecuado para entornos con requisitos de privacidad donde los datos no deben salir del equipo.
- Analisis de imagenes con texto asociado: al aceptar entrada image-text-to-text, sirve para describir capturas, extraer texto de imagenes o responder preguntas sobre documentos escaneados en local.
- Generacion de codigo asistida sin conexion: con 8.192 tokens de contexto y modo de razonamiento, puede usarse en editores locales para autocompletado y explicacion de fragmentos.
- Procesamiento de documentos legales o medicos: la supresion de rechazos reduce las negativas injustificadas en consultas que solo se parecen a peticiones sensibles, util en revision de contratos o resumenes clinicos.
- Escritura creativa y ficcion: el modelo puede abordar temas que los modelos con alineamiento estandar rechazan, util para guion y narrativa sin restricciones excesivas.
- Prototipado de pipelines multimodales en investigacion: permite probar flujos de vision-lenguaje sobre hardware de consumo antes de escalar a GPU.
- Educacion y tutoria tecnica: el modo de razonamiento y el contexto de 8.192 tokens permiten explicaciones paso a paso de problemas de matematicas o fisica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de inferencia: 2,4 a 3,7 tokens por segundo con la cabeza MTP borrando, medidos en un Ryzen AI 9 HX 370. La divergencia KL de 0,0037 y el recuento de rechazos de 9/100 son cifras del autor del modelo base, medidas antes de la conversion.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: Ryzen AI 300 o posterior; no funciona en GPU ni CPU.
- Descarga de 18,1 GB en formato Q4NX; el repositorio ocupa 35,2 GB.
- Runtime FastFlowLM 1.0.15 o superior, probado en Linux; Windows no probado.
- No cabe en GPU de consumo ni en GPU profesional: el formato Q4NX es exclusivo de la NPU.
- Despliegue mediante `flm run` o `flm serve` con `--family qwen3.8-mtp` y `--xclbin-folder Qwen3.8-27B-NPU2`; para versiones antiguas, la herramienta comunitaria `flm-add`.
- Throughput estimado: 2,4 a 3,7 tokens por segundo en Ryzen AI 9 HX 370; latencia no disponible.
- OpenFlowLM no probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-llmfan46-v2-Heretic-NPU2 | 27B denso | 4.096 por defecto, 8.192 probado | Q4NX (solo NPU XDNA 2) | Apache 2.0 | Hugging Face, 70 descargas |
| Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2 | 27B denso | No disponible | Q4NX (solo NPU XDNA 2) | Apache 2.0 | Hugging Face, misma coleccion |
| Qwen/Qwen3.8-27B (original) | 27B denso | No disponible | No disponible | No disponible | Hugging Face |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2 | 27B denso | No disponible | No disponible | No disponible | Hugging Face |

La diferencia clave frente a la build Ultra es la fidelidad al modelo original: v2 tiene divergencia KL de 0,0037 frente a 0,0244 de Ultra, con mas rechazos residuales. Los recuentos de rechazos de ambas builds usan lineas base distintas (100/100 y 91/100) y no son comparables directamente.

## Limitaciones y advertencias

- El modelo base fue modificado para rechazar menos; puede producir contenido danino, ofensivo o falso. El despliegue necesita su propia capa de seguridad y moderacion.
- Los rechazos se reducen, no se eliminan, y la cuantizacion puede alterar el recuento en cualquier direccion.
- Los efectos de la ablacion sobre capacidades generales son desconocidos.
- Exclusivo de NPU AMD XDNA 2 con FastFlowLM; no carga en Transformers, llama.cpp, Ollama ni vLLM.
- Contexto por defecto de 4.096 tokens, limitado para tareas de documentos largos.
- Solo probado en Linux; Windows no verificado, y OpenFlowLM no probado.
- FastFlowLM advierte de que no puede comprobar que los archivos coincidan con los kernels xclbin indicados.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Conversion no oficial, sin afiliacion con Qwen, llmfan46, AMD ni FastFlowLM.
- Rendimiento bajo (2,4-3,7 tokens/s) para uso interactivo exigente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/Qwen3.8-27B-llmfan46-v2-Heretic-NPU2
- Modelo base: https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Conversion Ultra de la misma serie: https://huggingface.co/istitov/Qwen3.8-27B-llmfan46-Ultra-Heretic-NPU2
- Coleccion de conversiones NPU2 Heretic: https://huggingface.co/collections/istitov/fastflowlm-npu2-heretic-conversions-6af22b7bf264c137a0b92875
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
