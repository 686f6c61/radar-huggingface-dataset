# listeningpost/LP-Cyber-31B

## Resumen

LP-Cyber-31B es un modelo de decisión tipada orientado a ciberseguridad publicado por Listening Post el 28 de diciembre de 2026. Se construye mediante Weight-Space Programming sin retropropagación (zero-backprop) sobre el modelo fundacional propietario `google/gemma-4-31B-it` (Apache-2.0) y el checkpoint ancla `listeningpost/LP-Decision-31B`, mezclando especialistas de decisión en ciberseguridad de la misma base abierta. Su receta ganadora es `cyber_top4_a18_mid_mlp`, una fusión enrutada por capas que preserva normas y evita interferencias entre tensores.

El modelo está diseñado para tareas de ciberseguridad que exigen una decisión tipada (veredictos estructurados) en lugar de texto libre, y se evalúa con el benchmark propio Cyber-Jev-Bench. Tiene 31.274B parámetros totales, no presenta parámetros activos declarados (no es un MoE según la información disponible) y el comando de ejemplo sugiere una longitud de contexto máxima de 131.071 tokens.

Su relevancia radica en que ofrece un artefacto 100% open-weight de origen estadounidense bajo Apache-2.0 con pesos en safetensors (62,6 GB en el repositorio), lo que permite despliegue en una sola GPU profesional como la RTX PRO 6000, con latencias de p50 de 86,59 ms en generación de decisión por lote unitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en `google/gemma-4-31B-it`; fusión en espacio de pesos curada manualmente (`cyber_top4_a18_mid_mlp`) |
| Parametros totales | 31,274B (según el autor) |
| Parametros activos | no disponible (modelo denso declarado, no se especifica MoE) |
| Longitud de contexto | 131.071 tokens (según ejemplo de ejecución) |
| Tipos de cuantizacion | FP8 (mencionado en el pipeline de ejemplo); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LP-Cyber-31B no se entrena con retropropagación. Se obtiene mediante Weight-Space Programming aplicada a un modelo base Gemma 4 31B-it y a un checkpoint ancla `LP-Decision-31B`. La receta ganadora se describe como una fusión enrutada por capas (`layer-routed merging`) no opositora y con preservación de norma, ejecutada sobre cuatro especialistas de decisión en ciberseguridad con la misma fundación: `tardellirs/duumvir-decider`, `sthanika-ai/Sieve-31B-v4`, `Poindexter-Labs/Copernicus-31B` y `plantwaterer/kudhab`. La model card menciona también una estrategia para la parte de visión con verificaciones de compatibilidad por tensor (guards de coseno), pero LP-Cyber-31B se anuncia como un modelo de la pista de texto (`Text` track).

No se publican detalles sobre la composición del corpus de entrenamiento original de Gemma 4, ni sobre procesos de RLHF/DPO, número de tokens o currículo de entrenamiento. Tampoco se detalla el número exacto de capas o si se emplea decodificación especulativa, attention lineal u otras optimizaciones. La innovación técnica declarada reside en la metodología de fusión en el espacio de pesos con restricciones de compatibilidad por tensor, algo infrecuente en modelos comerciales y típica de proyectos de investigación en open-weight.

## Capacidades

- Decisión tipada orientada a ciberseguridad: emisión de veredictos estructurados coherentes con el protocolo Cyber-Jev-Bench.
- Generación de texto en el estilo base de Gemma 4 31B-it (capacidad heredada, no detallada específicamente).
- Razonamiento de dominio específico para problemas de ciberseguridad dentro de la pista de texto.
- Fusión multilingüe heredada del modelo base (idiomas concretos no disponibles).
- Coherencia multi-paso en pipelines de decisión cuando se alimenta con `max_length=131071`.
- Despliegue optimizado para una sola GPU (RTX PRO 6000 con FP8) según las mediciones del autor.
- No se declara soporte explícito de tool calling, function calling, agentes autónomos, visión activada en esta variante, audio ni thinking mode en la información disponible.

## Casos de uso

- Triaje de alertas SOC: dado un incidente descrito en texto (logs, tickets, resúmenes de IDS), el modelo puede producir una decisión tipada de clasificación y priorización. La ventana de 131.071 tokens permite incorporar el contexto del incidente completo sin trocear.
- Evaluación de vulnerabilidades CVE: el modelo puede generar decisiones estructuradas sobre severidad, explotabilidad y recomendación de parcheo a partir de descripciones técnicas largas.
- Clasificación de muestras en pipelines de análisis defensivo: usado como nodo de decisión en flujos automatizados para clasificar informes de malware, avisos de CTI o informes de incidentes, reduciendo la variabilidad de salida respecto a un LLM generalista mediante su tipado de decisión.
- Asistencia a analistas en respuesta a incidentes: búsqueda de coherentia entre evidencias aportadas en ventanas extensas de contexto (hasta 131k tokens) y emisión de veredictos reproducibles en DFIR.
- Filtrado automatizado en revisión de código de seguridad: como clasificador adicional en pipelines de SAST en los que se requiere una decisión binaria o etiquetada tipada por hallazgo.
- Evaluación interna de herramientas de ciberseguridad: la inclusión de Cyber-Jev-Bench como métrica acompaña al despliegue del modelo en comparativas entre gates de decisión dentro de plataformas de scoring de riesgo.
- Despliegue en entornos con soberanía de datos estadounidense: la licencia Apache-2.0 y la cadena de procedencia 100% open-weight estadounidense lo hacen apto para despliegues que no admiten pesos con restricciones geográficas.

