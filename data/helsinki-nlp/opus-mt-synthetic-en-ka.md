# Helsinki-NLP/opus-mt-synthetic-en-ka

## Resumen
`Helsinki-NLP/opus-mt-synthetic-en-ka` es un modelo de traduccion automatica neuronal del par ingles-georgiano desarrollado por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP). Es la linea base "sintetica" del articulo "Scaling Low-Resource MT via Synthetic Data Generation with LLMs" (arXiv:2505.14423), cuyo objetivo es mitigar la escasez de datos paralelos de calidad en lenguas con pocos recursos mediante la generacion de traducciones con GPT-4o.

Se trata de un modelo MarianMT de arquitectura transformer-base (encoder-decoder) entrenado especificamente sobre datos sinteticos generados por traduccion directa de Europarl ingles al georgiano con GPT-4o, combinados con los corpus tradicionales de OPUS. Con 0,3 GB de repositorio y 165 descargas, es un artefacto modesto pensado como referencia reproducible tanto para la investigacion en aumento de datos como para pipelines de traduccion en produccion.

Su relevancia radica en que demuestra que datos sinteticos de un LLM de gran escala pueden servir como base solida para lenguas de bajos recursos: el modelo obtiene 49,49 de ChrF y 80,72 de COMET en FLORES+, compitiendo con sistemas entrenados sobre datos paralelos convencionales del mismo par.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT, variante transformer-base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo frase a frase de MarianMT) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en fp32; los formatos estandar de PyTorch admiten cuantizacion a demanda) |
| Idiomas soportados | Ingles (en), Georgiano (ka) |
| Licencia | Apache-2.0 OR CC-BY-4.0 (doble licencia) |
| Formato de pesos | PyTorch (modelo y tokenizador de `transformers`), tamano de repositorio 0,3 GB |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura MarianMT, un transformer encoder-decoder de tipo transformer-base con tokenizacion SentencePiece, disenada originalmente para traduccion automatica neuronal a escala. El entrenamiento se realizo sobre un corpus sintetico: Europarl en ingles fue traducido hacia el georgiano con GPT-4o (traduccion "forward"), y esas traducciones se combinaron con los datos paralelos tradicionales de OPUS para el par en-ka.

Segun la model card, el objetivo metodologico es incrementar el volumen de datos paralelos de calidad para lenguas infrarrepresentadas. La evaluacion del articulo combina metricas automaticas (ChrF, COMET) y evaluacion humana, mostrando mejoras sustanciales al incorporar los datos sinteticos en el entrenamiento de MT. Los hiperparametros exactos, el numero de tokens de entrenamiento y la composicion detallada del dataset no estan disponibles en la informacion proporcionada. No se reportaRLHF ni DPO.

## Capacidades
- Traduccion automatica de texto entre ingles y georgiano (la model card indica el par como "English ↔ Georgian", aunque el identificador del modelo esta orientado a en→ka).
- Traduccion en modo batched con `MarianMTModel` y `MarianTokenizer` de la libreria `transformers`.
- Procesamiento frase a frase con truncacion y padding estandar del tokenizador.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision, audio) ni modo de pensamiento.
- Soporte multilingue limitado a los dos idiomas del par; la model card incluye la etiqueta "multilingual" porque el articulo cubre varios pares, pero este checkpoint concreto solo cubre en-ka.

## Casos de uso
- Traduccion de documentacion tecnica al georgiano: integracion en una pipeline de localizacion que envia segmentos de texto a `MarianMTModel` con batching, adecuada porque el modelo alcanza 49,49 ChrF y 80,72 COMET en FLORES+, niveles competitivos para un par de bajos recursos.
- Localizacion de interfaz de usuario con cadenas cortas: la arquitectura transformer-base maneja con eficiencia segmentos cortos, por lo que es util para generar traducciones de labels y mensajes de error con latencia baja en CPU o GPU consumer.
- Generacion de datos paralelos a escala: el modelo puede usarse como sistema de traduccion forward para producir corpora sinteticos adicionales que alimenten el entrenamiento de modelos mayores de en→ka.
- Evaluacion de estudios sobre datos sinteticos: como linea base publicada del articulo arXiv:2505.14423, sirve para comparar metodologias de generacion sintetica en un par concreto y reproducible.
- Traduccion de contenido administrativo y parlamentario: al estar entrenado sobre Europarl, el dominio institucional es el mas alineado con su distribucion de datos, lo que lo hace adecuado para actas y comunicados.
- Pre/traduccion asistida en herramientas CAT: puede integrarse como motor de traduccion automatica en un flujo de post-edicion humana, con `transformers` o servidores de inferencia Marian/NMT.

