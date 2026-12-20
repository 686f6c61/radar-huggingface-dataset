# BeitTigreAI/tigre-upos-mmbert-base-tigtb-v1.0

## Resumen

Tigre UPOS tagger es un modelo de etiquetado de partes de la oracion (POS tagging) para tigre (ትግሬ, ISO 639-3 `tig`), lengua semitica de Eritrea escrita en alfabeto ge'ez. Lo desarrolla BeitTigreAI y consiste en un fine-tuning de `jhu-clsp/mmBERT-base` sobre las 1.531 frases del treebank UD_Tigre-TigTB v1.0, el primer treebank Universal Dependencies de esta lengua. El modelo asigna a cada palabra una de las 17 etiquetas UPOS definidas por Universal Dependencies.

El modelo es relevante porque el tigre es una lengua de bajos recursos con practicamente nula cobertura en herramientas de PLN, y este checkpoint proporciona una linea base reproducible para preanotacion de corpus, analisis morfosintactico y filtrado de datos. Con 307,5 millones de parametros y arquitectura ModernBERT multilingue, alcanza un 93,04 % de exactitud UPOS en validacion cruzada de 5 folds, por delante de XLM-R base (91,89 %) y de la linea base de etiqueta mas frecuente (78,20 %).

La licencia es CC BY-SA 4.0, heredada del treebank de entrenamiento, lo que impone obligaciones de atribucion y share-alike en usos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (base: `jhu-clsp/mmBERT-base`) con cabeza de clasificacion de tokens |
| Parametros totales | 307.543.313 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | tigre (`tig`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder multilingue basado en la familia ModernBERT, y anade una cabeza de clasificacion de tokens con 17 etiquetas UPOS. El entrenamiento se realizo sobre las 1.531 frases (18.105 palabras sintacticas) de UD_Tigre-TigTB v1.0, con una alineacion palabra-subtoken basada en offsets de caracteres: las palabras se unen con espacios, cada pieza se mapea a su palabra y solo la primera pieza de cada palabra lleva la etiqueta, ignorando el resto en la funcion de perdida.

Los hiperparametros documentados son: tasa de aprendizaje 5e-5, planificador lineal con 10 % de warmup, weight decay 0,01, tamano de batch 16, 10 epocas, semilla 42 y precision bf16. No se documenta uso de RLHF, DPO ni datos adicionales fuera del treebank. Una innovacion practica destacable es que el modelo espera frases ya segmentadas en palabras sintacticas UD (cliticos y afijos con funcion sintactica separados), y la model card advierte que alimentar palabras ortograficas sin segmentar reduce la precision; se sugiere usar el analizador morfologico `tigmorph` para la segmentacion.

## Capacidades

- Etiquetado UPOS de palabras en tigre con las 17 etiquetas Universal Dependencies (PUNCT, CCONJ, ADP, SCONJ, AUX, VERB, NOUN, DET, PRON, ADV, NUM, ADJ, PROPN, PART, INTJ, X, SYM).
- Salida con puntuacion de confianza por palabra, util para revision humana selectiva.
- Procesamiento de frases en alfabeto ge'ez (etiopico) a nivel de subpalabra (silabas).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes: es un modelo exclusivamente discriminativo de token classification.
- No es multilingue: esta especializado en tigre, aunque hereda el tokenizador multilingue de mmBERT.

## Casos de uso

- Preanotacion de corpus para treebanks: el modelo etiqueta frases nuevas de tigre y los anotadores corrigen la salida, reduciendo el coste de anotacion manual en una lengua sin recursos.
- Linea base para investigacion en PLN de tigre: permite comparar futuros modelos o tecnicas de segmentacion contra un resultado reproducible (93,04 % de exactitud en validacion cruzada).
- Filtrado y analisis de corpus: etiquetar grandes colecciones de texto en tigre para extraer estadisticas de clases de palabras, detectar nombres propios o separar contenido por categoria gramatical.
- Componente en pipelines de PLN: integrar el etiquetador como paso previo a analisis sintactico, extraccion de entidades o lematizacion en herramientas para tigre.
- Revision asistida con umbral de confianza: la model card indica que las palabras con confianza ≥ 0,97 son correctas aproximadamente el 97 % de las veces, y que marcar las palabras por debajo de 0,95 senala cerca del 5 % de las palabras y captura alrededor del 45 % de los errores, lo que permite priorizar la revision humana.
- Normalizacion y control de calidad de datos: detectar anomalias de etiquetado o segmentacion en corpus existentes comparando la salida del modelo con anotaciones previas.
- Investigacion linguistica comparada: estudiar distribuciones de categorias gramaticales en tigre y compararlas con lenguas semiticas relacionadas como el tigrina.

## Benchmarks y rendimiento

Validacion cruzada de 5 folds sobre las 1.531 frases de TigTB (cada frase se evalua exactamente una vez; en cada fold aproximadamente el 70 % de las frases se usa para entrenamiento y el 10 % para early stopping; mismas condiciones para todos los modelos):

| Modelo | Exactitud UPOS (media ± desviacion) | Rango entre folds |
|---|---|---|
| mmBERT-base (base de este modelo) | 93,04 ± 0,26 | 92,69–93,42 |
| mmBERT-small | 92,66 ± 0,27 | 92,33–93,00 |
| XLM-R base | 91,89 ± 0,63 | 91,40–92,79 |
| Linea base de etiqueta mas frecuente | 78,20 ± 0,38 | 77,58–78,55 |

F1 por etiqueta para mmBERT-base, agregado sobre todos los folds:

| Etiqueta | F1 | Soporte | Etiqueta | F1 | Soporte |
|---|---|---|---|---|---|
| PUNCT | 1,000 | 2211 | DET | 0,932 | 1400 |
| CCONJ | 0,988 | 780 | PRON | 0,878 | 632 |
| ADP | 0,968 | 1798 | ADV | 0,860 | 610 |
| SCONJ | 0,959 | 1464 | NUM | 0,836 | 95 |
| AUX | 0,950 | 832 | ADJ | 0,785 | 976 |
| VERB | 0,941 | 2706 | PROPN | 0,752 | 345 |
| NOUN | 0,916 | 4222 | PART | 0,529 | 25 |

INTJ (8 ejemplos), X (1) y SYM (0) son demasiado raras en los datos de entrenamiento para ser predichas. La model card advierte explicitamente de que no se debe evaluar este modelo sobre UD_Tigre-TigTB, ya que se entreno con todo el treebank y cualquier puntuacion resultaria inflada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp32 (307,5 M de parametros, tamano de repo 1,3 GB); en bf16/fp16 alrededor de 0,6 GB, mas memoria para activaciones y el tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4070 o RTX 4090, y tambien en A100/H100 aunque estas son sobredimensionadas para el modelo.
- Cabe en GPU consumer y en CPU: si, es un modelo pequeno de 307 M de parametros.
- Opciones de despliegue: `transformers` (libreria documentada), pipeline de `token-classification` (aunque la model card advierte de que no agrupa bien las subpalabras ge'ez en palabras y recomienda la funcion personalizada del ejemplo), y servidores compatibles con endpoints de Hugging Face (`endpoints_compatible` en los tags). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud UPOS en TigTB (CV 5 folds) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tigre UPOS tagger (mmBERT-base, este modelo) | 307,5 M | no disponible (ejemplo con truncado a 1024) | 93,04 % | CC BY-SA 4.0 | Hugging Face (`BeitTigreAI/tigre-upos-mmbert-base-tigtb-v1.0`) |
| mmBERT-small (fine-tune sobre TigTB) | no disponible | no disponible | 92,66 % | MIT (base) | no disponible como checkpoint publico |
| XLM-R base (fine-tune sobre TigTB) | no disponible | no disponible | 91,89 % | MIT (base) | no disponible como checkpoint publico |
| Linea base de etiqueta mas frecuente | n/a | n/a | 78,20 % | n/a | n/a |

No se han identificado en la informacion proporcionada otros etiquetadores POS publicos para tigre con los que comparar directamente.

## Limitaciones y advertencias

- Adjetivos frente a sustantivos: los adjetivos derivados en -ት/-ያት (por ejemplo ሸዕብየት, ሐማስየት) se etiquetan a menudo como NOUN.
- Nombres propios: el alfabeto ge'ez no tiene mayusculas, por lo que los nombres no vistos (especialmente extranjeros) se etiquetan frecuentemente como NOUN, y algunos prestamos se etiquetan como PROPN.
- Dominio: TigTB contiene mayoritariamente frases traducidas (datos SMOL ingles-tigre y ejemplos de UD_Tigrinya-TiTB); la exactitud en otros generos, convenciones ortograficas o dialectos puede ser menor.
- Tokenizador: el tokenizador de mmBERT carece de piezas ge'ez multisilabicas, por lo que el modelo lee el tigre silaba a silaba, lo que limita la precision en palabras largas.
- Segmentacion de entrada: el modelo espera palabras sintacticas UD ya segmentadas; usar palabras ortograficas sin segmentar reduce la precision.
- Evaluacion contaminada: el modelo se entreno con todo UD_Tigre-TigTB, por lo que no debe evaluarse sobre ese treebank; cualquier cifra sobre el mismo estara inflada.
- Clases raras: INTJ, X y SYM no se predicen de forma fiable por falta de ejemplos.
- Licencia: CC BY-SA 4.0 impone atribucion y compartir igual; el uso comercial es posible pero con obligaciones de share-alike sobre obras derivadas, lo que debe revisarse antes de integrarlo en productos propietarios.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de etiquetado erroneo con confianza alta en dominios fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeitTigreAI/tigre-upos-mmbert-base-tigtb-v1.0
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Treebank UD_Tigre-TigTB: https://github.com/UniversalDependencies/UD_Tigre-TigTB
- Universal Dependencies (etiquetas UPOS): https://universaldependencies.org/u/pos/
- Analizador morfologico tigmorph: https://huggingface.co/spaces/BeitTigreAI/tigmorph
- Paper mmBERT (arXiv): https://arxiv.org/abs/2509.06888
