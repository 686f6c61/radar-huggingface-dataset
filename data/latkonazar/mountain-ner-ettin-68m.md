# LatkoNazar/mountain-ner-ettin-68m

## Resumen
Mountain NER Ettin 68M es un modelo de reconocimiento de entidades nombradas (NER) especializado en topónimos de montañas en textos en inglés. Lo ha desarrollado Nazar Latko (usuario LatkoNazar en Hugging Face) mediante ajuste fino del encoder Ettin de 68 millones de parámetros del grupo JHU CLSP, disponible en `jhu-clsp/ettin-encoder-68m`. Su cometido es identificar menciones de picos y cordilleras y devolverlas anotadas en formato BIO junto con sus desplazamientos de caracteres (offsets) exactos en el texto original.

El modelo resuelve un problema concreto y poco cubierto por modelos NER genéricos: la detección fiable de nombres de montañas (Mont Blanc, Mount Everest, Alps, etc.) con límites de mención precisos, algo relevante para pipelines de extracción de información geográfica, indexación de textos científicos y bases de conocimiento. Con una huella de 68,4 millones de parámetros, es ligero y ejecutable en CPU o GPU de gama baja, lo que facilita su integración como componente dentro de sistemas más grandes.

Es relevante por su enfoque: en lugar de recurrir a un modelo generativo de gran tamaño, emplea un encoder compacto con un tokenizador adaptado (espaciado por prefijos) y un decodificador propio que devuelve offsets a nivel de carácter, lo que simplifica el postprocesado en producción. El checkpoint se publica el 26 de diciembre de 2026 y no registra descargas ni «likes» en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, según tag `modernbert`) |
| Parametros totales | 68.408.835 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | no disponible (la model card remite a la licencia del modelo base y a los términos de las fuentes del dataset) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se basa en el encoder Ettin (`jhu-clsp/ettin-encoder-68m`), una arquitectura de tipo ModernBERT con 68,4 millones de parámetros, ajustada para la tarea de clasificación de tokens (`token-classification`). El ajuste se realizó sobre el dataset `LatkoNazar/mountain-name-recognition` con esquema BIO (Begin-Inside-Outside) para etiquetar menciones de montañas, y se indica que se empleó la semilla 17, seleccionada a partir de datos de desarrollo.

Un elemento técnico destacable es que el repositorio usa un tokenizador con espaciado por prefijos junto a un decodificador personalizado que reconstruye las menciones originales y devuelve offsets de caracteres indexados desde cero y con final exclusivo (por ejemplo, Mont Blanc en `[11, 21)` y Mount Everest en `[26, 39)` dentro de la frase de ejemplo). No se documentan detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni el uso de técnicas como RLHF o DPO, que además son poco habituales en un modelo encoder de NER.

## Capacidades
- Extracción de entidades nombradas de tipo montaña (picos, cordilleras y topónimos geográficos relacionados) en textos en inglés.
- Clasificación de tokens en formato BIO con salida de menciones y offsets de caracteres exactos.
- Integración directa con `transformers` y compatibilidad con `endpoints_compatible` para despliegue gestionado.
- Inferencia ligera en CPU o GPU de consumo gracias a sus 68,4 millones de parámetros.
- No hay evidencia de soporte de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso
- Indexación de literatura científica: extraer automáticamente menciones de picos y cordilleras en artículos de geografía, geología o climatología, usando los offsets para enlazar cada mención con su contexto y construir índices consultables.
- Construcción de bases de conocimiento geográfico: alimentar grafos o catálogos de montañas a partir de corpus en inglés, aprovechando la salida BIO para identificar menciones normalizadas y sus posiciones.
- Procesamiento de guías de viaje y textos turísticos: detectar rutas y destinos de montaña para sistemas de recomendación o clasificación de contenidos, con la ventaja de ejecutarse en hardware modesto.
- Enriquecimiento de noticias y reportes meteorológicos o de alpinismo: localizar menciones de montañas en titulares y cuerpo de noticias para etiquetado temático o alertas geográficas.
- Etiquetado asistido en anotación humana: preanotar menciones de montañas en corpus a revisar, reduciendo el trabajo manual gracias a un F1 de 89,60 % en datos de desarrollo.
- Filtrado y deduplicación de datasets: identificar documentos con contenido geográfico de montaña en grandes volúmenes de texto en inglés antes de fases de entrenamiento o análisis.
- Componente en pipelines de extracción de información: combinado con un modelo más grande que resuelva coordenadas o relaciones geográficas, ya que este checkpoint devuelve las menciones y sus offsets pero no resuelve coordenadas.

