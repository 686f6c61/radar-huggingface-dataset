# ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B

## Resumen

DeepSeek-R1-Distill-Qwen-32B es un modelo de lenguaje de 32.763.876.352 de parametros desarrollado por DeepSeek AI, obtenido por destilacion de razonamiento desde DeepSeek-R1 sobre la base del modelo Qwen2. Esta ficha describe la republicacion realizada por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD), que copia los pesos del repositorio oficial `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B` en la revision `711ad2ea6aa40cfca18895e8aca02ab92df1a746` sin entrenar, ajustar ni evaluar nada por su parte.

El modelo emplea arquitectura transformer densa de la familia Qwen2 con 32.763.876.352 parametros de pesos, pesos en safetensors en un repositorio de 69,6 GB y pipeline de generacion de texto. Su relevancia radica en que reproduce, dentro de la familia Qwen2-32B, las capacidades de razonamiento paso a paso de DeepSeek-R1 mediante destilacion, lo que permite ejecutar razonamiento de tipo cadena de pensamiento en un modelo de 32B.

La republicacion tiene una advertencia tecnica critica: el archivo `model-00008-of-00008.safetensors` sirve bytes incorrectos con una cabecera valida, por lo que el modelo carga sin errores pero produce resultados erroneos de forma silenciosa. El autor proporciona un reemplazo troceado en `sharded/` cuyos bytes han sido verificados por sha256, aunque la carga completa no se ha probado en ese host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa de la familia Qwen2 (`qwen2` en transformers) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | `proprietary-exclusive-movies-ltd` en los metadatos del repositorio; la model card declara `mit` como licencia del modelo fuente |
| Formato de pesos | safetensors (8 shards; el shard 8 se ofrece tambien troceado en 4 objetos dentro de `sharded/` con indice JSON) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2, con 32.763.876.352 parametros de pesos completos segun los metadatos del Hub, orientado a generacion de texto y conversacional. No es un modelo MoE: no hay parametros activos diferenciados. Los pesos se distribuyen en 8 shards safetensors de aproximadamente 4 GB cada uno, con un total de repositorio de 69,6 GB.

Los detalles de entrenamiento no estan disponibles en la informacion proporcionada para esta republicacion. La model card indica que el modelo original es un distill de DeepSeek-R1 sobre Qwen2-32B y que el proceso de entrenamiento, evaluacion y las afirmaciones de benchmarks pertenecen a los autores originales de DeepSeek AI, no a la organizacion que republica. No se dispone del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato transformers.
- Razonamiento de tipo cadena de pensamiento, propio de la familia DeepSeek-R1 (la model card menciona etiquetas think en el modelo fuente).
- Razonamiento matematico y resolucion de problemas, heredado del proceso de destilacion de DeepSeek-R1.
- Generacion de codigo, al estar basado en Qwen2-32B.
- Compatibilidad con endpoints de text-generation-inference y `endpoints_compatible`, segun los tags del Hub.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados en el repositorio).
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de varios pasos generando cadenas de pensamiento antes de la respuesta final, gracias a la destilacion de DeepSeek-R1 sobre la base Qwen2.
- Generacion de codigo y depuracion: puede explicar errores y proponer correcciones paso a paso, aprovechando su tamano de 32B para mantener coherencia en tareas de programacion de longitud media.
- Analisis tecnico de documentos largos (dentro del contexto disponible): util para resumir y razonar sobre informes, siempre que el contexto se ajuste a la ventana real del modelo, no documentada en esta ficha.
- Prototipado de asistentes conversacionales: el tag `conversational` y la compatibilidad con text-generation-inference permiten desplegarlo detras de una API de chat para pruebas internas.
- Evaluacion de modelos de razonamiento en investigacion: adecuado como referencia de 32B para comparar tecnicas de destilacion de cadenas de pensamiento.
- Generacion de explicaciones didacticas: ideal para producir soluciones razonadas en entornos educativos, mostrando el proceso de resolucion, no solo el resultado.
- Uso industrial: solo si se cumple la licencia aplicable y se resuelve el problema de integridad del shard 8 descrito en esta ficha.

