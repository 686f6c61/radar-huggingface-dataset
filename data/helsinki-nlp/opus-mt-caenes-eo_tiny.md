# Helsinki-NLP/opus-mt-caenes-eo_tiny

## Resumen

`Helsinki-NLP/opus-mt-caenes-eo_tiny` es un modelo de traduccion automatica neuronal multilingue de la familia OPUS-MT, desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki). Traduce desde catalan, ingles y espanol hacia esperanto en una unica direccion, usando una arquitectura MarianNMT de tipo transformer encoder-decoder en su variante "tiny", con un tamano de repositorio de 0,1 GB.

El modelo resuelve la traduccion hacia una lengua de bajos recursos como el esperanto combinando corpus paralelos de Tatoeba para los tres pares linguisticos de origen. Su relevancia practica radica en que permite desplegar un traductor multilingue muy ligero en hardware modesto mediante el decodificador nativo de Marian, sin necesidad de cargarlo con `transformers`.

La model card advierte explicitamente de que el modelo no esta pensado para inferencia directa a traves de la libreria `transformers`; debe utilizarse el decodificador de Marian con los archivos incluidos en el repositorio (`model.npz.best-chrf.npz`, `tiny.decoder.yml`, `vocab.spm` y `run_model.sh`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder multilingue, variante tiny) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | eo, en, es, ca (direccion de traduccion: ca/en/es -> eo) |
| Licencia | Apache-2.0 OR CC-BY-4.0 |
| Formato de pesos | Marian NPZ (`model.npz.best-chrf.npz`); vocabulario SentencePiece (`vocab.spm`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MarianNMT, un transformer encoder-decoder con atencion completa y vocabulario compartido en SentencePiece (`vocab.spm`), configurado en una variante "tiny" de bajo coste computacional. Es un modelo multilingue de origen multiple: recibe texto en catalan, ingles o espanol y produce siempre esperanto como lengua destino.

El entrenamiento se realizo con datos paralelos de Tatoeba y con FLORES-200 como conjunto de desarrollo. Los recuentos de pares de frases de entrenamiento son 672.931 para ca-eo, 4.677.945 para es-eo y 5.000.000 para eo-en. El checkpoint incluido se selecciona por la metrica chrF (`best-chrf`). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Traduccion automatica multilingue hacia esperanto desde catalan, ingles y espanol.
- Traduccion de frases y parrafos cortos en los tres pares de origen, con vocabulario SentencePiece compartido.
- Operacion en modo inferencia mediante el decodificador de Marian, con opcion de normalizacion (`--normalize`).
- No soporta tool calling, function calling ni agentes.
- No incluye razonamiento multi-paso, modo thinking ni capacidades de vision o audio.
- No es un modelo de chat ni un modelo instructivo: no mantiene conversaciones ni sigue instrucciones.
- Capacidad multilingue limitada a los cuatro idiomas declarados (eo, en, es, ca) y a la direccion ca/en/es -> eo.

## Casos de uso

- Traduccion de documentacion tecnica al esperanto: el modelo permite convertir manuales y guias en ingles o espanol a esperanto por lotes con un script de linea de comandos sobre `marian-decoder`, apropiado para publicaciones comunitarias.
- Localizacion de interfaces y mensajes de aplicacion: al ser un modelo tiny de 0,1 GB, puede ejecutarse en servidores modestos para traducir cadenas cortas de interfaz desde catalan, espanol o ingles al esperanto en pipelines de localizacion.
- Traduccion de contenido de proyectos Wikimedia en esperanto: con un corpus multilingue de origen, sirve para pre-traducir articulos o secciones y agilizar la revision humana.
- Traduccion de subtitulos y transcripciones de videos educativos: puede procesarse un fichero en lote con la opcion `--normalize` para generar subtitulos en esperanto.
- Apoyo a la ensenanza de esperanto: permite a estudiantes con catalan, espanol o ingles como lengua materna obtener traducciones de referencia rapidas en un entorno local sin conexion.
- Integracion en herramientas de escritorio sin GPU: al ejecutarse con Marian en CPU, es viable embebirlo en aplicaciones o servicios internos de traduccion bajo demanda.
- Normalizacion de datos multilingues para investigacion: util para generar versiones en esperanto de corpus reducidos en experimentos de NMT de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara las metricas `bleu` y `chrf` y describe FLORES-200 como conjunto de desarrollo, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB, por lo que los pesos y el vocabulario caben sin problema en cualquier equipo.
- Al ser una variante tiny, la inferencia es viable en CPU; no se ha publicado la estimacion de VRAM, pero por el tamano del modelo es previsible que quepa en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) con amplio margen.
- GPU recomendadas: no disponible; el modelo no requiere un acelerador concreto y funciona con `--devices 0` en Marian.
- Opciones de despliegue: Marian (`marian-decoder` con `tiny.decoder.yml`). No esta pensado para su uso directo con la libreria `transformers`, vLLM, llama.cpp, Ollama ni TGI segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-caenes-eo_tiny | no disponible | no disponible | no disponible | Apache-2.0 OR CC-BY-4.0 | Hugging Face y distribucion OPUS-MT |
| Helsinki-NLP/opus-mt-* (otros pares OPUS-MT) | no disponible | no disponible | no disponible | Apache-2.0 o CC-BY-4.0 segun modelo | Hugging Face |
| Modelos Marian NMT genericos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos numericos de modelos comparables para una comparacion cuantitativa. La principal diferencia de este modelo frente a modelos OPUS-MT de mayor tamano es el uso de la arquitectura tiny y de una direccion unica hacia el esperanto desde tres lenguas de origen.

## Limitaciones y advertencias

- No esta pensado para inferencia directa con `transformers`: hay que usar Marian y los ficheros nativos del repositorio.
- Traduce solo hacia esperanto desde ca, en o es; no cubre la direccion inversa (eo -> ca/en/es) ni otros pares.
- Es un modelo tiny entrenado con datos de Tatoeba, un corpus de frases de diversa calidad y tematica, por lo que la calidad en dominios tecnico o especializado es limitada.
- Riesgo de alucinacion y de traducciones literales en frases largas, idiomaticas o con terminologia poco frecuente.
- No dispone de mecanismos de instruccion, rol ni control de estilo.
- Limitaciones de contexto: no se documenta la longitud maxima de secuencia, pero la arquitectura Marian tipica impone ventanas cortas, no adecuadas para documentos largos sin segmentacion previa.
- Licencia dual Apache-2.0 OR CC-BY-4.0: se puede usar comercialmente bajo cualquiera de las dos, pero conviene conservar la atribucion si se elige CC-BY-4.0.
- Los datos de entrenamiento provienen de Tatoeba; conviene revisar posibles sesgos y la procedencia de los corpus en usos sensibles.
- El repositorio puede haber sido creado o actualizado recientemente (creado el 2026-03-30), por lo que la validacion en produccion deberia hacerse con pruebas propias sobre FLORES-200 u otro conjunto representativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-caenes-eo_tiny
- Documentacion de Marian: https://marian-nmt.github.io/docs/
- Articulo de OPUS-MT (Tiedemann et al., 2024): https://doi.org/10.1007/s10579-023-09704-w
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