## Benchmarks y rendimiento
Los únicos datos publicados en la información disponible son métricas propias del autor sobre conjuntos evaluados durante el desarrollo:

| Conjunto de evaluación | Tamaño | Métrica | Resultado |
|---|---|---|---|
| Desarrollo | 198 frases | Exact-span F1 | 89,60 % |
| Extractos científicos | 180 extractos | Exact-span F1 | 78,82 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que la muestra científica ya había sido inspeccionada previamente y carece de revisión independiente, y que la semilla se eligió sobre datos de desarrollo, por lo que las cifras deben interpretarse con cautela.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 0,27 GB de pesos (68,4 M × 4 bytes), más overhead de activaciones y tokenizador; en FP16/BF16, en torno a 0,14 GB.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1650, RTX 3050, RTX 4090) y también en CPU para cargas de baja latencia por documento.
- El repositorio ocupa 0,3 GB, por lo que el almacenamiento necesario es mínimo.
- Opciones de despliegue: `transformers` (librería declarada), `endpoints_compatible` para inferencia gestionada; no se documentan despliegues con vLLM, TGI, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. Al ser un modelo encoder de 68 M, se espera inferencia de milisegundos por frase en GPU y de pocos cientos de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mountain NER Ettin 68M | 68,4 M | NER de montañas (inglés) | no disponible | no disponible | Hugging Face, pesos safetensors |
| Ettin encoder 68M (`jhu-clsp/ettin-encoder-68m`) | 68 M | Encoder base (sin ajuste NER) | no disponible | no disponible | Hugging Face |
| Modelos NER genéricos de `transformers` (p. ej. basados en BERT/DistilBERT) | variable | NER general | no disponible | variable | Hugging Face |

No se dispone en la información proporcionada de modelos comparables específicamente entrenados para NER de topónimos de montañas con los que contrastar parámetros, contexto o rendimiento. La comparación con el encoder base es directa en tamaño (68 M), pero este no realiza la tarea de clasificación de tokens sin ajuste.

## Limitaciones y advertencias
- Sesgos conocidos: la model card advierte que los nombres de personas pueden provocar falsos positivos (por ejemplo, apellidos coincidentes con topónimos).
- Riesgo de alucinación: limitado al marco de una tarea extractiva, pero la salida puede incluir menciones espurias en textos ambiguos, como confirma el aviso sobre nombres de personas.
- Limitación funcional importante: el modelo no resuelve coordenadas geográficas; solo detecta menciones.
- Ámbito lingüístico restringido a inglés; no se documenta soporte multilingüe.
- La evaluación en extractos científicos (F1 78,82 %) procede de una muestra previamente inspeccionada y sin revisión independiente, y la semilla se eligió sobre desarrollo, por lo que el rendimiento real en dominios nuevos puede ser inferior.
- Restricciones de licencia: la licencia del checkpoint no está declarada; se remite a la licencia del modelo base (`UPSTREAM-LICENSE.txt`) y a los términos de las fuentes del dataset. Parte de la procedencia de los CSV heredados no está documentada, y el release no concede derechos generales sobre el corpus de entrenamiento. Antes de usar en producción comercial conviene revisar ambos documentos.
- El repositorio emplea un tokenizador con espaciado por prefijos y un decodificador propio; los resultados obtenidos con pipelines genéricos de clasificación de tokens pueden diferir, por lo que se recomienda usar el código oficial (`inference.py`) o replicar su lógica de decodificación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/LatkoNazar/mountain-ner-ettin-68m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Dataset: https://huggingface.co/datasets/LatkoNazar/mountain-name-recognition
- Demo: https://latkonazar.github.io/mountain-name-recognition/
- Código Python: https://github.com/LatkoNazar/mountain-name-recognition
- Paper de evaluación: https://github.com/LatkoNazar/mountain-name-recognition/blob/master/PAPER.md
- Términos de fuentes del dataset: https://huggingface.co/datasets/LatkoNazar/mountain-name-recognition#sources-and-terms
