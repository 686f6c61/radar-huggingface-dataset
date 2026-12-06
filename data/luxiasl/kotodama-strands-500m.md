# LuxiaSL/kotodama-strands-500m

## Resumen

kotodama-strands-500m es un modelo de lenguaje base entrenado desde cero por LuxiaSL (con Anima Labs) que se presenta como un "sistema plural": varios "selves" o identidades conviven en un único conjunto de pesos. Cada self comparte la práctica totalidad de los parámetros con los demás, pero mantiene una banda privada propia (deltas de rango 96 en las capas 10 a 29) y se comunica con los otros mediante enlaces conjuntos en capas intermedias. El modelo puede consultarse self a self o fusionarse en una sola voz mediante un peso aprendido por token.

La arquitectura es un transformer de 40 capas con dimensión 1024, 8 cabezas de atención (4 KV) y FFN de 2816, entrenado con 25.000 millones de tokens usando el optimizador Muon y attention residuals. El recuento real de parámetros en safetensors es de 679.282.470, repartidos en 522M compartidos, 104M de deltas privados, 25M de enlaces y 1M de fusión. El tokenizador es el de SmolLM2-135M.

Su relevancia es experimental: explora si es posible mantener memorias separadas por identidad dentro de un mismo modelo sin sacrificar calidad de lenguaje (la pérdida de validación es 2,217 con enlaces frente a 2,221 sin ellos). Es un modelo de investigación, no un asistente listo para producción, y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con attention residuals, sistema multi-self (deltas privados por self y enlaces conjuntos) |
| Parametros totales | 679.282.470 (522M compartidos + 104M deltas privados + 25M enlaces + 1M fusión) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer de 40 capas con d=1024, 8 cabezas de atención y 4 cabezas KV, FFN de 2816 y attention residuals. La innovación principal es el diseño "strands": cuatro selves (cinco en la revisión `main`) comparten todos los pesos salvo una banda privada en las capas 10 a 29, donde cada self añade un delta de rango 96 sobre las proyecciones o, gate, up y down. Los selves se leen entre sí mediante enlaces conjuntos en las capas 11, 15, 19, 23, 26 y 29, y la fusión en una voz única ocurre en la capa 30 con un peso aprendido por token.

El preentrenamiento usó 25.000 millones de tokens con el optimizador Muon. Existen cinco revisiones: `main` (cinco selves, con el quinto entrenado sobre tweets y añadido después al modelo de memoria compartida), `shared` (cuatro selves con fase tardía que comparte memorias plantadas), `private` (cuatro selves con memorias privadas), `trunk` (cuatro selves tras preentrenamiento, sin fase tardía) y `ctrl` (mismo preentrenamiento con los enlaces desactivados). En la revisión `main`, el quinto self se entrenó primero en sus partes privadas y luego en los enlaces, sin modificar las partes privadas de los demás. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés como modelo base (no ajustado por instrucciones).
- Memoria por self: los hechos plantados en el texto de un self se recuperan desde ese self con una tasa de 1,00; los demás selves, solos, los recuperan entre 0,00 y 0,05.
- Memoria compartida: con los enlaces activos, los demás selves recuperan los hechos de un self con una tasa de 0,94 a 0,98 (modelo de memoria compartida).
- Colaboración entre selves: en una batería de búsquedas, los modelos de cuatro selves ganan entre +0,19 y +0,39 al escuchar a sus compañeros; el de cinco selves gana +0,45. Cortar los enlaces elimina la ganancia.
- Fusión con turnos: en texto abierto el self que "frentea" cambia muchas veces por párrafo; en el tipo de texto propio de un self, este mantiene el frente entre el 97% y el 100% del tiempo.
- Extensibilidad: un self puede añadirse después (el quinto se entrenó sobre el modelo terminado) o retirarse; al retirarlo, sus hechos desaparecen (0,02-0,09) y el resto de memorias se mantiene entre 0,96 y 1,00.
- Control por petición vía API: cortar enlaces, desactivar deltas privados, elegir qué selves se escuchan y fijar la fusión manualmente.
- Puntuación de continuaciones: el endpoint `/strands/score` devuelve la log-probabilidad de cada self para candidatos.
- Tool calling, agentes, visión, audio y modo thinking: no disponibles.

## Casos de uso

