# LaMOP/la_core_web_lg_ner_finetuned

## Resumen

`la_core_web_lg_ner_finetuned` es un modelo spaCy de reconocimiento de entidades nombradas (NER) especializado en latin, desarrollado por LaMOP sobre el modelo base `latincy/la_core_web_lg` (version 3.9.6). Se trata de un fine-tune del componente `ner` orientado a documentos historicos, en particular cartas y transcripciones medievales, con el objetivo de extraer personas y lugares de forma fiable en textos latinos.

El modelo resuelve un problema concreto: los pipelines NER genericos rinden mal sobre latin historico, con un F1 global de apenas 0,3170 en el pipeline dedicado previo al fine-tune. Tras el ajuste, el modelo alcanza un F1 global de 0,9359 sobre 544 documentos de validacion, con F1 de 0,9505 en `PERSON` y 0,9145 en `LOC`. Es relevante para proyectos de humanidades digitales que necesitan procesar corpus diplomaticos y cartularios a escala.

El modelo conserva el vocabulario y los 200 000 vectores estaticos de 300 dimensiones del modelo base, pero utiliza el tokenizer estandar de spaCy para latin en lugar del tokenizer normalizador de LatinCy, lo que preserva el texto original y los offsets de caracteres. El repositorio ocupa 0,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline spaCy con componente `ner` (transformer de tokens sobre embeddings estaticos de 300 dimensiones) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por la segmentacion estandar de spaCy) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Latin (`la`) |
| Licencia | MIT |
| Formato de pesos | Directorio de modelo spaCy (no safetensors ni GGUF) |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| Version del modelo | 3.9.6.1 |
| Modelo base | `latincy/la_core_web_lg` 3.9.6 |
| Biblioteca | spaCy |
| Componente incluido | `ner` unicamente |
| spaCy requerido | `>=3.8.21,<3.9.0` |
| Entorno de validacion | Python 3.13.5, spaCy 3.8.21 |
| Tamano del repositorio | 0.3 GB |
| Vectores estaticos | 200 000 vectores de 300 dimensiones (heredados del modelo base) |

## Arquitectura y entrenamiento

El modelo es un pipeline spaCy cuyo unico componente es `ner`. Se inicializa a partir del componente NER, el vocabulario y los 200 000 vectores estaticos de 300 dimensiones de `latincy/la_core_web_lg` 3.9.6, y solo se fine-tunean los pesos del componente NER; el resto del modelo base permanece inalterado. La arquitectura subyacente es la del reconocimiento de entidades de spaCy, que combina representaciones de tokens con una cabeza de clasificacion por token, sin mecanismos de atencion de contexto largo propios de los LLM.

El entrenamiento se realizo sobre datos historicos del corpus **HOME-Alcar: Aligned and Annotated Cartularies** (Stutzmann, Torres Aguilar, Chaffenet et al., 2021, Zenodo, DOI 10.5281/zenodo.5600884) junto con datos sinteticos. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni sobre el uso de tecnicas de RLHF o DPO, que no aplican a un modelo de este tipo.

La innovacion tecnica destacable es el cambio de tokenizer: frente al tokenizer de LatinCy, que normaliza ligaduras, acentos, macrones y las equivalencias `v` → `u` y `j` → `i`, este modelo emplea el tokenizer estandar de spaCy para latin, preservando el texto fuente y sus offsets de caracteres. Esto lo hace adecuado para anotacion sobre transcripciones originales, aunque implica que no es intercambiable con el modelo LatinCy original.

## Capacidades

- Reconocimiento de entidades nombradas en latin historico con tres etiquetas: `PERSON`, `LOC` y `NORP`.
- Especializacion en `PERSON` y `LOC`, con F1 de 0,9505 y 0,9145 respectivamente en validacion.
- Soporte de `NORP` (grupos nacionales, religiosos o politicos) sin especializacion declarada.
- Preservacion del texto original y de los offsets de caracteres gracias al tokenizer estandar de spaCy.
- Extraccion de entidades sobre documentos medievales, cartas y cartularios.
- Integracion directa en pipelines de spaCy mediante `spacy.load`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.

## Casos de uso

