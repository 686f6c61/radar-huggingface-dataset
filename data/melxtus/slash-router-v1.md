# Melxtus/slash-router-v1

## Resumen

Slash Router v1 es un sistema de enrutamiento de intenciones (*intent classification* para comandos tipo "slash") desarrollado por Melxtus y publicado en Hugging Face bajo licencia MIT. Se compone de tres niveles: `Slash-109M` (modelo ONNX INT8 de 181,5 MB para CPU), `Slash-Cascade` (escalado selectivo de consultas de bajo margen a un modelo de 9B) y `Slash-Max` (pila offline de investigación para techo de rendimiento). Resuelve el problema de clasificar intenciones de usuario en dominios de atención al cliente y comandos conversacionales con latencias de milisegundos y sin necesidad de GPU.

El modelo se entrenó y auditó en una única GPU de portátil de 8 GB, con un 0,00 % de contacto con etiquetas de test durante el entrenamiento, la calibración de temperatura y el pesado del ensemble. Su propuesta de valor es la eficiencia extrema: `Slash-109M` alcanza un 93,55 % de precisión media en BANKING77, CLINC150 y MASSIVE-en con 957 veces menos parámetros que una línea base de 105B. La versión v1 está marcada como obsoleta por `slash-router-v2` (v2.1), por lo que este repositorio se conserva únicamente por trazabilidad de auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de intenciones; el repositorio no detalla la arquitectura base) |
| Parametros totales | 109M (variante `Slash-109M`); pila `Slash-Cascade` con 0,77B efectivos; `Slash-Max` no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX); FP8 en la línea base de comparación Sarvam 105B |
| Idiomas soportados | Ingles (datasets BANKING77, CLINC150, MASSIVE-en y Bitext customer support) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) y matrices `.npz` congeladas para auditoría |

## Arquitectura y entrenamiento

El repositorio no publica detalles sobre la arquitectura interna del clasificador base de 109M (probablemente un transformer encoder o un modelo tipo DeBERTa/BERT, pero no se confirma en la model card). Lo que sí se documenta es una pila de tres niveles con estrategia de escalado en cascada: `Slash-109M` resuelve el 91,6 % de las consultas con margen superior a 0,80; las consultas restantes (8,4 %) se escalan a `GLiDE-9B` con `passes=1` para obtener predicciones más fiables. El techo offline `Slash-Max` usa una pila de 5 columnas con pesos congelados (`audit/job19_best_auditable.npz`).

Los datos de entrenamiento provienen de cuatro datasets públicos: PolyAI/banking77, CLINC OOS, AmazonScience/MASSIVE y Bitext customer-support. No se especifica el número de tokens ni la composición exacta del dataset, pero se garantiza que el 0,00 % de las etiquetas de test se tocaron durante el entrenamiento, la calibración de temperatura y el pesado del ensemble. La calibración de ECE (error de calibración esperado) se reporta como 0,0101 en 3 dominios adaptados y 0,0283 en 4 splits. Hay un registro de resultados negativos documentado (`audit/EXPERIMENT_LEDGER.md`) que incluye intentos descartados con RAC-DeBERTa, Qwen3-4B, Qwen3-Reranker-4B, GLiDE-27B y GLiDE-2B.

## Capacidades

- Clasificación de intenciones multi-dominio (BANKING77, CLINC OOS, MASSIVE-en).
- Enrutamiento de comandos *slash* con detección de intención y umbral de margen para escalado.
- Detección fuera de dominio (OOD) mediante margen de confianza: los queries con margen inferior a 0,80 se derivan al nivel superior.
- Ejecución en CPU pura con latencia p50 de 7,1-7,8 ms y p95 de 8,7-11,0 ms.
- Servidor FastAPI con endpoint `/route` y throughput de 205 req/s en modo concurrente.
- Modo cascada con escalado opcional a `GLiDE-9B` (`--enable-9b`) con `passes=1`.
- No soporta generación de texto libre, tool calling, visión, audio ni agentes multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Enrutado de comandos slash en chatbots locales: clasificar un input de usuario en una de las intenciones del dominio activo antes de invocar la herramienta o flujo correspondiente, con 7-8 ms de latencia y sin GPU.
- Pre-filtrado en asistentes de atención al cliente: decidir el dominio (banking, telecom, soporte técnico) y derivar solo el 8,4 % de consultas ambiguas a un LLM mayor, optimizando el coste por debajo de 0,77B de parámetros efectivos.
- Control de acceso o moderación de comandos en aplicaciones de escritorio: validar que un comando `/x` pertenece a una intención conocida antes de ejecutarlo, con detección OOD para rechazar instrucciones fuera de catálogo.
- Pipeline de microservicios FastAPI: desplegar `serve_router.py` y consumir el endpoint `/route` para clasificar peticiones en un entorno sin GPU (contenedores pequeños, 181,5 MB de pesos).
- Investigación reproducible sobre clasificación de intenciones con calibración: reutilizar los `.npz` congelados y `MANIFEST.sha256` para reproducir exactamente las métricas ECE y comparar estrategias de ensemble.
- Análisis de logs de conversaciones: clasificar lotes offline de mensajes con la variante `Slash-Max` (techo de 96,02 %, ECE 0,0101) para etiquetar históricos y auditar sesgos del enrutador.
- Benchmarking de robustez OOD: usar la brecha entre `Slash-109M` (93,55 %) y `Slash-Cascade` (95,51 %) para medir el valor de escalar un 8,4 % de consultas, útil en estudios de coste-calidad en sistemas de routing.

## Benchmarks y rendimiento

