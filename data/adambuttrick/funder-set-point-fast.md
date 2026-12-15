# adambuttrick/funder-set-point-fast

## Resumen

`funder-set-point-fast` es un bundle de inferencia para el emparejamiento de entidades financiadoras con registros del Research Organization Registry (ROR), desarrollado por el usuario de Hugging Face `adambuttrick`. No es un modelo generativo al uso, sino un pipeline de entity linking compuesto por dos codificadores supervisados: un `intfloat/multilingual-e5-base` congelado que actúa como recuperador denso y un cross-encoder `jhu-clsp/mmBERT-base` superpuesto que revisa una lista corta de candidatos. El objetivo es resolver consultas de financiadores (nombres de agencias, esquemas de financiación, acrónimos ambiguos) contra las tarjetas ROR v2.16 y devolver probabilidades calibradas con umbral `p >= 0.5`.

La variante `--fast` mantiene el pool completo de 48 candidatos de la etapa 1, puntúa los 48 en GPU con un modelo de interacción de alineamiento de tokens en la capa 8 de E5, enruta cada consulta a una lista corta de 4 u 8 tarjetas ROR preservando gemelos homónimos y pares padre-hijo, y revisa esa lista corta con `mmBERT-base` más calibración Platt condicionada por modo. En un NVIDIA H200 procesa entre 220 y 1.177 aserciones únicas por segundo según el modo (de 1 a 5) y alcanza 42.986 aserciones por segundo en régimen estable sobre corpus Mode 1 de 120.000 filas. Frente al modelo completo de 48 tarjetas, la comparación McNemar exacta emparejada en `test` da `p = 1.0000` con 25 victorias discordantes en cada dirección sobre 4.222 consultas.

