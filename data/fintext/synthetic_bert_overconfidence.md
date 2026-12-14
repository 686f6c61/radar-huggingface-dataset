# FinText/Synthetic_BERT_Overconfidence

## Resumen
BERTsyn-Overconfidence es un clasificador de texto basado en BERT desarrollado por FinText que identifica sobreconfianza gerencial (managerial overconfidence) en texto financiero. El modelo se inicializa desde google-bert/bert-base-uncased y se ajusta finamente sobre una muestra equilibrada de frases financieras sintéticas etiquetadas por consenso, cubriendo las clases Non-overconfidence y Overconfidence.

La supervisión sintética se construye mediante el marco generate–tag–consensus presentado en el artículo "When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis" (Rahimikia, Zhang y Poon, 2026). El modelo recibe una frase del dominio financiero y predice si refleja sobreconfianza de la dirección, una tarea relevante para el análisis de riesgo corporativo y la investigación en finanzas conductuales cuando las etiquetas reales son escasas.

El modelo se publica con licencia Apache 2.0, está orientado a inglés y se distribuye en formato transformers para pipelines de text-classification. Cuenta con cero descargas y cero likes en el momento de la consulta, lo que indica un lanzamiento reciente y de nicho académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only), inicializado desde google-bert/bert-base-uncased |
| Parametros totales | no disponible (repo de 1.3 GB; el checkpoint base BERT-base tiene ~110 M, pero la cifra exacta del modelo publicado no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la arquitectura BERT-base subyacente, típicamente 512 tokens; el autor no lo especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible explícitamente; el repo usa la librería transformers (pesos PyTorch) |

## Arquitectura y entrenamiento
El modelo es un clasificador de secuencias basado en un transformer encoder-only BERT, inicializado desde google-bert/bert-base-uncased y ajustado finamente para una tarea binaria de clasificación (LABEL_0: Non-overconfidence; LABEL_1: Overconfidence). No se documenta en la información disponible el número de capas, dimensiones ocultas ni la configuración exacta del cabezal de clasificación.

El entrenamiento utiliza supervisión sintética generada mediante el marco generate–tag–consensus: se generan frases financieras sintéticas, se etiquetan y se filtran por consenso para construir una muestra equilibrada de las dos clases. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (poco habituales en un clasificador encoder-only). La innovación destacable es precisamente el uso de etiquetado sintético por consenso para abordar la escasez de etiquetas en análisis de texto financiero.

## Capacidades
- Clasificación binaria de texto financiero en inglés: distingue entre Non-overconfidence y Overconfidence.
- Detección de lenguaje que refleja sobreconfianza gerencial en frases del dominio financiero.
- Procesamiento de frases individuales (pipeline text-classification); no está diseñado para generación de texto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- No se documentan capacidades especiales como modo thinking, visión o audio.
- Compatible con text-embeddings-inference y endpoints compatibles según las etiquetas del repo.

## Casos de uso
- Análisis de transcripciones de llamadas de resultados: el modelo puede clasificar frases de directivos para cuantificar el grado de sobreconfianza en la comunicación corporativa, útil para estudios de finanzas conductuales y para señales de riesgo.
- Investigación académica en finanzas: permite etiquetar automáticamente corpus de informes anuales, notas de prensa o transcripciones cuando no existen etiquetas manuales, aprovechando la supervisión sintética del marco generate–tag–consensus.
- Señal de riesgo para análisis fundamental: integrar la proporción de frases clasificadas como Overconfidence en un pipeline de scoring de empresas para complementar indicadores financieros.
- Monitorización de comunicación corporativa: detectar cambios en el tono de la dirección a lo largo del tiempo comparando la proporción de frases sobreconfiadas entre periodos.
- Filtrado y priorización de documentos: en un pipeline de análisis de grandes volúmenes de texto financiero, usar el clasificador para seleccionar las frases candidatas a revisión humana.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas preliminares sobre texto financiero real que luego se validan manualmente, reduciendo el coste de anotación.
- Análisis de discurso en relaciones con inversores: clasificar respuestas de la dirección en Q&A para estudiar patrones de sobreconfianza ante preguntas críticas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un BERT-base (~110 M de parámetros en el checkpoint base), la inferencia en fp32 requiere del orden de 0,5 GB de VRAM, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer con al menos ~1 GB de VRAM libre, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (pipeline text-classification), text-embeddings-inference y endpoints compatibles según las etiquetas del repo; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en google-bert/bert-base-uncased, pero no se han publicado métricas que permitan compararlo con alternativas de clasificación de sobreconfianza financiera.

## Limitaciones y advertencias
- Entrenado exclusivamente con frases financieras sintéticas etiquetadas por consenso: el rendimiento sobre texto financiero real no está documentado y puede degradarse por el desajuste de dominio.
- Solo soporta inglés; no se ha validado en otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación binaria, sin métricas publicadas que lo cuantifiquen.
- La longitud máxima de contexto no está documentada; frases o párrafos largos pueden truncarse según la configuración de BERT-base.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo se publica con fines de investigación y sin garantías.
- Cero descargas y cero likes en el momento de la consulta: ecosistema de validación mínimo, sin evidencia comunitaria de robustez.
- No se documentan sesgos conocidos ni evaluaciones de sesgo; el etiquetado sintético puede heredar sesgos del generador y del proceso de consenso.

## Enlaces
- Hugging Face: https://huggingface.co/FinText/Synthetic_BERT_Overconfidence
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Artículo: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
