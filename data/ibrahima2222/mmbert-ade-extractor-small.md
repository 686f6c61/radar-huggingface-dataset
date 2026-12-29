# ibrahima2222/mmbert-ade-extractor-small

## Resumen

`ibrahima2222/mmbert-ade-extractor-small` es un modelo de etiquetado de tokens (token classification) orientado a la extraccion de entidades en texto biomedico: detecta farmacos (`DRUG`) y efectos adversos (`ADVERSE_EFFECT`) en frases clinicas en ingles. Lo publica el usuario `ibrahima2222` el 26 de diciembre de 2026 y deriva del encoder `jhu-clsp/mmBERT-small` (familia ModernBERT, 140,6 millones de parametros, contexto de 8192 tokens, disenado para ser multilingue). Su publicacion es reciente y la descarga es baja (49 descargas, 0 likes en los metadatos del Hub), por lo que debe considerarse un modelo de nicho y en fase temprana de validacion por la comunidad.

Resuelve un problema concreto de farmacovigilancia: la extraccion automatica de senales de reacciones adversas a medicamentos (RAM) a partir de texto libre, un paso previo a la revision humana en sistemas de notificacion espontanea o vigilancia bibliografica. Se entrena exclusivamente sobre el corpus publico ADE-Corpus-v2 (`Ade_corpus_v2_drug_ade_relation`) ampliado con frases biomedicas no relacionadas con ADE, con el objetivo de reducir falsos positivos en texto clinico limpio sin usar datos clinicos restringidos.

