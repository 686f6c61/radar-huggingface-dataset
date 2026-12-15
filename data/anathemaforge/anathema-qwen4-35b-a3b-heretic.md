# anathemaforge/Anathema-Qwen4-35B-A3B-Heretic

## Resumen

Anathema-Qwen4-35B-A3B-Heretic es una cuantización experimental de precisión mixta selectiva del modelo Qwen4-35B-A3B-Uncensored-Heretic-v3, desarrollada por el usuario anathemaforge para el motor de inferencia Basalt. Se trata de un modelo MoE (Mixture of Experts) de 35.000 millones de parámetros totales con 3.000 millones activos, convertido directamente desde el checkpoint BF16 original en lugar de recuantizar un GGUF, y empaquetado en 33,78 GiB (36.271.703.352 bytes) con el objetivo de maximizar el rendimiento en hardware de consumo.

El proyecto investiga la asignación selectiva de precisión en lugar de aumentar ciegamente la profundidad de bits: usa NVFP4 para 35 de las 40 capas de expertos enrutados, MXFP8 para las capas 30 a 34, pesos densos y cabeza de salida en INT8 optimizado, hiperconexiones en FP8 y caché KV en INT8. La versión 1 se cualificó principalmente en un portátil con RTX 4060 Laptop (8 GB de VRAM dedicada, arquitectura Ada Lovelace SM89) y 64 GB de RAM, con una capacidad de contexto configurada de 131.072 tokens.

