# At1uri/active-inference-fep-vault

## Resumen

`At1uri/active-inference-fep-vault` no es un modelo de lenguaje, sino un repositorio de investigación publicado en Hugging Face por Ramprasad Atluri (usuario `At1uri`). Contiene implementaciones en Python de los algoritmos fundamentales del Principio de Energía Libre (FEP) de Karl Friston: la energía libre variacional (VFE) como cota inferior de la evidencia (ELBO), la descomposición algebraica de la energía libre esperada (EFE) y un modelo generativo POMDP canónico del laberinto T epistémico de 8 estados. El repositorio se distribuye con licencia MIT e incluye un manifiesto criptográfico de integridad SHA-256.

El interés del artefacto es teórico y pedagógico: proporciona código de referencia verificable para las identidades matemáticas que sostienen el paradigma del cerebro bayesiano (active inference), incluyendo la equivalencia entre la descomposición riesgo+ambigüedad de la EFE y la utilidad extrínseca menos la información mutua. No se trata de pesos entrenados ni de un sistema desplegable para inferencia generativa; es material de investigación reproducible.

La información disponible no incluye arquitectura de red neuronal, recuento de parámetros, longitud de contexto ni datos de entrenamiento, porque el artefacto no es un modelo entrenado. Cualquier uso en producción requeriría implementar los algoritmos sobre un sistema propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de algoritmos en Python; no es una red neuronal) |
| Parametros totales | No disponible (no es un modelo entrenado) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica (código fuente Python; manifiesto SHA-256 en `MANIFEST.json`) |

## Arquitectura y entrenamiento

El repositorio contiene tres módulos principales bajo `src/`: `variational_free_energy.py`, que implementa comprobaciones de identidad de la ELBO variacional y descenso de espejo (mirror descent) sobre el símplex; `expected_free_energy.py`, que verifica la equivalencia entre la descomposición riesgo+ambigüedad de la EFE y la utilidad extrínseca menos la información mutua epistémica; y `pomdp_agent.py`, que define un modelo generativo POMDP canónico del laberinto T epistémico de 8 estados. La suite de verificación en `benchmarks/eval_active_inference.py` comprueba la monotonicidad de la VFE, las identidades de la EFE y el comportamiento del agente en el laberinto T.

No hay proceso de entrenamiento: los algoritmos son analíticos y deterministas, basados en optimización variacional y teoría de la información. La innovación técnica reside en la formalización exacta de las identidades matemáticas y en el manifiesto criptográfico de integridad que permite verificar la reproducibilidad del contenido. No se documentan datos de entrenamiento, RLHF ni DPO porque no existen en este artefacto.

## Capacidades

- Cálculo de energía libre variacional (VFE) como cota inferior de la evidencia (ELBO) para un modelo generativo dado.
- Verificación de la identidad de descomposición de la EFE en riesgo pragmático más ambigüedad, equivalente a utilidad extrínseca menos información mutua epistémica.
- Selección de políticas por minimización de la energía libre esperada en un POMDP.
- Descenso de espejo sobre el símplex para la optimización de la distribución posterior variacional.
- Simulación de un agente en el laberinto T epistémico canónico de 8 estados.
- Comprobación de integridad criptográfica mediante manifiesto SHA-256.
- No incluye generación de texto, razonamiento en lenguaje natural, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Docencia e investigación en neurociencia computacional: el repositorio sirve como material de referencia reproducible para cursos sobre el principio de energía libre, con identidades matemáticas verificables ejecutando la suite de benchmarks.
- Reproducción de experimentos de active inference: el agente POMDP del laberinto T permite replicar resultados clásicos de la literatura de Friston sin reimplementar el modelo generativo desde cero.
- Validación de implementaciones propias: los tests de monotonicidad de la VFE y de equivalencia de la EFE pueden usarse como suite de conformidad para verificar bibliotecas de inferencia variacional de terceros.
- Base para sistemas de control bayesiano: los módulos de selección de políticas por EFE pueden adaptarse a problemas de exploración-explotación en robótica o agentes autónomos, aunque requerirían integración con un entorno concreto.
- Auditoría de integridad de artefactos científicos: el manifiesto SHA-256 sirve como ejemplo de práctica de reproducibilidad para publicaciones de investigación.
- Prototipado de arquitecturas de "cerebro bayesiano": investigadores pueden extender el POMDP de 8 estados a modelos generativos mayores para experimentar con planificación epistémica.
- Formación en teoría de la información aplicada: las identidades de información mutua y KL divergencia implementadas son útiles como ejercicios prácticos verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye una suite de verificación (`benchmarks/eval_active_inference.py`) que comprueba propiedades matemáticas (monotonicidad de la VFE, identidades de la EFE, comportamiento en el laberinto T), pero no se documentan métricas numéricas de rendimiento en la información proporcionada.

## Requisitos de hardware

- No requiere GPU: el código es Python puro sobre operaciones algebraicas y de optimización de pequeña escala (POMDP de 8 estados).
- Ejecutable en cualquier máquina con Python 3 y las dependencias científicas habituales (la información disponible no detalla el listado exacto de dependencias).
- VRAM estimada: no aplica.
- Opciones de despliegue: ejecución directa mediante `python benchmarks/eval_active_inference.py`; no se contemplan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) porque no hay pesos de modelo.
- Latencia y throughput: no disponibles; por la escala del problema, la ejecución completa de la suite debería completarse en segundos en hardware convencional, aunque este dato no está confirmado en la documentación.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada repositorios comparables de la misma categoría (vaults de investigación sobre active inference). Bibliotecas como `pymdp` o `inferactively-pymdp` cubren funcionalidad relacionada con active inference en POMDP, pero no se dispone de datos verificados para establecer una comparación rigurosa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un sistema generativo: no puede usarse para tareas de NLP, visión, código o diálogo.
- El alcance es experimental y pedagógico; no se documenta madurez de API ni compatibilidad con versiones futuras de Python o dependencias.
- No hay datos publicados sobre sesgos, alucinación o comportamiento en producción porque el artefacto no genera contenido.
- La licencia MIT permite uso comercial y modificación, pero el autor no ofrece garantías; el código se distribuye "tal cual".
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-06) es posterior a la fecha habitual de consulta, lo que puede indicar un error de metadatos o una fecha programada; conviene verificarla en la fuente original.
- La información disponible no detalla el listado de dependencias ni la versión de Python soportada, lo que puede complicar la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/At1uri/active-inference-fep-vault
- No se han encontrado en la búsqueda web otros enlaces (papers, blogs, repos o demos) asociados a este artefacto.
