# LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-Neutrino

## Resumen

Temple-Medium-Swift-Inkling-2-Mini-Neutrino (v3 SuperTern-v2) es una distribucion ternaria comprimida de un modelo multimodal MoE con bucle recurrente, publicado por el usuario LeonidasTGBU bajo los tags de su proyecto "temple-models" / "runa-os". Parte del checkpoint Swift-Inkling-2-Mini v3 y reduce su tamano de 49,19 GiB (BF16) a 13,63 GiB mediante pesos MoE ternarios empaquetados en base 3 (4.800 expertos ternarizados), codificacion DFloat11 sin perdidas para 320 expertos "calientes" y 296 tensores densos protegidos.

El modelo resuelve el problema de ejecutar un MoE multimodal de gran contexto en hardware de consumo: declara una ventana maxima de 1.048.576 tokens, 24 capas con nucleo recurrente de 3 pasadas y 8 expertos activos por token. Su relevancia practica esta en que conserva el 100 % (40/40) en BFCL tool calling y cero fugas de tokens especiales, aunque con una perdida medible de calidad en razonamiento general respecto a BF16.

El repositorio es muy reciente (creado y actualizado el 28 de diciembre de 2026), sin descargas ni likes registrados, y sus numeros de benchmark proceden exclusivamente de "recibos" incluidos por el autor, no de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle recurrente (`Inkling2LoopForConditionalGeneration`), 24 capas, `num_passes=3` |
| Parametros totales | 14.252.208.981 (~14,25 mil millones, segun metadatos del Hub) |
| Parametros activos | No disponible (weight-amount en runtime no detallado; 8 expertos MoE activos por token) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Ternaria (SuperTern-v2, empaquetado base 3 con rotacion Hadamard por bloques de 128), DFloat11 (expertos calientes y tensores densos), etiqueta `8-bit` en el Hub |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformers`), repo de 14,7 GB; incluye sidecar `kv_qat_fhead_sidecar.safetensors` (2,97 MB) y cartucho `engram_v2_gate.safetensors` |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE multimodal con bucle recurrente: 24 capas, `hidden_size=2304`, 24 cabezas Q y 8 KV, nucleo recurrente en las capas 6 a 18 con `num_passes=3` y `is_varloop=false`. El pipeline de compresion incluye rotacion Hadamard por bloques de 128 aplicada antes de la ternarizacion, empaquetado base 3 de 4.800 expertos, DFloat11 para 320 expertos calientes y 296 tensores densos, y proteccion bit-exacta de las dos primeras y dos ultimas capas y de 24 biases de router.

Se mencionan dos componentes adicionales: un cartucho "Engram v2" (2.038 entradas, 15.317 buckets, 35,47 MB) con una puerta `engram_v2_gate.safetensors` (`alpha=0,075542`, slot de capa 2, pre-bucle) que el autor valida con una ablacion OOD de deriva nula y tasa de abstencion del 100 %, y un sidecar de decodificacion especulativa KV-QAT F-Head (`rank=64`, `draft_horizon=4`, `shortlist_k=64`) con longitud esperada de aceptacion `alpha=3,02`. En el espacio de las etiquetas think se reporta ablation de profundidad: 10 % de macro precision con una pasada frente al 70 % con tres pasadas y modo de pensamiento alto, sobre una muestra de 10 tareas por benchmark.

No se informan el numero de tokens de entrenamiento, la composicion del dataset ni si el checkpoint base uso RLHF o DPO; el material disponible solo describe la compresion posterior y las ablaciones.

## Capacidades

- Generacion de texto conversacional multimodal: el pipeline del Hub declara `image-text-to-text`.
- Llamada a herramientas: 40/40 (100 %) en BFCL en este checkpoint ternario.
- Razonamiento y matematicas: capacidad degradada respecto a BF16; 52,90 % en ARC-Challenge y 38,38 % en GPQA-Diamond segun el autor.
- Codigo: metricas de codigo solo reportadas para las variantes BF16/NVFP4 del mismo pipeline, no medidas en esta version ternaria.
- Contexto largo: ventana declarada de 1M de tokens, con la suite Long-Horizon v2 reportada solo para NVFP4 (33,33 % en 2 de 6 pruebas, 4K-16K).
- Bucle recurrente de 3 pasadas, controlable por profundidad, y etiquetas think con modos de esfuerzo de razonamiento.
- Decodificacion especulativa propia mediante sidecar F-Head.
- Capacidades multilingues: no disponibles (sin listado de idiomas).

## Casos de uso

- Agentes con llamada a herramientas: al mantener 40/40 en BFCL y cero fugas de tokens especiales, es viable integrarlo como capa intermedia de tool calling barata en un pipeline de agentes.
- Analisis de documentos extensos: la ventana de 1M de tokens permite pasar contratos o repositorios completos en una sola peticion, con la advertencia de que la evaluacion long-horizon de este checkpoint no esta publicada.
- Prototipado de modelos multimodales en una sola GPU de 24 GB: su tamano de 13,63 GiB deja margen para KV cache y permite pruebas de image-text-to-text en RTX 4090/TS, algo inviable con el BF16 de 49,19 GiB.
- Servicio de conversacion de baja latencia: las 3 pasadas recurrentes con sidecar especulativo (`alpha=3,02`) reducen el coste por token en despliegues con carga concurrente.
- Comparativa interna de cuantizaciones: util como linea base ternaria frente a los hermanos BF16 y NVFP4 del mismo autor para decidir que variante llevar a produccion.
- Filtrado y enrutado de peticiones: la tasa de abstencion OOD del 100 % del modulo Engram lo hace apto como capa de deteccion de consultas fuera de dominio antes de derivar a un modelo mayor.
- Enseñanza e investigacion sobre cuantizacion: los recibos de ablacion de profundidad, Engram y F-Head permiten reproducir experimentos de compresion MoE ternaria.

## Benchmarks y rendimiento

Todas las cifras proceden de mediciones declaradas por el autor en la model card (recibos en `verified_receipts/`). Comparativa con las otras variantes del mismo pipeline:

| Benchmark | Base (`gen0_twostage`) | Super v3 BF16 | Super v3 NVFP4 | Super v3 Neutrino (ternario) |
|---|---:|---:|---:|---:|
| Coherency v2 / red-team (64 sondas) | 0,0 % (64 fugas) | 90,62 % (0 fugas) | 90,62 % (0 fugas) | 76,56 % (0 fugas) |
| BFCL tool calling (40 tareas) | — | 100,0 % | 100,0 % | 100,0 % |
| HumanEval+ pass@1 (n=164) | 53,66 % | — | 81,71 % | — |
| MBPP+ pass@1 (n=378) | — | — | 73,28 % | — |
| IFEval strict (n=541) | 27,54 % | — | 71,16 % | — |
| GSM8K strict (n=1319) | 45,72 % | — | 88,86 % | — |
| ARC-Challenge acc_norm (n=1172) | 69,54 % | 68,77 % | 68,09 % | 52,90 % |
| GPQA-Diamond (n=198) | 46,97 % | 44,95 % | 42,42 % | 38,38 % |
| MATH-500 (n=500) | — | — | 2,80 % | — |
| Long-Horizon Suite v2 (n=6) | — | — | 33,33 % | — |
| Temple-Bench v1 (n=300) | — | — | 6,00 % | — |

Ablacion de profundidad del bucle (muestra de 10 tareas por benchmark, `max_new_tokens=1536`): 10,0 % de macro precision con `depth=1`, 66,7 % con `depth=3, thinking=none` y 70,0 % con `depth=3, thinking=high`. No hay resultados de benchmarks independientes de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 13,63 GiB solo de pesos; con KV cache y activaciones conviene contar con 16-24 GB.
- GPU recomendadas: RTX 4090, RTX 5090, RTX A6000 o profesionales L40S/A100 para contextos largos; H100 para servido de produccion.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas con cuantizacion ternaria; el BF16 original (49,19 GiB) no cabe en una unica GPU de consumo.
- Opciones de despliegue: `transformers` es la libreria declarada y el repo trae `endpoints_compatible`; no se documenta soporte de llama.cpp, Ollama, vLLM o TGI (no disponible).
- Latencia y throughput: no disponibles a nivel agregado; el sidecar F-Head declara una longitud esperada de aceptacion de 3,02 tokens con probabilidad media de aceptacion de 0,7342 y horizonte de borrador de 4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Medium-Swift-Inkling-2-Mini-Neutrino (este) | 14,25 MM | 1M | 76,56 % Coherency v2, 52,90 % ARC-C, 100 % BFCL | Apache 2.0 | Hugging Face, 0 descargas |
| Temple-Medium-Swift-Inkling-2-Mini-NVFP4 (hermano) | no disponible | 1M (misma arquitectura base) | 90,62 % Coherency v2, 68,09 % ARC-C, 81,71 % HumanEval+ | Apache 2.0 | Hugging Face, 16,0 GiB |
| Swift-Inkling-2-Mini v3 BF16 (base sin comprimir) | no disponible (49,19 GiB en BF16) | 1M | 90,62 % Coherency v2, 68,77 % ARC-C, 100 % BFCL | Apache 2.0 | Hugging Face |
| Alternativas externas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es interna al propio pipeline del autor; para modelos ternarios MoE equivalentes de terceros no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion ternaria cuesta calidad: el propio autor admite la perdida (76,56 % frente a 90,62 % en Coherency v2; 52,90 % frente a 68,09 % en ARC-Challenge) y recomienda la variante NVFP4 para uso diario.
- No hay evaluacion independiente ni descargas registradas: todas las cifras son autocertificadas en recibos del repositorio, con muestras pequenas en las ablaciones (10 tareas por benchmark, 6 pruebas long-horizon).
- Riesgo de alucinacion: sin datos especificos; el modelo multimodal y MoE con cuantizacion agresiva no incluye filtros de seguridad documentados.
- Idiomas soportados no declarados: puede degradar en idiomas distintos del ingles, sobre todo en argumentos de herramientas.
- MATH-500 de la variante NVFP4 marca un 2,80 % con `reasoning_effort=none` y sin andamiaje de cadena de pensamiento, lo que indica un rendimiento muy fragil en matematicas fuera del modo correcto.
- La longitud de contexto de 1M es una capacidad declarada de la configuracion; el rendimiento efectivo en contextos largos solo esta medido en la variante NVFP4 (33,33 % en la suite tiny 4K-16K).
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no oferta garantias ni soporte.
- En este checkpoint no hay metricas de codigo (HumanEval+/MBPP+) propias; extrapolarlas desde NVFP4 no es valido.
- Repositorio de 14,7 GB y recien creado: riesgo de que la model card o los artefactos cambien o desaparezcan.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-Neutrino
- Checkpoint hermano NVFP4: https://huggingface.co/LeonidasTGBU/Temple-Medium-Swift-Inkling-2-Mini-NVFP4
- Documentacion, paper, repositorio de codigo y demos: no disponibles