- Extraccion de personas y lugares en cartularios medievales: el modelo procesa transcripciones diplomaticas y devuelve entidades `PERSON` y `LOC` con offsets exactos sobre el texto original, lo que permite enlazar las menciones con ediciones criticas sin perder la correspondencia con la fuente.
- Construccion de indices onomasticos y toponimicos: al preservar los offsets de caracteres, los resultados pueden volcarse directamente a bases de datos de prosopografia o de lugares para generar indices navegables de corpus historicos.
- Enriquecimiento de ediciones digitales: integrado en un pipeline de publicacion de textos latinos, el modelo anade marcas de entidades a las transcripciones para su visualizacion en visores web o en formatos TEI.
- Analisis de redes sociales historicas: la extraccion sistematica de `PERSON` y `LOC` sobre un corpus de cartas permite construir grafos de relaciones entre individuos y lugares a partir de la coocurrencia de entidades.
- Busqueda semantica sobre archivos historicos: las entidades extraidas pueden indexarse para permitir consultas del tipo "documentos que mencionan a Fulco Nerra" o "cartas emitidas en Sancti Germani" sin depender de busqueda literal.
- Limpieza y normalizacion de corpus para investigacion: el modelo sirve como paso previo de anotacion automatica en proyectos de humanidades digitales que necesitan etiquetar grandes volumenes de texto latino antes de una revision manual.
- Procesamiento por lotes en entornos de investigacion: al ser un pipeline spaCy ligero (repositorio de 0,3 GB) y con licencia MIT, puede ejecutarse en CPU sobre corpus de miles de documentos sin requerir GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 544 documentos de validacion (HOME-Alcar y datos sinteticos de validacion). Los valores no estan verificados de forma independiente (`verified: false`).

Comparativa antes y despues del fine-tune:

| Metrica | Pipeline dedicado antes del fine-tune | Modelo final |
|---|---:|---:|
| Precision global | 0,2958 | 0,9331 |
| Recall global | 0,3415 | 0,9387 |
| F1 global | 0,3170 | 0,9359 |
| F1 `PERSON` | 0,3718 | 0,9505 |
| F1 `LOC` | 0,1592 | 0,9145 |

Resultados finales por etiqueta:

| Etiqueta | Precision | Recall | F1 |
|---|---:|---:|---:|
| `PERSON` | 0,9490 | 0,9520 | 0,9505 |
| `LOC` | 0,9099 | 0,9192 | 0,9145 |

Metricas globales declaradas en el model-index: precision 0,9330767321, recall 0,9386709968, F1 0,9358655044.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un pipeline spaCy con embeddings estaticos y puede ejecutarse en CPU.
- GPU recomendadas: no se requieren GPU; cualquier CPU moderna es suficiente para inferencia por lotes.
- Cabe en GPU consumer: si, aunque no es necesario; el repositorio de 0,3 GB y los 200 000 vectores de 300 dimensiones ocupan del orden de cientos de MB en memoria.
- Opciones de despliegue: `spacy.load` desde el Hugging Face Hub (via `snapshot_download`) o desde un directorio local; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LaMOP/la_core_web_lg_ner_finetuned` | No disponible | No disponible | F1 global 0,9359 (validacion propia) | MIT | Hugging Face |
| `latincy/la_core_web_lg` | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otros modelos NER para latin | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base `latincy/la_core_web_lg`, del que este modelo hereda vocabulario y vectores. Las diferencias clave son: este modelo solo incluye el componente `ner`, usa el tokenizer estandar de spaCy para latin (preservando offsets) y esta especializado en documentos historicos. No se dispone de datos de benchmarks de alternativas para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- El modelo esta especializado en latin historico cercano a los datos de entrenamiento (cartas y transcripciones medievales); su rendimiento fuera de ese dominio no esta documentado.
- Solo se ha fine-tuneado el componente `ner`; no incluye el resto de componentes del pipeline LatinCy original.
- La etiqueta `NORP` no esta especializada y no se reportan metricas para ella.
- No es intercambiable con `latincy/la_core_web_lg` por las diferencias de tokenizacion (normalizacion de ligaduras, acentos, macrones, `v` → `u`, `j` → `i` en el modelo original).
- Las metricas declaradas tienen `verified: false`; no han sido verificadas de forma independiente.
- El modelo no genera texto ni razona; cualquier tarea fuera de la extraccion de entidades queda fuera de su alcance.
- Riesgo de alucinacion en el sentido de falsos positivos de entidades no cuantificado fuera del conjunto de validacion.
- La licencia MIT permite uso comercial, pero no se documentan restricciones adicionales sobre los datos de entrenamiento (HOME-Alcar) que el usuario deba considerar.
- Requiere spaCy `>=3.8.21,<3.9.0`; versiones fuera de ese rango pueden no ser compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LaMOP/la_core_web_lg_ner_finetuned
- Modelo base: https://huggingface.co/latincy/la_core_web_lg
- Corpus HOME-Alcar: https://doi.org/10.5281/zenodo.5600884
