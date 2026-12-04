# grapeseed-tech/glot500-papiamento-sib200-topic

## Resumen

El modelo `grapeseed-tech/glot500-papiamento-sib200-topic` es un clasificador de texto especializado en papiamento, desarrollado por Grapeseed, que asigna a cada frase uno de siete temas amplios: entretenimiento, geografía, salud, política, ciencia y tecnología, deportes y viajes. Se trata de un fine-tune del modelo multilingüe `cis-lmu/glot500-base` sobre la porción de papiamento (`pap_Latn`) del conjunto de datos SIB-200, un corpus de clasificación temática construido a partir de traducciones de FLORES-200.

El modelo resuelve un problema concreto: la ausencia de clasificadores temáticos funcionales para lenguas de bajos recursos como el papiamento, que apenas cuentan con recursos anotados. Con 394 millones de parámetros y una arquitectura XLM-RoBERTa, ofrece un punto de partida práctico tanto para el etiquetado temático aproximado de frases y párrafos cortos como para la investigación de referencia sobre SIB-200 en esta lengua.

Es relevante por su carácter pionero en un nicho muy específico: el papiamento, lengua criolla hablada principalmente en Aruba, Curazao y Bonaire. La ficha documenta con transparencia sus límites (dominio enciclopédico, ortografía de Curazao, siete categorías) y su licencia CC BY-SA 4.0, heredada del corpus de entrenamiento, que permite uso comercial bajo esos términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, base) |
| Parametros totales | 394.126.855 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (XLM-RoBERTa base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión original; cuantización posible vía herramientas externas) |
| Idiomas soportados | Papiamento (`pap`), ortografía de Curazao en entrenamiento |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `cis-lmu/glot500-base`, un modelo de la familia XLM-RoBERTa entrenado por el proyecto Glot500 sobre corpus que cubren 500 lenguas. Sobre esa base se añade una cabeza de clasificación de secuencias para resolver una tarea de clasificación temática de siete clases. El entrenamiento se realizó exclusivamente sobre la porción de papiamento (`pap_Latn`) de SIB-200: 701 frases de entrenamiento, 99 de desarrollo y 204 de test. El script de entrenamiento (`nmt/train_sib200.py`) usa los valores por defecto: 10 épocas, tasa de aprendizaje 3e-5, tamaño de lote 16, seleccionando la mejor época según la precisión en desarrollo.

No se documenta en la model card el uso de RLHF, DPO ni técnicas de alineación adicionales; se trata de un fine-tune supervisado estándar de clasificación. La innovación principal no reside en la arquitectura, sino en la adaptación de un modelo multilingüe de cobertura amplia a una lengua de bajos recursos con un corpus muy reducido, demostrando que el preentrenamiento multilingüe de Glot500 transfiere de forma útil incluso con 701 ejemplos de entrenamiento.

## Capacidades

- Clasificación temática de texto en papiamento en siete categorías: entretenimiento, geografía, salud, política, ciencia y tecnología, deportes y viajes.
- Etiquetado de frases y párrafos cortos de estilo enciclopédico o periodístico.
- Salida con puntuaciones de probabilidad por clase (permite `top_k` para obtener las tres etiquetas más probables).
- Integración con la librería `transformers` mediante `pipeline("text-classification")`.
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al papiamento; no se ha evaluado en otras lenguas.

## Casos de uso

- Etiquetado temático de noticias en papiamento: el modelo puede clasificar titulares y párrafos de medios digitales en las siete categorías para alimentar secciones automáticas o sistemas de recomendación, aprovechando que el entrenamiento usa texto de estilo periodístico y enciclopédico.
- Organización de archivos y corpus documentales: permite agrupar colecciones de textos en papiamento por tema para facilitar la búsqueda y la curación de contenidos, sin necesidad de anotación manual.
- Filtrado y moderación de contenidos: clasificar entradas de foros o comentarios según su temática para enrutarlos a moderadores o secciones adecuadas, con la advertencia de que el texto conversacional queda fuera del dominio de entrenamiento.
- Investigación lingüística y de PLN de bajos recursos: sirve como línea base reproducible para experimentos sobre SIB-200 en papiamento y para comparar con otros modelos multilingües ajustados con la misma receta.
- Enriquecimiento de metadatos en pipelines de datos: añadir etiquetas temáticas a registros de bases de datos o catálogos en papiamento para mejorar la analítica y la segmentación.
- Sistema de enrutamiento en atención al cliente: clasificar consultas escritas en papiamento por área temática (salud, viajes, deportes) para dirigirlas al departamento correspondiente, siempre que las consultas tengan suficiente longitud y registro formal.
- Evaluación comparativa de modelos multilingües: usar el clasificador como referencia para medir la transferencia de modelos como XLM-RoBERTa base frente a Glot500 en una lengua de bajos recursos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de SIB-200 `pap_Latn` (n = 204):

