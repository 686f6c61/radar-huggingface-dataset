# analystai-hq/finpdf-sec-page-gate-v1

## Resumen

`finpdf-sec-page-gate-v1` es un clasificador de texto en inglés desarrollado por AnalystAI (con ANA Studio) que puntúa el texto crudo extraído con `pdftotext` de páginas de informes SEC (formularios 10-K, 10-Q y 8-K) y separa las páginas que contienen estados financieros, tablas cuantitativas o desgloses numéricos de las que son portadas, índices, factores de riesgo, texto legal o prosa narrativa. Se construye sobre `microsoft/mdeberta-v3-base` (278 millones de parámetros) con destilación Soft-KL y calibración de temperatura (`T = 0.5954`).

Su función práctica es actuar como filtro previo (*gate*) delante de modelos de visión o parsers de tablas (Claude, GPT, Gemini, LlamaParse, Reducto): en CPU permite descartar entre el 51,5 % y el 63,8 % de las páginas de un informe SEC antes de pagar el coste de OCR o de inferencia multimodal. Está pensado para pipelines RAG sobre documentación financiera, donde el coste por página procesada con visión es el cuello de botella.

El modelo se entrenó con 3.492 páginas de 72 informes de 10 empresas, etiquetadas por un profesor (`deepseek-ai/DeepSeek-V4.1-Flash`), en una única GPU de consumo (RTX 3050 de 6 GB) durante 22,5 minutos. Se distribuye con licencia MIT y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3 / mDeBERTa-v3-base) para clasificación de secuencias |
| Parametros totales | 278.810.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length = 512`) |
| Tipos de cuantizacion | No se recomienda cuantizar a INT8; el autor indica cargar en FP32 (`torch_dtype=torch.float32`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3 en su variante multilingüe base (`microsoft/mdeberta-v3-base`), adaptado a clasificación binaria de secuencias con `AutoModelForSequenceClassification`. La entrada se trunca a 512 tokens, lo que cubre la mayoría de páginas de informes SEC una vez extraídas a texto plano. La salida son logits que deben dividirse por la temperatura de calibración `T = 0.5954` (archivo `calibration.json`) antes de aplicar softmax, de modo que la probabilidad resultante sea interpretable como probabilidad calibrada de que la página requiera visión o parseo de tablas.

El entrenamiento emplea destilación Soft-KL desde un profesor (`deepseek-ai/DeepSeek-V4.1-Flash`) sobre 3.492 páginas de 72 informes de 10 empresas, con un coste de API declarado de aproximadamente 0,65 USD. El conjunto de entrenamiento es disjunto en empresas y documentos respecto al conjunto de evaluación externo (33 empresas del S&P 500 de FinanceBench). El ajuste se realizó en `bf16` sobre una NVIDIA RTX 3050 de 6 GB en 22,5 minutos. En el test interno bloqueado y disjunto por empresa (`n = 530` páginas) se reporta ROC-AUC de 0,9842 y Brier de 0,0496; con banda 90/10 se resuelven 426 de 530 páginas (80,4 %) con 99,77 % de exactitud (0 falsos positivos, 1 falso negativo), y con banda 95/05 se resuelven 393 de 530 (74,2 %) con 100,00 % de exactitud.

## Capacidades

- Clasificación binaria calibrada de páginas de informes SEC: distingue páginas con estados financieros, tablas cuantitativas o desgloses numéricos de páginas de portada, índice, factores de riesgo, texto legal y prosa narrativa.
- Salida de probabilidad calibrada, apta para umbrales configurables (`p < 0,05`, `p < 0,10`, `p < 0,50`) y para cascadas de tres vías (`yes / no / escalate`).
- Triage semántico de tipos de tabla financiera donde una regla de densidad numérica ve cifras idénticas.
- Inferencia en CPU con coste muy bajo, pensada para ejecutarse antes de modelos de visión o parsers de tablas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es exclusivamente un clasificador de texto.
- Capacidad multilingüe: no disponible; el modelo está entrenado y evaluado solo en inglés.

## Casos de uso

- Filtro previo en pipelines RAG sobre informes SEC: cada página extraída con `pdftotext` se puntúa en CPU; las páginas con `p` por debajo del umbral se descartan y solo las restantes se envían a un modelo de visión o a un parser de tablas, reduciendo entre el 51,5 % y el 63,8 % de las llamadas costosas.
- Extracción de estados financieros con modelos multimodales: el gate identifica las páginas de balance, cuenta de resultados y flujo de caja para que el modelo de visión solo procese esas páginas, con el ahorro de coste y latencia correspondiente.
- Cascadas de tres vías con escalado selectivo: las páginas con probabilidad intermedia se marcan como `escalate` y se enrutan a un revisor humano o a un modelo mayor, mientras las de probabilidad extrema se resuelven automáticamente.
- Auditoría y control de calidad de extracciones: comparar las páginas que el gate marca como numéricas con las que el pipeline efectivamente parseó permite detectar páginas omitidas por error antes de publicar resultados.
- Procesamiento por lotes de archivos históricos: al ejecutarse en CPU y con 278 millones de parámetros, permite reprocesar miles de informes 10-K/10-Q/8-K en un servidor sin GPU.
- Enrutado previo en un sidecar FastAPI: el repositorio `analystai-hq/small-gate-kit` incluye un sidecar y scripts reproducibles de FinanceBench para integrar el gate como servicio HTTP delante del pipeline de extracción.
- Evaluación comparativa de parsers: usar el gate como referencia calibrada para medir qué porcentaje de páginas relevantes procesa cada parser de tablas y a qué coste.

## Benchmarks y rendimiento

Evaluación zero-shot sobre las 12.013 páginas de los 84 PDF SEC 10-K/10-Q/8-K públicos de Patronus FinanceBench (33 empresas del S&P 500 no vistas, 168 páginas de evidencia anotadas por humanos para 150 preguntas, sin solapamiento de empresa ni de documento con el entrenamiento):

| Metodo / umbral | Paginas descartadas (de 12.013) | Recall global (n=168) | Recall metricas financieras (n=69) | QA novel (n=46) | Prosa cualitativa (n=57) |
|---|---:|---:|---:|---:|---:|
| Baseline regex (`score < 10`) | 6.175 (51,4 %) | 149/168 (88,7 %) | 69/69 (100,0 %) | no disponible | no disponible |
| `finpdf-sec-page-gate-v1` (`p < 0,05`) | 6.189 (51,5 %) | 151/168 (89,9 %) | 69/69 (100,0 %) | 41/46 (89,1 %) | 44/57 (77,2 %) |
| `finpdf-sec-page-gate-v1` (`p < 0,10`) | 6.548 (54,5 %) | 146/168 (86,9 %) | 69/69 (100,0 %) | 38/46 (82,6 %) | 42/57 (73,7 %) |
| Baseline regex (`score < 20`) | 7.446 (62,0 %) | 140/168 (83,3 %) | 69/69 (100,0 %) | no disponible | no disponible |
| `finpdf-sec-page-gate-v1` (`p < 0,50`) | 7.665 (63,8 %) | 139/168 (82,7 %) | 69/69 (100,0 %) | 34/46 (73,9 %) | 39/57 (68,4 %) |

Test interno bloqueado y disjunto por empresa (`n = 530` páginas): ROC-AUC 0,9842, Brier 0,0496; banda 90/10 con 426/530 páginas resueltas (80,4 %) y 99,77 % de exactitud; banda 95/05 con 393/530 resueltas (74,2 %) y 100,00 % de exactitud.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 1,1 GB para los pesos de 278 millones de parámetros, más el overhead de activaciones para secuencias de 512 tokens; el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU; el autor lo presenta como modelo de inferencia en CPU. En GPU, cualquier tarjeta con 2 GB o más de VRAM es suficiente (RTX 3050 de 6 GB fue la usada para el entrenamiento).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna, y también en CPU.
- Opciones de despliegue: `transformers` (carga estándar con `AutoModelForSequenceClassification`), sidecar FastAPI incluido en `analystai-hq/small-gate-kit`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Advertencia de cuantización: el autor indica explícitamente no cuantizar DeBERTa-v3 a INT8 y cargar el modelo en FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finpdf-sec-page-gate-v1` | 278 M | 512 tokens | Clasificación binaria de páginas SEC (gate previo a visión) | MIT | Hugging Face, repo de 1,1 GB |
| Baseline regex (densidad numérica + palabras clave financieras) | no aplica | no aplica | Triage de páginas SEC | no aplica | Implementación propia |
| `microsoft/mdeberta-v3-base` (modelo base) | 278 M | 512 tokens | Encoder multilingüe de propósito general | MIT | Hugging Face |

