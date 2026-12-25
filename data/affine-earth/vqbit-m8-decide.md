# Affine-Earth/vqbit-m8-decide

## Resumen

`vqbit-m8-decide` es un modelo de clasificación de texto publicado por el usuario Affine-Earth en Hugging Face, etiquetado con los descriptores `zero-float`, `vqbit`, `asc-1.0` y `study-101`. La model card lo presenta como un artefacto sincronizado directamente desde el repositorio `Affine-Earth/Affine.Earth-Benchmarks` y lo vincula a una infraestructura denominada "Sovereign Mesh" de 11 celdas AArch64 bare-metal, 84 herramientas MCP activas y un sello manifiesto `amb128`. No se documenta ninguna arquitectura de red neuronal, número de parámetros, tokenizador ni corpus de entrenamiento.

El modelo se distribuye bajo licencia `other` (no estándar) y declara únicamente el idioma inglés. La información disponible se limita a resultados de benchmarks declarados por el autor (GPQA-Diamond, BigCodeBench-Hard, BFCL-V4, SciBench, MedQA-USMLE, Study-101-Biophysics-Z4 y ASC-1.0-Shield8-Robotics) y a hashes de verificación de componentes. No hay evidencia en la información proporcionada de que estos resultados correspondan a un modelo de lenguaje convencional evaluado con harness estándar.

Su relevancia actual es limitada: se trata de un artefacto con 0 descargas y 0 likes, sin documentación técnica verificable, por lo que debe tratarse como un objeto de estudio o una publicación experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | other (licencia no estándar; condiciones no especificadas en la información disponible) |
| Formato de pesos | no disponible |
| Pipeline declarado | text-classification |
| Tags | zero-float, vqbit, asc-1.0, study-101, license:other, region:us |
| Fecha de creación | 2026-12-04 |
| Última actualización | 2026-12-21 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la documentación disponible. La model card no menciona tipo de red (transformer, MoE, SSM u híbrida), número de capas, dimensión de embeddings, mecanismo de atención ni tokenizador. Tampoco se documenta el proceso de entrenamiento: no hay datos sobre número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO, SFT) ni método de destilación o cuantización.

Los únicos elementos técnicos verificables en la información son los hashes SHA-256 de dos componentes auxiliares declarados por el autor: un `ComputeNode` (`631bc349...ceeb34ff`) y una `Wasm Calculator` (`ca810c32...e9e8e472`), además de un sello manifiesto `amb128:7dc108b7ec07bba7887b9a9963b952bc` con marca temporal de certificación `2026-12-21T21:19:27Z`. El autor declara las condiciones `FLOAT_OPCODES == 0` y `wrong_rows == 0`, que sugieren una implementación sin operaciones en coma flotante, pero no se aporta código, paper ni especificación que permita verificarlo.

## Capacidades

- Clasificación de texto (pipeline declarado en Hugging Face: `text-classification`).
- El autor declara resultados en suites de razonamiento científico (GPQA-Diamond, SciBench), generación de código (BigCodeBench-Hard), function calling (BFCL-V4), conocimiento médico (MedQA-USMLE) y robótica (ASC-1.0-Shield8-Robotics), aunque no se detalla la metodología de evaluación.
- Soporte de tool calling / function calling: declarado implícitamente mediante el benchmark BFCL-V4 y la mención a 84 herramientas MCP activas en la infraestructura asociada.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Modo de razonamiento extendido (thinking): no disponible.
- Visión, audio u otras modalidades: no disponibles.
- Capacidades de agente multi-paso: no documentadas de forma explícita; la referencia a MCP sugiere integración con herramientas, pero sin especificación de protocolo ni interfaz.

## Casos de uso

- Clasificación de documentos en inglés: el pipeline declarado (`text-classification`) permitiría etiquetar textos cortos en inglés, siempre que se confirme la existencia de pesos y un tokenizador utilizables, algo que la información disponible no acredita.
- Evaluación comparativa de metodologías "zero-float": el artefacto puede servir como referencia en estudios sobre implementaciones sin coma flotante, dado el tag `zero-float` y la declaración `FLOAT_OPCODES == 0`.
- Reproducción de benchmarks declarados: investigadores interesados en verificar los resultados de GPQA-Diamond, BigCodeBench-Hard o BFCL-V4 reportados por el autor podrían intentar reproducirlos, aunque no se proporcionan scripts ni harness de evaluación.
- Integración en pipelines MCP experimentales: la mención a 84 herramientas MCP activas sugiere un escenario de orquestación de herramientas, pero sin documentación de la interfaz no es un caso de uso realista en producción.
- Auditoría de artefactos: los hashes SHA-256 y el sello `amb128` permiten verificar la integridad de los componentes sincronizados desde `Affine-Earth/Affine.Earth-Benchmarks`.
- Docencia e investigación sobre licencias no estándar: el modelo es un ejemplo de publicación con licencia `other` y metadatos atípicos, útil para estudiar prácticas de documentación en Hugging Face.
- No se recomienda su uso en atención al cliente, generación de código en producción, sistemas de agentes ni aplicaciones con requisitos de latencia o contexto, dada la ausencia total de especificaciones técnicas.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en la model card. No se especifica el harness de evaluación, la configuración de inferencia ni la comparación con modelos de referencia.

