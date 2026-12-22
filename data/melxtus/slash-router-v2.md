# Melxtus/slash-router-v2

## Resumen

Slash Router v2.1 (`Melxtus/slash-router-v2`) es un sistema de enrutamiento de intenciones y defensa OOD (out-of-distribution) en dos etapas, cuantizado a INT8 en formato ONNX y diseñado para ejecutarse íntegramente en CPU. Lo desarrolla el usuario Melxtus y se apoya en dos modelos base de Sentence Transformers: `all-MiniLM-L6-v2` (etapa rápida, 6 capas, 22,8 M de parámetros) y `BAAI/bge-base-en-v1.5` (verificador, 12 capas, 109,7 M de parámetros). El problema que resuelve es la clasificación de intención con detección de consultas fuera de dominio en entornos de borde, sin depender de modelos de miles de millones de parámetros ni de backend en la nube.

Su relevancia actual radica en la relación precisión/coste: la cascada por defecto (`cascade_balanced`, 15 % de derivación) alcanza un 93,82 % de media en tres dominios (BANKING77, CLINC150 y MASSIVE-en) con 4,24 ms de latencia p50 en CPU de 4 hilos, frente a los 10,45 ms del verificador completo y a los 120 GB de huella de un modelo baseline de 105 B en FP8. Además, incorpora una puerta OOD basada en energía y distancia de Mahalanobis con 0,062 ms por consulta que detecta el 95,8 % de las consultas `oos` de CLINC-150 con solo un 2,0 % de fuga en la etapa 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder en cascada de dos etapas: `Slash-Mini-6L` (6 capas, dimensión 384) + `Slash-109M v2` (12 capas, dimensión 768) |
| Parametros totales | 22,8 M (etapa 1) + 109,7 M (etapa 2); 132,5 M en cascada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El sistema es una cascada de dos encoders transformer con vocabulario WordPiece compartido de 30.522 tokens, de modo que cada consulta se tokeniza una sola vez mediante la librería Rust `tokenizers` (aproximadamente 0,04 ms). La etapa 1, `Slash-Mini-6L`, deriva de `all-MiniLM-L6-v2` y actúa como ruta rápida con 8,0 veces menos FLOPs de transformer que el verificador. La etapa 2, `Slash-109M v2`, deriva de `bge-base-en-v1.5` y se activa de forma adaptativa solo sobre el 16,2 % de consultas con menor margen o cola OOD en el perfil por defecto (`cascade_balanced`, presupuesto del 15 %). Existen además los perfiles `mini` (0 % de derivación), `cascade_fast` (10 %) y `full_v2` (100 %).

El entrenamiento se realizó con datos de `PolyAI/banking77`, `clinc/clinc_oos` y `mteb/MassiveIntentClassification`, y la model card declara un 0,00 % de contacto con etiquetas de test en destilación, escalado de temperatura, ajuste de la puerta OOD y calibración de umbrales de cascada. La defensa OOD combina pre-filtrado por energía (que evita Mahalanobis en el 80,6 % de consultas ID limpias, con una puerta 4,2 veces más rápida) con distancia de Mahalanobis y puntuaciones z. No se menciona RLHF ni DPO; el paradigma es de destilación y clasificación supervisada.

## Capacidades

