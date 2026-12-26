# algerian-nlp/NUMALIA

## Resumen

NUMALIA es un identificador de dialecto y lengua para el Magreb y el norte de África desarrollado por el Algerian NLP Collective (autor principal: Abderahmane Ainouche). Se trata de un modelo de clasificación de texto de 5,19 millones de parámetros (5.191.048), entrenado desde cero sobre 124.036 filas multidiálecto y distribuido en ocho clases: `algerian`, `moroccan`, `tunisian`, `libyan`, `hassaniya`, `msa`, `french` y `other_arabic`.

Su rasgo diferencial es que prescinde por completo del tokenizador: opera sobre bytes UTF-8 en bruto (vocabulario de 258 entradas, máximo de 512 bytes por entrada), lo que le permite procesar sin fragmentación artefactos como el arabizi, el cambio de código (code-switching) árabe-francés y mezclas de escritura latina y árabe. Además, devuelve junto a la etiqueta puntual un conjunto de predicción conformal calibrado con cobertura objetivo del 99 %, útil cuando el coste de un error de clasificación es alto.

Es relevante ahora porque los modelos multilingües generalistas confunden con frecuencia los dialectos magrebíes entre sí y con el árabe estándar moderno, y porque la alternativa habitual (modelos de cientos de millones de parámetros con tokenizador SentencePiece) es desproporcionada para una tarea de enrutado. NUMALIA ocupa 20,8 MB en float32 y se ejecuta en CPU, lo que lo hace viable en pipelines de preprocesado a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level ConvStem (kernels k=5/9/13) + transformer de 6 capas con SwiGLU + clasificador coseno LDAM + calibración conformal |
| Parametros totales | 5.191.048 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 bytes UTF-8 de entrada como máximo (sin tokenizador) |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos float32, 20,8 MB; al ser un modelo tan pequeño la cuantización aporta poco) |
| Idiomas soportados | ar, arq (dariya argelina), ary (dariya marroquí), aeb (dariya tunecina), aao (hassaniya), fr; clases adicionales `libyan` y `other_arabic` sin código ISO declarado en las etiquetas |
| Licencia | algerian-nlp-community-model-1.0 (licencia comunitaria propia; se aplican además los términos de los componentes upstream) |
| Formato de pesos | safetensors (pesos en el Hub), con código Python personalizado `modeling_numalia.py` que viaja junto a los pesos |

## Arquitectura y entrenamiento

NUMALIA es un clasificador de secuencias sin tokenizador. La entrada se convierte directamente en bytes UTF-8, que pasan por un ConvStem con tres anchos de kernel (k=5, k=9 y k=13) para capturar patrones de distinta granularidad —desde bigramas de caracteres hasta fragmentos cortos de palabra—. Esa representación alimenta un transformer de 6 capas con activación SwiGLU y una cabeza de clasificación coseno con estrategia LDAM (*Label-Distributed Margin*), pensada para conjuntos con desequilibrio de clases como es el caso de Hassaniya (552 ejemplos en test frente a 2.000 de marroquí). El modelo expone una API propia, `model.identify(texts)`, que devuelve la etiqueta `language`, una `confidence` y un `prediction_set` conformal.

El entrenamiento se hizo desde cero, sin inicialización a partir de un modelo preentrenado, sobre 124.036 filas repartidas en 8 clases. La model card no detalla la composición exacta del dataset ni el número de tokens vistos, ni indica si hubo fases de ajuste con RLHF o DPO (no es habitual en un clasificador de este tipo). Sí documenta la calibración conformal: con una cobertura objetivo del 99 % (`alpha = 0.01`), cualquier clase con probabilidad ajustada igual o superior al 1,96 % entra en el conjunto de predicción; en validación se obtiene una cobertura empírica del 99,13 % con un tamaño medio de conjunto de 2,02 clases. El parámetro `target_coverage` permite relajarlo (por ejemplo a 0,95) para obtener conjuntos más estrechos.

## Capacidades

- Clasificación de texto en 8 clases: `algerian`, `moroccan`, `tunisian`, `libyan`, `hassaniya`, `msa`, `french`, `other_arabic`.
- Identificación de lengua independiente de la escritura: procesa texto en alfabeto árabe, en arabizi (transliteración latina del árabe) y en francés con la misma cabeza clasificadora.
- Robustez ante cambio de código (code-switching) árabe-francés y ante transliteraciones inconsistentes, al operar sobre bytes y no sobre tokens.
- Predicción conformal calibrada: además de la etiqueta argmax, devuelve un conjunto de etiquetas con garantía de cobertura configurable.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta *tool calling* ni uso como agente; es un componente de enrutado en pipelines, no un modelo conversacional.
- Capacidad multilingüe limitada a las seis lenguas y los dos dialectos/regiones declarados; el resto de variedades árabes se agrupa en `other_arabic`.

