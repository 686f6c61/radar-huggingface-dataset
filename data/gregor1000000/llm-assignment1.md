# gregor1000000/llm-assignment1

## Resumen

`gregor1000000/llm-assignment1` es un repositorio de Hugging Face publicado por el usuario `gregor1000000` que contiene lo que su model card describe como una entrega de un trabajo de curso ("Course model submission"). No se trata de un modelo de lenguaje de propósito general distribuido por un laboratorio, sino de un paquete de artefactos de entrenamiento que incluye dos modelos personalizados implementados en PyTorch: una variante "baseline" y una variante "variant", cada una con su propio código fuente Python y sus pesos entrenados (`baseline/best.pt` y `variant/best.pt`).

El repositorio tiene un tamaño de 0,2 GB y no declara pipeline, licencia ni idiomas soportados. La model card únicamente documenta cómo ejecutar scripts de generación y evaluación mediante `source/tools.py`, e indica que es necesario el entorno del curso (PyTorch y dependencias del tokenizador, registradas en `environment.txt`). No se proporciona información sobre arquitectura, número de parámetros, vocabulario, datos de entrenamiento ni resultados de evaluación.

Por tanto, este artefacto es relevante únicamente como material didáctico o de reproducción de un ejercicio académico. Para cualquier evaluador externo, la información disponible es insuficiente para caracterizar el modelo técnicamente, y su uso en producción no está justificado ni documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo personalizado en PyTorch; no se especifica transformer, MoE ni SSM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen como checkpoints `.pt` de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints de PyTorch (`.pt`) para `baseline/best.pt` y `variant/best.pt` |

## Arquitectura y entrenamiento

La model card indica que se trata de "custom PyTorch models" con código fuente Python separado para la variante baseline y para la variante variant. No se especifica el tipo de arquitectura (transformer, MoE, SSM o híbrida), ni el número de capas, dimensión oculta, cabezas de atención o vocabulario. Tampoco se documenta el tokenizador utilizado más allá de mencionar que existen "tokenizer dependencies" dentro del entorno del curso.

Respecto al entrenamiento, solo se indica que `environment.txt` registra los paquetes usados durante el entrenamiento y que el texto de evaluación se suministra por separado ("Evaluation text is supplied separately"). No hay información sobre volumen de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto condicionada por un prompt, mediante el comando `generate` de `source/tools.py`, con control del número de tokens a generar (`--tokens`).
- Evaluación sobre un texto externo proporcionado por el usuario mediante el comando `evaluate` y el argumento `--text`.
- Ejecución en CPU (`--device cpu`) según los ejemplos de la model card.
- Existencia de dos variantes comparables (baseline y variant) que permiten contrastar resultados.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio, modo thinking ni multilingüismo.

## Casos de uso

- Reproducción de un ejercicio académico: ejecutar los comandos de generación y evaluación documentados para verificar el comportamiento de los checkpoints `baseline/best.pt` y `variant/best.pt` en el entorno del curso.
- Comparación baseline frente a variante: usar los dos modelos con el mismo prompt y el mismo texto de evaluación para medir diferencias de comportamiento introducidas por los cambios de la variante.
- Docencia sobre empaquetado de modelos: el repositorio sirve como ejemplo de estructura de entrega (código fuente, pesos, `manifest.json`, tests y `environment.txt`).
- Pruebas de integración de un pipeline mínimo de generación en PyTorch sobre CPU, útil para validar dependencias y scripts antes de escalar a modelos mayores.
- Auditoría de reproducibilidad: comprobar que el commit SHA del Hub y el `manifest.json` permiten reconstruir el estado exacto de la entrega.
- Ejecución de los tests del directorio `tests/` como verificación de que los scripts de generación y evaluación funcionan en un entorno limpio.

En ningún caso estos casos implican uso en producción: el modelo no está documentado para tareas reales de atención al cliente, generación de código, matemáticas ni agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,2 GB, lo que sugiere que los checkpoints son pequeños, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponibles. Los ejemplos de la model card usan explícitamente `--device cpu`.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio es plausible que quepa en cualquier GPU de consumo, pero no hay dato oficial.
- Opciones de despliegue: los scripts propios `baseline/source/tools.py` y `variant/source/tools.py`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `.pt` no es directamente cargable por esas herramientas sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque no se especifican arquitectura, tamaño ni tarea, y el artefacto corresponde a una entrega de curso sin benchmarks publicados.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: sin arquitectura, parámetros, contexto, tokenizador ni datos de entrenamiento, no es posible evaluar el modelo ni justificar su uso fuera del ámbito del curso.
- Licencia no declarada: no hay autorización explícita para uso comercial ni para redistribución; debe asumirse que no se permite hasta que el autor lo aclare.
- Idiomas no declarados: se desconoce qué idiomas cubre el tokenizador y los datos de entrenamiento.
- Riesgo de alucinación y sesgos: no evaluable sin benchmarks ni documentación de datos.
- Dependencia del entorno del curso: los scripts requieren PyTorch y las dependencias del tokenizador registradas en `environment.txt`; fuera de ese entorno pueden fallar.
- Advertencia de seguridad del propio autor: la model card indica "Only run source you trust", es decir, ejecutar código de terceros conlleva riesgo; conviene revisar `source/tools.py` antes de ejecutarlo.
- Integridad de la entrega: el autor pide preservar `manifest.json` y el commit SHA del Hub; alterar cualquiera de los dos invalida la reproducibilidad.
- Sin pipeline declarado en Hugging Face: no se puede cargar con `pipeline()` de transformers de forma estándar.
- Fecha de creación futura en los metadatos (2026-12-11): conviene verificar la coherencia de los metadatos del repositorio antes de confiar en ellos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gregor1000000/llm-assignment1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
