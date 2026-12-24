# flyingrobot/santali-hindi-onnx-int8

## Resumen

`flyingrobot/santali-hindi-onnx-int8` es un paquete de exportaciones ONNX en cuantización int8 (QInt8 dinámico) publicado por el usuario flyingrobot para una demo de reconocimiento de voz y traducción desde santali (escritura ol chiki) hacia hindi, además de pares santali-inglés e inglés-santali. No se trata de un modelo original: agrupa pesos derivados de cuatro modelos de AI4Bharat con licencia MIT (dos de reconocimiento de voz y dos de traducción), convertidos a ONNX y cuantizados a int8 para su despliegue ligero.

El repositorio ocupa aproximadamente 1,5 GB e incluye tres conjuntos de tokenizadores y vocabularios (it2/, indic_en/ y en_indic/) copiados sin cambios de los modelos de origen. La ficha del autor advierte explícitamente de que la calidad es limitada y de que no es una release oficial de AI4Bharat. El interés actual de esta publicación es su utilidad como referencia de despliegue ONNX int8 de una cadena ASR + MT completa para una lengua de bajos recursos como el santali, no como un modelo puntero en benchmarks.

No hay pipeline declarado en Hugging Face, no se listan idiomas en los metadatos y el repo registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cadena de modelos: Conformer (ASR) + transformer encoder-decoder (traducción), exportados a ONNX y cuantizados int8 dinámico |
| Parametros totales | No disponible como cifra del repo; los modelos de origen son indic-conformer-600m-multilingual (~600 M), indictrans2-indic-indic-dist-320M (~320 M), indictrans2-indic-en-dist-200M (~200 M) e indictrans2-en-indic-dist-200M (~200 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QInt8 dinámico (ONNX) |
| Idiomas soportados | Santali (ol chiki) y hindi en el par principal; santali-inglés e inglés-santali en los pares adicionales |
| Licencia | MIT |
| Formato de pesos | ONNX (int8); tokenizadores y vocabulario incluidos en el repo |

## Arquitectura y entrenamiento

El paquete combina dos etapas. La primera es un sistema de reconocimiento automático de voz basado en `ai4bharat/indic-conformer-600m-multilingual`, con encoder Conformer y cabeza CTC, configurado para el idioma `sat` (santali). La segunda es un sistema de traducción neuronal encoder-decoder basado en `ai4bharat/indictrans2-indic-indic-dist-320M` para santali-hindi y en `ai4bharat/indictrans2-indic-en-dist-200M` y `ai4bharat/indictrans2-en-indic-dist-200M` para los pares con inglés. Todas las exportaciones se han cuantizado a QInt8 dinámico en formato ONNX.

Los tokenizadores (`it2/`, `indic_en/`, `en_indic/`) y el vocabulario se copian sin modificar de los modelos originales. La model card señala que los decodificadores se exportan sin caché KV, lo que simplifica el graf ONNX pero incrementa el coste por token en generación autoregresiva. No se aportan datos propios sobre tokens de entrenamiento, composición del dataset ni fases de ajuste (RLHF/DPO); esa información no está disponible en el repo.

## Capacidades

- Reconocimiento automático de voz (ASR) en santali escrito en ol chiki mediante encoder Conformer con cabeza CTC.
- Traducción automática santali a hindi con Indictrans2 indic-indic (320M).
- Traducción santali a inglés con Indictrans2 indic-en (200M).
- Traducción inglés a santali con Indictrans2 en-indic (200M).
- Ejecución local en formato ONNX int8, sin dependencia de GPU dedicada necesariamente (runtime ONNX Runtime).
- Soporte multilingüe limitado a los pares indicados; no se declaran otros idiomas.
- Tool calling, function calling, agentes, visión y audio más allá del ASR de entrada: no disponibles en la información del repo.

## Casos de uso

- Transcripción de audio en santali en aplicaciones web o móviles: el encoder Conformer con cabeza CTC procesa segmentos cortos de audio y devuelve texto en ol chiki, útil para digitalizar grabaciones comunitarias.
- Traducción de transcripciones santali a hindi en un flujo de dos etapas: se encadena la salida del ASR con el Indictrans2 indic-indic 320M para obtener el texto en hindi de forma automática.
- Subtitulado automático de vídeos educativos en santali con subtítulos en hindi e inglés, usando los pares indic-indic e indic-en del paquete.
- Canal de atención a hablantes de santali en ayuda social o sanitaria: el pipeline permite recibir audio en santali y devolver una transcripción en hindi para revisión por personal no hablante.
- Entrenamiento y validación de pipelines ONNX int8 en investigación: el repo sirve como ejemplo reproducible de cuantización int8 de modelos ASR y MT sin reentrenamiento.
- Evaluación lingüística en lenguas de bajos recursos: la cadena ASR + MT permite estudiar errores de transcripción y de traducción en santali con un coste de cómputo reducido.
- Prototipado de aplicaciones accesibles offline: con ONNX Runtime puede ejecutarse en dispositivos sin conexión y sin GPU, aunque con la calidad limitada que el autor advierte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repo: aproximadamente 1,5 GB, que incluye todos los grafos ONNX int8 y los tokenizadores de los cuatro modelos.
- VRAM estimada para inferencia: no disponible en la información; con cuantización int8 los modelos individuales de 200-600 M de parámetros suelen poder cargarse en entornos de CPU o GPU con pocos GB de memoria, pero no hay cifras oficiales en el repo.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con 4-8 GB podría albergar las etapas por separado, pero no se proporcionan datos verificados.
- Cabe en consumer GPU: no disponible de forma explícita del repo; por el tamaño de los modelos de origen es razonable esperar que sí, pero no se confirma en la model card.
- Opciones de despliegue: ONNX Runtime (el formato del repo es ONNX int8). Los tokenizadores se incluyen como archivos, lo que sugiere uso con `transformers` o runtime tokenizers compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| flyingrobot/santali-hindi-onnx-int8 | No disponible en el repo; origen 200-600 M por componente | No disponible | MIT | Hugging Face, ONNX int8 |
| ai4bharat/indic-conformer-600m-multilingual | ~600 M | No disponible | MIT | Hugging Face |
| ai4bharat/indictrans2-indic-indic-dist-320M | ~320 M | No disponible | MIT | Hugging Face |
| ai4bharat/indictrans2-indic-en-dist-200M y indictrans2-en-indic-dist-200M | ~200 M cada uno | No disponible | MIT | Hugging Face |

Los cuatro modelos de origen son los componentes del paquete, por lo que la comparativa más directa es frente a ellos: la ventaja de esta publicación es la cuantización int8 y el empaquetado ONNX, mientras que el resto de características y la calidad subyacente dependen de AI4Bharat.

## Limitaciones y advertencias

- La propia model card advierte de que la calidad es limitada y remite al aviso legal de la demo.
- No es una release oficial de AI4Bharat: es un empaquetado derivado de modelos MIT.
- Los decodificadores de traducción se exportan sin caché KV, lo que penaliza el rendimiento en generaciones largas.
- No hay benchmarks publicados que permitan comparar la calidad antes y después de la cuantización int8.
- Sesgos conocidos: no disponibles en el repo; al heredar modelos de AI4Bharat, los sesgos serían los de sus corpus de entrenamiento, no documentados aquí.
- Riesgo de alucinación en la etapa de traducción: inherente a los modelos encoder-decoder, sin mitigación documentada.
- Restricciones de licencia: MIT permite uso comercial, pero no es la licencia de los modelos de origen declarada por el propio AI4Bharat de forma distinta a la del empaquetado; conviene verificar la licencia original antes de uso en producción.
- No hay información sobre idiomas adicionales, dominio de aplicación ni evaluación de robustez; el repo registra 0 descargas y 0 likes, lo que limita la evidencia de uso en comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flyingrobot/santali-hindi-onnx-int8
- Modelo de ASR de origen: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Modelo de traducción de origen (indic-indic): https://huggingface.co/ai4bharat/indictrans2-indic-indic-dist-320M
- Modelo de traducción de origen (indic-en): https://huggingface.co/ai4bharat/indictrans2-indic-en-dist-200M
- Modelo de traducción de origen (en-indic): https://huggingface.co/ai4bharat/indictrans2-en-indic-dist-200M