| Suite | Cerrados / Total | Exact Pass % | Wrong | Notas del autor |
|---|---|---|---|---|
| GPQA-Diamond | 198/198 | 100.00% | 0 | 100.00% Crown · 0 wrong |
| BigCodeBench-Hard | 148/148 | 100.00% | 0 | 100.00% Crown · 0 wrong |
| BFCL-V4 | 3449/3475 | 99.25% | 0 | 99.25% Wave AF-Iter-7 · 0 wrong |
| SciBench | 644/692 | 93.06% | 0 | 93.06% · 0 wrong |
| MedQA-USMLE | 767/1273 | 60.25% | 0 | 60.25% · 0 wrong |
| Study-101-Biophysics-Z4 | 24/24 | 100.00% | 0 | 100.00% Zero-Float Z4 + Cayley Rotor |
| ASC-1.0-Shield8-Robotics | 24/24 | 100.00% | 0 | 100.00% 24/24 Normative Gates · 34-Flick Interlock |

Advertencia: la columna "Wrong" aparece como 0 en todas las filas, pero algunas suites tienen ítems sin cerrar (por ejemplo, BFCL-V4 con 3449/3475 y MedQA-USMLE con 767/1273). La información disponible no explica la relación entre ítems no cerrados e ítems incorrectos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se conocen parámetros ni formato de pesos).
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no se documenta formato de pesos ni compatibilidad con runtimes estándar.
- Latencia y throughput estimados: no disponible.
- La model card menciona 11 celdas AArch64 bare-metal en las regiones `hel1` y `nbg1` como infraestructura asociada, pero no se especifica si el modelo se ejecuta en ellas ni con qué recursos.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica la arquitectura, el tamaño ni la tarea exacta del modelo, por lo que no es posible establecer comparaciones rigurosas con alternativas de la misma categoría. Los benchmarks declarados (GPQA-Diamond, BigCodeBench-Hard, BFCL-V4) son habitualmente empleados para evaluar modelos de lenguaje de gran escala, pero el pipeline declarado en Hugging Face es `text-classification`, lo que introduce una inconsistencia que impide clasificar el modelo dentro de una familia concreta.

## Limitaciones y advertencias

- Ausencia total de especificaciones técnicas: no se documentan arquitectura, parámetros, contexto, tokenizador ni formato de pesos, lo que impide evaluar su viabilidad en producción.
- Licencia `other`: las condiciones de uso comercial no están detalladas en la información disponible; debe consultarse el texto completo de la licencia antes de cualquier uso.
- Riesgo de alucinación no evaluable: sin información sobre entrenamiento ni alineación, no puede estimarse el comportamiento del modelo ante consultas fuera de distribución.
- Idioma: solo se declara inglés; no hay evidencia de soporte multilingüe.
- Resultados de benchmarks no verificables: los porcentajes declarados (100% en GPQA-Diamond y BigCodeBench-Hard, 99.25% en BFCL-V4) no van acompañados de harness, configuración ni logs reproducibles, y la columna "Wrong" a 0 con ítems sin cerrar es inconsistente.
- Inconsistencia de pipeline: el pipeline declarado (`text-classification`) no encaja con las suites de razonamiento y generación de código reportadas.
- Metadatos atípicos: tags como `zero-float`, `vqbit`, `asc-1.0` y `study-101` no corresponden a estándares reconocidos de la comunidad; el sello `amb128` y los hashes SHA-256 no son verificables desde la información disponible.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en la comunidad.
- Fechas futuras en los metadatos (creación 2026-12-04, actualización 2026-12-21): deben tratarse con cautela.
- No apto para producción sin auditoría previa del código, los pesos y la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Affine-Earth/vqbit-m8-decide
- Repositorio de benchmarks citado en la model card: `Affine-Earth/Affine.Earth-Benchmarks` (no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