## Casos de uso

- **Enrutado de tráfico de atención al cliente**: antes de despachar una conversación hacia el modelo generativo o la plantilla de respuesta adecuada (árabe estándar, dariya argelina, francés), NUMALIA clasifica el mensaje entrante. Su coste computacional (5,19 M de parámetros, 20,8 MB) permite ejecutarlo en CPU sobre cada petición sin penalizar la latencia del sistema.
- **Preprocesado de corpus para investigación en dialecto árabe**: filtrar y etiquetar a escala millones de documentos de redes sociales y foros por dialecto magrebí. La predicción conformal con cobertura del 99 % permite descartar automáticamente los casos ambiguos (tamaño de conjunto mayor que uno) y enviarlos a anotación humana, reduciendo el coste de etiquetado.
- **Construcción de datasets balanceados**: al contar con etiquetas por clase y una métrica F1 macro del 91,59 % en test, se puede usar para estimar la distribución dialectal de una fuente nueva antes de muestrear, y así evitar sesgos de recolección hacia el árabe marroquí y argelino, que dominan las fuentes públicas.
- **Normalización de texto previa a análisis de opinión**: un sistema que quiera aplicar un analizador de sentimiento entrenado en árabe estándar puede primero detectar si el texto es dariya y reencaminarlo a un modelo dialectal o a una tabla de normalización específica, mejorando la precisión final.
- **Moderación de contenido y política regional**: en plataformas con requisitos de cumplimiento por país del Magreb, la identificación de libio o hassaniya permite aplicar reglas de moderación diferenciadas o activar traductores automáticos específicos para esas variedades.
- **Anonimización y trazabilidad de datos**: etiquetar hablantes o documentos por variante permite aplicar retención y auditoría diferenciadas, un requisito creciente en gestión documental pública y sanitaria en la región.
- **Investigación lingüística cuantitativa**: medir la proporción de arabizi frente a alfabeto árabe en un corpus, o la presencia de Hassaniya en Mauritania, sin necesidad de anotadores nativos, buscando directamente la clase correspondiente en los conjuntos de predicción.
- **Detección de contaminación en benchmarks**: comprobar si un conjunto de evaluación etiquetado como «árabe» contiene en realidad francés o dariya, antes de publicar resultados comparativos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (`verified: false`, una sola ejecución con semilla 42, particiones selladas de `algerian-nlp/lid-benchmark`).

Conjunto de test (12.990 filas, 8 clases):

| Clase | Soporte | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| French (`french`) | 1.500 | 99,40 % | 100,00 % | 99,70 % |
| MSA (`msa`) | 1.861 | 98,36 % | 99,68 % | 99,01 % |
| Tunisian (`tunisian`) | 2.000 | 96,81 % | 92,50 % | 94,60 % |
| Other Arabic (`other_arabic`) | 2.000 | 94,67 % | 86,15 % | 90,21 % |
| Libyan (`libyan`) | 1.078 | 83,98 % | 96,29 % | 89,71 % |
| Hassaniya (`hassaniya`) | 552 | 81,35 % | 94,02 % | 87,23 % |
| Algerian (`algerian`) | 1.999 | 91,89 % | 82,14 % | 86,74 % |
| Moroccan (`moroccan`) | 2.000 | 81,57 % | 89,85 % | 85,51 % |
| **Macro media** | **12.990** | **91,00 %** | **92,58 %** | **91,59 %** |
| **Accuracy global** | **12.990** | — | — | **91,79 %** |

Conjunto de validación (9.389 filas):

| Metrica | Valor |
|---|---:|
| Accuracy | 93,64 % |
| Macro F1 | 94,08 % |
| Cobertura conformal empírica (objetivo 99 %, alpha=0,01) | 99,13 % |
| Tamano medio del conjunto de prediccion | 2,02 clases |

En el conjunto de validación, las métricas principales son accuracy 93,64 % y macro F1 94,08 %. No se han publicado resultados de benchmarks en la información disponible para tareas distintas de la identificación dialectal, ni comparativas con otros modelos.

## Requisitos de hardware

- **VRAM en inferencia**: el modelo ocupa 20,8 MB en float32 (5.191.048 parámetros). Incluso con activaciones, el pico de memoria para un lote de 512 bytes por muestra es de decenas de MB, no de gigabytes.
- **GPU recomendadas**: funciona en cualquier GPU, incluso las más modestas. GTX 1060, RTX 3050 o incluso iGPU son suficientes; A100/H100 no aportan ventaja porque el cuello de botella es el lanzamiento de kernels y el preprocesado de bytes.
- **CPU**: viable en producción. Con 5 M de parámetros y un transformer de 6 capas, el coste por muestra es de milisegundos en una CPU moderna de servidor, lo que permite clasificar corpus de millones de documentos con paralelismo por procesos.
- **Consumo**: despreciable frente al de cualquier LLM. Apto para entornos sin GPU, contenedores ligeros e incluso ejecución en dispositivo.
- **Opciones de despliegue**: `transformers` con `AutoModelForSequenceClassification.from_pretrained(..., trust_remote_code=True)`; al viajar la arquitectura en `modeling_numalia.py` del propio repositorio no está soportado en llamada sin `trust_remote_code`. La exportación a TorchScript/ONNX no está documentada. La propia API `model.identify(texts)` permite procesar listas en lote.
- **Latencia y throughput**: no disponibles en la información proporcionada. No se publica ningún dato medido.

