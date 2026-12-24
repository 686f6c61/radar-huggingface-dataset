# cycloevan/ransom-similarity

## Resumen

`cycloevan/ransom-similarity` es un conjunto de codificadores (encoders) basados en DistilBERT, entrenados para representar funciones de ensamblador normalizadas extraídas de ejecutables PE de Windows, tanto código nativo x86/x64 como CIL de .NET. El objetivo declarado es decidir si una muestra de ransomware es "recuperable", es decir, si existe un descifrador público para ella, comparando su representación con la de muestras recuperables conocidas. Lo publica el usuario cycloevan el 19 de diciembre de 2026 bajo licencia Apache 2.0.

El repositorio reúne varias etapas de entrenamiento: un tokenizador WordPiece de 8.192 tokens entrenado sobre el corpus de funciones, un modelo de preentrenamiento MLM de 49,8 M de parámetros, un encoder SimCSE de 49,2 M y dos variantes Siamese con un agregador Set Transformer de 21,5 M de parámetros adicionales. Además incluye dos pipelines heredados (clasificador de familias y clasificador binario benigno/ransomware) y los resultados brutos de evaluación en JSON.

Su relevancia práctica es limitada pero honesta: el propio autor advierte que se trata de artefactos de investigación y no de un detector. Los modelos Siamese colapsaron a nivel de PE (la versión v1 etiqueta todas las muestras de test como recuperables), por lo que las partes más reutilizables son los encoders de función `mlm/` y `simcse/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder de 6 capas y 768 dimensiones) con pooling por media para SimCSE; las variantes Siamese añaden un agregador Set Transformer y una cabeza de pares |
| Parametros totales | 49,8 M en `mlm/`; 49,2 M en `simcse/` y en los encoders Siamese; 49,2 M + 21,5 M en `siamese-v1/` y `siamese-v2/`; 51,3 M en `legacy/family-classifier-95/`; 51,2 M en `legacy/binary-classifier/` |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256 tokens por función como máximo en los modelos Siamese (hasta 256 funciones por ejecutable); en los encoders de función el límite es el propio de DistilBERT con `max_length=256` en los ejemplos de uso |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus es código ensamblador y CIL normalizado, no texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` por subcarpeta; `heads.safetensors` para el agregador y la cabeza de pares; `reference_db.npz` para la base de referencia) |

## Arquitectura y entrenamiento

Todos los modelos se inicializan desde `distilbert-base-uncased` y se reentrenan sobre un vocabulario específico de ensamblador normalizado. El tokenizador (`tokenizer/`) es un WordPiece de 8.192 tokens entrenado sobre el corpus de funciones, con 0 tokens desconocidos sobre 5.000 funciones de prueba. El preentrenamiento con objetivo de masked language modeling (`mlm/`) ajusta los embeddings a 8.192 tokens y se ejecuta durante 3 épocas, con 15 % de tokens enmascarados y un 5 % de los PE apartados: la pérdida de evaluación baja de 0,306 en el paso 1.000 a 0,069 (perplejidad 1,07). El encoder SimCSE (`simcse/`) se deriva de `mlm/` con entrenamiento contrastivo no supervisado y pooling por media; su pérdida de evaluación final es de 0,834 (0,873 en el paso 1.000).

Las variantes Siamese parten de `simcse/` y añaden un agregador tipo Set Transformer de 21,5 M de parámetros más una cabeza de pares (`bce_head.*`), que necesitan código propio del proyecto no incluido en el repositorio (las formas están en `model_config.json`). Los datos son 5.465 PE de Windows con funciones extraídas: 4.334 de ransomware (etiquetados `rec` o `norec` según haya descifrador) y 1.131 benignos. La partición es por PE con semilla 42 (3.935 de entrenamiento, 765 de validación y 765 de test), de modo que ningún PE aparece en dos particiones. Las funciones se obtienen con Ghidra para código nativo y con desensamblado de CIL para .NET, y las parejas de validación y test son 5.000 cada una (2.500 positivas y 2.500 negativas, omitidas las últimas por el corte de la model card). No se distribuyen las muestras, que son malware vivo.

