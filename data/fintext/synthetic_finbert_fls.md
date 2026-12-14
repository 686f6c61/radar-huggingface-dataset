# FinText/Synthetic_FinBERT_FLS

## Resumen

FinBERTsyn-FLS es un clasificador a nivel de frase para identificar declaraciones prospectivas (*forward-looking statements*, FLS) en texto financiero, desarrollado por FinText. El modelo se inicializa desde `yiyanghkust/finbert-pretrain`, un encoder BERT preentrenado sobre comunicación financiera, y se ajusta finamente sobre una muestra equilibrada de frases financieras sintéticas etiquetadas por consenso en tres categorías: FLS no específicas, no FLS y FLS específicas.

La supervisión sintética se construye mediante el marco *generate–tag–consensus* descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). El modelo resuelve el problema de escasez de etiquetas en el análisis de texto financiero, ofreciendo una alternativa entrenada con datos sintéticos supervisados en lugar de anotaciones humanas costosas.

Es relevante porque permite clasificar automáticamente enunciados prospectivos en informes anuales, transcripciones de resultados y comunicados, una tarea clave para el análisis de riesgo, la detección de lenguaje evasivo y la investigación en finanzas computacionales. El repositorio ocupa 1,3 GB y el modelo está orientado únicamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), inicializado desde `yiyanghkust/finbert-pretrain` |
| Parametros totales | no disponible (modelo base BERT; el tamaño del repo es de 1,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de transformers; probablemente safetensors o pytorch bin, sin confirmar) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura BERT de tipo encoder, partiendo de los pesos de `yiyanghkust/finbert-pretrain`, un modelo preentrenado sobre texto de comunicación financiera. Sobre esa base se realiza un ajuste fino para una tarea de clasificación de secuencias con tres clases: `LABEL_0` (Non-specific FLS), `LABEL_1` (Not FLS) y `LABEL_2` (Specific FLS).

El entrenamiento utiliza supervisión sintética generada mediante el marco *generate–tag–consensus*, en el que se generan frases financieras, se etiquetan y se consensúan las etiquetas para construir un conjunto de datos equilibrado entre las tres categorías. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (en un clasificador BERT no serían habituales). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación a nivel de frase de declaraciones prospectivas en texto financiero en tres categorías: FLS no específicas, no FLS y FLS específicas.
- Procesamiento de texto financiero en inglés (informes, comunicados, transcripciones).
- Integración directa con la librería `transformers` mediante el pipeline `text-classification`.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles, según las etiquetas del repositorio.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Clasificación de declaraciones prospectivas en informes anuales: el modelo permite etiquetar automáticamente frases de informes 10-K o memorias anuales para separar enunciados sobre expectativas futuras de hechos históricos, facilitando estudios de riesgo y análisis de lenguaje corporativo.
- Análisis de transcripciones de llamadas de resultados: se puede procesar cada intervención de directivos para detectar si contienen FLS específicas (con cifras o plazos) o genéricas, útil para medir la precisión del guidance.
- Detección de lenguaje evasivo en comunicados: las FLS no específicas suelen asociarse a comunicación poco comprometida; el modelo ayuda a cuantificar su proporción en comunicados de prensa.
- Investigación académica en finanzas computacionales: sirve como etiquetador reproducible para construir variables de análisis en estudios sobre información prospectiva, aprovechando que la supervisión sintética reduce la dependencia de anotación humana.
- Filtrado previo en pipelines de extracción de información: en un sistema que extrae cifras y previsiones, el modelo actúa como primer filtro para descartar frases no prospectivas antes de aplicar extractores más costosos.
- Monitorización de riesgo regulatorio: permite revisar grandes volúmenes de documentación financiera para localizar enunciados prospectivos que requieran revisión de cumplimiento normativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un BERT de clasificación, la inferencia cabe holgadamente en GPU de consumo (estimación orientativa de menos de 2 GB en fp32 para un BERT base, aunque el dato no está confirmado en la información proporcionada).
- GPU recomendadas: no especificadas; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente para inferencia por lotes.
- Cabe en GPU consumer: sí, previsiblemente, aunque no se documenta oficialmente.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (TEI) y endpoints compatibles, según las etiquetas del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinBERTsyn-FLS | BERT (finetune de finbert-pretrain) | no disponible | Clasificación FLS (3 clases) | no disponible | Hugging Face |
| yiyanghkust/finbert-pretrain | BERT | no disponible | Preentrenamiento financiero (base) | no disponible | Hugging Face |
| Modelos FinBERT de clasificación de sentimiento | BERT | no disponible | Sentimiento financiero | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos sintéticos, puede heredar sesgos del generador y del proceso de consenso.
- Riesgo de alucinación: limitado por ser un clasificador, pero las etiquetas sintéticas pueden no reflejar perfectamente la distribución real de FLS en documentos financieros.
- Limitaciones de contexto o idioma: solo inglés; la longitud máxima de contexto no está especificada.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveats para producción: el modelo se ha entrenado con supervisión sintética y etiquetado por consenso, lo que puede introducir ruido en los límites entre clases; conviene validar con datos reales anotados antes de desplegarlo en un flujo crítico.

## Enlaces

- Hugging Face: https://huggingface.co/FinText/Synthetic_FinBERT_FLS
- Modelo base: https://huggingface.co/yiyanghkust/finbert-pretrain
- Artículo: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
