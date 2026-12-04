# nassimjp/Bassarki-X2.6-4B-GGUF

## Resumen

Bassarki-X2.6-4B-GGUF es la exportación en formato GGUF del modelo Bassarki-X2.6-4B, un ajuste fino en pastún (ps) del modelo base Spark-X2.6-4B. Lo desarrolla el usuario nassimjp y está pensado para ejecutarse directamente con llama.cpp sin necesidad del parche de tipo `Byte` de 4 bits que requiere la versión en PyTorch. Con 4.112.079.360 parámetros (aproximadamente 4,1 mil millones), se posiciona como un modelo compacto orientado a generación de texto conversacional, con soporte declarado para pastún e inglés.

El modelo base Spark-X2.6-4B pertenece a la familia Spark-X2.6, y la model card menciona tanto un uso de LLM de solo texto (`llama-cli`) como un uso multimodal (`llama-mtmd-cli`), lo que sugiere que la arquitectura subyacente podría incluir capacidades de visión, aunque la información disponible no lo confirma de forma explícita para esta variante. La licencia Apache 2.0 facilita su uso comercial y su integración en productos.

La relevancia de esta ficha radica en que se trata de un modelo muy reciente (publicado en diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, lo que implica que no hay validación comunitaria ni benchmarks publicados. Es, por tanto, un modelo a evaluar con cautela y a verificar empíricamente antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Spark-X2.6-4B; la model card no detalla la arquitectura interna) |
| Parametros totales | 4.112.079.360 (~4,1 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (único archivo publicado: `Spark-X2.6-4B.F16.gguf`) |
| Idiomas soportados | Pastún (ps) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (exportado con Unsloth); el repo base usa safetensors/PyTorch |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Spark-X2.6-4B en la documentación proporcionada. Se sabe que es un transformer de aproximadamente 4,1 mil millones de parámetros y que el ajuste fino se realizó sobre el modelo base para especializarlo en pastún, manteniendo el inglés como idioma secundario. La model card menciona que la versión PyTorch requiere un parche de tipo `Byte` de 4 bits (`modeling_spark.py`), lo que indica una implementación de modelado personalizada en el repo original.

El proceso de conversión a GGUF se realizó con Unsloth, y la model card destaca que la versión GGUF no necesita ese parche porque se ejecuta a través de llama.cpp. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en pastún e inglés.
- Uso como LLM de solo texto mediante `llama-cli`.
- Posible soporte multimodal mediante `llama-mtmd-cli` (la model card incluye un ejemplo de uso multimodal, aunque no se detalla qué modalidades cubre).
- Compatible con el flag `--jinja` para plantillas de chat en llama.cpp.
- Ejecución directa en llama.cpp sin necesidad de parches de cuantización.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades de código, matemáticas avanzadas ni modo de razonamiento (thinking mode).

## Casos de uso

- Generación de texto en pastún para aplicaciones de contenido local: el modelo puede redactar textos, resúmenes y respuestas en pastún, lo que lo hace útil para medios, ONG y administraciones que operan en regiones pastunohablantes.
- Asistente conversacional bilingüe pastún-inglés: integrado en un chatbot mediante llama.cpp, puede gestionar diálogos multi-turno en ambos idiomas, aunque la longitud de contexto no está documentada y debe verificarse empíricamente.
- Traducción asistida pastún-inglés: aunque no se declara como modelo de traducción, su ajuste fino en pastún y su base en inglés permiten usarlo como apoyo en tareas de traducción con revisión humana.
- Prototipado rápido en local: al ser un GGUF de ~4 B parámetros y F16, puede desplegarse en estaciones de trabajo sin infraestructura GPU dedicada, lo que facilita pruebas de concepto.
- Educación y divulgación en pastún: generación de material didáctico, preguntas de práctica y explicaciones en pastún para plataformas educativas.
- Investigación sobre modelos de bajo recurso: sirve como caso de estudio para evaluar el rendimiento de ajustes finos en pastún sobre modelos base pequeños y su comportamiento tras la cuantización a GGUF.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite integrarlo en productos comerciales sin las restricciones de licencias copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 8,2 GB solo para los pesos (4,1 B parámetros × 2 bytes), más overhead de contexto y KV cache; se recomienda al menos 10-12 GB de VRAM para un contexto moderado.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para despliegues con contexto largo; GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080) pueden ejecutar el modelo en F16 con contexto limitado.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más de VRAM en F16; en GPUs con menos VRAM sería necesario convertir a cuantizaciones menores (Q4, Q5, Q8), que no están publicadas en este repo.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bassarki-X2.6-4B-GGUF | ~4,1 B | No disponible | Apache 2.0 | GGUF (solo F16) | Ajuste fino en pastún; sin benchmarks |
| Qwen2.5-3B | ~3 B | 32 K (típico) | Apache 2.0 | Safetensors, GGUF | Multilingüe, benchmarks publicados |
| Llama 3.2 3B | ~3 B | 128 K | Llama 3.2 Community License | Safetensors, GGUF | Multilingüe, benchmarks publicados |
| Gemma 2 2B | ~2 B | 8 K | Gemma Terms of Use | Safetensors, GGUF | Multilingüe, benchmarks publicados |

La comparación es orientativa: los modelos alternativos tienen benchmarks públicos y comunidades amplias, mientras que Bassarki-X2.6-4B-GGUF carece de validación externa. La ventaja diferencial del modelo es su especialización en pastún, un idioma de bajos recursos poco cubierto por los modelos generalistas.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia objetiva de su calidad en tareas estándar ni en pastún.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria ni informes de uso.
- Sesgos desconocidos: al ser un ajuste fino sobre un modelo base del que no se documenta la composición del dataset, no se pueden evaluar sesgos de género, etnia o religión.
- Riesgo de alucinación: inherente a los modelos de ~4 B parámetros; sin datos de evaluación, el riesgo es difícil de cuantificar.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el soporte se limita a pastún e inglés, sin garantías en otros idiomas.
- Solo se publica la cuantización F16: no hay archivos Q4/Q5/Q8, lo que limita el despliegue en hardware con poca VRAM.
- La model card menciona un uso multimodal con `llama-mtmd-cli`, pero no se detalla qué modalidades cubre ni si están validadas para esta variante en pastún.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar las obligaciones de atribución y las licencias del modelo base Spark-X2.6-4B.
- Fecha de creación futura (2026-12-03): conviene confirmar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nassimjp/Bassarki-X2.6-4B-GGUF
- Modelo base (PyTorch): https://huggingface.co/nassimjp/Bassarki-X2.6-4B
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
