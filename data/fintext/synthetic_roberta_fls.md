# FinText/Synthetic_RoBERTa_FLS

## Resumen

RoBERTasyn-FLS es un clasificador basado en RoBERTa para la detección a nivel de frase de forward-looking statements (FLS, declaraciones prospectivas) en texto financiero. Lo desarrolla el grupo FinText y se inicializa a partir de `FacebookAI/roberta-base`, afinado sobre una muestra equilibrada de frases financieras sintéticas etiquetadas por consenso en tres categorías: Non-specific FLS, Not FLS y Specific FLS.

El modelo aborda el problema de la escasez de etiquetas en el análisis de texto financiero mediante el marco generate–tag–consensus descrito en el artículo *When Labels Are Scarce: Synthetic Supervision for Financial Text Analysis* (Rahimikia, Zhang y Poon, 2026). Es relevante porque permite clasificar automáticamente declaraciones prospectivas en informes y comunicados financieros sin depender de grandes conjuntos anotados manualmente.

Al estar construido sobre `roberta-base`, hereda su arquitectura transformer encoder y su tokenizador BPE, con un tamaño de repositorio de 1,5 GB y soporte únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) |
| Parametros totales | No disponible (heredados de `FacebookAI/roberta-base`, aproximadamente 125 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la de `roberta-base` es de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Pesos de `transformers`/PyTorch (safetensors no confirmado); tamano del repo 1,5 GB |
| Tarea | Clasificacion de texto (3 clases) |
| Modelo base | `FacebookAI/roberta-base` (finetune) |
| Etiquetas | LABEL_0: Non-specific FLS; LABEL_1: Not FLS; LABEL_2: Specific FLS |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `FacebookAI/roberta-base`, un transformer encoder de tipo RoBERTa con atención bidireccional y tokenización BPE, adaptado a una cabeza de clasificación de secuencias con tres clases. El entrenamiento parte de una muestra específica de la tarea, equilibrada entre las tres categorías, compuesta por frases financieras sintéticas generadas y etiquetadas mediante un esquema de consenso (consensus labeling).

La innovación principal no reside en la arquitectura, sino en el método de supervisión: el marco generate–tag–consensus produce datos sintéticos etiquetados que sustituyen a las anotaciones humanas escasas en el dominio financiero. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni hiperparámetros de ajuste.

## Capacidades

- Clasificación a nivel de frase de declaraciones prospectivas financieras en tres categorías: Non-specific FLS, Not FLS y Specific FLS.
- Procesamiento de texto financiero en inglés (informes, comunicados, notas de prensa).
- Integración directa con la librería `transformers` mediante el pipeline `text-classification`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según las etiquetas del repositorio.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Detección de declaraciones prospectivas en informes anuales: el modelo clasifica cada frase de un documento financiero y permite aislar las secciones con FLS específicas o no específicas para su posterior revisión regulatoria o de analistas.
- Analisis de riesgo y cumplimiento: en procesos de escrutinio de comunicados corporativos, el clasificador ayuda a identificar afirmaciones sobre expectativas futuras que requieren advertencias o verificación legal.
- Alimentacion de pipelines de analisis financiero: las etiquetas generadas pueden usarse como característica en modelos posteriores de predicción de rendimiento o de volatilidad, aprovechando la distinción entre FLS específicas y no específicas.
- Filtrado previo en grandes corpus financieros: al ser un encoder de ~125 M de parámetros, permite procesar volúmenes elevados de frases a bajo coste computacional antes de aplicar modelos más grandes.
- Investigacion academica en NLP financiero: sirve como línea base reproducible para experimentos sobre supervisión sintética y etiquetado por consenso en tareas de clasificación financiera.
- Anotacion asistida: el modelo puede preetiquetar frases de nuevos documentos para que anotadores humanos revisen y corrijan, reduciendo el coste de construir datasets etiquetados en el dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de aproximadamente 125 M de parámetros, la inferencia en precisión FP32 requiere del orden de 0,5-1 GB de VRAM; en FP16 o con cuantización baja el requisito es inferior, aunque no se han publicado cifras específicas para este modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; para procesamiento por lotes a gran escala se pueden usar A100, H100 o GPUs de datacenter similares.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs consumer con al menos 2-4 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), text-embeddings-inference y endpoints compatibles; el despliegue con vLLM, llama.cpp u Ollama no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_RoBERTa_FLS | ~125 M (roberta-base) | No disponible (base: 512 tokens) | Clasificacion FLS (3 clases) | No disponible | Hugging Face |
| FinBERT (ProsusAI/finbert) | ~110 M (BERT base) | 512 tokens | Clasificacion de sentimiento financiero | No disponible en esta ficha | Hugging Face |
| FacebookAI/roberta-base | ~125 M | 512 tokens | Modelo base de lenguaje enmascarado | MIT (segun el modelo base) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, tarea y disponibilidad.

## Limitaciones y advertencias

- Entrenado exclusivamente con frases sintéticas etiquetadas por consenso: el rendimiento en texto financiero real puede diferir del observado en datos sintéticos, y no se han publicado evaluaciones en corpus reales.
- Solo soporta inglés; no está validado para otros idiomas.
- Licencia no disponible: antes de un uso comercial es necesario verificar los términos de uso del repositorio y del modelo base.
- Riesgo de sesgo derivado de los datos sintéticos y del esquema de consenso, que puede no reflejar la distribución real de declaraciones prospectivas en documentos corporativos.
- Clasificación a nivel de frase: no captura contexto entre frases ni dependencias a nivel de documento.
- Longitud de contexto limitada por la del modelo base (512 tokens en `roberta-base`), lo que puede truncar frases o pasajes largos.
- No se han publicado métricas de precisión, recall ni F1 en la información disponible, por lo que no es posible evaluar su fiabilidad en producción sin una validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_RoBERTa_FLS
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Articulo citado: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