- Clasificación de intención en inglés sobre dominios de banca, atención al cliente y asistentes virtuales.
- Detección de consultas fuera de dominio (OOD) con puerta de energía + Mahalanobis.
- Enrutamiento en cascada con derivación adaptativa a un verificador más grande.
- Ejecución 100 % en CPU con cuantización INT8 y formato ONNX.
- Demo en navegador mediante WASM (Space `Melxtus/slash-router-v2-demo`), sin llamadas a servidor.
- Resistencia a perturbaciones adversariales: erratas, relleno, truncado y consultas compuestas.
- No soporta tool calling, generación de texto libre, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de consultas en asistentes de banca: el modelo clasifica la intención de cada mensaje del usuario y deriva las consultas ambiguas al verificador, con 94,06 % en BANKING77 en el perfil `cascade_balanced`.
- Filtro de entrada en chatbots de atención al cliente: la puerta OOD rechaza consultas fuera de catálogo antes de invocar un LLM generativo, con 95,8 % de recall sobre CLINC-150 `oos` y solo 2,0 % de fuga.
- Clasificación en dispositivos de borde: con 59 MB en INT8 para la etapa rápida y 2,54 ms p50 en CPU de 4 hilos, es viable en portátiles y dispositivos sin GPU.
- Demo interactiva en navegador: la versión WASM permite probar la cascada en cliente sin backend, útil para validación rápida de taxonomías de intención.
- Pre-filtrado en pipelines RAG o de agentes: reducir el conjunto de herramientas o dominios candidatos antes de llamar a un modelo mayor, ahorrando coste de inferencia.
- Monitorización de calidad de diálogo: detectar consultas OOD en producción para identificar huecos en la taxonomía de intenciones.
- Clasificación robusta ante ruido de usuario: tolera erratas y truncados con 89,20 % en `typo1_filler` y 80,93 % en `trunc80` en el perfil por defecto.

## Benchmarks y rendimiento

Precisión en test no tocado (3 dominios, N = 10.554 adaptadas + 1.000 OOS + 1.000 BT-27):

| Perfil | Huella | Derivación | BANKING77 | CLINC150 | MASSIVE-en | Media 3 dominios | 4-split (con BT) | p50 CPU | Aceleración vs v2 |
|---|---|---|---|---|---|---|---|---|---|
| Sarvam 105B FP8 (baseline) | 120 GB | — | 91,75 % | 96,64 % | 89,21 % | 92,53 % | 94,33 % | Nube | — |
| Slash-109M v1 INT8 | 181,5 MB | — | 93,47 % | 97,40 % | 89,78 % | 93,55 % | 94,71 % | — | — |
| `mini` (Slash-Mini-6L) | 59,0 MB | 0,0 % | 93,73 % | 97,09 % | 89,31 % | 93,38 % | 94,58 % | 2,54 ms | 4,11× |
| `cascade_fast` (10 %) | 59 + 182 MB | 11,5 % | 94,03 % | 97,56 % | 89,78 % | 93,79 % | 94,89 % | 3,75 ms | 2,79× |
| `cascade_balanced` (15 %, por defecto) | 59 + 182 MB | 16,2 % | 94,06 % | 97,53 % | 89,88 % | 93,82 % | 94,92 % | 4,24 ms | 2,47× |
| `full_v2` (Slash-109M v2) | 182,0 MB | 100,0 % | 94,03 % | 97,53 % | 89,81 % | 93,79 % | 94,89 % | 10,45 ms | 1,00× |

Robustez adversarial (N = 750 por nivel, test no tocado):

| Nivel | Slash-109M v1 | Slash-Mini-6L | Cascade 15 % | Slash-109M v2 | C15 vs v1 | Error silencioso (v1 → C15 / v2) |
|---|---|---|---|---|---|---|
| `clean` | 93,47 % | 93,47 % | 93,60 % | 93,73 % | +0,13 | — → 3,33 % / 2,80 % |
| `typo1_filler` | 78,67 % | 83,20 % | 89,20 % | 89,07 % | +10,53 | — → 2,80 % / 2,27 % |
| `typo2_kb` | 69,73 % | 78,00 % | 83,60 % | 83,20 % | +13,87 | — → 2,27 % / 1,87 % |
| `trunc80` | 76,27 % | 79,87 % | 80,93 % | 80,93 % | +4,66 | — → 3,73 % / 3,33 % |
| `trunc65` | 63,20 % | 68,13 % | 69,07 % | 68,93 % | +5,87 | — → 4,53 % / 4,27 % |
| `trunc50` | 51,20 % | 55,20 % | 56,80 % | 56,67 % | +5,60 | — → 4,80 % / 4,53 % |
| `compound` | 40,53 % | 49,73 % | 56,53 % | 56,27 % | +16,00 | 11,47 % → 3,60 % / 2,93 % |