## Benchmarks y rendimiento

Resultados divulgados en la model card sobre FLORES+ para el par ingles ↔ georgiano:

| Par de idiomas | ChrF | COMET |
|---|---|---|
| Ingles ↔ Georgiano | 49,49 | 80,72 |

La model card tambien incluye resultados del marco experimental para otros pares (ingles ↔ euskera, gaelico escoces, islandes, macedonio, somali y ucraniano), con ChrF entre 45,10 y 57,72 y COMET entre 78,04 y 82,24. No se han publicado en la informacion disponible tablas comparativas directas con otros sistemas en-ka concretos.

## Requisitos de hardware
- VRAM estimada para inferencia: dado el tamano de repositorio de 0,3 GB y la arquitectura transformer-base de MarianMT, la inferencia en fp32 requiere aproximadamente 1 GB de memoria; en fp16/bf16 se reduce a unos 0,5-0,7 GB. No se dispone de cifras oficiales publicadas.
- GPU recomendadas: cualquier GPU moderna con 2 GB o mas de VRAM es suficiente; se puede ejecutar en A100, H100 o RTX 4090 sin aprovechar toda la capacidad.
- GPU consumer: cabe en cualquier GPU consumer actual (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU en modo batch pequeno.
- Opciones de despliegue: `transformers` (`MarianMTModel` + `MarianTokenizer`) es el metodo documentado; por la arquitectura MarianMT existen convertidores a CTranslate2/Argos Translate y a formatos compatibles con servidores NMT. No se documentan en la card opciones de vLLM, llama.cpp, Ollama ni TGI, que no son el camino natural para MarianMT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Par | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-synthetic-en-ka | no disponible (transformer-base) | no disponible | Apache-2.0 OR CC-BY-4.0 | en-ka | Hugging Face |
| Helsinki-NLP/opus-mt-en-ka (modelos OPUS MT clasicos) | no disponible | no disponible | Apache-2.0 / CC-BY-4.0 | en-ka | Hugging Face |
| `opus-mt-synthetic-en-*` del mismo articulo (otros pares de bajos recursos) | no disponible (transformer-base) | no disponible | Apache-2.0 OR CC-BY-4.0 | en-eu, en-gd, en-is, en-mk, en-so, en-uk | Hugging Face |

Datos comparativos de rendimiento con sistemas especificos no disponibles en la informacion proporcionada; la model card solo reporta los resultados por par del articulo.

## Limitaciones y advertencias
- Sesgos: al entrenarse principalmente con Europarl y traducciones generadas por GPT-4o, el modelo heredara los sesgos del corpus parlamentario europeo y del generador, y su rendimiento sera mejor en registro institucional que en dominios coloquiales o tecnicos especializados.
- Alucinacion: en par en-ka de bajos recursos, el modelo puede producir traducciones fluidas pero incorrectas o mezclar formas; la evaluacion humana del articulo reporta buena calidad general, pero no se detallan tasas de error especificas.
- Cobertura de dominio: limitado a texto escrito en ingles/georgiano; no maneja glosarios especializados sin adaptacion.
- Direccion: el identificador indica en→ka, aunque la card menciona "English ↔ Georgian"; conviene validar el comportamiento en direccion ka→en antes de usarlo en produccion.
- Contexto: MarianMT opera a nivel de frase; no es un modelo de contexto largo y puede degradar en documentos muy largos sin segmentacion previa.
- Licencia: Apache-2.0 OR CC-BY-4.0, ambas permiten uso comercial, pero CC-BY-4.0 exige atribucion; se recomienda elegir una y cumplir sus condiciones. Los datos fuente (Europarl) tienen sus propias condiciones, aunque los pesos se distribuyen bajo las licencias indicadas.
- Trazabilidad: al ser un modelo "synthetic", la calidad depende del modelo generador (GPT-4o) y de la version de Europarl usada; no se documenta el pipeline completo de limpieza en la informacion disponible.
- No se recomienda usarlo como unico sistema de traduccion en dominios sensibles (legal, medico) sin revision humana.

## Enlaces
- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-synthetic-en-ka
- Articulo: https://arxiv.org/abs/2505.14423
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset de evaluacion FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
