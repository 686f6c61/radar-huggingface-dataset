# Kaixiangshu/clb-gemma-2-2b

## Resumen

Counterfactual Lexical Bases (CLB) para `google/gemma-2-2b` es un artefacto de interpretabilidad mecanicista, no un modelo generativo independiente. Lo publica Kaixiang Shu y consiste en dos tablas de direcciones indexadas por palabra junto con un backbone lineal ajustado sobre las activaciones internas de Gemma 2 2B. El objetivo es descomponer y manipular la representacion lexica del modelo base en capas concretas, lo que permite experimentos de interpretabilidad controlados sin reentrenar la red neuronal.

El paquete se distribuye con presets predefinidos (`paper-8x` y `low-data-8192`) y referencias (`adjacent`, `input`) para cuatro capas (2, 8, 16 y 24, numeracion uno-based tras el bloque y antes de la normalizacion final). Cada bundle incluye las direcciones en FP32 y los parametros del backbone lineal en FP64, y se carga mediante la libreria `counterfactual-lexical-basis` con `CLB.from_pretrained(...)`.

Es relevante para investigadores que trabajan en mecanistica de modelos Gemma y necesitan artefactos reproducibles de direcciones lexicas contrafactuales. No es un modelo para inferencia generativa general: su utilidad esta en analisis de circuitos, edicion de activaciones y estudios de representacion. El repositorio ocupa 5,9 GB e incluye shards opcionales de reproduccion con pasajes de FineWeb-Edu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de interpretabilidad sobre transformer decoder (Gemma 2 2B); backbone lineal ajustado |
| Parametros totales | No disponible (el modelo base Gemma 2 2B tiene 2,6 mil millones; el artefacto CLB anade tablas de direcciones y backbone lineal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (direcciones en FP32, backbone en FP64) |
| Idiomas soportados | No disponible |
| Licencia | `clb-with-gemma-terms` (Apache 2.0 para las contribuciones del autor + Gemma Terms of Use y Prohibited Use Policy para materiales de Google) |
| Formato de pesos | `safetensors` (repo de 5,9 GB) |

## Arquitectura y entrenamiento

El artefacto se construye sobre `google/gemma-2-2b` (commit `c5ebcd40d208330abc697524c919956e692655cf`), un transformer decoder de 2,6 mil millones de parametros. CLB no modifica los pesos del modelo base: produce dos tablas de direcciones indexadas por palabra y un backbone lineal ajustado que mapean activaciones internas a direcciones lexicas contrafactuales en capas especificas. Las capas cubiertas son 2, 8, 16 y 24 (numeracion uno-based, tomadas tras el bloque y antes de la normalizacion final).

El ajuste se realiza con dos presets: `paper-8x` (configuracion del articulo, con 16 donantes propios y 16 de contexto por capa) y `low-data-8192` (variante con menos datos). Las referencias disponibles son `adjacent` (contexto adyacente) e `input` (solo en capa 24). Las direcciones conservan sus valores FP32 archivados y el backbone sus parametros FP64. Los shards de `reproduction/` contienen muestras congeladas de entrenamiento (pasajes muestreados y tokenizados de FineWeb-Edu, crawl `CC-MAIN-2013-20`) para reconstruir los diccionarios. No se documentan en la model card el numero total de tokens de entrenamiento ni si hubo RLHF/DPO, ya que el artefacto no es un modelo generativo entrenado por refuerzo.

## Capacidades

- Analisis de representaciones lexicas en capas 2, 8, 16 y 24 de Gemma 2 2B.
- Extraccion de direcciones contrafactuales indexadas por palabra mediante `CLB.from_pretrained`.
- Carga selectiva por capa: solo descarga el catalogo, config, vocabulario y tensor de la capa elegida.
- Reproduccion de diccionarios a partir de los shards congelados en `reproduction/`.
- Soporte de fijacion de revision (`revision=`) para citar ejecuciones reproducibles.
- No soporta generacion de texto, tool calling, agentes ni vision por si mismo; esas capacidades pertenecen al modelo base.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: cargar un bundle por capa y analizar como se codifican palabras concretas en las activaciones de Gemma 2 2B, comparando presets `paper-8x` y `low-data-8192`.
- Edicion de activaciones en produccion de experimentos: usar las direcciones contrafactuales para intervenir representaciones y medir el efecto en la salida del modelo base, con trazabilidad por commit.
- Reproduccion de resultados academicos: los shards de `reproduction/` permiten reconstruir los diccionarios y verificar cifras del articulo asociado.
- Auditoria de sesgos lexicos: inspeccionar que direcciones se asocian a terminos sensibles en capas intermedias y altas del modelo base.
- Desarrollo de herramientas de interpretabilidad: integrar `CLB` en pipelines propios que necesiten direcciones lexicas precalculadas sin reentrenar el backbone.
- Estudio comparativo entre capas: evaluar la evolucion de la representacion lexica desde la capa 2 hasta la 24 usando la misma interfaz de carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 5,9 GB y el backbone se almacena en FP64, lo que incrementa el consumo frente a FP32/FP16.
- GPU recomendadas: no especificadas por el autor; al tratarse de un artefacto de analisis sobre Gemma 2 2B, se requiere ademas cargar el modelo base para la mayoria de experimentos.
- Cabe en GPU consumer: probablemente si para el artefacto CLB aislado; para el modelo base Gemma 2 2B se necesita una GPU con suficiente VRAM (no cuantificada en la model card).
- Opciones de despliegue: la libreria `counterfactual-lexical-basis` (carga local o desde Hub); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaixiangshu/clb-gemma-2-2b | Artefacto de interpretabilidad sobre Gemma 2 2B | No disponible (base 2,6 B) | No disponible | `clb-with-gemma-terms` | Hugging Face |
| google/gemma-2-2b | Modelo generativo base | 2,6 B | No disponible en esta ficha | Gemma Terms | Hugging Face |
| Alternativas de interpretabilidad para Gemma 2 2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros artefactos CLB comparables en la busqueda realizada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para inferencia de texto, codigo o agentes de forma directa.
- Requiere el modelo base `google/gemma-2-2b` para la mayoria de experimentos, con las obligaciones de la Gemma Terms of Use y la Prohibited Use Policy.
- La licencia `clb-with-gemma-terms` combina Apache 2.0 (contribuciones del autor) con terminos de Google; el uso comercial esta sujeto a ambas.
- Los shards de `reproduction/` incluyen pasajes de FineWeb-Edu (ODC-By 1.0) y las paginas originales pueden tener sus propios terminos.
- Solo cubre cuatro capas (2, 8, 16, 24) y dos presets; no hay cobertura documentada para otras capas o configuraciones.
- Riesgo de alucinacion y sesgos: no aplica al artefacto en si, pero si al modelo base sobre el que se construye.
- No se documentan idiomas soportados ni limitaciones de contexto especificas del artefacto.
- Los valores en FP64 del backbone pueden requerir mas memoria de la esperada en GPUs consumer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaixiangshu/clb-gemma-2-2b
- Modelo base Gemma 2 2B: https://huggingface.co/google/gemma-2-2b/tree/c5ebcd40d208330abc697524c919956e692655cf
- Dataset FineWeb-Edu (data card fijada): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/blob/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9/README.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia ODC-By 1.0: https://opendatacommons.org/licenses/by/1-0/
- Terminos de Common Crawl: https://commoncrawl.org/terms-of-use
- Terminos de Gemma: incluidos en el repo como `LICENSES/Gemma-Terms.txt`
- Politica de uso prohibido de Gemma: incluida en el repo como `LICENSES/Gemma-Prohibited-Use.txt`
