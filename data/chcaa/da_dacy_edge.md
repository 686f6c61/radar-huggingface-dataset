# chcaa/da_dacy_edge

## Resumen

DaCy edge es un pipeline de procesamiento del lenguaje natural para danés, distribuido como modelo de spaCy y desarrollado por el Centre for Humanities Computing de la Universidad de Aarhus (Johana Mayerova, Mikkel Krøjer Svendsen y Kenneth Enevoldsen). Forma parte del marco DaCy, que agrupa pipelines de anotación lingüística para danés, y su variante "edge" está optimizada para inferencia eficiente en CPU, lo que la hace apta para despliegues de bajo coste y entornos sin GPU.

El modelo realiza las tareas clásicas de un pipeline lingüístico: tokenización, etiquetado morfológico y de categorías gramaticales (POS), lematización, análisis de dependencias y reconocimiento de entidades nombradas (NER). No es un modelo generativo ni un LLM: es un conjunto de componentes estadísticos de spaCy entrenados sobre corpus daneses de referencia, como UD Danish DDT v2.18, DaNE y DaCoref.

Su relevancia actual reside en que ofrece una alternativa ligera y de licencia Apache 2.0 para el preprocesado lingüístico de danés en producción, con métricas declaradas por el autor en el model-index y sin dependencia de aceleradores hardware. La versión documentada en la model card es la 0.3.0, mientras que la ficha interna del pipeline indica la versión 1.0.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de spaCy (tok2vec, morphologizer, parser, lemmatizer, senter, attribute_ruler, ner) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por documento, sin ventana fija declarada) |
| Tipos de cuantizacion | no disponible (modelo estadístico de spaCy, no se distribuye en formatos cuantizados) |
| Idiomas soportados | danés (da) |
| Licencia | Apache-2.0 |
| Formato de pesos | modelo de spaCy (spacy >=3.8.14,<3.9.0); no se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento

El pipeline combina componentes de spaCy organizados en cadena: `tok2vec` como extractor de representaciones compartidas, `morphologizer` para etiquetas POS y rasgos morfológicos, `parser` para dependencias, `lemmatizer` para lemas, `senter` para segmentación de oraciones, `attribute_ruler` para reglas y `ner` para entidades. El modelo no incluye vectores estáticos (0 claves, 0 vectores, 0 dimensiones), de modo que la información léxica proviene del tok2vec entrenado y de las reglas del attribute ruler.

Los datos de entrenamiento declarados son UD Danish DDT v2.18 (Johannsen, Martínez Alonso y Plank), DaCoref (Buch-Kromann) y DaNE (Hvingelby et al.). La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO; para un pipeline de anotación supervisada estos procedimientos no resultan de aplicación habitual. La innovación principal de la variante edge es la eficiencia en CPU, no una arquitectura novedosa.

## Capacidades

- Tokenización y segmentación de oraciones en danés.
- Etiquetado de categorías gramaticales (UPOS) y rasgos morfológicos (UFeats).
- Lematización.
- Análisis de dependencias sintácticas (arcos etiquetados y no etiquetados).
- Reconocimiento de entidades nombradas (NER) con esquema de etiquetas de DaNE.
- Aplicación de reglas lingüísticas mediante attribute ruler.
- Inferencia eficiente en CPU, sin necesidad de GPU.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento extendido.
- Monolingüe: únicamente danés.

## Casos de uso

