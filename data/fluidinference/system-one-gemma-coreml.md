# FluidInference/system-one-gemma-coreml

## Resumen

System One Gemma Core ML conversion toolkit es un repositorio de código fuente publicado por FluidInference que contiene los scripts necesarios para convertir el modelo `akash-kamat/system-one-gemma` (un adaptador sobre `google/gemma-3-270m`) al formato Core ML, con el objetivo de ejecutarlo de forma nativa en hardware Apple (CPU, GPU y Neural Engine). No se trata de un modelo con pesos: el repositorio está bloqueado y no redistribuye ni el adaptador entrenado ni los pesos base ni ningún derivado.

El repositorio fija versiones concretas del código de conversión (commit `cc75aa8042dec965003210fdba033fee8759735e` del repositorio upstream) y del modelo base (`google/gemma-3-270m`, revisión `9b0cfec892e2bc2afd938c98eabe4e4a7b1e0ca1`). El autor indica que la cuenta autenticada recibe HTTP 403 al intentar acceder al modelo base restringido (gated), y que los scripts están preparados pero no probados contra el modelo completo hasta que se conceda el acceso.

Su relevancia es limitada y fundamentalmente documental: sirve como referencia reproducible del proceso de conversión a Core ML para un adaptador con cabeza de puntuación escalar, y advierte explícitamente de las restricciones de licencia (herencia de la restricción no comercial de los pesos preentrenados y los términos de Gemma). No se publican métricas de latencia, tamaño, paridad ni rendimiento en Neural Engine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no describe la arquitectura; el modelo base es `google/gemma-3-270m`) |
| Parametros totales | No disponible (el modelo base referenciado es Gemma 3 de 270M) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio es un toolkit de conversión a Core ML; no se listan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible para el modelo; `LICENSE-CODE` cubre solo los scripts de conversión; el base y derivados se rigen por los Gemma Terms |
| Formato de pesos | No disponible (no se redistribuyen pesos; el destino de la conversión es un paquete Core ML) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo. Lo que sí se especifica es que el upstream `akash-kamat/system-one-gemma` consiste en un adaptador entrenado sobre `google/gemma-3-270m`, y que dicho adaptador contiene la "scalar score head" (cabeza de puntuación escalar). El modelo base Gemma 3 de 270M es un transformer de pequeño tamaño, pero la ficha del repositorio no aporta detalles sobre capas, atención, vocabulario ni composición del dataset de entrenamiento.

No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones técnicas de inferencia (decodificación especulativa, atención lineal, etc.). El único elemento técnico destacable es el propio pipeline de conversión a Core ML, cuyos comandos reproducibles, semántica nativa exacta y puertas de validación se describen en `README-toolkit.md`, aunque los scripts no han sido probados contra el modelo completo por falta de acceso.

## Capacidades

- No se documentan capacidades funcionales del modelo en la información disponible.
- El adaptador upstream incorpora una cabeza de puntuación escalar, lo que sugiere una función de scoring o ranking, pero el repositorio no describe su uso ni su semántica.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- No se confirman capacidades multilingües.
- No se confirman modos especiales (thinking, visión, audio).
- La única capacidad verificable del repositorio es la de servir como fuente de conversión reproducible a Core ML.

## Casos de uso

- Referencia de conversión a Core ML: usar los scripts fijados por commit para reproducir el pipeline de conversión de un adaptador sobre Gemma 3 270M a un paquete Core ML, una vez obtenido acceso legítimo al modelo base restringido.
- Auditoría de licencias: emplear las notas del repositorio para revisar la cadena de restricciones (restricción no comercial de los pesos preentrenados más Gemma Terms) antes de plantear cualquier redistribución de artefactos derivados.
- Evaluación de viabilidad en hardware Apple: estudiar el enfoque de conversión para modelos de 270M parámetros orientados a ejecución en CPU, GPU y Neural Engine, sin asumir cifras de latencia no publicadas.
- Integración de scoring ligero: si se obtiene acceso y se valida el adaptador, la cabeza de puntuación escalar podría emplearse en tareas de ranking o filtrado, aunque el repositorio no documenta dicho uso.
- Base para pipelines internos de conversión: reutilizar la estructura de scripts y las puertas de validación descritas en `README-toolkit.md` como plantilla para otros adaptadores sobre modelos Gemma.
- Formación y reproducibilidad: citar el repositorio como ejemplo de buenas prácticas de fijado de revisiones (commits y revisiones de modelo) en conversiones de formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se formula ninguna afirmación sobre latencia, Neural Engine, tamaño, paridad o Decision Index.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el destino declarado es Core ML, orientado a hardware Apple (CPU, GPU y Neural Engine).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Core ML como formato destino; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor declina explícitamente aportar cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FluidInference/system-one-gemma-coreml | No disponible (base de 270M) | No disponible | Toolkit de conversión a Core ML | `LICENSE-CODE` solo para scripts; base bajo Gemma Terms | Repositorio bloqueado, sin pesos |
| google/gemma-3-270m | 270M (según denominación del modelo base) | No disponible | Pesos originales (no detallado) | Gemma Terms | Modelo base restringido (gated) |
| akash-kamat/system-one-gemma | No disponible | No disponible | Adaptador entrenado con cabeza de scoring | Restricción no comercial heredada según el README upstream | Upstream referenciado, no redistribuido aquí |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni paquete Core ML; está bloqueado y solo aloja código fuente de conversión.
- Los scripts no han sido probados contra el modelo completo por falta de acceso (HTTP 403 al modelo base restringido).
- La licencia del modelo no está disponible en la ficha; `LICENSE-CODE` cubre únicamente los scripts y no altera los términos del base, del adaptador ni de los derivados.
- Los pesos preentrenados heredan una restricción no comercial según el README upstream, y los Gemma Terms rigen el base y las conversiones derivadas.
- Cualquier artefacto futuro requiere acceso legítimo y una revisión separada de derechos de redistribución.
- No hay datos publicados sobre sesgos, alucinación, límites de contexto o idioma.
- No se aportan métricas de latencia, tamaño, paridad ni rendimiento en Neural Engine, por lo que no debe asumirse ninguna cifra en producción.
- Uso comercial: condicionado por la revisión de licencias descrita; no se puede presumir permisividad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FluidInference/system-one-gemma-coreml
- Upstream del código de conversión: https://github.com/akash-kamat/system-one-gemma
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Términos de Gemma: https://ai.google.dev/gemma/terms
