# k123uan/HeartTranscriptor-ONNX-8bit

## Resumen

HeartTranscriptor-ONNX-8bit es una conversion no oficial del modelo HeartMuLa/HeartTranscriptor-oss a formato ONNX con cuantizacion de 8 bits, publicada por el usuario k123uan. El modelo original es un sistema de reconocimiento automatico del habla (ASR) orientado al idioma japones, y esta variante mantiene esa misma tarea y ese mismo idioma como unico soportado.

La relevancia de esta ficha radica en su proposito de despliegue: al estar exportado a ONNX y comprimido a 8 bits, el modelo puede ejecutarse en el navegador mediante WebGPU, lo que permite transcripcion local sin servidor. El autor indica que su uso previsto es la identificacion de letras de canciones en japones en el navegador, con el requisito tecnico de que el dispositivo soporte la extension `shader-f16`.

No se ha realizado ningun reentrenamiento ni ajuste fino: se trata exclusivamente de una conversion de formato y una cuantizacion del checkpoint original. El repositorio ocupa 0,9 GB y se distribuye bajo licencia Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ONNX) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base HeartMuLa/HeartTranscriptor-oss. Lo unico documentado es que la variante aqui descrita es una conversion a ONNX con cuantizacion a 8 bits, sin reentrenamiento, y que el pipeline declarado es `automatic-speech-recognition` para el idioma japones.

Al tratarse de una conversion mecanica del checkpoint original, las caracteristicas de entrenamiento (numero de tokens, composicion del dataset, uso de tecnicas como RLHF o DPO) corresponden al modelo base y no estan documentadas en la informacion proporcionada. No se dispone de datos sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla en japones.
- Transcripcion de audio orientada, segun el autor, a la identificacion de letras de canciones en japones.
- Ejecucion en el navegador mediante WebGPU, siempre que el dispositivo soporte `shader-f16`.
- Inferencia local en formato ONNX cuantizado a 8 bits.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; el modelo declara unicamente el idioma japones.
- Capacidades especiales (vision, audio adicional, modo de razonamiento): no disponible.

## Casos de uso

- Transcripcion de letras de canciones en japones en el navegador: el caso de uso declarado por el autor. El modelo en ONNX 8 bits se integra en una aplicacion web que use WebGPU y `shader-f16` para transcribir audio de canciones localmente, sin enviar el audio a un servidor.
- Aplicaciones web de privacidad reforzada: al ejecutarse en el cliente, el audio no abandona el dispositivo del usuario, lo que resulta adecuado para transcripcion de contenido sensible o para cumplir requisitos de minimizacion de datos.
- Herramientas de aprendizaje de idiomas: transcripcion de audio japones en el navegador para generar texto sincronizado con la reproduccion, util en ejercicios de escucha o en la practica de comprension oral.
- Indexacion de archivos de audio personales: un usuario puede transcribir localmente su coleccion de audio en japones para hacerla buscable por texto, aprovechando la inferencia en cliente.
- Prototipado rapido de pipelines ASR en web: al ser un unico artefacto ONNX, se puede cargar directamente en entornos web (por ejemplo, con ONNX Runtime Web) sin levantar infraestructura de servidor.
- Procesamiento por lotes en el navegador: transcripcion diferida de varios clips cortos en una misma sesion, siempre que el dispositivo cumpla el requisito de `shader-f16` y disponga de recursos GPU suficientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,9 GB y los pesos estan cuantizados a 8 bits, por lo que el consumo de memoria del modelo sera del orden de cientos de megabytes, sin cifra oficial.
- GPU recomendadas: no disponibles; el requisito declarado es que el dispositivo soporte WebGPU con la extension `shader-f16`.
- Compatibilidad con GPU de consumo: no confirmada de forma explicita. Al depender de WebGPU y `shader-f16`, queda condicionada a que la GPU y el navegador del usuario soporten esas funciones.
- Opciones de despliegue: ONNX Runtime Web con WebGPU; otras opciones (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de descripciones de modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeartTranscriptor-ONNX-8bit | no disponible | no disponible | no disponible | Apache-2.0 | ONNX, WebGPU |
| HeartMuLa/HeartTranscriptor-oss (base) | no disponible | no disponible | no disponible | Apache-2.0 | no disponible en la informacion |
| Otros modelos ASR en japones | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversion no oficial y de uso personal segun el propio autor; no cuenta con validacion ni soporte del equipo del modelo base.
- No se ha reentrenado ni evaluado el modelo tras la cuantizacion a 8 bits, por lo que no hay datos sobre la perdida de precision respecto al original.
- Unico idioma soportado: japones. No se garantiza ningun rendimiento en otros idiomas.
- Requiere WebGPU y la extension `shader-f16` en el dispositivo y el navegador; en equipos sin soporte la inferencia no sera posible.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; en ASR, la cuantizacion puede introducir errores de transcripcion no cuantificados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser una conversion no oficial conviene verificar los terminos del modelo base antes de un despliegue en produccion.
- El autor restringe el proposito declarado a uso personal; para produccion se recomienda evaluar el modelo base sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/k123uan/HeartTranscriptor-ONNX-8bit
- Modelo base: https://huggingface.co/HeartMuLa/HeartTranscriptor-oss
