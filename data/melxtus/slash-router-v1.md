# Melxtus/slash-router-v1

## Resumen

Slash Router v1 (`Melxtus/slash-router-v1`) es un modelo de clasificación de intenciones (intent classification) desarrollado por Melxtus, empaquetado en formato ONNX con cuantización int8 para ejecución en CPU y dispositivos edge. Forma parte de una pila de enrutamiento local denominada Slash, estructurada en tres niveles: `Slash-109M` (edge en CPU), `Slash-Cascade` (escalado selectivo a un modelo de 9B) y `Slash-Max` (techo de investigación offline). El modelo resuelve el problema de enrutar consultas de usuario hacia la intención o dominio correcto con baja latencia y sin dependencia de GPU.

Su relevancia radica en que el componente principal, `Slash-109M`, ocupa 181,5 MB en INT8 ONNX, presenta una latencia p50 de 7,1–7,8 ms en CPU y alcanza un 93,55 % de media en tres dominios adaptados (BANKING77, CLINC150 y MASSIVE-en), superando en +1,02 puntos a un baseline de 105B parámetros en FP8 con 957 veces menos parámetros. El modelo se entrenó y auditó en una única GPU de portátil de 8 GB con un 0,00 % de contacto con etiquetas de test durante el entrenamiento, la calibración de temperatura y el pesado del ensemble.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de intenciones; el componente principal se denomina Slash-109M) |
| Parametros totales | 109M en el componente principal (`Slash-109M`); 0,77B efectivos en `Slash-Cascade` |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | No disponibles (datasets en inglés: BANKING77, CLINC150, MASSIVE-en, Bitext-27) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8), con auditorías congeladas en `.npz` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del clasificador (tipo de transformer o encoder concreto). El sistema se organiza como una pila de tres niveles: `Slash-109M` como clasificador base en CPU, `Slash-Cascade` que escala únicamente el 8,4 % de consultas con menor margen (margen < 0,80) a `GLiDE-9B` con `passes=1`, y `Slash-Max` como ensemble offline de cinco columnas nativas de dominio (archivo `audit/job19_best_auditable.npz`).

El entrenamiento se realizó sobre los datasets PolyAI/banking77, clinc_oos, AmazonScience/massive y bitext/Bitext-customer-support-llm-chatbot-training-dataset. El autor declara un 0,00 % de contacto con etiquetas de test en entrenamiento, calibración de temperatura y pesado del ensemble, y documenta un registro de resultados negativos con modelos descartados (RAC-DeBERTa, Qwen3-4B FP8-LoRA, Qwen3-Reranker-4B, GLiDE-27B NF4 y HGPTQ, GLiDE-2B y GLiDE-9B con `passes=1` frente a `passes=2`). No se especifican el número de tokens de entrenamiento ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de intenciones y enrutamiento de consultas hacia dominios o esquemas predefinidos.
- Ejecución en CPU sin GPU (edge-ai) con cuantización INT8 ONNX.
- Escalado selectivo a un modelo mayor (`GLiDE-9B`) para consultas de baja confianza mediante umbral de margen.
- Servidor FastAPI incluido (`serve_router.py`) con endpoint `/route` para integración en producción.
- Procesamiento concurrente: 205 req/s en FastAPI según el autor.
- Cobertura de tres esquemas adaptados (BANKING77, CLINC150, MASSIVE-en) y emparejamiento zero-shot con `GLiDE-9B` en Bitext-27 no visto.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo clasifica la intención de mensajes entrantes (por ejemplo, "Why is my card payment still pending?") y los dirige al departamento o flujo adecuado, con latencia p50 inferior a 8 ms en CPU.
- Clasificación de tickets en soporte bancario: usando el esquema BANKING77 (93,47 % en `Slash-109M`), permite etiquetar automáticamente incidencias de tarjetas, transferencias o reclamaciones en pipelines de back-office.
- Enrutamiento en asistentes de voz o chatbots edge: al ejecutarse en CPU con 181,5 MB, puede desplegarse en dispositivos sin GPU para decidir si una consulta requiere escalado a un modelo mayor.
- Filtrado previo en sistemas RAG o agentes: clasificar la intención antes de invocar herramientas o recuperar documentos, reduciendo el coste de llamadas a modelos grandes.
- Escalado selectivo en producción: `Slash-Cascade` solo envía el 8,4 % de consultas de menor margen a `GLiDE-9B`, lo que permite mantener latencia baja y precisión del 95,51 % de media en cuatro splits.
- Auditoría y reproducibilidad de modelos: el repositorio incluye `MANIFEST.sha256`, arrays de predicciones congeladas y un registro de experimentos negativos, útil para equipos que necesitan trazabilidad en sistemas de clasificación.
- Procesamiento por lotes offline: `Slash-Max` alcanza un 96,02 % de media en cuatro splits y un 95,94 % de precisión micro sobre 11.554 filas, adecuado para reetiquetado o análisis masivo de corpus.

