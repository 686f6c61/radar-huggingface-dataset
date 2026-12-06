# mxk1998/RoboDemo-Refreward

## Resumen

RoboDemo Refreward es un modelo de puntuación (scorer) para recuperación de vídeos de robots, desarrollado por Xiangkai Ma, Zhihao Yuan y colaboradores en el marco del proyecto RoboDemo. No es un modelo generativo de lenguaje: su función es ordenar vídeos de demostraciones robóticas a partir de una imagen RGB inicial y una instrucción en lenguaje natural, combinando evidencia semántica, visual y procedimental. Se publica como componente auxiliar del pipeline RoboDemo, orientado a manipulación de largo horizonte.

El modelo es extremadamente compacto: 7.359.877 parámetros en formato safetensors, con pesos seleccionados en el paso 6.000 de entrenamiento. Se distribuye con licencia MIT y está etiquetado para la librería PyTorch con pipeline de robótica. Su relevancia actual radica en que resuelve el problema de seleccionar la demostración de referencia adecuada entre un corpus de episodios, una tarea previa habitual en el entrenamiento de políticas por imitación y en la evaluación de sistemas robóticos.

La versión publicada es v0.1-evaluation (20 de noviembre de 2026) y se describe explícitamente como un espejo de compatibilidad: el scorer, la configuración y el ejemplo de uso están integrados en el repositorio GitHub de RoboDemo, por lo que no requiere descarga separada desde Hugging Face. El código de entrenamiento no está incluido y se anuncia para una release posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (scorer de recuperación de vídeo; detalles en docs/retrieval.md del repo GitHub) |
| Parametros totales | 7.359.877 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (anotaciones asociadas bajo Apache 2.0) |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un scorer que combina tres tipos de evidencia: semántica (instrucción), visual (RGB inicial) y procedimental (progreso de ejecución del vídeo). El modelo rankea vídeos de robots y se apoya en codificadores congelados obtenidos de sus proyectos originales; las cachés de características de gran tamaño se reconstruyen en lugar de redistribuirse. Los pesos publicados corresponden al paso 6.000 de entrenamiento.

El paper asociado (arXiv:2611.32256, "RoboDemo: Reconciling Demonstration Intent and Execution Progress for Long-Horizon Manipulation") sugiere que el entrenamiento busca conciliar la intención de la demostración con el progreso real de ejecución, un problema clave en tareas de manipulación de largo horizonte donde el vídeo completo puede contener segmentos irrelevantes. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; el código de entrenamiento aún no se ha publicado.

## Capacidades

- Recuperación y ranking de vídeos de demostraciones robóticas a partir de una imagen RGB inicial y una instrucción en lenguaje natural.
- Fusión de evidencia semántica, visual y procedimental para puntuar episodios.
- Selección de la demostración de referencia más adecuada dentro de un corpus de episodios (en el ejemplo publicado selecciona el episodio 3836 con puntuaciones idénticas en CPU nativa y dentro de la imagen publicada).
- Ejecución en CPU: el ejemplo de medios reales funciona sin GPU.
- Soporte de cachés de características reanudables para acelerar la reconstrucción de features.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Selección de demostraciones para imitación: dado un corpus de episodios y una instrucción de tarea, el scorer ordena los vídeos y permite escoger la referencia más alineada con la intención, reduciendo el ruido en el entrenamiento de políticas.
- Evaluación de políticas robóticas: comparar la ejecución de un agente con la demostración de referencia recuperada para medir la fidelidad procedimental del comportamiento.
- Curación de datasets de robótica: filtrar episodios mal etiquetados o con progreso de ejecución incoherente respecto a la instrucción declarada.
- Búsqueda semántica en archivos de vídeo de robots: localizar episodios relevantes en repositorios grandes usando la instrucción como consulta y el RGB inicial como ancla visual.
- Preprocesado en pipelines de manipulación de largo horizonte: identificar el segmento o episodio que mejor representa la intención antes de alimentar un modelo de política.
- Despliegue ligero en entornos con recursos limitados: con 7,36 M de parámetros y ejecución en CPU, puede integrarse en herramientas de anotación o scripts de validación sin infraestructura GPU.
- Reproducibilidad de experimentos: al fijar el scorer y la configuración en el repo GitHub, permite replicar la selección de referencias en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la verificación del ejemplo de medios reales en CPU: selección del episodio 3836 con puntuaciones idénticas entre ejecución nativa y dentro de la imagen publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 7,36 M de parámetros el modelo es del orden de decenas de MB en precisión completa, pero no se confirma el consumo exacto.
- GPU recomendadas: no se especifican; el ejemplo oficial funciona en CPU.
- Compatibilidad con GPU de consumo: previsiblemente sí por tamaño, aunque no está documentado ni validado por el autor.
- Opciones de despliegue: PyTorch nativo; el ejemplo se ejecuta en CPU y dentro de la imagen publicada. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de scorer).
- Latencia y throughput: no disponibles. El coste dominante probablemente provenga de la extracción de características con codificadores congelados y de la reconstrucción de cachés, no del scorer en sí.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de recuperación de vídeos robóticos ni resultados frente a alternativas. Como referencia de tamaño, el scorer es tres órdenes de magnitud menor que un LLM de 7.000 M de parámetros, pero la comparación no es pertinente porque la tarea es distinta (ranking de vídeo frente a generación de texto).

## Limitaciones y advertencias

- Versión etiquetada como v0.1-evaluation: se trata de una release de evaluación, no de un artefacto estable para producción.
- Solo inglés: las instrucciones en otros idiomas no están soportadas según los metadatos.
- Código de entrenamiento no publicado: no es posible reproducir el entrenamiento ni auditar el proceso completo.
- Dependencia de codificadores externos: los pesos de los encoders congelados se obtienen de sus proyectos originales y las cachés grandes se reconstruyen, lo que añade pasos de preparación y posibles incompatibilidades de versión.
- Espejo de compatibilidad: el autor indica que no es necesario descargar desde Hugging Face; el paquete canónico está en GitHub, lo que puede generar divergencias entre ambas fuentes.
- Licencias mixtas: el scorer es MIT, pero las anotaciones asociadas se licencian por separado bajo Apache 2.0; conviene revisar ambas antes de uso comercial.
- Riesgo de sesgo y alucinación: no documentado. Al ser un scorer de ranking, el riesgo principal es una ordenación incorrecta de episodios, no la generación de contenido falso.
- Sin datos de benchmarks públicos: no hay evidencia cuantitativa de calidad frente a alternativas.
- Descargas y tracción muy bajas (106 descargas, 0 likes): comunidad reducida y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/mxk1998/RoboDemo-Refreward
- Paper (arXiv): https://arxiv.org/abs/2611.32256
- Release notes v0.1-evaluation: https://github.com/robodemo-2027/RoboDemo/releases/tag/v0.1-evaluation
- Página del proyecto: https://robodemo-2027.github.io/
- Recursos del scorer en GitHub: https://github.com/robodemo-2027/RoboDemo/tree/v0.1-evaluation/resources/refreward
- Documentación de arquitectura y cachés: https://github.com/robodemo-2027/RoboDemo/blob/v0.1-evaluation/docs/retrieval.md
- Ejemplo mínimo con medios reales: https://github.com/robodemo-2027/RoboDemo/tree/v0.1-evaluation/examples#2-retrieve-a-robot-reference
- Anotaciones (Apache 2.0): https://github.com/robodemo-2027/RoboDemo/tree/v0.1-evaluation/resources/refreward/data
