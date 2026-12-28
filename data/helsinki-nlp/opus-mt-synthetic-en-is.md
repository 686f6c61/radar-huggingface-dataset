# Helsinki-NLP/opus-mt-synthetic-en-is

## Resumen

`Helsinki-NLP/opus-mt-synthetic-en-is` es un modelo de traduccion automatica neuronal (NMT) para el par ingles-islandes, desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki). Se trata de la linea base "sintetica" del articulo *Scaling Low-Resource MT via Synthetic Data Generation with LLMs*, cuyo objetivo es medir cuanto puede mejorar la traduccion en lenguas con pocos recursos cuando se aumenta el corpus de entrenamiento con traducciones generadas por GPT-4o.

El modelo emplea la arquitectura transformer-base de Marian NMT, la misma familia de los OPUS-MT clasicos, con pesos publicados en formato PyTorch (safetensors/PyTorch, tamano de repositorio de 0,3 GB). El corpus de entrenamiento proviene de traducir hacia adelante (forward translation) el ingles de Europarl mediante GPT-4o, lo que permite disponer de pares ingles-islandes adicionales a los datasets paralelos tradicionales.

Es relevante porque sirve de referencia reproducible para evaluar el impacto de los datos sinteticos en lenguas de bajos recursos, y porque su licencia dual permisiva (Apache 2.0 o CC-BY 4.0) facilita tanto la investigacion como el uso comercial derivado. Los resultados publicados en FLORES+ para este par son 49,91 de ChrF y 80,16 de COMET.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-base (Marian NMT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch; no se publican variantes GGUF) |
| Idiomas soportados | Ingles (en) e islandes (is) |
| Licencia | Apache 2.0 OR CC-BY 4.0 (dual) |
| Formato de pesos | PyTorch (via `transformers` / MarianMTModel), repositorio de 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder estandar de la familia Marian (misma arquitectura que los modelos OPUS-MT), configurado en la variante `transformer-base`. Se carga con las clases `MarianMTModel` y `MarianTokenizer` de la libreria `transformers`. La informacion disponible no detalla el numero exacto de capas, dimensiones ocultas ni cabezas de atencion, por lo que estos datos figuran como no disponibles.

El entrenamiento se realizo sobre datos sinteticos generados mediante traduccion hacia adelante de Europarl en ingles con GPT-4o, complementando los corpus paralelos convencionales. No se indica en la informacion proporcionada el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas como RLHF o DPO. La innovacion principal no es arquitectonica, sino metodologica: demostrar que la generacion de datos sinteticos con modelos LLM de gran tamano mejora las metricas de traduccion en lenguas de bajos recursos. La evaluacion combino metricas automaticas (COMET y ChrF) y evaluacion humana.

## Capacidades

- Traduccion automatica bidireccional ingles-islandes (no solo unidireccional, segun la model card).
- Generacion de texto traducido por lotes (`batch_decode`) con padding y truncado configurables.
- Tokenizacion especifica de Marian para el par de idiomas.
- Capacidad multilingue limitada a los dos idiomas del par (en, is); no es un modelo multilingue general.
- No se documentan capacidades de razonamiento, generacion de codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni de agentes.
- No hay modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion de documentacion tecnica al islandes: el modelo permite traducir manuales, fichas de producto y guias de usuario del ingles al islandes para mercados islandeses, usando inferencia por lotes con `MarianMTModel`.
- Localizacion de interfaces y contenido web: puede integrarse en pipelines de localizacion para generar borradores de traduccion que luego revisa un traductor humano, reduciendo el coste en un par de idiomas de bajos recursos.
- Generacion de datos sinteticos para otros modelos: el mismo enfoque del articulo permite usar este modelo como referencia para producir corpus paralelos de arranque en estudios de aumentacion de datos.
- Investigacion en traduccion de bajos recursos: sirve como linea base reproducible con metricas conocidas (ChrF 49,91 y COMET 80,16 en FLORES+) para comparar tecnicas de data augmentation.
- Soporte de subtitulado o contenido audiovisual: al operar sobre texto, puede traducir guiones y subtitulos en ingles a islandes en flujos batch nocturnos donde la latencia no es critica.
- Prototipado de servicios de traduccion en produccion: al estar bajo Apache 2.0 o CC-BY 4.0, se puede desplegar en un microservicio interno de traduccion sin restricciones de licencia comercial.

## Benchmarks y rendimiento

La unica evaluacion publicada en la informacion disponible corresponde al conjunto FLORES+ para el par ingles-islandes, dentro de la tabla comparativa del articulo. No se publican resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que no aplican a un modelo NMT.

| Par de idiomas | ChrF | COMET | Fuente |
|---|---|---|---|
| Ingles-islandes (este modelo) | 49,91 | 80,16 | Tabla FLORES+ del articulo |
| Ingles-vasco | 53,00 | 81,51 | Tabla FLORES+ (referencia) |
| Ingles-gaelico escoces | 51,10 | 78,04 | Tabla FLORES+ (referencia) |
| Ingles-georgiano | 49,49 | 80,72 | Tabla FLORES+ (referencia) |
| Ingles-macedonio | 57,72 | 82,24 | Tabla FLORES+ (referencia) |
| Ingles-somali | 45,10 | 78,15 | Tabla FLORES+ (referencia) |
| Ingles-ucraniano | 51,71 | 78,89 | Tabla FLORES+ (referencia) |

No se dispone de comparacion directa con los OPUS-MT publicados previamente en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con un repositorio de 0,3 GB en precision completa (FP32), la huella en memoria seria de ese orden, lo que normalmente cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican. Por tamano, cualquier GPU con al menos unos pocos GB de VRAM deberia ser suficiente; no se dispone de datos de A100, H100 o RTX 4090 para este modelo concreto.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 0,3 GB del repositorio, aunque no se publican mediciones explicitas.
- Opciones de despliegue: la model card muestra uso con `transformers` (`MarianMTModel`, `MarianTokenizer`). No se documentan instrucciones para vLLM, llama.cpp, Ollama o TGI; la disponibilidad de formatos GGUF no esta confirmada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparaciones directas con otros modelos NMT para el par ingles-islandes. La tabla FLORES+ del articulo incluye pares de idiomas distintos, no modelos competidores, por lo que no resulta una comparativa de modelos equivalente. Se indica "no disponible".

## Limitaciones y advertencias

- Limitado a los idiomas en e is; no es un modelo multilingue general.
- Al entrenarse con datos sinteticos generados por GPT-4o, puede heredar sesgos y artefactos del generador; no se documenta analisis de sesgos.
- Riesgo de alucinacion en traduccion existente, aunque menor que en modelos generativos; la model card no cuantifica errores de contenido.
- Longitud de contexto maxima no documentada; el uso de `truncation=True` en el ejemplo sugiere que textos largos pueden truncarse.
- Licencia dual Apache 2.0 OR CC-BY 4.0: el uso comercial es permitido bajo cualquiera de las dos, pero requiere cumplir las condiciones de atribucion de la licencia elegida.
- La calidad de traduccion depende de la calidad del generador sintetico (segun el articulo), por lo que el modelo puede no ser optimo en dominios muy alejados de Europarl.
- No hay documentacion de cuantizaciones oficiales ni de despliegue optimizado; las variantes GGUF o cuantizadas no estan verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-synthetic-en-is
- Articulo: https://arxiv.org/abs/2505.14423
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Repositorio OPUS-MT (organizacion Helsinki-NLP): https://huggingface.co/Helsinki-NLP