El modelo es relevante porque demuestra que un pipeline de entity linking especializado y con calibración explícita puede igualar en precisión a un re-ranker completo reduciendo el coste de revisión a una lista corta de 4-8 candidatos, lo que permite despliegues de alto rendimiento sobre corpus masivos de financiación científica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: recuperador denso `multilingual-e5-base` (encoder transformer congelado) + cross-encoder `mmBERT-base` sobre lista corta; modelo de interacción Layer-8 con alineamiento bidireccional de tokens |
| Parametros totales | no disponible (el repo pesa 1,5 GB; no se desglosa el número de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens para la codificación E5; 96 tokens para las tarjetas ROR en el scorer de interacción |
| Tipos de cuantizacion | Índice proyectado en int8 simétrico con escalas fp16 mediante `--quantize-index` (reduce memoria residente en H200 de 6,64 GiB a 4,10 GiB) |
| Idiomas soportados | no disponibles (el encoder base `multilingual-e5-base` es multilingüe, pero la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (bundle con `manifest.json` y verificación SHA-256 de cada peso y config) |

## Arquitectura y entrenamiento

El pipeline consta de cuatro fases. Primero, `multilingual-e5-base` congelado ejecuta un forward pass sin padding con FlashAttention-2 por consulta única de hasta 384 tokens, emitiendo vectores pooled, cuatro slots de cuarto de span, 96 vectores de token con sus IDs y estados contextuales de la capa 8; recupera los 32 candidatos densos principales y fusiona candidatos léxicos aislados por modo hasta 48 registros. Segundo, `InteractionScorer` combina 48 características de solapamiento de tokens e IDF, 12 características del grafo de linaje ROR, 28 características de procedencia parseadas de la consulta (sin sesgo train-serve) y alineamiento bidireccional de tokens en capa 8 sobre tarjetas ROR de 96 tokens. Tercero, `FunderBenefitRouter` asigna anchura 4 a consultas limpias de margen alto y ensancha a anchura 8 los modos 5, nombres compuestos, homónimos desnudos, acrónimos ambiguos, esquemas de financiación desnudos y consultas de margen ajustado, sin bypass de anchura 0; sobre 65.336 consultas de evaluación, el 46,0 % va a anchura 4 y el 54,0 % a anchura 8, con anchura media de 6,16 tarjetas. Cuarto, un cross-encoder `mmBERT-base` empaquetado superpuesto puntúa solo la lista corta de 4 u 8 tarjetas y aplica calibración Platt fold-0 sin fuga por modo: `mode1` con `a = 0,64116` y `b = -0,780245`, `contextual` con `a = 0,544748` y `b = -0,23776`, y global con `a = 0,566018` y `b = -0,402826` a umbral 0,5.

El entrenamiento se ejecutó en un NVIDIA H200 durante 88,1 minutos con `funder_set_point.fast_fit` y un holdout estricto de linaje sobre 2.886 ROR sellados no vistos y sus vecinos de linaje a 1 salto. Se reconstruyeron pools naturales de 48 candidatos sobre 334.572 filas filtradas de Stage 2A y se re-puntuaron filas StartLux sin etiquetar con el profesor `stage2a_model` fold-0-clean tras eliminar la inflación de logits por `pos_weight = 2.0` contextual. Se entrenó un `InteractionScorer` fold-0-clean sobre 208.591 filas Stage 2B de oro puro no fold-0 y un `InteractionScorer` final sobre 341.783 filas Stage 2A seguidas de 260.376 filas Stage 2B con mezcla soft-out-of-fold, más una puerta de riesgo por desacuerdo sobre 60.849 consultas reservadas donde las listas cortas top-4 muestran un 3,9 % de desacuerdo del profesor antes del enrutado a anchura 8. La calibración Platt dual se ajustó sobre 49.788 filas fold-0 retenidas con un revisor de lista corta fold-0, y el revisor final se entrenó sobre 141.617 filas Stage 2A de lista corta y 3 épocas de listas cortas Stage 2B aumentadas preservando anchura.

## Capacidades

- Entity linking de financiadores a registros ROR v2.16 con probabilidades calibradas a umbral 0,5.
- Recuperación densa multilingüe mediante `multilingual-e5-base` con hasta 384 tokens por consulta.
- Re-ranking de lista corta con cross-encoder `mmBERT-base` sobre 4 u 8 candidatos.
- Enrutado por modo de consulta (modos 1 a 5) con ensanchamiento adaptativo de la lista corta.
- Preservación de gemelos homónimos de linaje distinto y pares padre-hijo compuestos durante la construcción de la lista corta.
- Puntuación de interacción con 48 características de solapamiento e IDF, 12 de grafo de linaje ROR y 28 de procedencia parseada.
- Inferencia por lotes con caché proyectada (`fast_cache.safetensors`) y precalentamiento multi-GPU/multi-proceso mediante `match fast-cache`.
- Verificación de integridad del bundle con SHA-256 contra `manifest.json` antes de cargar.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso, y no tiene modo de pensamiento ni capacidades de visión o audio.

## Casos de uso

- Desambiguación masiva de agencias financiadoras en corpus de publicaciones científicas: el pipeline procesa entre 220 y 1.177 aserciones únicas por segundo según el modo en un H200 y alcanza 42.986 aserciones por segundo en régimen estable sobre corpus Mode 1 de 120.000 filas, lo que permite normalizar metadatos de financiación a escala de millones de registros.
- Normalización de metadatos en repositorios de literatura: dado un campo de financiación con nombres compuestos o acrónimos ambiguos, el enrutador ensancha la lista corta a 8 tarjetas en modos 5 y consultas de margen ajustado, reduciendo falsos positivos frente a un top-1 directo.
- Enriquecimiento de bases de datos de subvenciones: `FunderMatcher` expone una API Python (`match(["National Science Foundation"])`) que devuelve filas con probabilidad calibrada, adecuada para pipelines ETL que necesitan un umbral explícito `p >= 0.5` y trazabilidad de la decisión.
- Integración en flujos de análisis bibliométrico: la preservación de pares padre-hijo compuestos permite distinguir un instituto de su universidad matriz cuando ambos aparecen en el mismo nombre de financiador.
- Despliegue en entornos con VRAM limitada: con `--quantize-index`, la memoria residente en H200 baja de 6,64 GiB a 4,10 GiB almacenando las tablas de tokens de pasaje proyectadas en int8 simétrico con escalas fp16.
- Auditoría y reproducibilidad de evaluaciones: `verify_fast_bundle` comprueba cada peso y archivo de configuración contra `manifest.json` por SHA-256, útil en pipelines regulados que exigen integridad de artefactos.
- Procesamiento por lotes con múltiples workers: el precalentamiento de la caché proyectada con `match fast-cache` evita recomputar la proyección en lanzamientos multi-GPU o multi-proceso, con `workers=12` en el ejemplo de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia los archivos `evaluation/wild_400_scorecard.json`, `evaluation/final_evaluation_scorecard.json` y `evaluation/final_evaluation_scorecard_int8.json`, pero el contenido de esas métricas no aparece en la información proporcionada.

Los únicos datos de rendimiento disponibles son de throughput y de comparación estadística:

| Metrica | Valor |
|---|---|
| Throughput Mode 1 (H200) | 1.134 a 1.177 aserciones únicas por segundo |
| Throughput Mode 2 (H200) | 726 aserciones únicas por segundo |
| Throughput Mode 3 (H200) | 538 a 555 aserciones únicas por segundo |
| Throughput Mode 4 (H200) | 430 a 444 aserciones únicas por segundo |
| Throughput Mode 5 (H200) | 220 a 226 aserciones únicas por segundo |
| Régimen estable Mode 1 (corpus de 120.000 filas) | 42.986 aserciones por segundo |
| Comparación McNemar exacta emparejada en `test` frente a `funder-set-point-set-model-mmbert-base` | `p = 1.0000`, 25 victorias discordantes en cada dirección sobre 4.222 consultas |
| Distribución de anchura de lista corta (65.336 consultas) | 46,0 % anchura 4, 54,0 % anchura 8, media 6,16 tarjetas |
| Tasa de desacuerdo del profesor en listas cortas top-4 (60.849 consultas reservadas) | 3,9 % antes del enrutado a anchura 8 |
| Tiempo de entrenamiento | 88,1 minutos en un NVIDIA H200 |

## Requisitos de hardware

- VRAM estimada para inferencia: 6,64 GiB residentes en H200 en configuración sin cuantizar; 4,10 GiB con `--quantize-index` (índice proyectado en int8 simétrico con escalas fp16).
- GPU recomendadas: NVIDIA H200 es la GPU de referencia para las cifras de throughput publicadas. No se publican cifras para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el requisito de memoria residente (4,10-6,64 GiB) está dentro del rango de GPUs de consumo con 8 GB o más, pero no se han publicado mediciones en esas tarjetas.
- Opciones de despliegue: paquete Python `funder-set-point-matching` instalado con `uv sync --extra gpu` en Linux con CUDA; API Python `FunderMatcher` y CLI `python -m funder_set_point.match run --fast`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 1.134-1.177 aserciones/s en Mode 1, 726 en Mode 2, 538-555 en Mode 3, 430-444 en Mode 4 y 220-226 en Mode 5 sobre un H200; 42.986 aserciones/s en régimen estable sobre corpus Mode 1 de 120.000 filas. No se publica latencia por consulta.
- Requiere descarga previa de los registros ROR v2.16 y las tablas de búsqueda del dataset `adambuttrick/funder-set-point-matching-train-validation-test`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `adambuttrick/funder-set-point-fast` | Pipeline de entity linking (E5 + mmBERT-base) | no disponible | 384 tokens (E5), 96 tokens (tarjetas ROR) | 220-1.177 aserciones/s en H200; `p = 1.0000` frente al modelo completo en `test` | MIT | Hugging Face, 0 descargas, 0 likes |
| `adambuttrick/funder-set-point-set-model-mmbert-base` | Modelo completo de 48 tarjetas | no disponible | no disponible | Referencia de comparación; McNemar `p = 1.0000` frente a `fast` sobre 4.222 consultas | no disponible | Hugging Face |
| `intfloat/multilingual-e5-base` | Encoder de recuperación densa | no disponible | 512 tokens (modelo base) | No comparable directamente: es el recuperador congelado de la etapa 1 | MIT | Hugging Face |
| `jhu-clsp/mmBERT-base` | Cross-encoder multilingüe | no disponible | no disponible | No comparable directamente: es el revisor de lista corta | no disponible | Hugging Face |

No se dispone de datos de benchmarks públicos de `funder-set-point-fast` frente a alternativas de entity linking generalistas, por lo que la comparativa se limita a los componentes y al modelo hermano citados en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos.
- Riesgo de alucinación: el modelo no es generativo, por lo que no alucina texto, pero puede asignar probabilidades calibradas altas a candidatos ROR incorrectos en consultas ambiguas; el enrutado a anchura 8 mitiga pero no elimina este riesgo.
- Limitaciones de contexto o idioma: la codificación E5 trunca a 384 tokens por consulta y las tarjetas ROR se puntúan a 96 tokens; la model card no declara idiomas soportados pese a usar un encoder multilingüe.
- Restricciones de licencia: MIT, permite uso comercial con atribución; deben respetarse además las licencias de los modelos base (`intfloat/multilingual-e5-base` y `jhu-clsp/mmBERT-base`) y de los datos ROR v2.16.
- Dependencia de datos externos: requiere descargar los registros ROR v2.16 y las tablas de búsqueda del dataset `adambuttrick/funder-set-point-matching-train-validation-test`; sin ellos el pipeline no funciona.
- Requisito de plataforma: la instalación documentada exige Linux con CUDA (`uv sync --extra gpu`); no se documenta soporte CPU.
- Estado del artefacto: 0 descargas y 0 likes en Hugging Face, creado y actualizado el 2026-12-15, sin pipeline declarado; no hay evidencia de uso en producción por terceros.
- Las métricas de evaluación referenciadas en la model card (`evaluation/wild_400_scorecard.json`, `evaluation/final_evaluation_scorecard.json`, `evaluation/final_evaluation_scorecard_int8.json`) no están incluidas en la información disponible, por lo que no se pueden verificar los números de precisión o recall.
- La calibración Platt está ajustada por modo (`mode1`, `contextual`, global) con coeficientes fijos; consultas fuera de esos modos pueden no estar bien calibradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adambuttrick/funder-set-point-fast
- Modelo completo de referencia: https://huggingface.co/adambuttrick/funder-set-point-set-model-mmbert-base
- Dataset de entrenamiento, validación y test: https://huggingface.co/datasets/adambuttrick/funder-set-point-matching-train-validation-test
- Repositorio de código: https://github.com/adambuttrick/funder-set-point-matching
- Modelo base recuperador: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo base revisor: https://huggingface.co/jhu-clsp/mmBERT-base
