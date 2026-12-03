# LuxiaSL/kotodama-strands-500m

## Resumen

kotodama-strands-500m es un modelo de lenguaje base entrenado desde cero por LuxiaSL (Luxia, con Anima Labs) bajo una arquitectura experimental denominada "strands", en la que un único conjunto de pesos alberga varias "personalidades" o *selves* que comparten el tronco del transformer pero mantienen pequeñas porciones privadas y se comunican mediante enlaces internos. El modelo resuelve un problema de investigación concreto: cómo dotar a un mismo modelo de memorias separadas por identidad y, a la vez, permitir que esas identidades compartan información cuando los enlaces están activos.

Técnicamente es un transformer denso de 40 capas con dimensión 1024, 8 cabezas de atención (4 KV) y FFN de 2816, con 679.282.470 parámetros totales según safetensors (522M compartidos, 104M en deltas privados, 25M en enlaces y 1M en la fusión). Se entrenó con 25B tokens usando el optimizador Muon y una variante de residuales de atención, y emplea el tokenizador de SmolLM2-135M. Es relevante ahora porque explora una línea poco habitual (multiplicidad de identidades dentro de un solo modelo) con resultados medibles sobre recuperación de hechos plantados y sin penalización apreciable en pérdida de validación.

La versión `main` incorpora cinco *selves*: cuatro entrenados de forma conjunta con una fase tardía que comparte memorias y un quinto añadido después sobre el modelo terminado. El modelo es de tipo base, solo en inglés y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con "strands": tronco compartido, deltas privados por self y enlaces entre selves (attention residuals) |
| Parametros totales | 679.282.470 (522M compartidos, 104M deltas privados, 25M enlaces, 1M fusión) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo se organiza en 40 capas con d=1024, 8 cabezas de atención y 4 KV heads, FFN de 2816. Sobre ese tronco compartido se superpone una "banda privada" en las capas 10 a 29, donde cada self añade un delta de rango 96 sobre las proyecciones o, gate, up y down. Los selves se comunican mediante enlaces conjuntos en las capas 11, 15, 19, 23, 26 y 29, y existe una fusión (*merge*) en la capa 30 que combina las voces. En la versión `main`, un peso aprendido por token decide qué self "frentea" (fronting) en cada momento.

El preentrenamiento usó 25B tokens con el optimizador Muon y residuales de atención. Hay varias revisiones: `trunk` (cuatro selves tras preentrenamiento), `ctrl` (mismo preentrenamiento con enlaces desactivados), `private` y `shared` (fases tardías que mantienen privadas o comparten las memorias plantadas) y `main` (modelo de memoria compartida con un quinto self entrenado después sobre tweets, primero sus partes privadas y luego los enlaces). La pérdida de validación es 2.217 con enlaces frente a 2.221 sin ellos, lo que indica que el mecanismo no degrada la modelización del lenguaje.

## Capacidades

- Generación de texto en inglés como modelo base (sin ajuste de instrucciones).
- Multiplicidad de identidades: cada self puede consultarse por separado o fusionarse en una sola voz con *fronting* por token.
- Memoria privada por self: los hechos plantados en el texto de un self se recuperan desde ese self con precisión 1.00 y desde los demás con 0.00–0.05.
- Memoria compartida cuando los enlaces están activos: otros selves recuperan los hechos de un self con 0.94–0.98.
- Uso cruzado entre selves: ganancias de +0.19 a +0.39 en baterías de búsqueda para modelos de cuatro selves y +0.45 para el de cinco; al cortar los enlaces la ganancia desaparece.
- *Fronting* dinámico: en texto abierto el self que frentea cambia varias veces por párrafo; en el tipo de texto propio de un self, este mantiene el frente el 97–100% del tiempo.
- Extensibilidad: un self puede añadirse después (el quinto, entrenado sobre tweets) o retirarse, llevándose sus hechos (0.02–0.09 de recuperación) sin afectar a las memorias restantes (0.96–1.00).
- No se documentan tool calling, function calling, agentes, visión, audio ni modo thinking.

## Casos de uso

