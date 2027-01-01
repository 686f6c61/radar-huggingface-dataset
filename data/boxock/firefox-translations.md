# boxock/firefox-translations

## Resumen

`boxock/firefox-translations` es un espejo byte a byte de los modelos de traducción neuronal que Mozilla distribuye en Firefox dentro del proyecto `mozilla/translations` y del consorcio Bergamot. El repositorio lo mantiene el usuario Boxock como copia de seguridad de `midudev/firefox-translations`, con el objetivo de que los modelos sigan disponibles para `runonweb/translate` incluso si el repositorio original desaparece. La motivación técnica del espejo es concreta: los buckets de Mozilla no envían cabeceras CORS, por lo que un navegador no puede cargar los modelos directamente desde allí.

El paquete contiene 106 pares directos entre inglés y 58 idiomas, con la arquitectura que Firefox publica para cada par (priorizando `base-memory`, luego `base` y `tiny`). Son modelos Marian NMT destilados y cuantizados a int8, de entre 17 y 44 MB por par. El repositorio ocupa 3,3 GB e incluye, además de los pesos, la lista corta léxica (`lex`), el vocabulario SentencePiece de cada par y el runtime WASM de Bergamot (`@mkljczk/bergamot-translator` 0.4.16).

Su relevancia es de infraestructura más que de investigación: permite traducción local y offline en el navegador con modelos de decenas de megabytes, sin enviar texto a un servidor, y evita la dependencia de un único repositorio comunitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (seq2seq transformer encoder-decoder destilado, familia Bergamot) |
| Parametros totales | no disponible (tamaño de fichero por par: 17–44 MB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantización de los modelos publicados por Mozilla) |
| Idiomas soportados | 106 pares directos entre inglés y 58 idiomas |
| Licencia | MPL-2.0 |
| Formato de pesos | ficheros del runtime Bergamot (Marian) descomprimidos de gzip; vocabulario SentencePiece; runtime WASM en `runtime/` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian NMT empleada por el proyecto Bergamot: redes encoder-decoder de tipo transformer, destiladas y cuantizadas a int8 para ejecutarse en el navegador mediante WebAssembly. Cada par de traducción es un modelo independiente con su propio vocabulario SentencePiece y su lista corta léxica (`lex`), que restringe el vocabulario candidato durante la decodificación para acelerar la inferencia en CPU.

Los modelos originales fueron entrenados por Mozilla y el consorcio Bergamot; esta ficha describe un espejo, no un entrenamiento nuevo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Los ficheros se publican descomprimidos de gzip y sin ninguna otra modificación respecto al original; las revisiones y sumas de comprobación provienen del registro de modelos de Mozilla y el SDK solicita `<pair>/<file>?rev=<revision>`.

## Capacidades

- Traducción neuronal de texto entre inglés y 58 idiomas, con 106 pares directos.
- Ejecución local en el navegador mediante el runtime WASM de Bergamot (`@mkljczk/bergamot-translator` 0.4.16), sin envío de texto a servidores.
- Selección automática de arquitectura por par según la prioridad de Firefox (`base-memory` > `base` > `tiny`).
- Uso vía SDK TypeScript: `new Translator({ from: 'en', to: 'es' })` y `t.translate('Hello world')`.
- Decodificación con lista corta léxica (`lex`) para reducir el coste computacional en CPU.
- No dispone de tool calling, modo razonamiento, visión, audio ni capacidades de agente.

## Casos de uso

- Traducción de páginas web en el cliente: integrar el runtime WASM en una extensión o aplicación web para traducir contenido en el navegador sin salida de datos, aprovechando el tamaño reducido (17–44 MB por par).
- Aplicaciones de privacidad y cumplimiento (RGPD): traducir texto sensible localmente, evitando transferir contenido a una API externa.
- Traducción offline en entornos sin conectividad: los modelos y el runtime se empaquetan y se sirven desde el propio dispositivo o red local.
- Formularios y soporte multilingüe en front-end: traducir mensajes de interfaz y respuestas de usuario en tiempo real con el SDK `runonweb/translate`.
- Replicación de la experiencia de traducción de Firefox: distribuir un navegador o cliente derivado que necesite el mismo conjunto de pares e infraestructura CORS propia.
- Investigación y evaluación de NMT de bajo coste: usar los pares int8 como línea base reproducible para comparar calidad y latencia frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU mediante WASM: no requiere GPU; el coste por par es de 17–44 MB de pesos int8.
- VRAM estimada: no aplica para el modo previsto (ejecución en CPU/navegador); no disponible para despliegues con GPU.
- GPU recomendadas: no disponible (el paquete está orientado a ejecución WASM en cliente).
- Cabe en GPU de consumo: irrelevante para el caso de uso principal; el modelo está diseñado para CPU.
- Opciones de despliegue: runtime WASM de Bergamot (`@mkljczk/bergamot-translator` 0.4.16) y SDK TypeScript `runonweb/translate`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas / pares | Tamaño | Licencia | Ejecución |
|---|---|---|---|---|---|
| boxock/firefox-translations (este) | Marian NMT destilado int8 | 106 pares entre inglés y 58 idiomas | 17–44 MB por par | MPL-2.0 | WASM en navegador / CPU |
| midudev/firefox-translations | Espejo del mismo paquete | Igual | Igual | MPL-2.0 | WASM en navegador / CPU |
| Modelos de traducción de servidor de gran tamaño (p. ej. familia NLLB) | Transformer NMT | Cientos de idiomas | Cientos de MB a varios GB | Variable según modelo | GPU o CPU servidor |

La comparación cuantitativa de calidad con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo comunitario, no el repositorio oficial de Mozilla; la autoría y la licencia corresponden a Mozilla y al proyecto Bergamot.
- No se dispone de datos sobre sesgos, dominios de entrenamiento ni cobertura real de calidad por par.
- Los modelos son destilados y cuantizados a int8, por lo que su calidad es inferior a la de modelos NMT de mayor tamaño.
- La longitud de contexto no está documentada; los textos largos deben segmentarse en frases.
- No hay información sobre herramientas de agente, razonamiento ni capacidades multimodales.
- La licencia MPL-2.0 impone obligaciones de copyleft a nivel de fichero: si se modifica el código o los ficheros cubiertos, deben publicarse esas modificaciones bajo la misma licencia.
- Las revisiones y sumas de comprobación dependen del registro de modelos de Mozilla; si ese registro cambia, el espejo puede quedar desincronizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/boxock/firefox-translations
- Repositorio original espejado: https://huggingface.co/midudev/firefox-translations
- Proyecto de traducciones de Mozilla: https://github.com/mozilla/translations
- Consumidor documentado del paquete: https://runonweb.ai/models/translate
