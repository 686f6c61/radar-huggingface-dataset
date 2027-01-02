# Helsinki-NLP/opus-mt-eo-caenes_tiny

## Resumen

OPUS-MT `eo-caenes_tiny` es un modelo de traduccion automatica neural multilingue desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Traduce desde esperanto hacia tres idiomas de destino (ingles, espanol y catalan), seleccionables mediante etiquetas de idioma en la frase de entrada (`>>eng<<`, `>>spa<<`, `>>cat<<`).

Se trata de un modelo MarianMT de arquitectura "tiny" (variante reducida de encoder-decoder transformer), disenado para ser ligero y facil de desplegar en entornos con recursos limitados. El repositorio ocupa aproximadamente 0,1 GB e incluye el checkpoint en formato Marian (`model.npz.best-chrf.npz`), la configuracion del decoder, el vocabulario SentencePiece y un script de ejemplo.

El modelo es relevante para la comunidad por dos motivos: cubre un par de traduccion poco frecuente (esperanto como lengua origen) que no suele estar cubierto por modelos comerciales, y se publica con licencia permisiva (Apache 2.0 o CC-BY 4.0) junto con datos de entrenamiento documentados (Tatoeba), lo que facilita su uso en proyectos de investigacion y en aplicaciones comunitarias de la lengua esperanto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder), variante tiny |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en formato Marian `.npz`) |
| Idiomas soportados | esperanto (origen); ingles, espanol, catalan (destino) |
| Licencia | Apache 2.0 o CC-BY 4.0 (doble licencia, SPDX: Apache-2.0 OR CC-BY-4.0) |
| Formato de pesos | Marian `.npz` (`model.npz.best-chrf.npz`), vocabulario `vocab.spm` (SentencePiece) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MarianMT, un transformer encoder-decoder estandar orientado a traduccion automatica, en una configuracion "tiny" (menor numero de capas y dimensiones que las variantes estandar de OPUS-MT). El sistema de inferencia previsto es el decodificador de Marian (`marian-decoder`), no la libreria `transformers`: la model card advierte explicitamente de que no esta pensado para inferencia directa mediante `transformers`.

El entrenamiento se realizo con datos paralelos de Tatoeba como conjunto de entrenamiento y FLORES-200 como conjunto de desarrollo. Los volumenes de pares de frases indicados son: ca-eo 672.931 pares, es-eo 4.677.945 pares y eo-en 5.000.000 pares. No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset mas alla de Tatoeba, ni si hubo etapas de RLHF o DPO (poco habituales en modelos de traduccion). La model card declara metricas evaluadas (BLEU y ChrF) sin publicar sus valores.

El multilingueidad en el lado de destino se controla mediante etiquetas de prefijo (`>>eng<<`, `>>spa<<`, `>>cat<<`) aplicadas a la frase origen. El checkpoint incluido se optimizo por ChrF (`best-chrf`).

## Capacidades

- Traduccion de esperanto a ingles, espanol y catalan mediante etiquetas de idioma destino.
- Seleccion de idioma destino por prefijo en la entrada, lo que permite usar un unico modelo para tres pares de traduccion.
- Normalizacion de texto durante la decodificacion (opcion `--normalize` del decodificador Marian).
- Procesamiento por lotes de frases mediante `marian-decoder` (lectura de flujo de entrada por stdin y escritura a fichero).
- No se documentan capacidades de razonamiento, generacion libre, codigo, matematicas, vision, tool calling ni agentes: es un modelo exclusivamente de traduccion.
- No se documenta modo "thinking" ni etiquetas think.
- Multilingue en la salida (tres idiomas) pero monolingue en la entrada (solo esperanto como origen; no hay direccion inversa documentada en esta tarjeta).

## Casos de uso

