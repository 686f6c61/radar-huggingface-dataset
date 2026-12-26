# MOH749/boo-rnd-artifacts

## Resumen

`MOH749/boo-rnd-artifacts` no es un modelo de lenguaje entrenado, sino un repositorio de artefactos de investigación que reúne scripts de sondeo, registros de ejecución (run logs) y pequeños conjuntos de prueba del proyecto "Boo". El repositorio lo mantiene el usuario MOH749 y fue renombrado desde `MOH749/yaatal-rnd-artifacts`.

El contenido se organiza en tres carpetas: `bonsai/` (scripts de sondeo y ejecución), `edge-export/` (herramientas de exportación y evaluación "ears") y `split-brain-e2e/` (código de harness end-to-end y logs fechados el 2026-10-31). El autor indica explícitamente que son "working files, not packaged models", es decir, ficheros de trabajo y no modelos empaquetados listos para inferencia.

Es relevante como material de trazabilidad de experimentos: los modelos base utilizados en esos experimentos se acreditan en sus propios repositorios (se mencionan NVIDIA Nemotron ASR, Qwen y Kyutai Pocket TTS), y este repositorio solo agrupa los scripts y los logs propios. No contiene pesos, arquitectura propia ni endpoints de inferencia; el tamaño del repositorio es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de scripts y logs, no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para los scripts propios; los componentes de terceros conservan sus licencias |
| Formato de pesos | no disponible (no contiene pesos; el directorio edge-export indica herramientas de exportación, sin formato especificado) |
| Tamano del repositorio | 0.0 GB |
| Pipeline de inferencia | no disponible |
| Fecha de creacion | 2026-10-30 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo propia. La información disponible se limita a la organización del contenido en tres directorios: `bonsai/`, con scripts de pruebe y de ejecución; `edge-export/`, con utilidades de exportación y evaluación para el componente denominado "ears"; y `split-brain-e2e/`, con código de harness end-to-end y registros de ejecución fechados el 2026-10-31.

El autor declara que no entrenó los modelos base empleados en los experimentos y que estos se acreditan en sus respectivos repositorios, citando como ejemplos NVIDIA Nemotron ASR, Qwen y Kyutai Pocket TTS. No se proporcionan datos sobre número de tokens de entrenamiento, composición de datasets, técnicas de alineación como RLHF o DPO, ni innovaciones de arquitectura o de decodificación. La evaluación se documenta únicamente mediante logs de ejecución por experimento, con fechas indicadas en los nombres de las carpetas; no se publican métricas agregadas.

## Capacidades

- No se documenta ninguna capacidad de inferencia atribuible a este repositorio, dado que no contiene un modelo entrenado.
- El repositorio incluye scripts de sondeo y ejecución en `bonsai/`, cuyo propósito funcional exacto no se detalla.
- Incluye herramientas de exportación y evaluación en `edge-export/` (componente "ears"), sin especificación del formato de exportación.
- Incluye un harness de pruebas end-to-end en `split-brain-e2e/`, con logs de ejecución fechados el 2026-10-31.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Trazabilidad de experimentos: el repositorio conserva logs de ejecución fechados que permiten reproducir y auditar las pruebas realizadas; es adecuado porque los logs están organizados por experimento y fecha.
- Reproducción de pipelines de exportación a dispositivo: las utilidades de `edge-export/` permiten reutilizar el flujo de exportación y evaluación de "ears" siempre que se disponga de los modelos base citados.
- Integración con modelos de terceros: los scripts emplean modelos de NVIDIA Nemotron ASR, Qwen y Kyutai Pocket TTS, por lo que pueden servir como punto de partida para montar pruebas end-to-end sobre esos modelos.
- Referencia para equipos de investigación: el harness `split-brain-e2e/` documenta una configuración completa de extremo a extremo, útil para comparar de diseño con configuraciones propias.
- Base para pruebas de regresión: los pequeños conjuntos de prueba incluidos pueden incorporarse a suites internas de evaluación cualitativa.
- Auditoría de licencias: el README diferencia los scripts propios (Apache-2.0) de los componentes de terceros, lo que facilita revisar la procedencia en proyectos con requisitos de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No disponible: el repositorio no contiene pesos, por lo que no hay requisitos de VRAM para su descarga.
- Los scripts y logs se pueden almacenar y versionar en cualquier máquina; el tamaño del repositorio es de 0.0 GB según la plataforma.
- La ejecución de los scripts de exportación y evaluación end-to-end dependerá de los modelos base referenciados (NVIDIA Nemotron ASR, Qwen, Kyutai Pocket TTS), cuyos requisitos de hardware no se especifican en este repositorio.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- GPU recomendadas: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Contenido | Parametros | Contexto | Licencia | Uso de inferencia |
|---|---|---|---|---|---|
| MOH749/boo-rnd-artifacts | Scripts, logs y tiny datasets | no aplica | no disponible | Apache-2.0 (scripts) | No |
| MOH749/yaatal-rnd-artifacts | Nombre anterior del mismo repositorio | no aplica | no disponible | Apache-2.0 | No |
| NVIDIA Nemotron ASR (citado) | Repositorio de modelo base de terceros | no disponible | no disponible | Segun su propio repositorio | Si |
| Qwen (citado) | Familia de modelos base de terceros | no disponible | no disponible | Segun su propio repositorio | Si |
| Kyutai Pocket TTS (citado) | Repositorio de modelo base de terceros | no disponible | no disponible | Segun su propio repositorio | Si |

No se dispone de una comparativa de rendimiento con otros repositorios de artefactos de investigación, ya que no hay benchmarks publicados.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni configuración de inferencia; no puede cargarse con librerías como transformers, vLLM o llama.cpp.
- Riesgo de alucinación no aplicable en sentido estricto, aunque las respuestas generadas por los modelos base citados podrían estar sesgadas por sus propios entrenamientos; esos modelos conservan sus licencias y términos.
- Licencia granular: Apache-2.0 cubre solo los scripts propios; los componentes de terceros mantienen sus licencias, por lo que conviene revisar cada una antes de redistribuir.
- El README no dispone de traducción al castellano ni al inglés completo (incluye inglés y francés), lo que limita la claridad de la documentación.
- El contenido se describe como "working files", por lo que no hay garantía de estabilidad de las interfaces, formatos de log ni reproducibilidad futura.
- El repositorio tiene 0 descargas, 0 likes y no figura en ningún pipeline de Hugging Face, lo que indica un uso muy limitado o reciente.
- No se especifica la composición de los conjuntos de prueba ("small test sets"), lo que impide conocer su sesgo o representatividad.
- Los modelos base citados (Nemotron ASR, Qwen, Kyutai Pocket TTS) no se han validado dentro de este repositorio; cualquier afirmación sobre su calidad requiere consultar sus propias model cards.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/MOH749/boo-rnd-artifacts
- Nombre anterior (redirección probable): https://huggingface.co/MOH749/yaatal-rnd-artifacts
- Repositorio de NVIDIA Nemotron ASR (citado, sin URL concreta en la información disponible): no disponible
- Repositorio de Qwen (citado, sin URL concreta en la información disponible): no disponible
- Repositorio de Kyutai Pocket TTS (citado, sin URL concreta en la información disponible): no disponible
