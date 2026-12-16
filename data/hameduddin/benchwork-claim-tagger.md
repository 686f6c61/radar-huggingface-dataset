# hameduddin/benchwork-claim-tagger

## Resumen

`benchwork-claim-tagger` es un etiquetador morfosintáctico (POS tagging, token classification) en inglés especializado en el lenguaje de las reivindicaciones de patentes. Lo desarrolla el usuario `hameduddin` y se distribuye en Hugging Face con licencia Apache 2.0. A diferencia de los taggers generalistas, está entrenado para resolver los errores sistemáticos que Stanza o spaCy cometen sobre legalese de patentes (`said`, `wherein`, `comprising`, `means`) y sobre compuestos participio-sustantivo como `sliding friction` o `printed circuit`.

Técnicamente no es un transformer: es un averaged perceptron de enteros con etiquetado Penn Treebank, pesos `Int32` multiplicados por 10.000 y desempate alfabético determinista. Esto le permite producir etiquetas 100 % idénticas bit a bit entre Python y Swift en cualquier sistema operativo, sin PyTorch, sin Core ML y sin GPU. El repositorio de Hugging Face ocupa 0,0 GB porque los pesos binarios (`claim-tagger.b64`, 30,3 MB, formato `PTCT` v1) se almacenan fuera del árbol Git.