| Nivel / Modelo | Huella | Latencia | BT-27 (0-shot) | BANKING77 | CLINC150 | MASSIVE-en | 4-Split Mean | 3-Adapted Mean | ECE |
|---|---|---|---|---|---|---|---|---|---|
| Sarvam 105B (línea base) | 120 GB FP8 | Nube | 99,70 % | 91,75 % | 96,64 % | 89,21 % | 94,33 % | 92,53 % | 0,0472 |
| Slash-109M (INT8 ONNX) | 181,5 MB | 7,84 ms p50 CPU | 98,20 % | 93,47 % | 97,40 % | 89,78 % | 94,71 % | 93,55 % | 0,0209 |
| Slash-Cascade (INT8 → 9B) | 0,77B efectivos | 8,4 % escalado | 98,20 % | 94,61 % | 98,07 % | 91,16 % | 95,51 % | 94,61 % | No disponible |
| Slash-Max (techo bloqueado) | GPU 8 GB local | Offline/lote | 98,20 % | 95,32 % | 98,31 % | 92,23 % | 96,02 % | 95,29 % | 0,0101 (3 dominios) / 0,0283 (4 splits) |

Precisión micro de `Slash-Max` sobre 11.554 filas: 95,94 % (IC de Wilson al 95 %: [95,57 %, 96,29 %]). No se publican resultados de MMLU, HumanEval ni GSM8K (no aplica: el modelo no es generativo).

## Requisitos de hardware

- Inferencia en CPU pura recomendada para `Slash-109M`: 181,5 MB de pesos INT8, sin GPU (el modelo se construyó en una GPU de portátil de 8 GB solo para entrenamiento/auditoría).
- Latencia p50 de 7,1-7,8 ms y p95 de 8,7-11,0 ms en CPU; throughput de 205 req/s en FastAPI concurrente.
- `Slash-Cascade` requiere `GLiDE-9B` para el 8,4 % de consultas escaladas (opcional con `--enable-9b`), prolongando la latencia de esas peticiones.
- `Slash-Max` es una pila offline para investigación, no un modelo desplegable en producción; se ejecuta en lote en GPU de 8 GB.
- Opciones de despliegue: ONNX Runtime (CPU), servidor FastAPI incluido (`serve_router.py --port 8081`) y consumo HTTP vía `POST /route`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador ONNX).
- Cabe holgadamente en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, iGPU) y en CPU ARM o x86, dado su tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 3 dominios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sarvam 105B (línea base del repositorio) | 105B | No disponible | 92,53 % | No disponible | Nube |
| Slash-109M (este modelo) | 109M | No disponible | 93,55 % | MIT | Hugging Face (ONNX) |
| Slash-Cascade | 0,77B efectivos | No disponible | 94,61 % | MIT | Hugging Face, con `GLiDE-9B` |
| Sarvam 105B FP8 | 105B | No disponible | 94,33 % (4-split) | No disponible | Nube |

Advertencia de comparativa: el repositorio solo compara con Sarvam 105B y con sus propios niveles internos (`Slash-109M`, `Slash-Cascade`, `Slash-Max`). No se publican comparaciones directas con clasificadores estándar tipo DeBERTa/BERT-base afinados, lo cual limita la evaluación independiente. La versión v2 (v2.1) añade `Slash-Mini-6L` (59 MB, speedup 2,5-4,1× en CPU), defensas OOD Mahalanobis + Energy (95,8 % en CLINC OOS) y resiliencia +15,7 puntos a erratas, lo que convierte a v1 en una referencia histórica.

## Limitaciones y advertencias

- **Modelo obsoleto:** la model card lo declara superseded por `Melxtus/slash-router-v2` (v2.1); el repositorio se mantiene solo por trazabilidad. Para uso nuevo, evaluar v2 antes que v1.
- **Solo inglés en los datasets de entrenamiento** (BANKING77, CLINC150, MASSIVE-en y Bitext-English): no hay evidencia de rendimiento en castellano ni en otros idiomas. Los campos "Idiomas" vienen como "no disponibles" en el repositorio.
- **Tarea restringida:** no es un modelo generativo; no soporta tool calling nativo, agentes multi-paso, visión ni audio.
- **Escalado a 9B:** `Slash-Cascade` depende de `GLiDE-9B` para el 8,4 % de consultas; sin esa dependencia, la precisión cae al nivel de `Slash-109M` (93,55 % en 3 dominios adaptados).
- **Zero-shot en BT-27:** el 98,20 % en Bitext-27 se obtiene emparejando `Slash-109M` con `GLiDE-9B` zero-shot; la tubería v1 desactiva por defecto el override zero-shot de 9B en dominios adaptados según el "Job 28C".
- **Riesgo de alucinación:** aplicable a las consultas que pasan por `GLiDE-9B`; el clasificador base de 109M no genera texto y no alucina, pero puede etiquetar erróneamente consultas ambiguas con margen inferior a 0,80.
- **Metodología auditable pero limitada:** el test-label touch de 0,00 % se aplica al ensamblaje y calibración, pero no se describen los splits concretos ni la variabilidad entre ejecuciones; los intervalos de confianza solo se reportan para `Slash-Max` (IC 95 % [95,57 %, 96,29 %]).
- **Licencia MIT:** permite uso comercial y modificación sin restricciones, pero conviene revisar la licencia de `GLiDE-9B` si se habilita el escalado.
- **Tamaño de muestra desconocido:** no se especifica el número de ejemplos de entrenamiento ni de validación utilizado para la calibración de temperatura.

## Enlaces

- Hugging Face: https://huggingface.co/Melxtus/slash-router-v1
- Versión sucesora v2: https://huggingface.co/Melxtus/slash-router-v2
- Demo WASM en navegador (v2): https://huggingface.co/spaces/Melxtus/slash-router-v2-demo
- Dataset PolyAI/banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset CLINC OOS: https://huggingface.co/datasets/clinc_oos
- Dataset AmazonScience/MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset Bitext customer support: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