Detección OOD en CLINC-150 (4.500 ID + 1.000 OOS):

| Sistema | Derivación ID | Fuga OOS etapa 1 | Recall OOS | FA OOS | FP ID | F1 OOS | Precisión conjunta (5.500) |
|---|---|---|---|---|---|---|---|
| Slash-Mini-6L (`z_ood`) | 0,0 % | 0,0 % | 92,6 % | 7,4 % | 5,1 % | 85,94 % | 93,36 % |
| Cascade 10 % | 12,9 % | 3,0 % | 95,4 % | 4,6 % | 6,9 % | 84,20 % | 92,67 % |
| Cascade 15 % | 18,5 % | 2,0 % | 95,8 % | 4,2 % | 7,6 % | no disponible | no disponible |

## Requisitos de hardware

- Inferencia solo en CPU; no requiere GPU. Huella de disco de 59 MB (etapa 1) y 182 MB (etapa 2), con 0,3 GB de tamaño total del repositorio.
- Latencia p50 de 2,54 ms (`mini`) y 4,24 ms (`cascade_balanced`) en Xeon de 4 hilos (Kaggle).
- En un portátil Intel Kaby Lake AVX2 de 2 núcleos y 4 hilos sin AVX-512/VNNI, `full_v2` mide 13,49-17,52 ms p50, con 590 ms de carga en frío y 21,4-21,8 ms bajo carga de fondo con `threads=2`.
- Despliegue mediante ONNX Runtime y Rust `tokenizers`; la demo usa WASM en navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Aceleración de AVX2/AVX-512 recomendada; el rendimiento escala con los ratios de cascada de 2,5 a 4,1 veces.

## Comparativa con modelos similares

| Modelo | Parámetros | Huella | Media 3 dominios | Latencia CPU p50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sarvam 105B FP8 | ~105 B | 120 GB | 92,53 % | Nube | no disponible | no disponible |
| Slash-109M v1 INT8 | 109,7 M | 181,5 MB | 93,55 % | no disponible | MIT (según repo actual) | Hugging Face |
| Slash Router v2.1 (`cascade_balanced`) | 132,5 M en cascada | 59 + 182 MB | 93,82 % | 4,24 ms | MIT | Hugging Face |
| Slash Router v2.1 (`mini`) | 22,8 M | 59 MB | 93,38 % | 2,54 ms | MIT | Hugging Face |

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- El modelo está especializado en clasificación de intención; no genera texto ni razona de forma abierta.
- La longitud de contexto no está documentada; los benchmarks de truncado muestran caídas notables (56,80 % en `trunc50`), lo que indica sensibilidad a consultas muy cortas o incompletas.
- La precisión en consultas compuestas cae al 56,53 % incluso en la cascada, con un error silencioso del 3,60 %.
- En CLINC-150, la cascada por defecto tiene un 7,6 % de falsos positivos sobre consultas ID, lo que puede rechazar consultas válidas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, y los benchmarks proceden únicamente de la model card del autor; no hay validación independiente.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los modelos base (`all-MiniLM-L6-v2` y `bge-base-en-v1.5`) y de los datasets empleados.
- No se documenta calibración de umbrales en dominios distintos de los tres entrenados; el comportamiento fuera de esos dominios es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/Melxtus/slash-router-v2
- Demo WASM en navegador: https://huggingface.co/spaces/Melxtus/slash-router-v2-demo
- Modelo base etapa 1: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo base etapa 2: https://huggingface.co/BAAI/bge-base-en-v1.5
- Dataset BANKING77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset CLINC OOS: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset MASSIVE Intent Classification: https://huggingface.co/datasets/mteb/MassiveIntentClassification
