# karthikeyan37/adeguard-biobert-ner

## Resumen

ADEGuard BioBERT NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en farmacovigilancia, desarrollado por el usuario karthikeyan37. Se basa en BioBERT (dmis-lab/biobert-base-cased-v1.1) y está afinado para extraer eventos adversos (ADE) y fármacos o vacunas (DRUG) de informes de reacciones adversas en texto libre, usando etiquetado BIO. Incluye además una tercera etiqueta, SEVERITY, marcada como experimental por el propio autor.

El modelo resuelve un problema concreto: procesar y estructurar el volumen masivo de informes del sistema VAERS (Vaccine Adverse Event Reporting System) de EE. UU., donde gran parte de la información clínica relevante está en texto libre no estructurado. El autor emplea una estrategia de supervisión débil sobre aproximadamente 672.000 informes, seguida de un ajuste fino sobre un conjunto pequeño de informes etiquetados manualmente.

Es relevante por su enfoque metodológico transparente: documenta explícitamente la brecha entre etiquetas débiles y anotaciones humanas, publica resultados estrictos y laxos, y advierte de las limitaciones de su conjunto de evaluación (solo 26 informes). Con 107,7 millones de parámetros, es un modelo compacto y desplegable, pero sus métricas estrictas (F1 de 0,364) reflejan que aún está lejos de un uso productivo sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), token classification con etiquetado BIO |
| Parametros totales | 107.725.063 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BioBERT base admite hasta 512 tokens, aunque no se especifica en la model card) |
| Tipos de cuantizacion | ONNX 8-bit (q8) disponible; pesos PyTorch en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model.onnx y model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo parte de BioBERT base cased v1.1, un encoder transformer BERT de 12 capas y 768 dimensiones de representación, preentrenado sobre corpus biomédicos (PubMed y PMC). Sobre esa base se añade una cabeza de clasificación de tokens para NER con etiquetas BIO que cubren ADE, DRUG y SEVERITY.

El entrenamiento se realizó en dos etapas. La primera consistió en un epoch sobre aproximadamente 672.000 informes VAERS con etiquetas débiles generadas automáticamente, emparejando términos codificados de síntomas (SYMPTOM1–SYMPTOM5) y campos de tipo de vacuna con el texto libre (batch 32, learning rate 2e-5, bf16). La segunda etapa afinó el modelo resultante sobre 63 informes etiquetados manualmente (learning rate 3e-5, batch 8), seleccionando 20 epochs mediante validación sobre 12 informes y reentrenando después sobre los 51 de entrenamiento más los 12 de validación. El entrenamiento completo se realizó en una GPU NVIDIA GB10 en aproximadamente 75 minutos. La motivación de las dos etapas es que las convenciones de las etiquetas débiles y las humanas difieren sustancialmente: las débiles marcan términos genéricos y cortos, mientras que los anotadores marcan nombres comerciales y frases más largas. Un modelo entrenado solo con etiquetas débiles quedó por debajo de una línea base de diccionario. Antes del entrenamiento se aplicó una limpieza mecánica a las etiquetas manuales (recorte de espacios y puntuación, descarte de spans con menos de dos caracteres alfanuméricos, eliminación de duplicados y fusión de solapamientos), reduciendo 446 spans a 337.

## Capacidades

- Extracción de entidades de tipo ADE (eventos adversos) en texto libre de informes de farmacovigilancia.
- Extracción de entidades de tipo DRUG (fármacos o vacunas), incluyendo nombres comerciales y frases como "1st dose of Shingrix".
- Etiquetado SEVERITY incluido pero marcado como experimental por el autor.
- Clasificación de tokens a nivel de word-piece con agrupación de entidades mediante `aggregation_strategy="simple"` en el pipeline de transformers.
- Exportación ONNX con versión cuantizada a 8 bits para inferencia en navegador mediante `@huggingface/transformers`.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multimodales.
- Modelo monolingüe en inglés; no se documenta soporte multilingüe.

## Casos de uso

- Revisión asistida de informes VAERS: el modelo preetiqueta eventos adversos y fármacos en lotes de informes de texto libre, reduciendo el trabajo manual de revisores de farmacovigilancia que después validan las entidades extraídas.
- Triaje y organización de grandes volúmenes de reportes: dado que el modelo procesa texto libre y devuelve spans estructurados, puede usarse para agrupar informes por reacción o producto antes de un análisis estadístico posterior.
- Extracción de señales para estudios observacionales: los spans de ADE y DRUG permiten construir tablas de coocurrencia fármaco-reacción que alimenten análisis de desproporcionalidad, siempre con revisión humana dado el F1 estricto limitado.
- Demo interactiva en navegador: la versión ONNX cuantizada (108 MB) permite desplegar la extracción de entidades en el cliente sin backend, útil para prototipos y formación de revisores.
- Preprocesamiento en pipelines de NLP clínico: el modelo puede actuar como primer paso de un pipeline que después aplique normalización a terminologías médicas (MedDRA, RxNorm) sobre los spans extraídos.
- Investigación académica sobre supervisión débil: el modelo y su código de reproducción sirven como caso de estudio de cómo las etiquetas débiles y las anotaciones humanas requieren una etapa de adaptación de convenciones.

