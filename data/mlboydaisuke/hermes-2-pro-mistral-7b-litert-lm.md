# mlboydaisuke/Hermes-2-Pro-Mistral-7B-LiteRT-LM

## Resumen

Hermes-2-Pro-Mistral-7B-LiteRT-LM es una conversión cuantizada en formato `.litertlm` del modelo NousResearch/Hermes-2-Pro-Mistral-7B, publicada por mlboydaisuke dentro de la librería LiteRT-LM. El objetivo es ejecutar un modelo de 7.000 millones de parámetros directamente en dispositivos Android (móviles), utilizando el backend de CPU o GPU de LiteRT-LM en lugar de un stack de inferencia tradicional.

El archivo resultante ocupa 4.147.897.014 bytes (unos 4,1 GB) y corresponde a una receta de cuantización `int4` generada con la herramienta `hf-to-litertlm` a partir de la revisión `24dbda51d986` del modelo base. El único dispositivo móvil probado por el autor es un Galaxy S26 con backend CPU y LiteRT-LM v0.19.0; en ese entorno se midieron 16,67 tokens/s en prefill y 5,57 tokens/s en decode.

Su relevancia actual es práctica: demuestra que un modelo de chat de 7B puede empaquetarse en un único fichero portable y ejecutarse en un teléfono mediante adb, sin servidor. No obstante, la conversión es un artefacto de perfil bajo (100 descargas, 0 likes) y el propio autor advierte de que el rendimiento está aún en ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de NousResearch/Hermes-2-Pro-Mistral-7B) |
| Parametros totales | 7B (según el modelo base, Mistral-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en esta ficha (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | int4 (receta `int4` de hf-to-litertlm) |
| Idiomas soportados | no disponible (tags de idioma no declarados) |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM, fichero único de 4,15 GB) |

## Arquitectura y entrenamiento

Esta publicación no contiene un modelo entrenado desde cero, sino una conversión de formato y cuantización del modelo NousResearch/Hermes-2-Pro-Mistral-7B, que es un transformer decoder-only de 7B parámetros. La conversión se realizó con `hf-to-litertlm` en la receta `int4` a partir de la revisión `24dbda51d986` del repositorio base, y los pesos se empaquetan junto al grafo de ejecución en un único `.litertlm`.

No se detallan en esta model card los datos de entrenamiento del modelo original (tokens, composición, RLHF/DPO), ni innovaciones técnicas propias más allá de la propia conversión. Sí se documenta un cambio funcional: el 29 de diciembre de 2026 se sustituyó el fichero por uno corregido en el que solo se ha modificado el tokenizador, añadiendo un paso al decoder que convierte el token `<0x0A>` en un salto de línea antes de unir el resto de tokens de byte. Los pesos y el grafo son idénticos al fichero anterior (SHA-256 `83126b04…`). El fichero actual tiene SHA-256 `42130606c72384c83b55fdec2b45fe1d1d05ba3fa0e94548d2d26c472046d29d`.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas cortas, validada con 8/8 preguntas de respuesta conocida en Linux CPU y en Galaxy S26 CPU.
- Razonamiento aritmético básico, como confirma la prueba «17 + 25» respondida correctamente.
- Inferencia en dispositivo con backend CPU y, de forma incipiente, GPU: con `--backend=gpu` el fichero cargó y respondió correctamente una de las 8 preguntas de comprobación.
- Capacidades heredadas del modelo base Hermes-2-Pro-Mistral-7B, como tool calling y conversación multi-turno, según la documentación de NousResearch; no verificadas en esta conversión.
- Capacidades multilingües: no disponibles en la información proporcionada (los tags de idioma del repositorio están vacíos).

## Casos de uso

- Asistentes conversacionales 100 % locales en Android: el `.litertlm` se copia con `adb push` y se ejecuta con `litert_lm_main`, sin conexión a servidor, útil para escenarios de privacidad en el móvil.
- Pruebas de aritmética y preguntas cortas de respuesta cerrada en dispositivos: el autor valida 8 preguntas con respuesta conocida; el modelo responde correctamente a «17 + 25».
- Prototipado de apps de IA en teléfono: permite a desarrolladores integrar un 7B int4 en un proyecto Android usando LiteRT-LM v0.19.0 como runtime, sin desplegar un endpoint en la nube.
- Evaluación de viabilidad de IA en el dispositivo: serviría como banco de pruebas para medir prefill y decode en hardware real; en Galaxy S26 CPU se obtuvieron 16,67 tok/s de prefill (175 tokens) y 5,57 tok/s de decode (727 tokens).
- Generación de listas y párrafos cortos con formato controlado, que es el área en la que se corrigió el tokenizador para gestionar emojis tras una línea en blanco (0 de 5 respuestas con error frente a 3 de 5 en el fichero anterior).
- Demostración de portabilidad de modelos cuantizados: el fichero tiene 4.147.897.014 bytes y SHA-256 verificable, lo que permite reproducir el artefacto con `hf-to-litertlm` desde la revisión `24dbda51d986` del modelo base y comprobar integridad en auditorías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento publicados son las comprobaciones funcionales y de velocidad del autor:

| Prueba | Resultado |
|---|---|
| 8 preguntas cortas de respuesta conocida, Linux CPU, inmediatamente tras la conversión | 8/8 correctas (6 necesarias) |
| Las mismas 8 preguntas, Galaxy S26 CPU | 8/8 correctas (6 necesarias) |
| Velocidad de Galaxy S26 CPU | prefill 16,67 tok/s (175 tokens), decode 5,57 tok/s (727 tokens) |
| 5 peticiones con emoji tras línea en blanco, Linux CPU, LiteRT-LM 0.21.0, primeros 400 caracteres | fichero anterior: 3 de 5 con error; fichero nuevo: ninguna |

Conviene notar que estas cifras corresponden al fichero anterior (mismos pesos y grafo) y que el fichero nuevo no se ha probado en teléfono: solo se ejecutó una pregunta en Linux CPU con LiteRT-LM 0.19.0.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero int4 pesa 4,15 GB, por lo que se necesita espacio libre en el dispositivo de al menos ese tamaño más el overhead del runtime.
- GPU recomendadas: no disponibles para este formato; el backend `--backend=gpu` solo ha respondido correctamente 1 de las 8 preguntas de comprobación según el autor.
- Dispositivo de referencia: Galaxy S26 (CPU), único teléfono probado, con LiteRT-LM v0.19.0.
- Compatibilidad con consumer GPU: no disponible; el runtime documentado es LiteRT-LM para arm64 Android y Linux CPU.
- Opciones de despliegue: LiteRT-LM (`litert_lm_main` con `--backend=cpu` o `--backend=gpu`, y `litert-lm run --from-huggingface-repo`). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI para el formato `.litertlm`.
- Latencia y throughput: prefill 16,67 tok/s (175 tokens) y decode 5,57 tok/s (727 tokens) en Galaxy S26 CPU; «speed still being tuned» según el autor.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye resultados de benchmarks ni comparaciones frente a otros modelos cuantizados para LiteRT-LM u otros runtimes (por ejemplo, GGUF o AWQ). Como alternativas de la misma familia en otras distribuciones, cabe mencionar el propio NousResearch/Hermes-2-Pro-Mistral-7B (pesos originales safetensors, licencia apache-2.0) y las conversiones a GGUF, pero no se han aportado datos de rendimiento para compararlas.

## Limitaciones y advertencias

- Sesgos conocidos en esta ficha: no disponibles; no se documentan sesgos del modelo base en la información proporcionada.
- Riesgo de alucinación: no evaluado en la model card; solo se reportan 8 preguntas cortas de respuesta conocida.
- Estado del fichero: el 29 de diciembre de 2026 el fichero inicial (SHA-256 `83126b04…`) se reemplazó bajo el mismo nombre; el anterior podía terminar una respuesta con el error `Stable text shrunk compared to released.` cuando aparecía un emoji tras una línea en blanco. Si se descargó el antiguo, hay que volver a descargarlo y copiarlo al teléfono.
- Problemas de descargas: si una descarga se cortó con versiones de LiteRT-LM anteriores a 0.21.0, hay que borrar la parte descargada y también la copia en `~/.litert-lm/cache/huggingface/`, porque `litert-lm run --from-huggingface-repo` reutiliza la copia existente aunque esté incompleta o sea obsoleta.
- El fichero nuevo no se ha probado en móvil; las cifras de velocidad corresponden al fichero anterior.
- Solo se ha probado un dispositivo (Galaxy S26, CPU) y una versión del runtime (LiteRT-LM v0.19.0 para las pruebas en teléfono; 0.21.0 para las de emoji en Linux).
- Licencia: Apache-2.0, igual que declara el modelo base; el uso comercial está permitido, aunque conviene revisar la licencia del modelo base por si hubiera términos adicionales.
- Para producción en móvil hay que considerar el tamaño (4,15 GB), la ausencia de datos de contexto e idiomas y el soporte GPU aún parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Hermes-2-Pro-Mistral-7B-LiteRT-LM
- Versión anterior del fichero: https://huggingface.co/mlboydaisuke/Hermes-2-Pro-Mistral-7B-LiteRT-LM/tree/751cb66ae43f80adb44b293359e4912047192116
- Modelo base: https://huggingface.co/NousResearch/Hermes-2-Pro-Mistral-7B
- Herramienta de conversión: https://github.com/john-rocky/hf-to-litertlm