## Benchmarks y rendimiento

| Tier / Modelo | Huella | Latencia | BT-27 (0-shot) | BANKING77 | CLINC150 | MASSIVE-en | Media 4-split | Media 3-adaptados | vs 105B | ECE |
|---|---|---|---|---|---|---|---|---|---|---|
| Sarvam 105B (baseline) | 120 GB FP8 | Cloud | 99,70 % | 91,75 % | 96,64 % | 89,21 % | 94,33 % | 92,53 % | — | 0,0472 |
| Slash-109M (INT8 ONNX) | 181,5 MB | 7,84 ms CPU p50 | 98,20 %* | 93,47 % | 97,40 % | 89,78 % | 94,71 % | 93,55 % | +1,02 (3-dom) | 0,0259 |
| Slash-Cascade (INT8 → 9B) | 0,77B efectivos | 8,4 % escalado | 98,20 % | 94,64 % | 98,04 % | 91,06 % | 95,51 % | 94,58 % | +1,18 | — |
| Slash-Max (techo offline) | GPU local 8 GB | Offline/lote | 98,20 % | 95,32 % | 98,31 % | 92,23 % | 96,02 % | 95,29 % | +1,69 | 0,0101 (3-dom) / 0,0283 (4-split) |

\*`Slash-109M` cubre los tres esquemas adaptados en CPU y se empareja con `GLiDE-9B` zero-shot en Bitext-27 no visto. Precisión micro de `Slash-Max` sobre 11.554 filas: 95,94 % (IC de Wilson al 95 %: [95,57 %, 96,29 %]). Los datos proceden de la model card del autor y no se han verificado de forma independiente.

## Requisitos de hardware

- Inferencia en CPU: `Slash-109M` en INT8 ONNX ocupa 181,5 MB y no requiere GPU; el autor reporta 7,1–7,8 ms p50 (8,7–11,0 ms p95) en CPU.
- GPU: no se especifica una GPU mínima para el componente base. El entrenamiento y auditoría se realizaron en una GPU de portátil de 8 GB.
- Escalado opcional: `Slash-Cascade` usa `GLiDE-9B` con `passes=1` para el 8,4 % de consultas de menor margen; el autor indica que `passes=1` aporta aproximadamente un 35 % de aceleración y menor NLL en BT/B77.
- Despliegue: servidor FastAPI incluido (`serve_router.py --port 8081`, con `--enable-9b` para escalado en GPU local) y scripts de inferencia (`infer_router.py`, `verify_release.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 205 req/s en FastAPI concurrente según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Huella | Contexto | Rendimiento (media 3-adaptados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Slash-109M | 109M | 181,5 MB INT8 ONNX | No disponible | 93,55 % | MIT | Hugging Face (ONNX) |
| Slash-Cascade | 0,77B efectivos | INT8 + 9B bajo demanda | No disponible | 94,58 % | MIT | Hugging Face (ONNX) |
| Sarvam 105B | 105B | 120 GB FP8 | No disponible | 92,53 % | No disponible | Baseline en la model card |
| GLiDE-9B | 9B | No disponible | No disponible | No disponible | No disponible | Componente de escalado citado |

No se dispone de datos de otros clasificadores de intenciones comparables (por ejemplo, modelos basados en DeBERTa o BERT) en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks proceden exclusivamente de la model card del autor y no se han verificado de forma independiente.
- Los idiomas soportados no están declarados; los datasets de entrenamiento son en inglés, por lo que el rendimiento en castellano u otros idiomas no está documentado.
- La longitud de contexto no está especificada, lo que limita la evaluación para consultas largas.
- El modelo es un clasificador de intenciones, no un generador: no produce respuestas, solo etiquetas de enrutamiento.
- El componente `Slash-Cascade` depende de `GLiDE-9B`, cuyos detalles de licencia y disponibilidad no se indican en la información disponible.
- El autor documenta resultados negativos con varios modelos descartados, lo que sugiere que la selección de arquitectura y configuración es sensible al ajuste.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopción externa.
- La licencia MIT permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (BANKING77, CLINC150, MASSIVE, Bitext) antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Melxtus/slash-router-v1
- Datasets citados:
  - https://huggingface.co/datasets/PolyAI/banking77
  - https://huggingface.co/datasets/clinc_oos
  - https://huggingface.co/datasets/AmazonScience/massive
  - https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
