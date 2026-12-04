# FINAL-Bench/Darwin-35B-ColdWeight

## Resumen

Darwin-35B-ColdWeight es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por FINAL-Bench (con VIDraft como contacto editorial) que combina un núcleo de razonamiento de aproximadamente 34,66B de parámetros totales con unos 3B activos por token, junto con una metodología propietaria denominada ColdWeight para la inyección de conocimiento en tiempo de inferencia. El modelo base es FINAL-Bench/Darwin-36B-Opus, del cual hereda los pesos y la licencia Apache-2.0.

La propuesta central es separar el conocimiento del razonamiento: en lugar de incorporar hechos nuevos mediante fine-tuning o volcar grandes bloques de contexto en el prompt (RAG convencional), ColdWeight recupera un hecho compacto y preciso de un almacén externo editable y lo inyecta durante la inferencia. Según la model card, esto eleva la puntuación Exact-Match en QA de conocimiento en coreano de 20,0 a 56,0 (techo de 94,8) sin reentrenar el modelo, con un consumo de aproximadamente 21 GB en cuantización Q4 y una velocidad de unos 40 tok/s en un único DGX Spark.

El modelo está optimizado para coreano (aunque declara soporte multilingüe con inglés), está pensado para despliegue on-premise en redes cerradas y se posiciona en el ámbito de la "IA soberana" para sectores como finanzas, seguros y administración pública. La fecha de creación del repositorio es diciembre de 2026 y, en el momento de la consulta, no registra descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-MoE text decoder (atención híbrida local/global, modo thinking/CoT) |
| Parametros totales | ~34,66B (≈35B) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | GGUF Q4 (~21 GB recomendado), GGUF Q3 (para máquinas de 16 GB) |
| Idiomas soportados | Coreano (optimizado), inglés, multilingüe |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (recomendado para llama.cpp); no se detalla el formato de los pesos originales en la información disponible |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE) basada en el decoder Qwen3.5-MoE, con atención híbrida local/global y capacidad de razonamiento en cadena (modo thinking). De los ~34,66B de parámetros totales, solo unos 3B se activan por token, lo que reduce el coste computacional de decodificación manteniendo todos los pesos residentes en memoria. El contexto máximo declarado es de 256K tokens.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacada no reside en el entrenamiento sino en el sistema ColdWeight: un pipeline propietario y con patente pendiente que indexa, recupera, selecciona e inyecta hechos de un almacén externo editable en el momento de la inferencia. Según el autor, la inyección de un único hecho correcto y compacto, junto con espacio para razonar, supera a la inclusión de múltiples pasajes ruidosos. El pipeline interno no se incluye en esta release; la model card reporta capacidad, no la receta.

## Capacidades

- Generación de texto y razonamiento en cadena mediante modo thinking (CoT).
- Respuesta a preguntas de conocimiento con inyección de hechos en tiempo de inferencia (sistema ColdWeight).
- Razonamiento multi-hop: según la model card, compone hechos puente (preguntas bridge de 27,0 a 73,0 en HotpotQA en inglés con hechos de apoyo suministrados).
- Capacidad multilingüe con optimización específica para coreano nativo (no traducido).
- Trazabilidad de fuentes: el sistema puede mostrar la fuente del hecho inyectado como medida anti-alucinación.
- Actualización de conocimiento mediante edición de un fichero del almacén externo, sin reentrenamiento.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni de agentes multi-paso.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Asistente de conocimiento empresarial on-premise: desplegado dentro de la red corporativa, el modelo responde consultas sobre documentación interna aprobada usando el almacén ColdWeight, sin que los datos salgan del perímetro de la organización.
- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 256K tokens) y responder con hechos actualizados del almacén, mostrando la fuente para reducir alucinaciones.
- Sector financiero y asegurador: consultas sobre normativa, productos y procedimientos internos donde la privacidad y la auditabilidad son requisitos; la actualización de un hecho se resuelve editando un fichero, sin reentrenar.
- Administración pública y "IA soberana": despliegue en redes cerradas para consultas sobre trámites y legislación, con control total sobre las fuentes de conocimiento.
- Mantenimiento de bases de conocimiento: el equipo responsable puede corregir o añadir hechos instantáneamente y verificar el impacto sin ciclos de fine-tuning.
- Investigación y evaluación de sistemas RAG: útil como banco de pruebas para estudiar la sinergia entre razonamiento (modelo pequeño) y cobertura de recuperación (almacén externo), dado que el autor separa explícitamente resultados closed-book y open-book.
- Despliegue en hardware modesto: con GGUF Q4 (~21 GB) corre en un portátil Apple Silicon de 32 GB de RAM o en un DGX Spark, lo que permite prototipos y despliegues de borde sin GPU de datacenter.

