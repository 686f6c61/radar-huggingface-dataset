# IndrasMirror/DeepSeek-V4.1-Flash-GSQ-Uncensored

## Resumen

DeepSeek-V4.1-Flash-GSQ-Uncensored es una cuantización mixta calibrada del checkpoint abliterado de DeepSeek-V4.1-Flash, publicada por el usuario IndrasMirror. El modelo base es un MoE de 552B parámetros con 40 capas, 384 expertos enrutados por capa (top-6 por token), experto compartido, Hyper-Connections, atención dispersa CSA y una memoria n-gram llamada Engram, además de un módulo de visión MTP. El autor aplica una asignación de precisión por experto (ternaria PTQ1_0, Q2_0 y Q3_K) para reducir los pesos de los expertos a 2,25 bits de media y hacer viable su ejecución en un PC de consumo.

La relevancia del proyecto radica en que demuestra un MoE de clase frontier corriendo en un equipo con RTX 4090 (24 GB de VRAM), 90 GB de RAM y NVMe, mediante un motor de inferencia específico llamado Xolotl (antes Strata-DSV4.1) que trata los expertos como una caché de tres niveles: VRAM, RAM fijada y fichero en disco. No es un GGUF estándar: usa tipos de cuantización por experto que llama.cpp, Ollama o LM Studio no cargan, y requiere Xolotl.

El modelo se publica como lanzamiento de investigación experimental de un solo desarrollador, medido en un único PC, con licencia MIT. El repositorio ocupa 177 GB repartidos en 16 partes más ficheros auxiliares y un módulo de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con 40 capas, 384 expertos enrutados por capa (top-6 por token), experto compartido, Hyper-Connections, atención dispersa CSA y memoria n-gram Engram |
| Parametros totales | 552B en el modelo base DeepSeek-V4.1-Flash; 543,6B en los expertos enrutados (15.360 expertos) |
| Parametros activos | no disponible (top-6 por token, número concreto de activos no publicado) |
| Longitud de contexto | 512K (512.000 tokens) |
| Tipos de cuantizacion | Expertos: PTQ1_0 ternario (1,75 bits/peso, 42,8% del peso de expertos), Q2_0 (2,25 bits/peso, 39,2%), Q3_K (3,44 bits/peso, 18,0%); media 2,250 bits/peso. Denso (atención, experto compartido, head): Q8_0. Embedding, compresor e indexer: F16. Norms, router y mHC: F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF modificado con tipos por experto (no compatible con llama.cpp/Ollama/LM Studio); requiere Xolotl; 16 partes con SHA256SUMS y reassemble.sh |

## Arquitectura y entrenamiento

La arquitectura heredada del modelo base DeepSeek-V4.1-Flash es un MoE de 40 capas con 384 expertos enrutados por capa y selección top-6 por token, complementado por un experto compartido, Hyper-Connections, atención dispersa CSA y una memoria n-gram denominada Engram. Los expertos están enrutados con un router F32 y los módulos mHC también permanecen en F32. Los expertos enrutados del V4.1 original se entrenaron en FP4, de modo que los 384 expertos de una capa comparten la misma distribución de pesos por cada 32; eso impide priorizar qué expertos merecen más bits mediante métricas solo de pesos, y obliga a usar métricas de activaciones.

La cuantización es una asignación mixta calibrada: cada proyección gate/up y down de cada experto recibe su propio formato entre PTQ1_0 ternario, Q2_0 y Q3_K, con rejillas y escalas distintas (escala fp16 por cada 128, por cada 64 y sub-escalas de 6 bits cada 16 con fp16 cada 256, respectivamente). El reparto es neutral en presupuesto: ocupa exactamente los bytes de un cuantizado uniforme de 2,25 bits (todo Q2_0), pero redistribuye según la calibración. Según el autor, en el proxy de calibración la mezcla tiene un 17% menos de error de salida que Q2_0 uniforme al mismo tamaño. El método sigue a GSQ (Gumbel-Softmax Quantization) y a RCO (asignación exacta de presupuesto) del DAS Lab del IST Austria, pero esta publicación es solo la fase inicializada con GPTQ y una asignación propia "RCO-lite"; el refinamiento Gumbel-Softmax de GSQ no se ha aplicado. La calibración se hizo con corpus de sesiones reales de agentes de código (secretos borrados valor a valor y resultados de herramientas recortados) más los 4.690 prompts imatrix de antirez/ds4, todo re-renderizado con el encoder de chat V4.1 de DeepSeek (formato DSML de tool-call). El pipeline completo está en Xolotl/tools/v41 y se ejecutó en una sola RTX 4090.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable (presupuesto de 32K mencionado en las mediciones del autor).
- Generación y edición de código: HumanEval 21/21 medido a través del servidor con thinking activado y sesgo de ruta "coding-safe".
- Llamada a herramientas: 10/10 en tool calls medidos por el autor.
- Uso en agentes y razonamiento multi-paso: 3/3 en pruebas agénticas del autor.
- Capacidades multilingües: no disponibles en la información proporcionada; los idiomas del modelo no se detallan.
- Visión: el repositorio incluye el fichero V41-MTP-Vision.gguf, lo que indica un módulo de visión MTP, aunque la model card no describe su funcionamiento.
- Memoria n-gram Engram como componente de contexto interno.
- Decodificación especulativa DSpark en el servidor, con muestreo especulativo exacto y verificación condicionada por confianza.
- Caché KV en 4 bits "bit-exact" mediante `--kv-fp4` (+1,1 GiB de VRAM a 512K).
- Arena de expertos adaptativa a la conversación, activada por defecto, que mueve expertos en NVMe a RAM entre turnos.
- Servidor con gestión de conversación y sesgo de ruta configurable.

