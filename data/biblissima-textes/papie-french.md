# biblissima-textes/papie-french

## Resumen

pie-thunder-french es un modelo de etiquetado de secuencias (token classification) especializado en el procesamiento del frances antiguo (frm) y el frances medio (fro). Lo desarrolla el proyecto biblissima-textes, vinculado al ecosistema Biblissima y a la investigacion sobre corpus historicos franceses, y se distribuye bajo licencia CC-BY-4.0. No es un modelo generativo de lenguaje: es una herramienta de anotacion linguistica que produce lemas, categorias gramaticales (POS) y, en algunas variantes, rasgos morfologicos sobre texto historico.

El modelo resuelve un problema concreto: la anotacion automatica de textos medievales y premodernos, donde los modelos entrenados en frances moderno fallan por la evolucion ortografica y morfologica. Emplea una arquitectura BiRNN con decoder de copia (copy-decoder) que opera sobre entrada de bytes, lo que le permite manejar grafias no normalizadas sin depender de un vocabulario cerrado.

El repositorio contiene cuatro variantes empaquetadas en carpetas independientes: `old` (frances antiguo, lema y POS), `middle` (frances medio, ajustado desde la variante old), `old-morph` (anade siete rasgos morfologicos) y `middle-morph`. La libreria de carga es `pie-thunder` y el tamano total del repositorio es de 0,2 GB, lo que lo hace ligero y desplegable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRNN con copy-decoder, entrada a nivel de byte |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | frances antiguo (frm), frances medio (fro) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Tarea | token-classification (lematizacion, POS, morfologia) |
| Libreria | pie-thunder |
| Tamano del repositorio | 0,2 GB |
| Normalizacion de entrada | NFKC |

## Arquitectura y entrenamiento

El modelo es un BiRNN con decoder de copia que recibe bytes como entrada, disenado para lematizacion y etiquetado POS sobre grafias historicas. La variante `old` se entreno sobre OF3C (Old French Collective Corpus de la Ecole des chartes; Camps, Clerice, Duval, Kanaoka, Pinche 2021, arXiv:2109.11442) con 1,16 millones de tokens de entrenamiento y un split de 98 % train / 2 % dev. La variante `old-morph` parte de `old` por transferencia (warm-start) y se entrena sobre la build morfologica del mismo corpus con 486.000 tokens, anadiendo siete cabezas de rasgos (MODE, TEMPS, PERS, NOMB, GENRE, CAS, DEGRE).

Las variantes de frances medio (`middle` y `middle-morph`) se ajustan desde la variante `old` sobre mf-corpus (subcorpus mf1, mf4, mf6; unos 116.000 tokens, fechados entre 1300 y 1532), con particion por textos completos: 96.600 tokens de entrenamiento, 6.700 de desarrollo y 12.000 de test. `middle-morph` se ajusta directamente desde `old` y no desde `old-morph`, porque esta ultima opcion resulto peor (lema 0,910, numero 0,714). No consta uso de RLHF ni DPO: es un modelo supervisado de etiquetado. Los resultados corresponden a una unica ejecucion sin semillas multiples.

## Capacidades

- Lematizacion de palabras en frances antiguo y frances medio.
- Etiquetado POS con el tagset Pie (por ejemplo NOMcom, VERcjg).
- Anotacion morfologica en las variantes `-morph`: modo, tiempo, persona, numero, genero, caso y grado.
- Procesamiento de grafias historicas no normalizadas gracias a la entrada a nivel de byte.
- Anotacion por lotes de listas de palabras mediante `tagger.annotate([["word", "word"]])`.
- Soporte de multiples variantes seleccionables en carga (`old`, `middle`, `old-morph`, `middle-morph`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Edicion digital de textos medievales: anotar automaticamente lemas y categorias gramaticales de transcripciones para alimentar bases de datos filologicas y glosarios, aprovechando la precision de lema del 93,4 % en frances antiguo.
- Creacion de corpus anotados para investigacion: generar capas de lematizacion y POS sobre corpus de frances medio con particion por textos completos, adecuadas para estudios de linguistica historica.
- Enriquecimiento de bibliotecas digitales: procesar colecciones de textos de los siglos XIII a XVI para permitir busquedas por lema en lugar de por forma superficial.
- Analisis morfologico para estudios de evolucion linguistica: usar `old-morph` y `middle-morph` para extraer rasgos de caso, genero y numero y comparar su comportamiento entre periodos.
- Preanotacion asistida para filologos: generar una primera capa de etiquetas que el investigador revisa y corrige, reduciendo el trabajo manual sobre corpus de decenas de miles de tokens.
- Integracion en pipelines de humanidades digitales: al ser un modelo ligero (0,2 GB) y ejecutable en CPU, puede incorporarse a flujos de procesamiento por lotes de bibliotecas y archivos sin infraestructura GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (muestra de test NCA del corpus, 34.000 tokens para frances antiguo; split de test propio de 12.000 tokens para frances medio; ejecucion unica sin semillas):

| Variante | Metrica | Resultado |
|---|---|---|
| old | lemma_accuracy | 0,9344 |
| old | pos_accuracy | 0,9452 |
| middle | lemma_accuracy | 0,9236 |
| middle | pos_accuracy | 0,9445 |
| old-morph | lemma_accuracy | 0,9322 |
| old-morph | pos_accuracy | 0,9440 |
| old-morph | CAS_accuracy | 0,9408 |
| old-morph | DEGRE_accuracy | 0,9792 |
| old-morph | GENRE_accuracy | 0,9528 |
| old-morph | MODE_accuracy | 0,9886 |
| old-morph | NOMB_accuracy | 0,9672 |
| old-morph | PERS_accuracy | 0,9854 |
| old-morph | TEMPS_accuracy | 0,9855 |
| middle-morph | lemma_accuracy | 0,9200 |
| middle-morph | pos_accuracy | 0,9370 |
| middle-morph | CAS_accuracy | 0,9028 |
| middle-morph | DEGRE_accuracy | 0,9638 |
| middle-morph | GENRE_accuracy | 0,7681 |
| middle-morph | MODE_accuracy | 0,9586 |
| middle-morph | NOMB_accuracy | 0,7743 |
| middle-morph | PERS_accuracy | 0,9280 |
| middle-morph | TEMPS_accuracy | 0,9525 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 0,2 GB, por lo que cada variante cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) e incluso en entornos sin GPU.
- Opciones de despliegue: libreria `pie-thunder` mediante `from_pretrained`; no consta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de lematizacion y POS para frances antiguo y medio, ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Los resultados de frances medio no son comparables con los de frances antiguo: se miden sobre splits de test distintos y con distribuciones diferentes.
- Ejecucion unica sin semillas multiples: no se reporta varianza ni intervalos de confianza.
- En `middle-morph`, genero y numero son debiles (0,7681 y 0,7743) porque la etiqueta x confluye "no aplicable" y "no anotado".
- La variante `middle-morph` queda ligeramente por debajo de `middle` en lema y POS (0,9200 / 0,9370 frente a 0,9236 / 0,9445).
- La entrada debe normalizarse en NFKC antes de la inferencia.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar las condiciones de atribucion al proyecto y al corpus de origen.
- Riesgo de error en grafias muy alejadas del corpus de entrenamiento (OF3C y mf-corpus), con posible degradacion fuera de esos dominios.
- No se documentan sesgos especificos, pero al derivarse de corpus historicos puede heredar sesgos de seleccion editorial de las fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/biblissima-textes/papie-french
- Paper del corpus OF3C: https://arxiv.org/abs/2109.11442