- Investigación sobre identidad y memoria en modelos: permite estudiar cómo se aísla y se comparte información entre subpersonalidades dentro de un mismo conjunto de pesos, con métricas de recuperación de hechos concretas.
- Experimentos de atribución de conocimiento: plantar hechos en el texto de un self y medir su recuperación desde otros selves (1.00 frente a 0.00–0.05 en privado; 0.94–0.98 en compartido) para analizar mecanismos de memoria.
- Prototipado de asistentes con "voces" diferenciadas: usar el *fronting* por token para alternar registro o estilo dentro de una misma generación, útil en investigación de diálogo multi-persona.
- Estudio de edición modular de modelos: añadir o eliminar un self (como el quinto entrenado sobre tweets) sin reentrenar el resto, para evaluar técnicas de extensión post-hoc.
- Análisis de mecanismos de atención entre módulos: los enlaces en capas concretas (11, 15, 19, 23, 26, 29) permiten instrumentar cómo fluye la información entre selves y medir el efecto de cortarlos.
- Base para experimentos de compartición selectiva de memoria: la elección de fase tardía (`private` frente a `shared`) sirve para estudiar privacidad de información en modelos multi-identidad.
- Generación de texto en inglés para tareas exploratorias donde se acepte un modelo base de 500M con texto fluido pero divagante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos son internos del autor:

| Metrica | Resultado |
|---|---|
| Pérdida de validación (con enlaces) | 2.217 |
| Pérdida de validación (sin enlaces, `ctrl`) | 2.221 |
| Recuperación de hechos del propio self | 1.00 |
| Recuperación de hechos por otros selves (privado) | 0.00–0.05 |
| Recuperación de hechos por otros selves (compartido) | 0.94–0.98 |
| Ganancia por escucha entre selves (4 selves) | +0.19 a +0.39 |
| Ganancia por escucha entre selves (5 selves) | +0.45 |
| Retención de frente en texto propio | 97–100% |
| Recuperación tras retirar el quinto self | 0.02–0.09 (sus hechos); 0.96–1.00 (resto) |

## Requisitos de hardware

- El script de ejemplo (`scripts.eval.strands_example`) requiere GPU según la model card.
- VRAM estimada: no disponible de forma oficial. Con 679M parámetros en fp32 (unos 2,7 GB de pesos) más estados de activación y deltas, se puede inferir en GPUs consumer con suficiente memoria, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. Por tamaño, cabría en RTX 3090/4090 y superiores, pero no está verificado en la documentación.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el acceso previsto es mediante la librería `kotodama` (`kotodama.ckpt.load`) y el repositorio `anima-research/kotodama`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kotodama-strands-500m | 679M | no disponible | Apache 2.0 | Multi-self con memoria privada/compartida; solo inglés; base |
| SmolLM2-135M | 135M | no disponible en la información | Apache 2.0 | Referencia del tokenizador; modelo base pequeño |
| no disponible | — | — | — | No se dispone de comparativas publicadas con alternativas equivalentes en la información proporcionada |

No hay datos de rendimiento comparativo con otros modelos en la documentación disponible.

## Limitaciones y advertencias

- Es un modelo base de 500M: el texto es fluido pero a menudo divaga; no está ajustado para instrucciones.
- Los hechos plantados salen con más fiabilidad en la voz del self que los aprendió; preguntados en la voz de otro self, rara vez se recuperan.
- Un self fuera de tema presente en la sala consume una parte igual de la atención de los enlaces y reduce ligeramente la recuperación (aproximadamente 0.07).
- Solo soporta inglés.
- No se documenta la longitud de contexto, lo que limita su uso en tareas de contexto largo.
- Al ser un modelo de investigación, no hay garantías de robustez en producción ni datos de sesgos o tasas de alucinación medidos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado ni validado para ello.
- Las métricas de memoria y *fronting* son internas del autor y no han sido replicadas de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/LuxiaSL/kotodama-strands-500m
- Repositorio de código: https://github.com/anima-research/kotodama (documentación en `docs/STRANDS.md`)
- Anima Labs: https://animalabs.ai/
- Perfil del autor en X: https://x.com/kataletheia
- Tokenizador de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Claude (Anthropic): https://www.anthropic.com/claude