## Benchmarks y rendimiento

Resultados reportados por el autor (Exact-Match sobre el split público de desarrollo; las cifras ColdWeight son resultados de sistema, no del modelo desnudo):

| Tarea | Modelo solo (closed-book) | + ColdWeight (open-book) | Techo (hecho correcto dado) |
|---|---|---|---|
| multiloko coreano (dev, n=250) | 20,0 | 56,0 (+36,0) | 94,8 |
| HotpotQA multi-hop, inglés (hechos de apoyo suministrados) | 33,3 | 74,7 | no disponible |
| HotpotQA preguntas bridge | 27,0 | 73,0 | no disponible |

Según la model card, cuando el hecho correcto está presente el modelo lo utiliza aproximadamente el 95% de las veces, por lo que la brecha restante hasta el techo se atribuye a la cobertura de recuperación y no al razonamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~21 GB en GGUF Q4 (recomendado); una cuantización Q3 permite funcionar en máquinas de 16 GB.
- GPU recomendadas: el autor cita un único DGX Spark (GB10) alcanzando ~40 tok/s; también funciona en portátiles Apple Silicon con 32 GB de RAM.
- Cabe en GPU de consumo: sí, en configuraciones de 24 GB o más (por ejemplo, RTX 4090) con Q4, aunque el autor no lo confirma explícitamente; en 16 GB requiere Q3.
- Opciones de despliegue: llama.cpp con GGUF (recomendado por el autor); la librería declarada es transformers. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: ~40 tok/s en DGX Spark (GB10) con Q4, según el autor; solo ~3B parámetros activos por token, lo que acelera la decodificación manteniendo todos los pesos residentes.

## Comparativa con modelos similares

La model card compara categorías de arquitectura, no productos concretos. No se dispone de datos de modelos comparables de mismo tamaño en la información proporcionada.

| Criterio | LLM grande en la nube | RAG convencional | Fine-tuning | Darwin-35B-ColdWeight |
|---|---|---|---|---|
| Hechos privados, recientes o coreanos | Desconocidos, alucina | Depende de los fragmentos | Congelados en entrenamiento | Suministrados y actuales |
| Actualización de conocimiento | Reentrenar (inviable) | Reindexar | Reentrenar | Editar un fichero |
| On-premise / offline | No (API en la nube) | Parcial | Sí | Sí (portátil / red cerrada) |
| Coste por consulta | Por token | Cómputo | Coste de entrenamiento | Autoalojado, ~gratuito |
| Los datos salen del perímetro | Sí | Variable | No | No |
| Fuente mostrada (anti-alucinación) | No | Sí | No | Sí |
| Huella de cómputo | Muy grande | Depende del modelo | Grande (entrenamiento) | ~3B activos, 21 GB (Q4) |

## Limitaciones y advertencias

- Para conocimiento general abierto, razonamiento amplio y programación sin almacén, los modelos grandes siguen siendo superiores, según reconoce el propio autor.
- La precisión depende de la calidad del almacén de conocimiento que se construya; una recuperación deficiente limita el rendimiento (la brecha hasta el techo de 94,8 se atribuye a cobertura de recuperación).
- El pipeline ColdWeight (indexación, recuperación, selección, inyección) es propietario y con patente pendiente; no se incluye en esta release, por lo que no es reproducible a partir del repositorio.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni recetas de datos; esta opacidad dificulta la evaluación independiente de sesgos.
- Riesgo de alucinación inherente al modelo base cuando no hay hecho inyectado; el sistema mitiga mostrando la fuente, pero no la elimina.
- El repositorio tiene 0,0 GB y 0 descargas en el momento de la consulta: los pesos podrían no estar disponibles públicamente, lo que impide verificar las cifras reportadas.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene verificar las condiciones del modelo base Darwin-36B-Opus.
- Optimizado para coreano; el rendimiento en castellano no está documentado.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-35B-ColdWeight
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Dataset de benchmark multiloko: https://huggingface.co/datasets/facebook/multiloko
- Editor (FINAL-Bench): https://huggingface.co/FINAL-Bench
- Editor (VIDraft): https://huggingface.co/VIDraft
- Contacto: vidraft@mail.vidraft.net
