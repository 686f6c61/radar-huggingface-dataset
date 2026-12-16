# litert-community/MiniTranslator-2B

## Resumen

MiniTranslator-2B es un modelo de traduccion automatica de 2.000 millones de parametros desarrollado por Caldalis y empaquetado por la comunidad litert-community para el runtime LiteRT-LM de Google. Cubre la traduccion entre chino, ingles y otras 20 lenguas (entre ellas espanol, aleman, frances, japones, coreano, arabe, ruso, hindi, turco o ucraniano), lo que lo convierte en una alternativa compacta y multilingue para tareas de traduccion en dispositivo.

La relevancia de esta publicacion concreta radica en el formato: no se distribuyen pesos en safetensors sino dos ficheros `.litertlm` cuantizados a INT8 (2,55 y 2,56 GB) pensados para ejecutarse en moviles Android, macOS y Linux mediante `litert-lm`. El modelo base es Caldalis/MiniTranslator-2B y la licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La ficha se centra en la variante LiteRT-LM; los datos de arquitectura interna y entrenamiento del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 2B parametros; arquitectura interna no detallada) |
| Parametros totales | 2B (segun nombre y model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens en `MiniTranslator-2B_int8_v0200.litertlm`; 4.096 tokens en `MiniTranslator-2B_int8.litertlm` |
| Tipos de cuantizacion | INT8 (estatico en el fichero v0200; INT8 dinamico en el fichero general) |
| Idiomas soportados | zh, en, ja, ko, ar, de, fr, es, ru, bn, cs, et, fa, he, id, kn, ro, ta, te, tl, tr, uk (22 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`), pesos en seccion TFLiteWeights |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Caldalis/MiniTranslator-2B: la model card de esta variante solo describe el empaquetado para LiteRT-LM. Se sabe que el modelo tiene 2.000 millones de parametros y que esta especializado en traduccion, con un pipeline declarado de `translation`.

El proceso de publicacion en litert-community consiste en la conversion del modelo base a dos ficheros LiteRT-LM con pesos INT8: uno con cuantizacion estatica orientado a prompts y respuestas de hasta 2.048 tokens (mas rapido en GPU de Pixel 11 Pro, Snapdragon Galaxy S26 y Mac M4 Max), y otro con cuantizacion INT8 dinamica que admite hasta 4.096 tokens. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Traduccion entre 22 idiomas, incluyendo chino, ingles, espanol, aleman, frances, japones, coreano, arabe, ruso, hindi, turco, ucraniano, bengali, checo, estonio, persa, hebreo, indonesio, kannada, rumano, tamil, telugu y tagalo.
- Traduccion bidireccional con instrucciones en el idioma del prompt (por ejemplo, pedir la traduccion al chino en chino o al ingles en ingles).
- Decodificacion greedy recomendada por el autor (`--top-k 1`) para maximizar la fidelidad de la traduccion.
- Ejecucion en dispositivo (on-device) mediante LiteRT-LM en CPU y GPU de Android, macOS y Linux.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion offline en moviles Android: el modelo cabe en 2,55 GB y se ejecuta con LiteRT-LM en CPU y GPU de dispositivos como Snapdragon Galaxy S26 o Pixel 11 Pro, lo que permite traducir texto sin conexion a la red.
- Traduccion de contenido en aplicaciones de mensajeria: con 2.048 tokens de contexto en el fichero v0200 se cubren conversaciones multi-turno y mensajes largos, manteniendo latencias de primer token de unos 4,4 segundos en CPU de movil.
- Localizacion de documentacion tecnica: el soporte de 22 idiomas y la licencia Apache 2.0 permiten integrar el modelo en pipelines de traduccion de manuales y articulos sin coste de licencia.
- Traduccion en entornos de escritorio macOS: se ejecuta en CPU y GPU de un Mac M4 Max con `litert-lm`, util para herramientas de escritorio que traduzcan texto seleccionado sin enviar datos a la nube.
- Procesamiento de textos largos con el fichero de contexto extendido: `MiniTranslator-2B_int8.litertlm` admite hasta 4.096 tokens, adecuado para articulos, correos extensos o fragmentos de codigo con comentarios.
- Traduccion en servidores Linux sin GPU: el modelo funciona en CPU con `litert-lm` (versiones 0.19.0 a 0.20.1), lo que permite desplegarlo en contenedores ligeros para tareas por lotes.
- Traduccion de idiomas de bajos recursos: la inclusion de bengali, kannada, tamil, telugu, tagalo, estonio, checo o persa amplia la cobertura frente a modelos centrados solo en lenguas europeas.

## Benchmarks y rendimiento

La model card proporciona datos de velocidad en CPU (4 hilos) para `MiniTranslator-2B_int8.litertlm` con LiteRT-LM v0.20.1, sobre un prefill de 1.024 tokens y 256 tokens decodificados:

| Dispositivo | Prefill (tokens/s) | Decode (tokens/s) | Time to first token (s) |
|---|---|---|---|
| Snapdragon Galaxy S26 (CPU, 4 hilos) | 235,40-238,76 | 15,30-16,37 | 4,35-4,42 |

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, COMET, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: cada fichero `.litertlm` ocupa aproximadamente 2,55-2,56 GB; el repositorio completo pesa 5,1 GB.
- GPU recomendadas: se ha verificado en GPU de Pixel 11 Pro, Snapdragon Galaxy S26 y Mac M4 Max. No hay datos para A100, H100 ni RTX 4090.
- Cabe en dispositivos consumer: si, en moviles de gama alta (Pixel 11 Pro, Galaxy S26) y en Mac con chip M4 Max; no se documenta su ejecucion en GPU de sobremesa.
- Opciones de despliegue: `litert-lm` (CLI y API Python), versiones 0.19.0 a 0.20.2; requiere Python 3.10 o superior en la version 0.20.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 235-239 tokens/s de prefill y 15-16 tokens/s de decode en CPU de Snapdragon Galaxy S26; tiempo hasta el primer token de 4,35-4,42 s. En GPU de movil y Mac M4 Max el fichero v0200 fue mas rapido que el dinamico, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento de alternativas como NLLB, M2M-100 o modelos de traduccion de tamano similar). Por tanto, la comparativa se marca como no disponible.

## Limitaciones y advertencias

- El fichero `MiniTranslator-2B_int8_v0200.litertlm` limita prompt y respuesta a 2.048 tokens en conjunto (incluidos los tokens que anade la plantilla de chat); el fichero `MiniTranslator-2B_int8.litertlm` amplia el limite a 4.096 tokens.
- En scripts, `litert-lm run` lee stdin hasta el final cuando no es una terminal; hay que anadir `< /dev/null` para evitar bloqueos con pipes abiertos.
- Descargas interrumpidas sin error pueden quedar en la cache (`~/.litert-lm/cache/huggingface/...`) y reutilizarse; si falla con bus error o `too large for file size`, hay que borrar el `.litertlm` y repetir.
- Con LiteRT-LM 0.18.1, 0.19.0 y 0.20.0, una llamada bloqueante `send_message` que siga generando tras 10 minutos falla con `DEADLINE_EXCEEDED`; se recomienda `send_message_async` o reducir `max_output_tokens`.
- En LiteRT-LM 0.18.1 y 0.19.1, un mensaje que no cabe en el contexto provoca que todos los mensajes posteriores de esa conversacion fallen; hay que iniciar una conversacion nueva.
- En Pixel 8a con builds Android de LiteRT-LM v0.18.0/v0.18.1 se ha reportado un SIGSEGV al construir el motor GPU para ficheros con pesos en seccion TFLiteWeights (issue #3986); esta variante no se probo en esas builds.
- No se han verificado las respuestas en GPU de Mac M4 Max para ninguno de los dos ficheros.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluacion de calidad de traduccion; al ser un modelo especializado en traduccion, no debe usarse como modelo generalista de razonamiento o codigo.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/MiniTranslator-2B
- Modelo base: https://huggingface.co/Caldalis/MiniTranslator-2B
- Issue de LiteRT-LM sobre crash en GPU en Pixel 8a: https://github.com/google-ai-edge/LiteRT-LM/issues/3986