Su relevancia practica radica en tres factores: ventana de contexto de 8192 tokens (frente a los 512 de los baselines tipo PubMedBERT), licencia Apache 2.0 sin restricciones para uso comercial y exportacion a ONNX/transformers.js con cuantizacion QUInt8 (268,4 MB), lo que permite ejecutarlo en navegador o CPU con latencias de decenas de milisegundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer de `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.643.461 (metadatos del Hub; la model card cita 141M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | FP32 y QUInt8 (`onnx/model.onnx` y `onnx/model_quantized.onnx`) |
| Idiomas soportados | Ingles (`en`); el modelo base mmBERT se declara multilingue, pero el fine-tuning y los ejemplos son en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder de arquitectura ModernBERT, la variante de `jhu-clsp/mmBERT-small` (base declarada en los metadatos). Se utiliza como backbone para una cabeza de token classification con las etiquetas `DRUG` y `ADVERSE_EFFECT`. El contexto de 8192 tokens permite procesar abstracts completos, notas de caso o parrafos extensos sin trocear y sin perder coherencia entre el farmaco mencionado al principio y el efecto adverso descrito posteriormente.

El entrenamiento se realizo exclusivamente con datos publicos: el subconjunto `Ade_corpus_v2_drug_ade_relation` de ADE-Corpus-v2, ampliado con frases biomedicas sin eventos adversos verificadas. La model card subraya que no se usaron datos clinicos restringidos, lo que simplifica el cumplimiento normativo en Europa. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de ajuste adicional (por ejemplo, DPO o busqueda de hiperparametros). La innovacion principal no esta en la arquitectura (un finetuning estandar de un encoder) sino en la incorporacion de negativos duros no-ADE para reducir falsos positivos sobre texto clinico normal.

## Capacidades

- Extraccion de spans de farmacos (`DRUG`) y efectos adversos (`ADVERSE_EFFECT`) en frases biomedicas en ingles.
- Etiquetado de tokens con agregacion de spans (`aggregation_strategy="simple"` en el pipeline de transformers).
- Procesamiento de documentos largos de hasta 8192 tokens en una sola pasada.
- Ejecucion en CPU y en navegador gracias a los artefactos ONNX y a la etiqueta `transformers.js`.
- Soporte del modelo base mmBERT para otros idiomas a nivel de embedding, aunque el modelo afinado esta optimizado para ingles.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo think: es un modelo discriminatorio de tipo encoder.
- No es multimodal (sin vision ni audio) ni generativo de texto libre.

## Casos de uso

- Vigilancia de notificaciones espontaneas: procesar lotes de descripciones de reacciones adversas y extraer pares (farmaco, efecto) para triage previo a la revision humana en un sistema de farmacovigilancia.
- Revisión sistematica de literatura: recorrer abstracts de PubMed completos (hasta 8192 tokens) y marcar automaticamente menciones de farmacos y efectos adversos, reduciendo el cribado manual.
- Analisis de informes de ensayos clinicos internos: detectar eventos adversos en informes narrativos cortos en ingles, con la ventaja de que el contexto largo evita perder entidades por particionado.
- Integracion en navegador con transformers.js: desplegar un extractor local de efectos adversos en una aplicacion web de gestion de historiales, con la variante cuantizada QUInt8 (268,4 MB) sin salida a servidor.
- Cribado de resumenes de casos clinicos: identificar si un caso menciona interacciones farmaco-reaccion antes de remitirlo a un especialista.
- Etiquetado asistido para creacion de corpus: generar anotaciones preliminares sobre nuevos textos para acelerar el entrenamiento de modelos downstream o la validacion manual.
- Deteccion de ototoxicidad, hepatotoxicidad o sindromes graves en frases como las de los ejemplos de la model card, utiles en sistemas de alerta temprana de seguridad farmacologica.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test retenido (1140 frases, incluidas 500 negativas duras no-ADE), F1 exacto de entidad con `seqeval`:

| Modelo | F1 global | F1 `DRUG` | F1 `ADVERSE_EFFECT` | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| `mmbert-ade-extractor-small` (141M, 8192 ctx) | 0.7972 | 0.8550 | 0.7453 | 0.7776 | 0.8178 |
| `mmbert-ade-extractor-base` (307M, 8192 ctx) | 0.7685 | 0.8456 | 0.6994 | 0.7362 | 0.8037 |
| BiomedBERT / PubMedBERT (110M, 512 ctx, solo ingles) | 0.7992 | 0.8758 | 0.7316 | 0.7457 | 0.8609 |

Latencias publicadas en CPU (4 hilos, secuencia de 128 tokens):

| Artefacto | Tamano | Paridad de tokens vs PyTorch | Latencia CPU |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 563,1 MB | 100,00% | 61,42 ms |
| `onnx/model_quantized.onnx` (QUInt8) | 268,4 MB | 100,00% | 66,33 ms |

El modelo small supera a su hermano base de 307M en este benchmark, y se queda a 0,002 puntos del F1 global de PubMedBERT con un contexto 16 veces mayor. El recall es inferior al del baseline (0,8178 frente a 0,8609).

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 0,56 GB solo de pesos (140,6M de parametros), mas overhead de activaciones para 8192 tokens; en la practica, cabe en cualquier GPU de 4 GB o superior.
- Version cuantizada QUInt8: 268,4 MB, ejecutable en CPU sin GPU dedicada, con latencia de 66,33 ms para 128 tokens en 4 hilos de CPU.
- GPU recomendadas: cualquier RTX 3060, RTX 4090 o superior; para lotes grandes en produccion, A100 o H100 con vLLM/TGI para token classification (soporte experimental).
- Si cabe en consumer GPU: si, en cualquier GPU con al menos 2 GB de VRAM (incluso GPUs integradas para la variante cuantizada).
- Opciones de despliegue: transformers (pipeline `token-classification`), ONNX Runtime, transformers.js en navegador, y TGI o vLLM con soporte de token classification.
- Throughput: no se publican mediciones de throughput por lote; solo las latencias individuales del cuadro anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 global (ADE) | Licencia | Idiomas | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| `mmbert-ade-extractor-small` | 140,6M | 8192 | 0,7972 | Apache 2.0 | en (base multilingue) | ONNX, safetensors, transformers.js |
| `mmbert-ade-extractor-base` | 307M | 8192 | 0,7685 | Apache 2.0 (mismo autor) | en (base multilingue) | ONNX, safetensors |
| BiomedBERT / PubMedBERT | 110M | 512 | 0,7992 | Apache 2.0 (comunidad biomedica) | en | Amplia, muchos repositorios |
| No disponible | - | - | - | - | - | - |

La comparativa publicada en la model card solo incluye estos tres. No hay datos sobre otros extractores publicos de efectos adversos (por ejemplo, modelos especificos de farmacovigilancia) en la informacion disponible.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado sobre ADE-Corpus-v2 (casos reportados de reacciones adversas), por lo que puede no generalizar bien a notas clinicas reales con jerga, abreviaturas o grafitos.
- Idioma: aunque el modelo base mmBERT es multilingue, el fine-tuning y los tests son en ingles; no hay evidencia de rendimiento en castellano. No debe usarse en produccion en castellano sin validacion propia.
- Alucinacion controlada: al ser un extractor de spans, no genera contenido, pero puede asignar etiquetas erroneas en texto ambiguo o sin relacion con ADE.
- Falsos positivos/negativos: la precision es de 0,7776 y el recall de 0,8178; se recomienda revisar humano en contextos de seguridad farmacologica.
- Ausencia de validacion independiente: la model card publica datos sobre su propio split; no se han encontrado evaluaciones por terceros.
- Repositorio reciente y sin adopcion: 49 descargas y 0 likes a fecha de la consulta; hay riesgo de que el modelo carezca de mantenimiento.
- Licencia Apache 2.0: sin restricciones para uso comercial, pero la responsabilidad legal sobre decisiones clinicas recae en el implementador.
- Efectos secundarios de contexto largo: con 8192 tokens el coste de atencion crece de forma cuadratica; conviene truncar o fragmentar si no se necesita el contexto completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-ade-extractor-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo hermano (base): https://huggingface.co/ibrahima2222/mmbert-ade-extractor-base
- Clasificador de frases: https://huggingface.co/ibrahima2222/mmbert-adverse-drug-event-base
- Codigo reproducible: https://github.com/ibusnowden/cookbook
- Dataset: https://huggingface.co/datasets/ade-benchmark-corpus/ade_corpus_v2
- Baseline PubMedBERT: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
