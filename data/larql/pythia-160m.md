# larql/pythia-160m

## Resumen

`larql/pythia-160m` es un contenedor VINDEX3 publicado por larql que empaqueta los pesos F16 sin modificar del checkpoint final de EleutherAI/pythia-160m (Pythia-160M), junto con la estructura del modelo representada como un grafo ejecutable e inspeccionable para el runtime LARQL. No es un modelo nuevo ni un fine-tune: es una recodificación del modelo base de EleutherAI para su uso dentro del ecosistema LARQL, una herramienta orientada a la interpretabilidad y a la intervención sobre activaciones.

El contenedor está pensado para ejecución en CPU, con soporte de generación de texto y de captura e intervenciones mediante LQL (el lenguaje de consulta de LARQL). Requiere una versión de LARQL posterior a v0.6.1, ya que la arquitectura de Pythia no está soportada en las versiones publicadas hasta esa fecha. Al tratarse de un modelo base, completa texto y no dispone de plantilla de chat.

Su relevancia es acotada: no compite en capacidad con modelos generativos actuales, sino que sirve como banco de pruebas reproducible para inspeccionar atención, FFN y representaciones internas de un transformer pequeño y bien documentado, con la ventaja de que los pesos son idénticos a los originales y la licencia Apache 2.0 se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Pythia-160M de EleutherAI); en LARQL, atención y FFN se ejecutan en paralelo sobre el residual entrante de cada capa, con rotación de un cuarto de cada cabeza de atención |
| Parametros totales | 160 millones (según el modelo base Pythia-160M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Pythia-160M usa 2048 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible; el contenedor incluye los pesos originales en F16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 (pesos F16 sin modificar más grafo estructural ejecutable); exportación a GGUF no soportada todavía |

## Arquitectura y entrenamiento

El modelo subyacente es Pythia-160M de EleutherAI, un transformer decoder-only de 160 millones de parámetros entrenado por EleutherAI como parte de la suite Pythia, diseñada para estudios de escalado y trazabilidad del entrenamiento. Esta ficha no dispone de detalles sobre el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO en el entrenamiento original; esos datos corresponden a la model card de EleutherAI/pythia-160m, no incluida aquí.

La aportación específica de este repositorio es la codificación en VINDEX3: los pesos F16 se conservan sin modificar y se añade la estructura del modelo como grafo ejecutable e inspeccionable. LARQL ejecuta el bloque de Pythia tal como está declarado, incluyendo la ejecución en paralelo de atención y FFN sobre el residual de entrada a cada capa y la rotación de un cuarto de cada cabeza de atención. El contenedor se generó a partir del commit `50f5173d932e8e61f858120bcb800b97af589f46` de EleutherAI/pythia-160m, con verificación y digests documentados en `PROVENANCE.md`.

## Capacidades

- Generación de texto autoregresiva como modelo base (completado, sin plantilla de chat).
- Captura e intervención sobre activaciones mediante LQL, orientada a interpretabilidad.
- Inspección de la estructura interna del modelo como grafo ejecutable.
- Ejecución en CPU.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Exportación a GGUF: no soportada todavía.
- Aceleración Metal: no soportada todavía.
- Composición `INSERT` de LQL: no soportada todavía (se rechaza con un motivo explícito).

## Casos de uso

- Interpretabilidad de mecanismos de atención: el grafo ejecutable permite inspeccionar cómo se distribuye la atención por cabeza y capa en un transformer pequeño, con pesos idénticos a los originales de Pythia-160M, lo que facilita reproducir experimentos publicados sobre ese modelo.
- Intervenciones sobre activaciones en investigación: mediante LQL se pueden capturar y modificar representaciones internas para estudiar circuitos, direcciones de rasgos o efectos de editar componentes concretos, sin reentrenar el modelo.
- Docencia y formación en mecánica interna de transformers: al ejecutarse en CPU y con 160 millones de parámetros, permite experimentar con atención y FFN en equipos sin GPU.
- Validación de pipelines de LARQL: sirve como caso de prueba para verificar que el runtime ejecuta correctamente la arquitectura de Pythia (atención y FFN en paralelo, rotación de cabezas) antes de portar modelos mayores.
- Reproducibilidad y auditoría de pesos: los digests de procedencia permiten comprobar que el contenedor contiene exactamente los pesos del checkpoint final de Pythia-160M, útil en entornos donde se exige trazabilidad del artefacto.
- Generación de texto de completado en prototipos: con `larql run` se pueden obtener continuaciones de texto para pruebas de integración del propio runtime, aunque la calidad del modelo base es limitada.
- Comparación de implementaciones: al ser un modelo pequeño y bien especificado, permite contrastar el comportamiento numérico de LARQL frente a otras implementaciones de Pythia-160M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Este repositorio no incluye evaluaciones propias y no se dispone de métricas del modelo base en la documentación proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo soportado, que es ejecución en CPU. Como referencia, 160 millones de parámetros en F16 ocupan aproximadamente 0,3 GB de memoria (tamaño del repositorio: 0,3 GB).
- GPU recomendadas: no disponible; la aceleración Metal no está soportada todavía y no se documenta soporte de CUDA.
- GPU de consumo: no se documenta soporte de GPU; el contenedor está pensado para CPU, por lo que cabe en cualquier equipo con memoria suficiente para unos 0,3 GB de pesos más el overhead del runtime.
- Opciones de despliegue: LARQL (versión posterior a v0.6.1), mediante `larql pull larql/pythia-160m` y `larql run larql/pythia-160m "..."`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la exportación a GGUF no está soportada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| larql/pythia-160m | 160 M | no disponible | Contenedor VINDEX3 para LARQL con pesos de Pythia-160M e intervención LQL | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| EleutherAI/pythia-160m | 160 M | no disponible en esta ficha | Modelo base original de EleutherAI | Apache 2.0 | Hugging Face |
| Otros contenedores LARQL de modelos pequeños | no disponible | no disponible | Mismo formato VINDEX3 | según modelo base | no disponible |

La comparación relevante es con EleutherAI/pythia-160m: comparten pesos exactos y licencia, pero el contenedor de larql añade el grafo estructural y las capacidades de captura e intervención de LARQL, a cambio de requerir un runtime específico y no ofrecer todavía exportación a GGUF ni aceleración Metal. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- Es un modelo base de 160 millones de parámetros: la calidad de generación es baja para tareas complejas y no tiene plantilla de chat ni ajuste por instrucciones.
- Requiere una versión de LARQL posterior a v0.6.1; las versiones publicadas hasta esa fecha no pueden ejecutar el contenedor.
- No soporta Metal, exportación a GGUF ni la composición `INSERT` de LQL; estas operaciones se rechazan con un motivo explícito.
- Solo se documenta ejecución en CPU, lo que limita el throughput en comparación con implementaciones aceleradas por GPU.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar los pesos de Pythia-160M, arrastra los sesgos del dataset de entrenamiento original, no documentado aquí.
- Riesgo de alucinación: alto en términos relativos por el tamaño del modelo; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; los pesos proceden de EleutherAI y se redistribuyen sin modificar.
- El repositorio tiene 0 descargas y 0 likes, y la librería `larql` es específica del ecosistema; la adopción y el mantenimiento del runtime son un riesgo a considerar en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/pythia-160m
- Modelo base: https://huggingface.co/EleutherAI/pythia-160m
- Proyecto VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Procedencia y digests: https://huggingface.co/larql/pythia-160m/blob/main/PROVENANCE.md