- Traduccion de contenido web o documentacion de la comunidad esperantista al espanol, ingles o catalan: sirve para llevar articulos, paginas de asociaciones o wikis en esperanto a los idiomas de destino, gestionando el idioma deseado con una etiqueta en la entrada.
- Subtitulado o localizacion de materiales en esperanto a bajo coste: el tamano reducido del modelo (repositorio de 0,1 GB) permite ejecutarlo en maquinas sin GPU dedicada, integrandolo en scripts de procesamiento por lotes.
- Enriquecimiento de corpus paralelos: traducir automaticamente frases en esperanto a los tres idiomas para generar datos de entrenamiento adicionales o para alinear corpus en proyectos de investigacion en procesamiento del lenguaje natural.
- Sistemas de mensajeria o foros multilingues: validar y traducir mensajes de usuarios que escriben en esperanto hacia la lengua del receptor (por ejemplo, catalan o espanol) mediante la seleccion de etiqueta y la API de Marian.
- Herramientas educativas de aprendizaje de idiomas: generar traducciones de referencia en espanol o catalan a partir de textos en esperanto, aprovechando la licencia permisiva para distribuir la aplicacion.
- Investigacion comparativa en traduccion automatica de bajos recursos: reutilizar el checkpoint y los datos documentados (Tatoeba) como linea base de comparacion para experimentos con lenguas de baja densidad, dado el licenciamiento abierto.
- Integracion en pipelines de traduccion por lotes en servidores sin GPU: por su ligereza, se puede ejecutar con `marian-decoder` en CPU y encadenar con otras herramientas de normalizacion, aunque no se dispone de datos de latencia documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se evaluaron las metricas BLEU y ChrF, pero no incluye sus valores numericos en los datos proporcionados.

## Requisos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (0,1 GB) sugiere un modelo muy pequeno que probablemente se ejecuta en CPU sin problemas, pero no se conoce el numero exacto de parametros ni los requisitos de memoria.
- GPU recomendadas: no disponibles. Por su configuracion tiny, modelos de este tipo suelen funcionar en GPUs modestas e incluso en CPU; no hay datos oficiales en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente si, dados los 0,1 GB de repositorio, pero no se documenta oficialmente la VRAM minima.
- Opciones de despliegue: inferencia obligatoria con Marian (`marian-decoder`, script `run_model.sh` incluido). La model card advierte que no esta destinado a inferencia directa con `transformers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio proyecto OPUS-MT publica variantes estandar (no tiny) para pares de idiomas similares, pero no hay datos comparativos en la documentacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-eo-caenes_tiny | no disponible | no disponible | no disponible | Apache 2.0 o CC-BY 4.0 | Hugging Face (Helsinki-NLP) |
| Variantes estandar OPUS-MT | no disponible | no disponible | no disponible | Apache 2.0 o CC-BY 4.0 | Hugging Face (Helsinki-NLP) |
| Modelos comerciales de traduccion (GPT, DeepL, etc.) | no disponible | no disponible | no disponible | propietaria | servicios gestionados |

No se han documentado comparativas formales al respecto en la informacion disponible.

## Limitaciones y advertencias

- La model card advierte de que el modelo no esta disenado para inferencia directa mediante `transformers`; hay que usar `marian-decoder` con la configuracion `tiny.decoder.yml` y el vocabulario SentencePiece incluido.
- La direccion de traduccion es unicamente desde esperanto; no se documenta soporte para traducir hacia esperanto.
- La seleccion de idioma destino depende de etiquetas (`>>eng<<`, `>>spa<<`, `>>cat<<`); un uso incorrecto de la etiqueta producira salidas en un idioma no deseado.
- El numero de pares de entrenamiento es muy desigual entre destinos: ca-eo tiene 672.931 pares frente a 5.000.000 pares en eo-en, lo que puede implicar una calidad inferior en la direccion a catalan.
- No se publican resultados BLEU/ChrF, por lo que no se puede verificar objetivamente la calidad de traduccion.
- Riesgo de alucinacion no medido: al ser un modelo de traduccion no se documentan evaluaciones de fidelidad; la calidad puede degradarse en frases fuera de dominio (el entrenamiento se basa en Tatoeba, frases cortas).
- Restricciones de licencia: penggunaan comercial permitida bajo Apache 2.0 o CC-BY 4.0, pero en el caso de CC-BY 4.0 se debe atender a la atribucion; se recomienda citar el articulo de Democritizing neural machine translation with OPUS-MT.
- No hay informacion sobre sesgos conocidos ni sobre el tratamiento de terminologia tecnica o de longitudes de frase largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-eo-caenes_tiny
- Documentacion de Marian NMT: https://marian-nmt.github.io/docs/
- Articulo de OPUS-MT (citacion): https://doi.org/10.1007/s10579-023-09704-w
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