## Benchmarks y rendimiento

Evaluación sobre 26 informes etiquetados manualmente no vistos en entrenamiento (89 entidades ADE y DRUG):

| Sistema | F1 estricto | F1 laxo |
|---|---|---|
| Línea base de diccionario | 0,259 | 0,443 |
| BioBERT solo con etiquetas débiles | 0,070 | 0,552 |
| BioBERT en dos etapas (este modelo) | 0,364 | 0,758 |

Desglose por tipo de entidad para este modelo:

| Tipo | P / R / F1 estricto | P / R / F1 laxo | Entidades de test |
|---|---|---|---|
| ADE | 0,292 / 0,339 / 0,313 | 0,764 / 0,742 / 0,753 | 62 |
| DRUG | 0,429 / 0,556 / 0,484 | 0,743 / 0,852 / 0,794 | 27 |

Comparación de versiones ONNX:

| Versión | Tamano | F1 estricto | F1 laxo |
|---|---|---|---|
| PyTorch / onnx/model.onnx | 431 MB | 0,364 | 0,758 |
| onnx/model_quantized.onnx (8-bit) | 108 MB | 0,342 | 0,755 |

El propio autor advierte que con solo 26 informes de test las cifras conllevan una incertidumbre amplia y deben considerarse preliminares. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos más overhead de activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- Versión ONNX cuantizada a 8 bits: 108 MB, ejecutable en CPU y en navegador.
- GPU recomendadas: no requiere GPU dedicada; una NVIDIA GB10 fue suficiente para entrenar en 75 minutos. Para inferencia, cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU consumer y en CPU: la versión cuantizada está pensada para ejecución en navegador.
- Opciones de despliegue: pipeline de transformers, ONNX Runtime, `@huggingface/transformers` en JavaScript, y potencialmente vLLM o TGI aunque no se documentan para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADEGuard BioBERT NER | 107,7 M | No disponible | NER de ADE/DRUG en farmacovigilancia | MIT | Hugging Face, ONNX, demo en navegador |
| BioBERT base (dmis-lab) | 108 M | 512 tokens | Modelo base biomédico, sin cabeza NER específica | Apache 2.0 | Hugging Face |
| BioBERT solo con etiquetas débiles (variante del autor) | 107,7 M | No disponible | NER de ADE/DRUG | MIT | No publicada como modelo independiente |
| Línea base de diccionario | No aplica | No aplica | Coincidencia exacta contra entidades de entrenamiento | No aplica | Referencia interna del paper |

No se dispone de comparación con otros modelos NER de farmacovigilancia publicados en la información proporcionada.

## Limitaciones y advertencias

- Conjunto de evaluación muy pequeño: 89 informes etiquetados en total y solo 26 para test, lo que implica intervalos de confianza amplios y resultados preliminares.
- F1 estricto bajo (0,364): el modelo frecuentemente delimita spans de forma distinta a los anotadores humanos, aunque el F1 laxo (0,758) indica que localiza la región correcta en tres de cada cuatro casos.
- La etiqueta SEVERITY es experimental y no se reportan métricas específicas para ella.
- Entrenado únicamente con datos de VAERS (vacunas en EE. UU.), lo que puede limitar su generalización a otros dominios farmacológicos o a fármacos no vacunales.
- Modelo monolingüe en inglés; no soporta castellano ni otros idiomas.
- Riesgo de alucinación y falsos positivos inherente a todo modelo NER; no debe usarse para diagnóstico, decisiones clínicas ni para establecer causalidad entre producto y reacción, tal como advierte el autor.
- Licencia MIT permite uso comercial, pero las limitaciones de rendimiento desaconsejan su uso en producción sin revisión humana.
- El autor revela que un modelo previo solo con etiquetas débiles fue evaluado en el test set y que una prueba de humo imprimió puntuaciones de test durante el desarrollo; la configuración final se evaluó una sola vez, pero la transparencia sobre este punto es relevante para interpretar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karthikeyan37/adeguard-biobert-ner
- Repositorio de código y pipeline completo: https://github.com/Karthikeyan37/ADEGuard_APP
- Demo en vivo (navegador): https://huggingface.co/spaces/karthikeyan37/ADEGuard
- Modelo base BioBERT: https://huggingface.co/dmis-lab/biobert-base-cased-v1.1