## Benchmarks y rendimiento

En la informacion disponible no se han publicado resultados de benchmarks especificos de esta republicacion. La model card de la fuente original incluye afirmaciones de benchmarks de los autores de DeepSeek AI, pero no se han reproducido ni verificado en este repositorio y no se dispone de los valores numericos en la informacion proporcionada, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 65 GB de RAM total para cargar el modelo completo en fp16/bf16, segun la propia model card de la republicacion ("loading the full 32B model needs about 65 GB of RAM").
- GPU recomendadas: A100 80 GB, H100 80 GB o multi-GPU con al menos 65-70 GB agregados para fp16/bf16.
- En GPU de consumo: no cabe en una sola RTX 4090 (24 GB) en fp16; seria necesario cuantizar (no se distribuyen archivos GGUF en el repositorio) o usar offload a CPU/RAM.
- Opciones de despliegue: `transformers` (biblioteca declarada), text-generation-inference, endpoints compatibles con el Hub; vLLM, llama.cpp u Ollama no estan verificados en esta informacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B (republicacion) | 32.763.876.352 | no disponible | no disponible | `proprietary-exclusive-movies-ltd` en metadatos; la fuente declara `mit` | Hugging Face, con defecto documentado en el shard 8 |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B (fuente) | 32.763.876.352 | no disponible | afirmaciones de los autores originales | `mit` | Hugging Face, revision `711ad2ea...` |
| Otras variantes Qwen2-32B | ~32B | no disponible | no disponible | segun modelo | no disponible en la informacion proporcionada |

La unica comparacion con datos solidos es frente al repositorio fuente: los pesos son byte-identicos excepto por el shard 8 servido incorrectamente en esta republicacion, que se sustituye por el contenido de `sharded/` verificado por sha256. Recomendacion practica: usar directamente el repositorio oficial de DeepSeek AI, que evita el defecto.

## Limitaciones y advertencias

- Defecto critico de integridad: `model-00008-of-00008.safetensors` (4.073.821.536 bytes) sirve bytes distintos a los del LFS id declarado; 28.879.938 bytes difieren entre las posiciones 48.000.000 y 111.999.999. El modelo carga sin error pero produce salidas incorrectas sin aviso. No usar ese archivo; usar `sharded/` o el repositorio fuente.
- La reparacion in situ no es posible: el puntero LFS del Hub ya registra el id correcto, por lo que subir los bytes correctos se rechaza como commit vacio. Los cuatro objetos de `sharded/` son objetos nuevos y verificados por sha256, pero la carga completa no se ha probado en ese host (1 GB de RAM).
- Los otros siete shards no estan afectados por el defecto, segun la model card.
- Riesgo de alucinacion: no hay datos especificos de evaluacion de alucinacion para esta republicacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: no declarados en el repositorio; no se puede garantizar soporte de idiomas concretos.
- Licencia: los metadatos del repositorio declaran `proprietary-exclusive-movies-ltd`, mientras que la model card declara `mit` para el modelo fuente. Esta discrepancia debe resolverse antes de cualquier uso comercial o distribucion.
- La republicacion no ha entrenado, ajustado ni evaluado el modelo; todas las afirmaciones de calidad corresponden a DeepSeek AI.
- No se distribuyen cuantizaciones oficiales (GGUF, AWQ, GPTQ) en este repositorio, lo que dificulta el despliegue en GPU de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B
- Modelo fuente: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B (revision `711ad2ea6aa40cfca18895e8aca02ab92df1a746`)
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Web oficial: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Repositorio de DeepSeek-V2 (logo y enlaces de proyecto): https://github.com/deepseek-ai/DeepSeek-V2
- Discord de DeepSeek AI: https://discord.gg/Tc7c45Zzu5
