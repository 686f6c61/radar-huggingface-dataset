# easyminnn/utt-checkpoints

## Resumen

UTT checkpoints es un repositorio de puntos de control (checkpoints) de modelos de robótica táctil publicados por el usuario easyminnn en Hugging Face. No se trata de un modelo generativo de lenguaje, sino de un conjunto de pesos de PyTorch destinados a evaluación en tareas de robótica con percepción táctil, etiquetados con el pipeline `robotics`. El repositorio agrupa 36 checkpoints procedentes de distintas ejecuciones de entrenamiento, cada uno asociado a un identificador de evaluación, un número de paso y un commit de Git del código fuente de entrenamiento.

El propósito del repositorio es la preservación byte a byte de los pesos tal como se generaron durante el entrenamiento, de modo que los resultados sean reproducibles y auditables. Cada directorio de modelo incluye un `metadata.json` con el tamaño en bytes y el checksum SHA-256, y un `manifest.json` en la raíz lista todos los checkpoints confirmados. El tamaño total del repositorio es de 45,6 GB, lo que indica que se almacenan múltiples versiones completas de los pesos.

La relevancia para desarrolladores e investigadores radica en su uso como material de referencia para reproducir experimentos de robótica táctil, comparar variantes de entrenamiento (baseline, physics, local, observable, preserve) y verificar la integridad de los pesos. No hay información pública sobre la arquitectura, el número de parámetros ni el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`) |
| Tamano del repositorio | 45,6 GB |
| Numero de checkpoints | 36 |
| Pipeline | robotics |
| Etiquetas | tactile, robotics, pytorch |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo: no se indica si es un transformer, una red convolucional, un modelo híbrido o una política de control. Los checkpoints se organizan por familias de ejecución (`baseline`, `physics`, `local`, `observable`, `preserve`, `preserve_v3`, `preserve_v4`, `preserve_v5`, `preserve_v6`) y por número de paso de entrenamiento (25k, 30k, 50k, 75k, 100k, con una excepción en 30032). Cada familia apunta a un commit de Git concreto del código de entrenamiento, lo que sugiere que las variantes corresponden a cambios en la configuración o en el código de entrenamiento.

No se dispone de información sobre el número de tokens, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Dado el etiquetado `tactile` y `robotics`, es razonable inferir que el entrenamiento se realizó sobre datos de sensores táctiles en entornos robóticos, pero no hay detalles públicos que lo confirmen.

## Capacidades

- Evaluación de políticas o modelos de percepción táctil en robótica, según el etiquetado del repositorio.
- Reproducción de experimentos de entrenamiento mediante checkpoints intermedios (25k, 30k, 50k, 75k, 100k pasos).
- Comparación entre variantes de entrenamiento (`baseline`, `physics`, `local`, `observable`, `preserve` y sus versiones v3 a v6).
- Verificación de integridad de pesos mediante checksums SHA-256 incluidos en `metadata.json`.
- No se dispone de información sobre generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de robótica táctil: los checkpoints permiten repetir evaluaciones en los mismos pasos de entrenamiento y con el mismo código fuente (identificado por commit de Git), lo que facilita la comparación entre variantes.
- Auditoría de integridad de pesos: el `metadata.json` con SHA-256 permite verificar que los pesos descargados coinciden byte a byte con los originales del entrenamiento.
- Estudio de curvas de aprendizaje: al disponer de checkpoints en 25k, 30k, 50k, 75k y 100k pasos, es posible analizar la evolución del rendimiento a lo largo del entrenamiento.
- Comparación de configuraciones de entrenamiento: las familias `physics`, `local`, `observable` y `preserve` permiten aislar el efecto de cambios en el código o en la configuración sobre el rendimiento final.
- Base para fine-tuning en tareas táctiles específicas: los checkpoints intermedios pueden servir como inicialización para nuevos entrenamientos en dominios de manipulación robótica.
- Integración en pipelines de evaluación offline: los pesos en formato `.pt` se cargan directamente con PyTorch, lo que simplifica su uso en scripts de evaluación sin necesidad de conversiones.
- Archivado y trazabilidad de resultados de investigación: al preservar los pesos byte a byte junto con el commit de Git, el repositorio actúa como registro reproducible de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 45,6 GB en total, pero se reparte entre 36 checkpoints; el tamaño individual de cada checkpoint no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los pesos están en formato PyTorch (`.pt`), por lo que se cargan con PyTorch. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de robótica táctil con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No se especifica la licencia, por lo que no se puede confirmar si el uso comercial está permitido.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma; el modelo no es de lenguaje, por lo que estas categorías no aplican directamente, pero tampoco se documentan sesgos en la percepción táctil.
- No se describe la arquitectura ni el dataset de entrenamiento, lo que impide evaluar la generalización fuera del dominio de entrenamiento.
- Los checkpoints están pensados para evaluación y reproducción; no se indica que sean modelos listos para producción ni se documentan procesos de validación.
- El repositorio es de tamaño elevado (45,6 GB) y contiene múltiples versiones; descargar el conjunto completo puede ser costoso en almacenamiento y ancho de banda.
- No se proporcionan instrucciones de uso, dependencias ni scripts de evaluación en la información disponible.
- La fecha de creación (2026-11-21) y actualización (2026-12-02) son posteriores a la fecha actual de referencia habitual; conviene verificar la vigencia y procedencia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/easyminnn/utt-checkpoints
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información proporcionada.