## Capacidades

- Extracción de embeddings de funciones de ensamblador normalizado (una vez aplicado el normalizador propio del proyecto), con vectores de 768 dimensiones por función.
- Cálculo de similitud coseno entre funciones y, en las variantes Siamese, entre conjuntos de hasta 256 funciones de un mismo PE.
- Clasificación indirecta de muestras de ransomware como recuperables o no recuperables mediante comparación contra una base de referencia de 1.924 PE recuperables (96 familias) con hashes anonimizados (`ref-00000` en adelante).
- Clasificación heredada a nivel de función: 94 familias más benigno (`legacy/family-classifier-95/`, 95 etiquetas) y benigno/ransomware (`legacy/binary-classifier/`), ambas sin verificar.
- Soporte de tool calling, agentes y capacidad multilingüe: no disponible.
- Capacidades de visión, audio, razonamiento o modo de pensamiento: no disponibles (etiquetas think: no aplica).
- Preprocesamiento documentado: normalización que colapsa registros de 64/32/16/8 bits a `reg8`, `reg4`, `reg2`, `reg1`, registros vectoriales e x87/MMX a `regx`, `regf`, `regm`, `regs`, `regc`, direcciones hexadecimales largas, etiquetas `FUN_` de Ghidra e `IL_` de CIL a `[addr]`, constantes a `[const]`, cadenas a `[str]` e importaciones `imp._` a `[api]`. El token `[BB]` existe en el vocabulario pero el normalizador nunca lo emite.

## Casos de uso

- Triage de incidentes de ransomware: dado un ejecutable recuperable, el encoder SimCSE produce embeddings de sus funciones y se comparan por similitud coseno contra `reference_db.npz` para inferir si existe una utilidad pública de descifrado y orientar al equipo de respuesta antes de escalar.
- Búsqueda de muestras similares en una base de análisis: la base de referencia contiene 1.924 PE recuperables de 96 familias, lo que permite recuperar vecinos cercanos y asociar una muestra nueva a una familia conocida, siempre que se acepte que la etiqueta final es una aproximación.
- Clustering de funciones para ingeniería inversa: los embeddings de `simcse/` agrupan funciones con estructura parecida tras la normalización, útil para priorizar funciones de un binario grande o para construir firmas de rutinas criptográficas.
- Enriquecimiento de pipelines de análisis estático: los encoders son pequeños (49,2 M de parámetros) y se integran en un flujo que ya use Ghidra o un desensamblador CIL para generar el texto normalizado de cada función.
- Experimentación e investigación: el tokenizador de 8.192 tokens y el modelo MLM con perplejidad 1,07 servirán como punto de partida para tareas downstream de código binario, aunque el autor matiza que la baja perplejidad no implica buena separación de clases.
- Evaluación comparativa de metodologías de similitud binaria: el repositorio incluye particiones fijas por PE y 5.000 pares de test, así que sirve como banco de pruebas reproducible para técnicas de contraste o modelos de agregación de conjuntos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Modelo y nivel | Metrica | Valor |
|---|---|---:|
| `mlm/` | Pérdida de evaluación final | 0,069 (perplejidad 1,07) |
| `simcse/` | Pérdida contrastiva de evaluación final | 0,834 |
| `siamese-v1/`, pares de test (4.816 de 5.000 codificables, umbral coseno 0,9205) | Accuracy | 0,763 |
| `siamese-v1/`, pares de test | Precision | 0,719 |
| `siamese-v1/`, pares de test | Recall | 0,875 |
| `siamese-v1/`, pares de test | F1 | 0,789 |
| `siamese-v1/`, pares de test | MCC | 0,538 |
| `siamese-v1/`, pares de test | FPR | 0,352 |
| `siamese-v1/`, nivel de muestra (test) | F1 | 0,684 (baseline todo positivo: 0,685) |
| `siamese-v2/` | F1 de pares en validación | 0,668 (sin ejecución en test) |