## Comparativa con modelos similares

No hay comparativas publicadas por el autor frente a otros identificadores de dialecto árabe.

| Modelo | Parametros | Contexto | Idiomas/dialectos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NUMALIA | 5,19 M | 512 bytes | 8 clases del Magreb + MSA + frances | Comunitaria 1.0 | Hugging Face, repo ligero (0 GB) |
| Alternativas generalistas tipo modelos de identificacion de lengua | no disponible en la fuente | no disponible | no disponible | no disponible | no disponible |

La búsqueda no aporta nombres, métricas ni tamaños de modelos alternativos con los que comparar; el autor tampoco incluye una tabla comparativa. Para un desarrollador, el punto de referencia más directo es un clasificador de lengua basado en `fastText` o un Bert multilingüe, pero no hay datos de rendimiento publicados en esta ficha para contrastarlos con honestidad.

## Limitaciones y advertencias

- **Confusión entre dialectos fronterizos**: en test, Algerian tiene precision 91,89 % pero recall 82,14 %, y Moroccan tiene precision 81,57 %, con recall 89,85 %. Es decir, el modelo tiende a llamar «marroquí» a textos argelinos. En los ejemplos de la model card, la primera entrada argelina se clasifica como `algerian` con 93,06 % de confianza pero su conjunto conformal incluye `moroccan`.
- **Tamaño pequeño del conjunto de test: Hassaniya** (552 filas) tiene un F1 de 87,23 %. Las métricas globales están dominadas por las clases con más soporte (french, msa, tunisian, moroccan, algerian).
- **Resultados no verificados**: todas las cifras del model-index tienen `verified: false` y proceden de una única ejecución con semilla 42. No hay intervalo de confianza ni repeticiones.
- **Riesgo de alucinación**: no aplica en sentido generativo, pero sí hay riesgo de falsa etiqueta. En textos cortos (palabras sueltas, *chats* de menos de 10 caracteres) o muy mezclados, el argmax puede ser arbitrario; conviene usar el conjunto conformal y no la etiqueta puntual.
- **Límite de 512 bytes**: las entradas se truncan a nivel de bytes, no de palabra. Un truncamiento puede cambiar por completo la clase en el caso de una discusión larga con varias lenguas.
- **Idiomas cubiertos**: no clasifica egipcio, levantino, golfo, sudanés, yemení ni otras variantes árabes como clases propias; todas caen en `other_arabic`. El francés se reconoce bien (F1 99,70 %) pero el modelo no distingue registro ni calidad de la lengua.
- **Licencia**: la licencia comunitaria `algerian-nlp-community-model-1.0` es *other*, no estándar, con texto en `LICENSE-MODEL` en el repositorio. No se ha podido confirmar en la información disponible si permite uso comercial, redistribución o derivados. Hay que leerla antes de uso en producción.
- **`trust_remote_code`**: ejecutar el modelo implica cargar código Python arbitrario del repositorio (`modeling_numalia.py`). En entornos corporativos hay que auditar ese archivo y fijar la revisión (commit SHA) al instalar.
- **Mantenimiento**: el repositorio tiene 83 descargas y 0 likes; el soporte de la comunidad y la probabilidad de actualizaciones son limitados. La licencia de uso comunitario tampoco da garantías de soporte.
- **Dependencia de PyTorch**: la model card solo muestra uso con `torch` y `transformers`; no documenta compatibilidad con `llama.cpp`, `vLLM` ni `Ollama`, y al no haber sido auditado para esos runtimes el despliegue en esos motores no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/NUMALIA
- Licencia del modelo: https://huggingface.co/algerian-nlp/NUMALIA/resolve/main/LICENSE-MODEL
- Página de la licencia en el repositorio: https://huggingface.co/algerian-nlp/NUMALIA/blob/main/LICENSE-MODEL
- Dataset de evaluación (`algerian-nlp/lid-benchmark`): https://huggingface.co/datasets/algerian-nlp/lid-benchmark (referenciado en el model-index; la página no se ha verificado en esta sesión)
- Código de arquitectura personalizado: `modeling_numalia.py` dentro del propio repositorio de Hugging Face
- Paper: no disponible
- Blog o demo: no disponible
- Repositorio de código adicional: no disponible