- Preprocesado de corpus daneses para investigación lingüística: el pipeline genera anotaciones morfológicas, sintácticas y de entidades en un solo paso, lo que permite construir treebanks y estudios de frecuencia léxica con salida compatible con el formato de Universal Dependencies.
- Enriquecimiento de datos para búsqueda y recuperación: la lematización y el etiquetado POS permiten normalizar consultas y documentos en danés antes de indexarlos en un motor de búsqueda, mejorando la coincidencia entre formas flexivas.
- Extracción de entidades en documentos administrativos: el componente NER identifica personas, organizaciones y lugares en textos oficiales daneses, útil para clasificación y archivado automatizado.
- Análisis de opiniones y reseñas: la segmentación de oraciones y el etiquetado gramatical facilitan la extracción de sujetos, predicados y modificadores en reseñas de productos o servicios en danés.
- Moderación y filtrado de contenido en plataformas: el análisis de dependencias ayuda a detectar patrones sintácticos y entidades en mensajes de usuario, como base para reglas de moderación.
- Despliegue en entornos sin GPU: al estar optimizado para CPU, puede ejecutarse en contenedores pequeños, funciones serverless o dispositivos de borde para anotar flujos de texto en tiempo casi real.
- Anonimización asistida: la detección de entidades nombradas sirve como primer paso para localizar nombres de personas y organizaciones que deban seudonimizarse en conjuntos de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Metrica | Valor | Dataset |
|---|---|---|---|
| NER | Precision | 0.744 | DaNE (test) |
| NER | Recall | 0.7081 | DaNE (test) |
| NER | F Score | 0.7256 | DaNE (test) |
| POS | UPOS Accuracy | 0.9453 | UD Danish DDT (test, da_ddt) |
| Morfologia | UFeats Accuracy | 0.9338 | UD Danish DDT (test, da_ddt) |
| Lematizacion | Lemma Accuracy | 0.9427 | UD Danish DDT (test, da_ddt) |
| Dependencias | UAS | 0.8101 | UD Danish DDT (test, da_ddt) |
| Dependencias | LAS | 0.7606 | UD Danish DDT (test, da_ddt) |
| Segmentacion | Sentences F-Score | 0.9456 | UD Danish DDT (test, da_ddt) |

No se han publicado en la informacion disponible resultados comparativos con otros pipelines de danés.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU y no requiere GPU.
- GPU recomendadas: no necesarias; cualquier GPU compatible con spaCy podría acelerar el proceso, pero no es un requisito.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0.0 GB y no incluye vectores estáticos, por lo que la huella de memoria es reducida.
- Opciones de despliegue: spaCy (versión >=3.8.14,<3.9.0) y el paquete DaCy; no se distribuye en formatos GGUF ni para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de pipeline.
- Latencia y throughput: no disponibles en la información proporcionada; la variante edge está orientada a eficiencia en CPU, pero no se declaran cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| da_dacy_edge | Pipeline spaCy (token-classification) | da | no disponible | Apache-2.0 | Hugging Face, repo DaCy |
| Otros pipelines DaCy (variantes large/medium) | Pipeline spaCy | da | no disponible | Apache-2.0 | Hugging Face, repo DaCy |
| Modelos daneses de la familia DaCy basados en transformers | Transformer | da | no disponible | según variante | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento de las alternativas que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo monolingüe: solo procesa danés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de errores en NER: el F Score declarado de 0.7256 indica una tasa apreciable de falsos positivos y negativos, especialmente en entidades poco frecuentes o ambiguas.
- Dependencias sintácticas moderadas: un LAS de 0.7606 implica que aproximadamente una de cada cuatro relaciones etiquetadas es incorrecta en el conjunto de test.
- Sin vectores estáticos: la ausencia de representaciones léxicas preentrenadas puede limitar la generalización a vocabulario fuera de dominio.
- Sesgos: la model card no documenta evaluaciones de sesgo; el marco DaCy menciona guías sobre sesgos y robustez, pero no se aportan resultados concretos para esta variante.
- Alucinación: no aplica en el sentido generativo, pero pueden producirse anotaciones incorrectas que se propaguen a sistemas posteriores.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; conviene revisar las licencias de los corpus de entrenamiento (UD, DaNE, DaCoref) si se redistribuyen datos derivados.
- Caveat de producción: la model card interna indica versión 1.0.0 mientras que el model-index referencia 0.3.0; conviene verificar la versión efectiva antes de desplegar.
- Requiere una versión concreta de spaCy (>=3.8.14,<3.9.0), lo que puede condicionar el resto del stack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chcaa/da_dacy_edge
- Repositorio DaCy: https://github.com/centre-for-humanities-computing/Dacy
- Documentación DaCy: https://centre-for-humanities-computing.github.io/DaCy/
- Centre for Humanities Computing, Universidad de Aarhus: https://chc.au.dk/
- UD Danish DDT v2.18: https://github.com/UniversalDependencies/UD_Danish-DDT
- Dataset DaNE: https://huggingface.co/datasets/alexandrainst/dane
- Dataset DaCoref: https://huggingface.co/datasets/alexandrainst/dacoref
- Dataset DaCy Data: https://huggingface.co/datasets/chcaa/dacy-data
