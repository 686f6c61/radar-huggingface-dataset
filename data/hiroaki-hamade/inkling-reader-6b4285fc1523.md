# hiroaki-hamade/inkling-reader-6b4285fc1523

## Resumen

Inkling looped reader es un paquete de pesos distribuido por el usuario hiroaki-hamade bajo el identificador `inkling-reader-6b4285fc1523`. No se trata de un modelo lingüístico entrenado desde cero, sino de un bundle local que envuelve el modelo Thinking Machines Inkling 2 Mini y lo acompaña de componentes auxiliares (los llamados "lenses") procedentes de otros repositorios. El paquete se presenta como una entrada para el reto Looped Lens Challenge organizado por NDIF, cuyo objetivo es construir lentes de lectura sobre modelos con capas recurrentes o "looped".

La model card es explícita sobre la naturaleza derivada del artefacto: los coeficientes RMS pequeños y las estadísticas de longitud de vocabulario se toman del checkpoint abierto de Inkling 2 Mini (licencia Apache 2.0), y el modelo nativo es el que ejecuta la lectura final. El repositorio ocupa 0,1 GB, lo que es coherente con un conjunto de pesos auxiliares y no con un modelo completo de miles de millones de parámetros.

La relevancia de esta ficha es limitada desde el punto de vista de evaluación de modelos: no hay información sobre arquitectura propia, contexto, idiomas ni benchmarks. Se documenta aquí como artefacto de investigación reproducibilidad de un challenge, no como modelo listo para producción. Todos los datos que no aparecen en la información disponible se marcan como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (bundle de pesos auxiliares sobre Thinking Machines Inkling 2 Mini) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT (el bundle); modelo base Inkling 2 Mini bajo Apache 2.0 |
| Formato de pesos | safetensors (archivos `lens11.safetensors`, `t5c_numbank.safetensors`, `translators-arith-twohop.safetensors`) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura de modelo propia. Según la model card, el modelo nativo que ejecuta la lectura es Thinking Machines Inkling 2 Mini, y este bundle aporta componentes de "lens" (lentes de lectura) sobre él. Los ficheros safetensors referenciados provienen de tres repositorios de terceros (mlyang721, sohv y Tachyeon), todos bajo licencia MIT, con hashes SHA-256 documentados para verificación de integridad.

No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la innovación técnica concreta del bundle más allá de la mención a coeficientes RMS pequeños y estadísticas de longitud de vocabulario derivadas del checkpoint de Inkling 2 Mini. La model card advierte que "el método publicado completo y los componentes de un solo estado usados en esta entrada pueden diferir", por lo que la reproducibilidad exacta no está garantizada.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas o visión propias de este bundle.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- La única capacidad implícita es la de servir como lente de lectura sobre Inkling 2 Mini en el contexto del Looped Lens Challenge de NDIF.
- No se documenta ningún modo especial (thinking, visión, audio).

## Casos de uso

- Reproducción de experimentos del Looped Lens Challenge: el bundle permite cargar los mismos pesos y hashes que la entrada original para verificar resultados de evaluación locales.
- Verificación de integridad de pesos: los hashes SHA-256 documentados permiten comprobar que los safetensors no han sido alterados antes de usarlos en un pipeline de investigación.
- Estudio de lentes de lectura sobre modelos con capas recurrentes: útil para investigadores que analizan cómo se lee información en modelos "looped".
- Comparación de componentes de terceros: al agregar lentes de tres repositorios distintos, sirve para contrastar enfoques de lectura en un mismo entorno.
- Docencia y divulgación: ejemplo práctico de empaquetado reproducible de artefactos de investigación con trazabilidad de licencias y hashes.
- Auditoría de licencias: el bundle documenta la procedencia MIT de cada componente y la Apache 2.0 del modelo base, lo que facilita revisiones de cumplimiento en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling looped reader (este bundle) | No disponible | No disponible | MIT | Hugging Face (hiroaki-hamade) |
| Thinking Machines Inkling 2 Mini | No disponible | No disponible | Apache 2.0 | Hugging Face (thinkingmachines) |
| mlyang721/inkling2-gated-translator-lens | No disponible | No disponible | MIT | Hugging Face |
| sohv/looped-lens-t5c-numbank | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa entre estas entradas.

## Limitaciones y advertencias

- El bundle no es un modelo autónomo: depende de Thinking Machines Inkling 2 Mini para ejecutar la lectura.
- La model card advierte que el método publicado completo puede diferir de los componentes incluidos, lo que limita la reproducibilidad exacta.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas del modelo base en esta entrada.
- La licencia MIT del bundle no exime de cumplir la Apache 2.0 del modelo base ni las licencias MIT de los tres repositorios de lentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No se documenta pipeline, idiomas ni formato de despliegue, por lo que no es apto para producción sin trabajo adicional de integración.
- La fecha de creación (2026-11-28) y la ausencia de benchmarks impiden evaluar su madurez.

## Enlaces

- Repositorio del bundle: https://huggingface.co/hiroaki-hamade/inkling-reader-6b4285fc1523
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge (NDIF): https://github.com/ndif-team/looped-lens-challenge
- Lente mlyang721: https://huggingface.co/mlyang721/inkling2-gated-translator-lens/tree/6002a8803a192b932537f21f6214a379c88889b7
- Lente sohv: https://huggingface.co/sohv/looped-lens-t5c-numbank/tree/c37e265d45fd9a1fc9a97d19324b5bd82c9feda7
- Lente Tachyeon: https://huggingface.co/Tachyeon/looped-lens-translators/tree/4e957f8da3a416b86d9a099ae7b74d0cdb16ec0b