Nota: el propio autor señala que, en 10-K limpios en inglés, el baseline regex obtiene 69/69 (100 %) de recall de métricas con un descarte del 51 % al 62 %, y que el gate solo mejora en +1,2 % el recall global con un 51,5 % de descarte. Las ventajas del modelo aparecen en probabilidades calibradas y cascadas de tres vías, en informes multilingües o con moneda distinta del dólar, y en el triage semántico de tipos de tabla. No se dispone de comparativa con otros clasificadores específicos de documentos financieros en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado en inglés; su uso con informes en otros idiomas no está validado.
- Ventaja limitada frente a reglas simples en 10-K limpios en inglés: el autor reconoce que un regex de densidad numérica + palabras clave financieras obtiene el 100 % de recall de métricas con descartes del 51 % al 62 %, por lo que en ese escenario concreto el modelo aporta una mejora marginal.
- Truncamiento a 512 tokens: las páginas más largas se truncan, de modo que la decisión se toma sobre el inicio de la página.
- Requiere aplicar la temperatura de calibración `T = 0,5954` para que las probabilidades sean significativas; sin ella, los umbrales no son comparables con los reportados.
- No debe cuantizarse a INT8 según el autor; hacerlo puede degradar la calibración.
- Riesgo de falsos negativos: con `p < 0,50` el recall global baja al 82,7 % y el de prosa cualitativa al 68,4 %, por lo que un umbral agresivo puede descartar páginas con evidencia relevante.
- Sesgos conocidos: no disponibles en la información proporcionada; el conjunto de entrenamiento son 72 informes de 10 empresas, lo que puede limitar la generalización a formatos, sectores o emisores atípicos.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- Uso en producción: el modelo es un filtro de triage, no un extractor; no debe usarse como fuente de cifras financieras ni como sustituto de la verificación humana en contextos regulatorios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/analystai-hq/finpdf-sec-page-gate-v1
- Repositorio de código, entrenador, sidecar FastAPI y scripts de FinanceBench: https://github.com/analystai-hq/small-gate-kit
- Sitio de AnalystAI: https://analystai.ai
- ANA Studio: https://anastudio.co
- FinanceBench (Patronus AI): https://github.com/patronus-ai/financebench
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
