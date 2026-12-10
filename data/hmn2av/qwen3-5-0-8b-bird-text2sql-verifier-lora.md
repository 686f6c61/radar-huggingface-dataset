# hmn2av/qwen3.5-0.8b-bird-text2sql-verifier-lora

## Resumen

El modelo `hmn2av/qwen3.5-0.8b-bird-text2sql-verifier-lora` es un adaptador LoRA (PEFT) publicado por el usuario hmn2av que actúa como verificador o scorer de consultas SQL candidatas en pipelines de text-to-SQL. No es un modelo generativo independiente: se aplica sobre `Qwen/Qwen3.5-0.8B` una vez fusionado el adaptador generador `hmn2av/qwen3.5-0.8b-bird-text2sql-lora`, formando así un sistema de dos etapas (generación y verificación) sobre una misma base de 0,8 mil millones de parámetros.

La relevancia del artefacto reside en su planteamiento de reranking dentro de text-to-SQL: en lugar de confiar en una única consulta generada, el verificador puntúa varias candidatas y permite seleccionar la más probable. El nombre del repositorio sugiere un entrenamiento orientado al benchmark BIRD, habitual en evaluación de text-to-SQL sobre bases de datos reales, aunque la model card no aporta detalles sobre el dataset ni el procedimiento de entrenamiento.

El repositorio está vacío en el momento de la consulta (0,0 GB, 0 descargas, 0 likes), por lo que no hay pesos publicados ni métricas verificables. La ficha se basa exclusivamente en la información declarada en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-0.8B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se monta sobre el modelo base Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. El adaptador no modifica la arquitectura del modelo base; añade matrices de bajo rango en las capas que el autor haya seleccionado, y su uso previsto es la puntuación de consultas SQL candidatas (verificación), no la generación libre de texto.

Según la model card, el verificador se aplica sobre el modelo base con el adaptador generador `hmn2av/qwen3.5-0.8b-bird-text2sql-lora` ya fusionado mediante `merge_and_unload()`. No se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni detalles sobre la función de pérdida del verificador (por ejemplo, si se entrena como clasificador binario de corrección o como modelo de recompensa). Tampoco se documenta la inicialización LoRA (rank, alpha, dropout) ni las capas objetivo.

## Capacidades

- Puntuación de consultas SQL candidatas en pipelines de text-to-SQL (función principal declarada).
- Integración con un generador text-to-SQL previo sobre el mismo modelo base para formar un sistema de generación más reranking.
- Hereda del modelo base Qwen3.5-0.8B las capacidades de comprensión de lenguaje y esquemas de bases de datos, aunque el adaptador está especializado en verificación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reranking en pipelines text-to-SQL: generar N consultas candidatas con el adaptador generador y usar este verificador para ordenarlas por probabilidad de corrección antes de ejecutarlas contra la base de datos.
- Validación previa a ejecución: puntuar consultas generadas para descartar las de baja confianza y evitar errores costosos en bases de datos de producción.
- Evaluación automática de sistemas text-to-SQL: usar el verificador como señal complementaria a la ejecución exacta en benchmarks tipo BIRD o Spider.
- Enrutado de consultas: en un sistema con varios generadores, emplear el verificador para seleccionar la consulta más fiable entre las producidas por distintos modelos.
- Asistencia a analistas de datos: integrar el par generador-verificador en una herramienta interna que proponga SQL y marque el nivel de confianza antes de mostrarlo al usuario.
- Investigación en verificación de código: servir como punto de partida para estudiar técnicas de reranking aplicadas a lenguajes formales como SQL sobre modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa muy poco espacio (el repositorio figura con 0,0 GB); el coste real lo determina el modelo base Qwen3.5-0.8B.
- VRAM estimada para inferencia del modelo base en fp16: en torno a 1,6 GB de pesos más overhead de activaciones y caché KV; en cuantización de 8 bits o 4 bits, por debajo de 1 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para el modelo base; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, con holgura, incluso en configuraciones de 4-8 GB de VRAM.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card); llama.cpp u Ollama requerirían convertir el adaptador a GGUF, no documentado; vLLM y TGI admiten LoRA, pero no hay configuración publicada para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hmn2av/qwen3.5-0.8b-bird-text2sql-verifier-lora | 0,8B (base) + LoRA | no disponible | Verificador text-to-SQL | Apache 2.0 | Repositorio vacío en la consulta |
| hmn2av/qwen3.5-0.8b-bird-text2sql-lora | 0,8B (base) + LoRA | no disponible | Generador text-to-SQL | no disponible | Adaptador complementario |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | Modelo base generalista | no disponible | Modelo base de referencia |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio aparece vacío (0,0 GB) en el momento de la consulta: no hay pesos descargables, por lo que el adaptador no es utilizable tal cual.
- No hay métricas, dataset ni procedimiento de entrenamiento documentados; la calidad del verificador no es verificable.
- Depende de un adaptador generador concreto (`...-text2sql-lora`) que debe fusionarse antes; el uso con otro generador no está validado.
- El modelo base de 0,8B limita la profundidad de razonamiento sobre esquemas de bases de datos complejos.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños; el verificador puede asignar alta confianza a SQL sintácticamente válido pero semánticamente incorrecto.
- Sesgos: no documentados; se heredan los del modelo base Qwen3.5-0.8B.
- Licencia Apache 2.0 declarada, permisiva para uso comercial, pero conviene verificar la licencia del modelo base y del adaptador generador.
- Sin información sobre idiomas soportados ni sobre el dominio de bases de datos cubierto (el nombre sugiere BIRD, no confirmado).

## Enlaces

- Hugging Face: https://huggingface.co/hmn2av/qwen3.5-0.8b-bird-text2sql-verifier-lora
- Adaptador generador complementario: https://huggingface.co/hmn2av/qwen3.5-0.8b-bird-text2sql-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Benchmark BIRD (referencia del nombre): https://bird-bench.github.io/