Su relevancia es de nicho pero clara: para pipelines de análisis de patentes, extracción de elementos de reivindicación y herramientas de revisión legal, un tagger determinista y ligero que supera a modelos grandes en el dominio específico evita dependencias pesadas y garantiza reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Averaged perceptron de enteros (no transformer, no red neuronal profunda) |
| Parametros totales | No disponible (pesos en formato `PTCT` v1, fichero de 30,3 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (etiquetado token a token, sin ventana de contexto declarada) |
| Tipos de cuantizacion | No aplica: pesos enteros `Int32` con factor de escala 10.000 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `PTCT` v1 en base64 (`claim-tagger.b64`, 30,3 MB) |

## Arquitectura y entrenamiento

El modelo es un averaged perceptron multiclase para etiquetado secuencial con el conjunto de etiquetas Penn Treebank. La inferencia se ejecuta en aritmética entera pura: los pesos son `Int32` multiplicados por 10.000 y el desempate entre puntuaciones se resuelve de forma alfabética determinista. Esta decisión de diseño garantiza que la salida sea idéntica bit a bit entre la implementación en Python y la implementación en Swift, sin depender de runtime de PyTorch, Core ML ni aceleración por GPU.

El entrenamiento se documenta en el repositorio con una receta denominada `L3 R1–R13` y un conjunto de datos derivado de USPTO con partición family-disjoint que cubre el periodo 1976–2026. El autor menciona atribución a datos de USPTO y a un modelo profesor en `THIRD-PARTY-NOTICES.md`, pero el número exacto de tokens de entrenamiento, la composición detallada del dataset y si hubo fases de ajuste adicional no están disponibles en la información proporcionada. La variante publicada aplica poda de pesos con umbral `|w| >= 2`.

## Capacidades

- Etiquetado POS de tokens en inglés con el inventario Penn Treebank, orientado a reivindicaciones de patentes.
- Resolución de casos de legalese de patentes que los taggers generalistas fallan: `said`, `wherein`, `comprising`, `means`.
- Etiquetado correcto de compuestos participio-sustantivo (`sliding friction`, `printed circuit`).
- Inferencia determinista con salida idéntica bit a bit entre Python y Swift.
- Ejecución en aritmética entera sin dependencias externas (`zero-dependency`), sin GPU y sin frameworks de deep learning.
- Interfaz de línea de comandos (`benchwork-claim-tagger`) y API Python (`ClaimTagger.load`, `ClaimTagger.from_pretrained`).
- API Swift mediante SwiftPM (`BenchworkClaimTagger`, `ClaimTagger(contentsOf:)`).
- Descarga automática desde Hugging Face Hub mediante el extra `benchwork-claim-tagger[hub]`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador de tokens, no un modelo generativo.

## Casos de uso

- Extracción de elementos de reivindicación en pipelines de análisis de patentes: el tagger identifica verbos, sustantivos y modificadores en cada reivindicación, lo que permite segmentar preamble, transitional phrase y body con reglas sintácticas fiables.
- Preprocesado para búsqueda y recuperación sobre corpus de patentes: al etiquetar correctamente `means`, `wherein` y `said`, se pueden construir índices y filtros sintácticos que los taggers generalistas degradan.
- Herramientas de revisión de redacción de reivindicaciones: detección de usos inconsistentes de términos (`said` sin antecedente claro, `means-plus-function`) a partir de las etiquetas POS y de las dependencias que se derivan de ellas.
- Análisis de libertad de operación y mapeo de componentes: la identificación fiable de compuestos técnicos (`printed circuit`, `sliding friction`) mejora la extracción de entidades y términos técnicos en informes de patent landscape.
- Integración en aplicaciones Swift nativas (macOS/iOS) para revisión legal offline: al ser cero dependencias y determinista, se puede empaquetar en una app de escritorio sin incluir PyTorch ni Core ML.
- Reproducibilidad en auditoría legal: la salida idéntica bit a bit entre plataformas permite certificar que un pipeline de etiquetado produce siempre el mismo resultado, requisito habitual en flujos con trazabilidad.
- Etiquetado de corpus para entrenar o evaluar otros modelos: sirve como anotador débil de alta precisión en el dominio de patentes (96,04 % exacto en el gold set `g2`) para generar datos de entrenamiento de modelos mayores.

## Benchmarks y rendimiento

Evaluación sobre el gold set de reivindicaciones reservado `g2` (2.372 tokens):

| Modelo | Exact POS | Ambiguous-Tolerant | Verb / Non-Verb |
|---|---:|---:|---:|
| Stanza 1.11 | 89,5 % | 91,5 % | 76,3 % |
| spaCy `en_core_web_trf` | 91,5 % | 94,2 % | 75,7 % |
| benchwork-claim-tagger (podado `\|w\| >= 2`) | 96,04 % | 98,5 % | 93,9 % |

En el gold set de desarrollo `g1` (2.537 tokens) el modelo alcanza un 97,99 % exacto. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM: 0 GB. La inferencia es en CPU con aritmética entera.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier CPU consumer, incluidos dispositivos móviles y embebidos.
- Huella en disco: fichero de pesos de 30,3 MB en formato `PTCT` v1 base64.
- Opciones de despliegue: paquete Python (`pip install -e .`), CLI `benchwork-claim-tagger`, SwiftPM (`BenchworkClaimTagger`) y descarga desde Hugging Face Hub con el extra `[hub]`. No aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un perceptron de enteros sin framework, la latencia esperada es de microsegundos por token en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Exact POS en `g2` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| benchwork-claim-tagger | Averaged perceptron entero | No disponible (30,3 MB de pesos) | No disponible | 96,04 % | Apache 2.0 | Hugging Face + repo propio |
| Stanza 1.11 | Red neuronal (BiLSTM/transformer) | No disponible en la informacion | No disponible | 89,5 % | No disponible en la informacion | Librería Stanza |
| spaCy `en_core_web_trf` | Transformer | No disponible en la informacion | No disponible | 91,5 % | No disponible en la informacion | Librería spaCy |

La comparativa se limita a los tres sistemas evaluados por el autor en el mismo gold set. No hay datos de otros taggers especializados en patentes en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo no cubre otros idiomas.
- Dominio restringido: está entrenado para reivindicaciones de patentes; su rendimiento fuera de ese registro (texto general, conversación, código) no está documentado y previsiblemente será inferior al de taggers generalistas.
- No es un modelo generativo: no produce texto, no razona, no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de etiquetado erróneo en construcciones no vistas durante el entrenamiento.
- Los pesos no están en el repositorio de Hugging Face (tamaño 0,0 GB): el autor indica que se publican en Hugging Face Hub o en GitHub Releases, por lo que hay que verificar su disponibilidad antes de integrar.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye un descargo explícito: las etiquetas POS son metadatos lingüísticos para herramientas de NLP y flujo de trabajo, y no constituyen asesoramiento legal.
- El dataset de entrenamiento deriva de USPTO y de un modelo profesor; las condiciones de atribución están en `THIRD-PARTY-NOTICES.md` y deben revisarse antes de uso en producción.
- El número de descargas y likes en Hugging Face es 0, lo que indica que el modelo es reciente y no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hameduddin/benchwork-claim-tagger
- Documentación del modelo: `docs/MODEL-CARD.md` (en el repositorio del autor)
- Documentación del dataset: `docs/DATASET-CARD.md` (en el repositorio del autor)
- Guía de anotación POS para reivindicaciones: `docs/tagging-guideline.md` (en el repositorio del autor)
- Script de serialización de pesos: `scripts/build-claim-tagger` (en el repositorio del autor)
- Atribución de datos y modelo profesor: `THIRD-PARTY-NOTICES.md` (en el repositorio del autor)
- Guía de contribución: `CONTRIBUTING.md` (en el repositorio del autor)
