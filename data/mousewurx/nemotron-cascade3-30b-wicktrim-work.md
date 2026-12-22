# MouseWurX/Nemotron-Cascade3-30B-WickTrim-work

## Resumen

Nemotron-Cascade3-30B-WickTrim-work es un repositorio de trabajo publicado por el usuario MouseWurX que contiene cuantizaciones GGUF experimentales del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un transformer MoE de 31.577.940.288 parámetros totales. El objetivo del repositorio no es ofrecer un modelo listo para producción, sino documentar los resultados de WickTrim, una técnica de cuantización de precisión mixta con imatrix orientada a reducir el peso de los expertos MoE sin degradar la distribución de salida respecto al modelo BF16 original.

El interés del repositorio es fundamentalmente metodológico: compara cuantizaciones estándar de llama.cpp (MXFP4 y Q2_0 con imatrix) frente a variantes WickTrim, midiendo divergencia KL (KLD) sobre wikitext-2 y sobre respuestas propias del modelo. Los resultados publicados el 21 de diciembre de 2026 muestran un empate técnico en 17,98 GB (KLD 0,074) y un archivo Q2_0 roto que fue retirado. El autor advierte explícitamente de que ninguno de los archivos WickTrim merece aún ser usado.

La relevancia actual reside en el problema de cuantizar expertos MoE de dimensiones 2688x1856, que no encajan en los tipos de 3 bits de llama.cpp (requieren filas divisibles por 256), dejando un hueco entre Q2_0 (aproximadamente 2 bits, demasiado grueso) y MXFP4 (aproximadamente 4 bits, demasiado grande para una GPU de 16 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según el modelo base Nemotron-Labs-Cascade-3-30B-A3B) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible (el sufijo A3B del modelo base sugiere aproximadamente 3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: MXFP4 (expertos MXFP4, resto Q8_0), Q2_0 (expertos Q2_0, resto Q8_0), variantes WickTrim WICK-M-MXFP4 y WICK-F-Q2_0 (retirada) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 58,6 GB |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |

## Arquitectura y entrenamiento

El modelo subyacente es NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un transformer con mezcla de expertos (MoE). Los expertos tienen dimensiones de 2688x1856, un detalle crítico para la cuantización: los tipos de 3 bits de llama.cpp requieren filas divisibles por 256, y estas dimensiones no lo son. Esto obliga a elegir entre Q2_0 (aproximadamente 2 bits, demasiado agresivo) y MXFP4 (aproximadamente 4 bits, demasiado pesado para una GPU de 16 GB).

Este repositorio no entrena el modelo: solo aplica cuantización. La técnica WickTrim consiste en un paso de redondeo aprendido que mejora los pesos dentro de los tipos disponibles (incluido Q2_0), con estimaciones de coste por capa publicadas en archivos `err-*.tsv`. No se elimina ningún experto en estos archivos. El autor indica que la viabilidad de un Cascade pequeño con esta técnica está aún sin demostrar en su laboratorio. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Razonamiento y generación de código: el autor menciona "held-back tool work" como conjunto de evaluación, lo que sugiere soporte de uso de herramientas en el modelo base.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento extendido: no disponible.
- Nota importante: los archivos publicados son experimentales y el autor declara que ninguno de los WickTrim es utilizable todavía. `WICK-M-MXFP4.gguf` funciona pero no mejora a MXFP4 estándar; `WICK-F-Q2_0.gguf` estaba roto (no completaba "The capital of France is" con "Paris") y fue retirado.

## Casos de uso

- Evaluación de técnicas de cuantización: el repositorio sirve como banco de pruebas reproducible para comparar KLD de cuantizaciones MoE. Un investigador puede descargar los archivos de `files/` con sus checksums y reproducir las mediciones de KLD sobre wikitext-2 frente al BF16 completo.
- Estudio de precisión mixta en expertos MoE: los archivos `err-*.tsv` con estimaciones de coste por capa permiten analizar qué capas contribuyen más a la degradación y diseñar esquemas de cuantización por capa más eficientes.
- Desarrollo de métodos de redondeo aprendido: el hueco entre Q2_0 y MXFP4 en expertos de 2688x1856 es un caso de estudio concreto para propuestas de redondeo que quepan en tipos existentes de llama.cpp.
- Investigación sobre el límite de tamaño para GPU de 16 GB: los datos de KLD frente a tamaño (10,64 GB con KLD 1,565; 11,97 GB con KLD 1,071; 17,98 GB con KLD 0,074) permiten trazar la curva de compromiso tamaño-fidelidad para desplegar un MoE de 30B en hardware de consumo.
- Validación de fallos de cuantización: el caso documentado de `WICK-F-Q2_0.gguf` (fallo en completar una frase trivial) es un ejemplo útil de cómo una métrica de KLD moderada puede ocultar un fallo funcional grave, y sirve para diseñar baterías de pruebas de cordura.
- Referencia para pipelines de cuantización con llama.cpp: los comandos y tipos usados (imatrix, MXFP4, Q2_0) sirven como plantilla para cuantizar otros modelos MoE con dimensiones de experto no alineadas a 256.

## Benchmarks y rendimiento

Resultados publicados por el autor el 21 de diciembre de 2026. KLD es la divergencia KL media de las probabilidades del siguiente token frente al modelo BF16 completo (menor es mejor; 0 es idéntico). "KLD on its own answers" se mide sobre trabajo de herramientas reservado, contando solo las palabras escritas por el propio modelo. "Same top word" es la frecuencia con la que el archivo y el modelo completo eligen la misma palabra más probable.

| Archivo | Tamano | KLD vs BF16 (wikitext-2) | Same top word | KLD on its own answers | Resultado |
|---|---|---|---|---|---|
| STOCK-MXFP4E.gguf (expertos MXFP4, resto Q8_0) | 17,98 GB | 0,074 | no disponible | 0,017 | referencia |
| WICK-M-MXFP4.gguf | 17,98 GB | 0,074 | 88,0% | 0,016 | empate: sin ganancia real |
| STOCK-Q2_0E.gguf (expertos Q2_0, resto Q8_0) | 10,64 GB | 1,565 | no disponible | 0,802 | no utilizable |
| WICK-F-Q2_0.gguf | 11,97 GB | 1,071 | 59,1% | 0,307 | roto, archivo retirado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 GB para los archivos MXFP4 (17,98 GB de pesos, más overhead de contexto y KV cache); aproximadamente 11-12 GB para los archivos Q2_0 (10,64-11,97 GB de pesos).
- GPU recomendadas: para MXFP4, GPU con 24 GB o más (RTX 4090, A10G, L4 de 24 GB, A100, H100). Para Q2_0, GPU de 16 GB (RTX 4060 Ti 16 GB, RTX 4080, A4000) en teoría, aunque el autor señala que MXFP4 "es demasiado grande para una tarjeta de 16 GB" y Q2_0 es "demasiado grueso", por lo que el objetivo de 16 GB no se cumple con calidad aceptable.
- Cabe en GPU de consumo: sí en RTX 4090 (24 GB) con MXFP4; en 16 GB solo con Q2_0, con calidad no utilizable.
- Opciones de despliegue: llama.cpp (formato GGUF, compatible con `endpoints_compatible`); el repositorio está etiquetado con `llama.cpp`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Cascade3-30B-WickTrim-work (este repo) | 31,58B totales | no disponible | KLD 0,074 en MXFP4 (17,98 GB); Q2_0 no utilizable | OpenMDW 1.1 | GGUF en Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,58B totales | no disponible | referencia BF16 | OpenMDW 1.1 | pesos originales en Hugging Face |
| MouseWurX/Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF | 31,58B totales | no disponible | incluye WICK-M-MXFP4.gguf | OpenMDW 1.1 | GGUF en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: el autor declara explícitamente que "ninguno de los archivos WickTrim merece aún ser usado". `WICK-F-Q2_0.gguf` estaba roto (no completaba "The capital of France is" con "Paris") y fue eliminado.
- `WICK-M-MXFP4.gguf` funciona pero no supera a MXFP4 estándar del mismo tamaño (KLD 0,074 en ambos casos): no aporta ganancia real.
- La cuantización Q2_0 con KLD 1,565 sobre wikitext-2 se clasifica como "no utilizable"; el archivo WickTrim Q2_0 reduce el KLD a 1,071 pero sigue siendo "demasiado".
- El repositorio no contiene ningún experto eliminado; las estimaciones de coste por capa son solo datos de análisis.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Licencia OpenMDW 1.1: es una licencia "other" con términos específicos; hay que revisar el enlace de licencia antes de uso comercial.
- No hay datos de benchmarks estándar ni de latencia/throughput; no apto para planificación de producción sin mediciones propias.
- Riesgo de alucinación: no evaluado en la información disponible; el fallo documentado en Q2_0 muestra que las cuantizaciones agresivas pueden producir errores funcionales graves no visibles en métricas agregadas.
- El repositorio ocupa 58,6 GB, muy por encima del tamaño de un único archivo GGUF, porque incluye los archivos estándar, checksums y TSV de análisis.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MouseWurX/Nemotron-Cascade3-30B-WickTrim-work
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Página de release con WICK-M-MXFP4.gguf: https://huggingface.co/MouseWurX/Nemotron-Labs-Cascade-3-30B-A3B-WickTrim-GGUF
- Paper de WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Gráfica de KLD: https://mousewurx-wicktrim-paper.static.hf.space/graphs/cascade-wikitext.svg
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