Es relevante porque demuestra hasta dónde se puede llevar un MoE de 35B en un portátil de consumo mediante precisión heterogénea, uso escalonado de VRAM, RAM del sistema y NVMe, y decodificación especulativa nativa MTP con un drafter DFlash2 embebido. El autor es un aficionado independiente, no un investigador profesional, y el modelo se distribuye sin garantía ni soporte comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); detalles internos no disponibles |
| Parametros totales | 35.000 millones (según nombre del modelo) |
| Parametros activos | 3.000 millones (según nombre del modelo) |
| Longitud de contexto | 131.072 tokens (capacidad configurada en el perfil de referencia) |
| Tipos de cuantizacion | Precisión mixta selectiva: NVFP4 (35 de 40 capas de expertos), MXFP8 (capas 30-34), INT8 en pesos densos y cabeza de salida, FP8 en hiperconexiones, caché KV en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (empaquetado propio para el motor Basalt; tamaño del repo 36,3 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B-Uncensored-Heretic-v3 de OS-Software, un MoE con 35B de parámetros totales y 3B activos. Anathema no es un reentrenamiento: es una conversión y cuantización del checkpoint BF16 original, realizada directamente en lugar de recuantizar un GGUF. La asignación de precisión es heterogénea y selectiva: NVFP4 para 35 de las 40 capas de expertos enrutados, MXFP8 para las capas 30 a 34 (indexadas desde cero), INT8 para pesos densos y cabeza de salida, y FP8 para las hiperconexiones.

La investigación evaluó configuraciones de Q4 a Q8, precisiones fraccionarias, ocho asignaciones contiguas de capas selectivas y refinamientos puntuales, optimizando la precisión práctica por unidad de latencia en lugar de la profundidad de bits máxima. El candidato ganador, A7, se seleccionó con una métrica compuesta normalizada respecto a la línea base, ponderada al 60 % por precisión medida en tareas y al 40 % por rendimiento de generación de prosa a 128K. El modelo incorpora decodificación especulativa MTP nativa con assets de drafter DFlash2 embebidos, y conserva los componentes de visión, aunque la visión está deshabilitada en el perfil de referencia y no cualificada. La etiqueta Q4.5 denota la asignación selectiva nominal, no los bits por peso medidos del modelo completo.

## Capacidades

- Generación de texto en contexto largo, con capacidad configurada de hasta 131.072 tokens.
- Razonamiento: 31/40 aciertos en la categoría de razonamiento de la evaluación sintética propia del autor.
- Comprensión de código: 40/40 en la evaluación del autor (no implica corrección de código ejecutable).
- Decisiones de uso de herramientas (tool decisions): 30/30 en la evaluación del autor.
- Conversación multi-turno: 15/15 en la evaluación del autor.
- Recuperación en contexto largo: 29/30 en la evaluación del autor.
- Decodificación especulativa MTP nativa con drafter DFlash2 embebido.
- Componentes de visión presentes pero deshabilitados en el perfil de referencia y no cualificados.
- Idiomas soportados: no disponible.

## Casos de uso

- Generación de prosa larga en local: con 131.072 tokens de contexto configurado y 79,21 t/s de generación a 128K en el equipo de referencia, es adecuado para redactar documentos extensos o mantener conversaciones muy largas en un portátil con 8 GB de VRAM.
- Asistente de programación en local: la evaluación de comprensión de código (40/40) y las decisiones de herramientas (30/30) sugieren que puede integrarse en flujos de autocompletado y explicación de código, siempre verificando la corrección ejecutable de forma independiente.
- Recuperación sobre documentos extensos: la puntuación de 29/30 en recuperación en contexto largo lo hace utilizable para preguntas y respuestas sobre corpus grandes cargados en contexto, sin necesidad de infraestructura en la nube.
- Experimentación con cuantización y motores de inferencia: sirve como caso de estudio reproducible de asignación selectiva de precisión, conversión nativa desde BF16 y uso escalonado de VRAM, RAM y NVMe para investigadores que trabajen en optimización de inferencia local.
- Evaluación de agentes con uso de herramientas: las decisiones de herramientas (30/30) permiten probar pipelines de agentes multi-paso en hardware de consumo, con la advertencia de que la evaluación es sintética y propia del autor.
- Docencia y formación en IA local: permite demostrar en un aula o laboratorio con portátiles RTX 40-series cómo se ejecuta un MoE de 35B con precisión mixta y decodificación especulativa, sin aceleradores empresariales.
- Investigación sobre alineación y seguridad: al derivar de un modelo con alineación de seguridad sustancialmente reducida, puede usarse en entornos controlados para estudiar comportamiento de modelos sin filtros, con las precauciones indicadas en limitaciones.

## Benchmarks y rendimiento

Los datos proceden de evaluaciones sintéticas propias del autor, no de benchmarks estándar de la industria. La comparación es a nivel de sistema (checkpoint y runtime distintos en la línea base STRATA), no una comparación aislada de cuantización o motor.

| Configuración | Precisión (155 tareas) | Generación de prosa 128K |
|---|---:|---:|
| Línea base original STRATA | 83,23 % | 58,87 t/s |
| Basalt nativo Q4 | 88,39 % | 80,85 t/s |
| Selectiva A6 | 92,90 % | 71,83 t/s |
| Q5.4 | 91,61 % | 67,76 t/s |
| Anathema v1 | 93,55 % | 79,21 t/s |

| Capacidad de contexto | Prefill de prosa | Generación de prosa |
|---|---:|---:|
| 64K | 3.231,84 t/s | 83,30 t/s |
| 128K | 3.121,19 t/s | 79,21 t/s |

| Categoría | Aciertos |
|---|---:|
| Razonamiento | 31/40 |
| Comprensión de código | 40/40 |
| Decisiones de herramientas | 30/30 |
| Conversación | 15/15 |
| Recuperación en contexto largo | 29/30 |
| Combinado | 145/155 |

Evaluación independiente en conjunto reservado: 53/55. Frente a la configuración STRATA original, el autor reporta un 34,55 % más de rendimiento de generación de prosa a 128K, un 69,66 % más de prefill medido, 10,32 puntos porcentuales más de precisión, un 61,54 % menos de respuestas incorrectas y un 21,27 % menos de tiempo total de evaluación. Anathema retiene aproximadamente el 98 % del rendimiento de prosa de Q4 nativo con mayor precisión medida. Las cifras de contexto indican capacidad configurada y el rendimiento es específico del equipo de prueba, no garantizado.

## Requisitos de hardware

- VRAM estimada: el empaquetado ocupa 33,78 GiB, por lo que no cabe íntegramente en 8 GB de VRAM; el perfil de referencia usa VRAM dedicada, RAM del sistema y NVMe de forma escalonada.
- Equipo de referencia cualificado: Dell G16 7630 con Intel Core i9-13900HX, RTX 4060 Laptop (Ada Lovelace SM89, 8 GB), 64 GB de RAM, NVMe SSD, CachyOS Linux, runtime Basalt-Ada v0.7.2 y CUDA 13.5.
- GPU recomendadas: RTX 4060 Laptop es la plataforma principal cualificada; se incluyen instrucciones separadas para ARM64/Blackwell SM121 orientadas a DGX Spark, aunque el paquete exacto no se ha cualificado en Spark. No se han publicado requisitos para A100, H100 u otras GPUs.
- Cabe en GPU de consumo: sí, en el sentido de que el perfil de referencia funciona en una RTX 4060 Laptop de 8 GB apoyándose en RAM del sistema y NVMe, no cargando todo el modelo en VRAM.
- Opciones de despliegue: motor Basalt (Basalt-Ada v0.7.2) es el runtime objetivo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de prosa de 3.231,84 t/s a 64K y 3.121,19 t/s a 128K; generación de 83,30 t/s a 64K y 79,21 t/s a 128K, medidos en el equipo de referencia con cargas específicas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anathema-Qwen4-35B-A3B-Heretic | 35B totales / 3B activos (MoE) | 131.072 tokens configurados | 93,55 % en evaluación sintética propia; 79,21 t/s a 128K | Apache 2.0 | Hugging Face (repo de 36,3 GB) |
| Qwen4-35B-A3B-Uncensored-Heretic-v3 (base) | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible | Hugging Face |
| Configuración STRATA (línea base del autor) | mismo modelo base, checkpoint y runtime distintos | no disponible | 83,23 %; 58,87 t/s a 128K | no disponible | no disponible |
| Basalt nativo Q4 | mismo modelo base | no disponible | 88,39 %; 80,85 t/s a 128K | no disponible | no disponible |

No se dispone de comparación con modelos de otras familias de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Investigación experimental sin garantía ni soporte comercial; el autor se declara aficionado independiente.
- El modelo base Heretic tiene la alineación de seguridad sustancialmente reducida; las salidas pueden ser inexactas, sesgadas, dañinas o inapropiadas y deben verificarse de forma independiente.
- El autor recomienda evitar despliegues públicos o de cara al usuario final.
- Los benchmarks son evaluaciones sintéticas personalizadas, no estándares de la industria; la puntuación combinada incluye tareas de la fase de ajuste.
- La comprensión de código no establece corrección de código ejecutable.
- La comparación con STRATA es a nivel de sistema (checkpoint y runtime distintos), no aislada de cuantización o motor.
- Las cifras de contexto indican capacidad configurada; el rendimiento es específico del equipo de prueba y no está garantizado.
- Los componentes de visión están presentes pero deshabilitados en el perfil de referencia y no cualificados.
- No se han publicado idiomas soportados ni detalles de arquitectura interna más allá de ser MoE.
- La etiqueta Q4.5 es una asignación selectiva nominal, no bits por peso medidos del modelo completo.
- El paquete no se ha cualificado en DGX Spark; las instrucciones para ARM64/Blackwell SM121 son separadas.
- Configuraciones de memoria, versiones de CUDA, builds del runtime, límites de potencia de GPU y cargas de trabajo pueden producir resultados sustancialmente distintos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben revisarse las licencias upstream incluidas en el repositorio (carpeta LICENSES/).

## Enlaces

- Hugging Face: https://huggingface.co/anathemaforge/Anathema-Qwen4-35B-A3B-Heretic
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Guía de instalación Linux / RTX 40-series: SETUP.md (en el repositorio)
- Guía DGX Spark: DGX-SPARK-SETUP.md (en el repositorio)
- Informe de investigación: BASALT-RESEARCH-REPORT.md (en el repositorio)
- Procedencia del modelo: MODEL-CARD.md (en el repositorio)
- Comprobaciones de integridad: SHA256SUMS (en el repositorio)
- Licencias upstream: LICENSES/ (en el repositorio)
