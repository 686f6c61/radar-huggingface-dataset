# AXERA-TECH/Qwen3.5-27B-AX8860-SGLang

## Resumen

AXERA-TECH/Qwen3.5-27B-AX8860-SGLang es un repositorio publicado en Hugging Face por AXERA-TECH que, por su identificador y por la ausencia de documentación sustantiva en la model card, parece corresponder a una adaptación o empaquetado del modelo Qwen3.5 de 27.000 millones de parámetros para su ejecución sobre el acelerador AX8860 mediante el motor de inferencia SGLang. No se trata, por tanto, de un modelo entrenado desde cero por AXERA-TECH, sino de un artefacto de despliegue orientado a hardware específico.

La model card publicada es prácticamente vacía: solo contiene el campo de licencia (BSD-3-Clause) y no incluye descripción, arquitectura, datos de entrenamiento, idiomas ni instrucciones de uso. El repositorio no registra descargas ni "likes" en el momento de la consulta, lo que sugiere una publicación muy reciente o de circulación limitada.

Por todo ello, la información verificable sobre este artefacto es mínima. Los datos que siguen se limitan a lo que puede deducirse del identificador del repositorio y de las convenciones habituales de la familia Qwen; cualquier cifra no confirmada se marca explícitamente como no disponible para no inducir a error.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere un transformer de la familia Qwen3.5; no confirmado en la model card) |
| Parametros totales | 27B (según el identificador del repositorio; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el sufijo SGLang apunta a un artefacto de despliegue, posiblemente con pesos cuantizados para AX8860; no confirmado) |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF ni otro formato en la model card) |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF, DPO u otras). El nombre del repositorio indica que el artefacto está pensado para ejecutarse con SGLang sobre el acelerador AX8860 de AXERA, lo que implica que el contenido del repositorio es probablemente un conjunto de pesos y configuración de despliegue adaptado a ese backend, no una variante reentrenada del modelo base.

Dado que AXERA-TECH es un fabricante de chips de inferencia, la innovación técnica atribuible a este repositorio sería la integración del modelo Qwen3.5-27B con su hardware y con SGLang, no cambios en el modelo en sí. No se dispone de detalles sobre esa integración, sobre el esquema de cuantización empleado ni sobre posibles optimizaciones de kernel.

## Capacidades

No es posible enumerar capacidades específicas a partir de la información proporcionada. Lo único que puede afirmarse es lo siguiente:

- El artefacto corresponde, por nombre, a un modelo de la familia Qwen3.5 de 27B, por lo que cabría esperar capacidades de generación de texto y razonamiento propias de esa familia, pero no hay confirmación documental en el repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documentan capacidades multilingües ni idiomas concretos.
- No se documenta ningún modo especial (thinking mode, decodificación especulativa, etc.).

## Casos de uso

La ausencia de documentación impide proponer casos de uso contrastados. Los siguientes escenarios son hipótesis razonables basadas en el identificador del repositorio y deben validarse antes de cualquier uso en producción:

- Despliegue en hardware AX8860: el propósito declarado por el nombre es ejecutar Qwen3.5-27B con SGLang sobre el acelerador AX8860; sería el caso de uso principal, orientado a entornos con ese hardware y requisitos de eficiencia energética.
- Inferencia en borde o en servidor con aceleradores dedicados: si el artefacto incluye pesos cuantizados para AX8860, podría emplearse en despliegues donde no se dispone de GPU convencionales.
- Servicio de generación de texto a escala: un modelo de 27B suele emplearse para asistentes y generación de contenido, pero no hay datos de rendimiento que lo respalden en este empaquetado.
- Integración en pipelines SGLang: el repositorio podría servir como punto de partida para servir el modelo con la API compatible de SGLang, aunque no se documenta configuración alguna.
- Evaluación comparativa de backends: útil para comparar el rendimiento de AX8860 frente a GPU en la misma carga de trabajo, si se dispone de ambos entornos.
- Prototipado interno: dado el estado vacío de la documentación, solo cabría usarlo en entornos de prueba controlados hasta validar su comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Para un modelo de 27B, una estimación orientativa en FP16 sería de unos 54 GB de pesos, y en cuantización de 8 bits unos 27 GB, pero estas cifras no están confirmadas para este artefacto.
- GPU recomendadas: no disponible. El repositorio apunta a ejecución sobre el acelerador AX8860, no sobre GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; no puede confirmarse.
- Opciones de despliegue: SGLang (según el identificador del repositorio). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de datos de rendimiento ni de especificaciones verificadas de este artefacto, por lo que no es posible establecer una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card está prácticamente vacía: no hay descripción, instrucciones de uso, ni datos de entrenamiento, lo que impide evaluar el modelo con rigor.
- No puede confirmarse que los pesos correspondan realmente a Qwen3.5-27B ni en qué estado (cuantización, fine-tuning) se encuentran.
- Riesgo de alucinación y sesgos: no evaluables sin documentación ni benchmarks.
- Licencia BSD-3-Clause: permite uso comercial y modificación con atribución, pero conviene verificar que esa licencia cubre también los pesos del modelo base Qwen3.5, cuyas condiciones originales podrían ser distintas.
- El artefacto está orientado a hardware AX8860; su portabilidad a otros entornos no está documentada.
- No debe emplearse en producción sin una validación previa exhaustiva del contenido del repositorio y del comportamiento del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-27B-AX8860-SGLang
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