## Benchmarks y rendimiento

El único conjunto de métricas publicado por el autor corresponde al índice `Cyber-Jev-Bench` con una evaluación de 25.000 filas estratificadas (verificación de honestidad 0.3), comparando contra el checkpoint ancla `LP-Decision-31B`:

| Metrica | Ancla `LP-Decision-31B` | `LP-Cyber-31B` | Delta |
|---|---:|---:|---:|
| Indice oficial All-25k | 75,26 | 75,32 | +0,05 |
| Split DEV-24 | 80,59 | 80,68 | +0,10 |
| Split UNSEEN-13 (no visto) | 65,33 | 65,31 | -0,02 |

No se han publicado resultados de benchmarks públicos adicionales (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Las mejoras son marginales y en el split no visto (UNSEEN-13) existe un ligero retroceso (-0,02).

## Requisitos de hardware

- VRAM estimada: con 31,274B parámetros, la inferencia en FP16 requeriría en torno a 62 GB de VRAM; en FP8 aproximadamente 31 GB; el autor proporciona cifras reales en una RTX PRO 6000 con `fp8=true`.
- GPU recomendadas: GPU profesional con >= 32 GB de VRAM para FP8 (RTX PRO 6000 según el autor, A100 40GB, H100 80GB). En FP16 se requiere A100/H100 80GB o similar.
- Cabe en GPU de consumo: no disponible confirmación en la información proporcionada; por el tamaño de pesos (62,6 GB) en safetensors y el modelo de 31B, no cabe holgadamente en GPUs de consumo comunes (RTX 4090 de 24 GB) en precisiones altas. No se han publicado pesos cuantizados a 4 bits por el autor.
- Opciones de despliegue: el autor documenta el motor `karpo-decision` (instalable desde el repositorio `machinepulse-ai/karpo-decision` en el commit `e5826d41e36c58e9e0829e4329c66c955903ddcd`) con el engine `karpo_decision.serve.engine:DecisionIndexEngine`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: single-GPU RTX PRO 6000, `bs=1`: p50 = 86,59 ms, p80 = 377,78 ms, media = 444,79 ms. No se publica throughput total en tokens/s ni latencia en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Observaciones |
|---|---|---|---|---|---|
| `listeningpost/LP-Cyber-31B` | 31,274B | 131.071 | Decisión tipada ciberseguridad | Apache-2.0 | Objeto de esta ficha |
| `listeningpost/LP-Decision-31B` | no disponible | no disponible | Decisión tipada (ancla) | no disponible | El propio autor lo usa como baseline; LP-Cyber-31B mejora solo +0,05 en el índice oficial |
| `google/gemma-4-31B-it` | 31B (según nomenclatura) | no disponible | Modelo generalista instruct | Apache-2.0 | Fundación sobre la que se aplica la fusión; base de todas las variantes |

No se han podido identificar tres alternativas comparables adicionales en la información disponible. Los especialistas fusionados (`tardellirs/duumvir-decider`, `sthanika-ai/Sieve-31B-v4`, `Poindexter-Labs/Copernicus-31B`, `plantwaterer/kudhab`) son referencia directa por ser los componentes de la mezcla, aunque no se dispone de sus especificaciones completas.

## Limitaciones y advertencias

- Mejoras marginales: frente al ancla, las deltas en el índice oficial son de +0,05 y en el split no visto hay retroceso de -0,02. El autor denomina su evaluación "honesty check"; conviene tratar las cifras como orientativas y reproducir con propia validación.
- Sesgos: no hay análisis de sesgos publicado; el modelo hereda los sesgos de Gemma 4 y de los especialistas fusionados.
- Alucinación: como modelo generativo basado en Gemma con tipado de decisión, la salida puede ser confiada aunque sea errónea; se recomienda validación estructural de los veredictos en producción.
- Idiomas: no se declara conjunto de idiomas soportados; se debe asumir el del modelo base.
- Licencia: Apache-2.0 conforme al metadato del repositorio, pero la cadena de procedencia incluye especialistas cuyas licencias individuales no se detallan en la model card. Verificar cada componente antes de uso comercial.
- Compatibilidad: el pipeline documentado depende del paquete `karpo-decision` en un commit concreto y no se declara compatibilidad con vLLM, llama.cpp u otros servidores; el despliegue más allá del motor indicado no está respaldado por la documentación.
- Benchmarks: no hay resultados en benchmarks públicos estándar (MMLU, HumanEval, GSM8K); la única métrica es Cyber-Jev-Bench, definida por el mismo autor.
- Tamaño del repositorio (62,6 GB) y ausencia de pesos cuantizados oficiales: el despliegue en hardware de consumo no es directo.
- Repositorio recién creado (0 descargas, 0 likes en la fecha de la ficha): ausencia de comunidad que valide resultados y de issues resueltas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/listeningpost/LP-Cyber-31B
- Repositorio del motor de decisión: https://github.com/machinepulse-ai/karpo-decision (commit `e5826d41e36c58e9e0829e4329c66c955903ddcd`)
- Modelo fundacional: https://huggingface.co/google/gemma-4-31B-it
- Checkpoint ancla: https://huggingface.co/listeningpost/LP-Decision-31B
- Especialistas fusionados:
  - https://huggingface.co/tardellirs/duumvir-decider
  - https://huggingface.co/sthanika-ai/Sieve-31B-v4
  - https://huggingface.co/Poindexter-Labs/Copernicus-31B
  - https://huggingface.co/plantwaterer/kudhab