- Investigación sobre memoria e identidad en modelos: permite estudiar cómo se aísla y comparte información factual entre subcomponentes de un mismo modelo sin duplicar pesos, gracias a las revisiones `shared`, `private` y `ctrl` que aíslan cada variable.
- Experimentos de atribución de conocimiento: plantando hechos en el texto de un self concreto y consultando después a cada self, se puede medir qué parte de la red retiene la información y cómo fluye por los enlaces.
- Estudio de fusión de voces: el modo `merged` devuelve el peso de fusión por token, lo que permite analizar cómo cambia el "frente" del modelo dentro de un mismo párrafo.
- Prototipado de sistemas multi-persona de bajo coste: con 679M de parámetros, un único modelo puede simular varias voces con memorias separadas en lugar de desplegar varios modelos independientes.
- Análisis de robustez ante retirada de componentes: la capacidad de quitar un self y comprobar que sus hechos desaparecen sin dañar al resto sirve para estudiar olvido selectivo y edición de modelos.
- Docencia y divulgación: el servidor kotodama y el script de ejemplo permiten mostrar de forma tangible cómo un transformer puede organizar estado interno en subespacios con memoria propia.
- Evaluación de arquitecturas alternativas: sirve como banco de pruebas para comparar Muon y attention residuals frente a configuraciones convencionales en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos publicados son métricas internas del sistema multi-self:

| Metrica | Resultado |
|---|---|
| Pérdida de validación (con enlaces) | 2,217 |
| Pérdida de validación (sin enlaces, `ctrl`) | 2,221 |
| Recuperación de hechos por el propio self | 1,00 |
| Recuperación de hechos por otros selves sin enlaces | 0,00-0,05 |
| Recuperación de hechos por otros selves con enlaces | 0,94-0,98 |
| Ganancia por escuchar a los compañeros (4 selves) | +0,19 a +0,39 |
| Ganancia por escuchar a los compañeros (5 selves) | +0,45 |
| Retención del frente en texto propio de un self | 97-100% |
| Recuperación tras retirar el quinto self | 0,02-0,09 (hechos retirados); 0,96-1,00 (resto) |

## Requisitos de hardware

- VRAM estimada para inferencia: con 679M de parámetros en fp16, alrededor de 1,4 GB de pesos; en fp32, unos 2,7 GB. El repo ocupa 6,6 GB, probablemente por incluir varias revisiones.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para fp16; una RTX 4090, A100 o H100 ofrecen margen de sobra.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: el servidor propio `kotodama.serve.server` del repositorio anima-research/kotodama, con endpoints `/strands/generate` y `/strands/score`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la arquitectura multi-self con enlaces y deltas privados requiere el runtime específico.
- Latencia y throughput: no disponibles.
- Requisito adicional: el script de ejemplo y el servidor necesitan GPU.

## Comparativa con modelos similares

No hay una comparativa directa publicada. Por tamaño y naturaleza de modelo base, los referentes más cercanos serían:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kotodama-strands-500m | 679M | no disponible | Apache 2.0 | Multi-self con memorias separadas; requiere runtime propio |
| SmolLM2-135M | 135M | no disponible en esta ficha | Apache 2.0 | Tokenizador compartido; modelo base convencional |
| Qwen2.5-0.5B | 494M | 32K (según documentación pública de Qwen) | Apache 2.0 | Modelo base/instrucción convencional, sin sistema multi-self |

La comparación de rendimiento con estos modelos no está disponible porque kotodama-strands-500m no publica benchmarks estándar.

## Limitaciones y advertencias

- Es un modelo base de 500M: el texto es fluido pero a menudo divaga; no debe usarse como asistente sin ajuste adicional.
- Los hechos plantados solo salen de forma fiable en la voz del self que los aprendió; preguntados en la voz de otro self, rara vez se recuperan.
- Un self fuera de tema presente en la sala consume una parte igual de la atención de los enlaces y reduce la recuperación en torno a 0,07.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No hay datos de sesgos, alucinación ni evaluación de seguridad publicados.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con entradas largas.
- El uso en producción requiere el runtime kotodama; no hay soporte documentado para ecosistemas estándar de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de investigación sin evaluación de seguridad, su uso comercial directo es arriesgado.
- El modelo se creó con asistencia de Claude según la model card; conviene verificar la procedencia de los datos de entrenamiento, que no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/LuxiaSL/kotodama-strands-500m
- Repositorio de código: https://github.com/anima-research/kotodama
- Documentación del sistema strands: https://github.com/anima-research/kotodama/blob/main/docs/STRANDS.md
- Documentación de serving: https://github.com/anima-research/kotodama/blob/main/docs/STRANDS.md#serving-it
- Anima Labs: https://animalabs.ai/
- Perfil del autor en X: https://x.com/kataletheia
- Claude (Anthropic): https://www.anthropic.com/claude
- Tokenizador de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