## Casos de uso

- Asistente de código local en un PC de consumo: con 512K de contexto y un modo de pensamiento de 32K, el modelo puede cargar repositorios grandes y mantener tareas de refactorización o revisión de código. El autor reporta HumanEval 21/21 y tool calls 10/10 en esa configuración, con un sesgo de ruta "coding-safe" ×0.5 que prioriza precisión frente a velocidad.
- Agente autónomo con herramientas: el soporte de tool calling en formato DSML y las pruebas agénticas 3/3 permiten ejecutar bucles de planificación y llamada a herramientas en local, sin depender de API externas, con latencias de 17 a 30 tok/s en decodificación.
- Análisis de documentos largos: los 512K de contexto con caché KV en 4 bits (solo +1,1 GiB de VRAM) permiten procesar contratos, informes o bases de código extensas en una sola pasada; el prefill a unos 250 tok/s acelera la carga.
- Desarrollo sin conexión y con requisitos de privacidad: al ejecutarse en un equipo propio con pesos en disco local, es adecuado para entornos con datos sensibles que no pueden salir a servicios en la nube; el motor incluye borrado de secretos en la calibración, aunque no se detalla cómo se gestiona en inferencia.
- Investigación en cuantización de MoE: el pipeline abierto (tools/v41) y los formatos por experto sirven para reproducir o extender métodos de asignación de bits basados en activaciones, comparando frente a Q2_0 uniforme en proxies de calibración.
- Despliegue de modelos abliterados para tareas de redacción sin filtros: el checkpoint base es un "uncensored" abliterado, orientado a usos donde se necesita un estilo o contenido que los modelos con filtros rechazan; debe evaluarse el riesgo legal y de sesgo antes de producción.
- Inferencia de borde con caché jerárquica: la arquitectura de tres niveles (VRAM, RAM fijada y NVMe con O_DIRECT y prefetch de una capa) sirve como referencia para ejecutar modelos mayores que la máquina en sistemas con NVMe rápido.

## Benchmarks y rendimiento

Los datos proceden de las mediciones del propio autor, ejecutadas a través del servidor con modo pensamiento activado (presupuesto de 32K) y el sesgo de ruta por defecto. No hay comparación con modelos externos en la información proporcionada.

| Prueba | Resultado | Condiciones |
|---|---|---|
| HumanEval | 21/21 | Sesgo coding-safe ×0.5 (20/21 sin thinking; 16/21 con sesgo completo antiguo) |
| Tool calls | 10/10 | Sesgo coding-safe ×0.5 |
| Agéntica | 3/3 | Sesgo coding-safe ×0.5 |
| Decodificación | 26,8 tok/s | Medido en servidor con thinking |
| Decodificación DSpark | 17–30 tok/s | Sesgo coding-safe; con verificación por confianza: prosa 9,5 → 17,3, código 18,8 → 25,5, Python 26,6 → 29,1 tok/s |
| Prefill | ~250 tok/s | Modo exacto |
| Error de salida vs Q2_0 uniforme | −17% | Proxy de calibración |