| Modelo | Accuracy | Macro-F1 |
|---|---|---|
| FacebookAI/xlm-roberta-base, misma receta | 81,4 % | 0,809 |
| glot500-papiamento-sib200-topic (este modelo) | 83,3 % | 0,819 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo esperable al tratarse de un clasificador temático y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en precisión completa (fp32) para 394 millones de parámetros; alrededor de 0,8 GB en fp16 y menos de 0,5 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son más que suficientes y quedan sobredimensionadas para esta carga.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores; también funciona en CPU, como indica la propia model card (probado en CPU con `transformers` 5.24).
- Opciones de despliegue: `transformers` con `pipeline`, text-embeddings-inference, endpoints compatibles; también es posible exportar a ONNX o cuantizar con herramientas externas para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por frase en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SIB-200 pap | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glot500-papiamento-sib200-topic | 394 M | No disponible | 83,3 % | CC BY-SA 4.0 | Hugging Face |
| xlm-roberta-base (misma receta) | 278 M | 512 tokens | 81,4 % | MIT | Hugging Face |
| cis-lmu/glot500-base (base sin ajuste) | 394 M | No disponible | No disponible (no es clasificador) | Apache-2.0 | Hugging Face |

La comparación directa con XLM-RoBERTa base bajo la misma receta muestra una mejora de 1,9 puntos porcentuales en accuracy y 0,010 en macro-F1, atribuible al preentrenamiento multilingüe más amplio de Glot500. No se dispone de comparaciones con otros clasificadores específicos de papiamento en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test es muy pequeño (204 frases), por lo que una única ejecución puede variar varios puntos según la semilla; los resultados deben interpretarse con cautela.
- No se ofrece desglose por clase (solo accuracy global y macro-F1), lo que impide conocer el rendimiento en categorías minoritarias.
- El texto de entrenamiento usa la ortografía de Curazao; la ortografía de Aruba funciona pero no formó parte del entrenamiento, lo que puede degradar el rendimiento en textos arubeños.
- El dominio de entrenamiento es enciclopédico y periodístico; el chat, las redes sociales y las entradas muy cortas quedan fuera de dominio.
- Solo cubre siete temas amplios; no sirve para clasificaciones finas ni para secciones de noticias específicas de Aruba.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en entradas ambiguas o fuera de dominio.
- Licencia CC BY-SA 4.0: permite uso comercial bajo los términos de atribución y compartir igual; las obras derivadas deben distribuirse con la misma licencia.
- El resto de modelos y conjuntos de la colección de Grapeseed son no comerciales; solo este modelo es CC BY-SA 4.0.
- No se incluyen las frases de SIB-200 en el repositorio; deben obtenerse de `Davlan/sib200`.
- Los sesgos del corpus subyacente (FLORES-200 y SIB-200) pueden reflejarse en las predicciones, especialmente en temas con vocabulario culturalmente marcado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grapeseed-tech/glot500-papiamento-sib200-topic
- Modelo base Glot500: https://huggingface.co/cis-lmu/glot500-base
- Conjunto de datos SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Sitio de Grapeseed: https://www.grapeseed.nl
- Contacto de Grapeseed: https://www.grapeseed.nl/contact
- Repositorio de incidencias y solicitudes de retirada: https://github.com/ManoloTonto1/Papiamento-ML/issues
- Paper de SIB-200 (EACL 2024): https://arxiv.org/abs/2402.18024
- Paper de Glot500 (ACL 2023): https://arxiv.org/abs/2305.12182
- Paper de NLLB / FLORES-200: https://arxiv.org/abs/2207.04672
- Paper de FLORES-101: https://arxiv.org/abs/2106.03193