Por cortes de `siamese-v1/` con el mismo umbral: en 2.445 pares rec–rec positivos el recall es 0,875 y en 1.264 pares rec–norec negativos la tasa de verdaderos negativos es 0,571; el corte rec–benigno queda truncado en lamodel card. Los pipelines heredados figuran como no verificados. No hay datos de MMLU, HumanEval ni GSM8K porque la tarea no es de lenguaje natural.

## Requisitos de hardware

- Cada encoder pesa aproximadamente entre 197 y 206 MB en precisión completa (49,2 a 51,3 M de parámetros), muy por debajo del tamaño total del repositorio de 1,4 GB, que acumula el tokenizador, `mlm/`, `simcse/`, las dos variantes Siamese, los pipelines heredados y los JSON de evaluación.
- Las cifras anteriores encajan con su carga en GPUs de consumo como una RTX 4090 (24 GB), una RTX 3090 o incluso GPUs de 8 GB, y con la ejecución en CPU para lotes pequeños.
- Para entrenamiento o fine-tuning con lotes grandes se recomienda A100 o H100 por throughput, aunque el tamaño no impone restricciones de memoria.
- Despliegue mediante la librería `transformers` (el ejemplo oficial usa `AutoTokenizer` y `AutoModel` con `subfolder`), en servidores de inferencia compatibles con modelos `endpoints_compatible`; no se documentan conversiones a GGUF ni guías de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. En la documentación solo se indica que los modelos Siamese codifican hasta 256 funciones de 256 tokens por ejecutable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cycloevan/ransom-similarity` (`simcse/`) | 49,2 M | 256 tokens por función | Pérdida contrastiva 0,834; F1 de pares Siamese v1 0,789 | Apache 2.0 | Hugging Face |
| `distilbert/distilbert-base-uncased` (modelo base) | 66 M | 512 tokens | Métricas generales de lenguaje natural, no aplicables a ensamblador | Apache 2.0 | Hugging Face |
| Alternativas especificas de similitud de código binario | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado modelos comparables de la misma categoría en la información disponible; las únicas referencias documentadas son el modelo base de DistilBERT del que se parte y los pipelines heredados del propio repositorio.

## Limitaciones y advertencias

- El autor declara explícitamente que son artefactos de investigación y no un detector de ransomware.
- Los modelos Siamese colapsaron a nivel de PE: `siamese-v1` clasifica todas las muestras de test como recuperables y su F1 de muestra (0,684) iguala la línea base de todo positivo (0,685). Los datos de muestra no son fiables.
- A nivel de pares, la tasa de falsos positivos es del 35,2 % y la tasa de verdaderos negativos solo del 57,1 % en pares rec–norec; el 3,68 % de los pares de test ni siquiera pudo codificarse.
- `siamese-v2` no tiene resultados de test y su F1 en validación (0,668) es inferior al de v1.
- Los modelos heredados (`family-classifier-95` y `binary-classifier`) no están verificados.
- El uso requiere un normalizador y un desensamblador externos (Ghidra o CIL) que no se distribuyen; el tokenizador no pasa el texto a minúsculas, por lo que hay que aplicar la normalización descrita.
- `heads.safetensors` no se puede ejecutar sin el código propio del proyecto, que no está en el repositorio.
- DistilBERT no acepta `token_type_ids`, de modo que hay que pasar `return_token_type_ids=False`.
- Los hashes de las muestras de referencia están anonimizados; no se pueden verificar muestras individuales contra la base.
- Los bajos valores de perplejidad del MLM no garantizan que los embeddings separen clases.
- Idiomas, cuantizaciones y sesgos conocidos: no disponible. No se identifican restricciones adicionales al uso comercial más allá de la licencia Apache 2.0.
- Las muestras originales son malware vivo y no se distribuyen con el modelo.

## Enlaces

- Página del modelo: https://huggingface.co/cycloevan/ransom-similarity
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de SimCSE: https://arxiv.org/abs/2104.08821
- Paper de Set Transformer: https://arxiv.org/abs/1810.00825
- Repositorios de código y resultados completos: no disponible