No se han publicado resultados de MMLU, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM: el autor indica que funciona con una RTX 4090 de 24 GB; la caché KV en 4 bits añade 1,1 GiB a 512K. La VRAM cache aloja los ~1.300–1.600 expertos más calientes.
- RAM: 90 GB, de los cuales 60 GiB forman la arena fijada con ~6.700 expertos accesibles por DMA directo a la GPU; el resto de expertos (~8.700) viven en NVMe con lecturas O_DIRECT y prefetch de una capa.
- Almacenamiento: repositorio de 177 GB en NVMe; el rendimiento depende críticamente del disco.
- GPU recomendadas: RTX 4090 (24 GB) es la referencia medida. No se han publicado mediciones para A100, H100 ni otras GPU; el diseño está orientado a consumer GPU.
- Despliegue: exclusivamente con Xolotl (antes Strata-DSV4.1), construido con `build-xolotl`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni LM Studio según la propia model card.
- Latencia y throughput: prefill ~250 tok/s; decodificación 17–30 tok/s (26,8 tok/s en la última medición). Un turno de +180 tokens en contexto de 6K pasa de 8,5 a 7,6 s con la arena adaptativa (−21 a −30% de lecturas NVMe); un turno de +1.000 tokens pasa de 40 a 20 s a 512K tras las optimizaciones de octubre de 2026. El prefill de turnos pequeños se reduce un 12% con logits idénticos bit a bit.
- Reensamblado: 16 partes con verificación SHA256SUMS mediante reassemble.sh, que rechaza el ensamblado si falta alguna parte o está corrupta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Observable |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-GSQ-Uncensored | 552B (MoE, top-6 de 384 por capa) | 512K | Mixta ternario/Q2/Q3 por experto en GGUF modificado para Xolotl | MIT | 4.096 descargas, 23 likes |
| DeepSeek-V4.1-Flash | 552B (MoE) | no disponible | Pesos originales FP4 en expertos | no disponible | Modelo base oficial de deepseek-ai |
| DeepSeek-V4.1-Flash-UNCENSORED-FP8 | 552B (MoE) | no disponible | FP8, checkpoint abliterado | no disponible | Base directa de esta cuantización |
| GLM-5.3-Flash | no disponible | no disponible | servido por Xolotl, no cuantización publicada en esta ficha | no disponible | Mencionado como soportado por el mismo motor |
| Qwen3.8 (familia) | no disponible | no disponible | servido por Xolotl | no disponible | Mencionado como soportado por el motor |

Las alternativas directas de cuantización de bajo bit para hardware de consumo no están documentadas en la información proporcionada; no hay datos de rendimiento comparativos entre estos modelos.

## Limitaciones y advertencias

- Es un lanzamiento de investigación experimental de un solo desarrollador, medido en un único PC; los resultados de HumanEval, tool calls y velocidad son del propio autor y no están verificados por terceros.
- Formato propietario: no funciona con llama.cpp, Ollama, LM Studio ni otras herramientas habituales; requiere el motor Xolotl y el procedimiento de ensamblado de 16 partes.
- La cuantización por expertos no ha aplicado la fase de refinamiento Gumbel-Softmax de GSQ; es solo la etapa GPTQ con asignación "RCO-lite", por lo que el autor indica explícitamente lo que queda pendiente.
- Los pesos de 2,25 bits de media implican pérdida de calidad no medida en benchmarks estándar (no hay MMLU, GSM8K ni otros publicados); las pruebas reportadas son de código, herramientas y agentes.
- El rendimiento depende críticamente del NVMe y de la RAM: 90 GB de RAM y disco NVMe son requisitos reales; en sistemas con menos RAM o discos lentos las tasas de decodificación caerán.
- El sesgo de ruta "coding-safe" ×0.5 reduce la velocidad a cambio de precisión en código; con el sesgo completo, HumanEval baja a 16/21, lo que muestra sensibilidad a la configuración de enrutado.
- El checkpoint base es abliterado ("uncensored"): no se han publicado evaluaciones de sesgos ni de seguridad; el uso comercial o público debe evaluar riesgos legales y de contenido.
- Idiomas soportados no documentados; el contexto de 512K es la arquitectura del modelo base, pero el rendimiento efectivo a esa longitud puede degradarse por el diseño de caché de tres niveles.
- Repositorio de 177 GB: almacenamiento y gestión de partes son una carga operativa significativa.
- La licencia MIT se aplica a esta cuantización, pero no se detalla en la información proporcionada si el modelo base o el checkpoint abliterado tienen restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-GSQ-Uncensored
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Checkpoint abliterado base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-UNCENSORED-FP8
- Repositorio del motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Pipeline de cuantización v41: https://github.com/Indras-Mirror/Xolotl/tree/main/tools/v41
- Repositorio Strata: https://github.com/Niko1221/Strata
- GSQ (Gumbel-Softmax Quantization): https://github.com/IST-DASLab/GSQ
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
