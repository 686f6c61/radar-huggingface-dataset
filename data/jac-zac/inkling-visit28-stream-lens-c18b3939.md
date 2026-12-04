# Jac-Zac/inkling-visit28-stream-lens-c18b3939

## Resumen

Inkling visit28 stream lens es un adaptador de pesos (fine-tune) publicado por el usuario Jac-Zac sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo entrenado desde cero, sino de una modificación de los pesos orientada a un comportamiento de lectura concreto: según la model card, el denominado reader visit-28 aplica direcciones fijas sobre las consultas (q) en un único token durante la segunda pasada por el núcleo de atención, mientras que el reader visit-39 emplea una corrección pre-Coda publicada en otro repositorio del mismo autor. Ambas lecturas operan sobre las seis capas Coda del modelo base.

El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y fue creado el 28 de noviembre de 2026. La información disponible es muy escasa: no se publican parámetros, longitud de contexto, idiomas ni resultados de evaluación. La licencia declarada es MIT, lo que permite uso comercial y modificación, pero la ausencia de documentación técnica limita seriamente su evaluación rigurosa.

La relevancia de esta ficha es principalmente descriptiva: documenta un artefacto de investigación de nicho (intervenciones sobre mecanismos de atención) y advierte de que no debe confundirse con un modelo listo para producción. Cualquier dato no presente en la model card se marca explícitamente como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base `thinkingmachines/Inkling-2-Mini`; se mencionan seis capas Coda y mecanismo de atención) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio reporta 0,0 GB, sin pesos visibles) |

## Arquitectura y entrenamiento

La model card describe una intervención sobre la atención del modelo base: el reader visit-28 aplica direcciones fijas a las consultas (q) en un token concreto durante la segunda pasada por el núcleo, y el reader visit-39 utiliza una corrección pre-Coda publicada en un repositorio hermano. Ambos readouts operan sobre las seis capas Coda del modelo base. El entrenamiento se realizó sobre "authored prompts" (prompts escritos por el autor) con semilla 1337, sin que se especifiquen el número de tokens, la composición del dataset, ni si hubo RLHF, DPO o ajuste supervisado convencional.

No se documenta la arquitectura interna del modelo base (transformer, MoE, híbrido u otra), ni innovaciones técnicas como decodificación especulativa o atención lineal. La única innovación descrita es el propio mecanismo de "lens" o lectura dirigida sobre la atención, que no viene acompañado de paper, código de entrenamiento ni métricas.

## Capacidades

- Generación de texto: presumiblemente heredada del modelo base, pero no verificada en la información disponible.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: lectura dirigida mediante direcciones fijas sobre q en un token durante la segunda pasada del núcleo, y corrección pre-Coda en la variante visit-39.

## Casos de uso

- Investigación sobre mecanismos de atención: el adaptador permite estudiar cómo direcciones fijas sobre las consultas afectan a la segunda pasada del núcleo, útil para equipos que analizan interpretabilidad de transformers.
- Reproducción de experimentos de interpretabilidad: con la semilla 1337 y los prompts del autor, un investigador puede intentar replicar el comportamiento descrito, aunque faltan los prompts originales.
- Comparación de variantes de lectura (visit-28 frente a visit-39): sirve para contrastar el efecto de la corrección pre-Coda frente a la intervención directa sobre q.
- Docencia y formación: como ejemplo de fine-tune de nicho sobre un modelo base pequeño, para ilustrar intervenciones sobre atención en cursos avanzados.
- Auditoría de artefactos de Hugging Face: caso de estudio sobre repositorios con documentación mínima y licencia permisiva pero sin pesos visibles.
- Prototipado exploratorio: solo si el equipo dispone del modelo base y acepta la ausencia de garantías de calidad; no recomendado para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base, cuyos parámetros no se documentan).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el repositorio reporta 0,0 GB, por lo que no se pueden verificar los pesos ni su formato.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling visit28 stream lens | No disponible | No disponible | No disponible | MIT | Repositorio de 0,0 GB, sin descargas |
| thinkingmachines/Inkling-2-Mini (base) | No disponible | No disponible | No disponible | No disponible | Referenciado como base_model |
| inkling-null-space-pre-coda-39-2ad8aef1 | No disponible | No disponible | No disponible | No disponible | Repositorio hermano del mismo autor |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Documentación mínima: no se especifican parámetros, contexto, idiomas ni formato de pesos, lo que impide evaluar su idoneidad técnica.
- Repositorio vacío o sin pesos visibles: el tamaño de 0,0 GB sugiere que los pesos no están publicados o no son accesibles.
- Sin benchmarks ni métricas: no hay evidencia de calidad, sesgos o robustez.
- Riesgo de alucinación: inherente a los modelos generativos, pero no cuantificado para este adaptador.
- Sesgos conocidos: no documentados; los prompts de entrenamiento son "authored prompts" sin descripción de su composición.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia del modelo base (`thinkingmachines/Inkling-2-Mini`) debe verificarse por separado antes de cualquier despliegue.
- Caveat para producción: no apto para entornos productivos sin una evaluación independiente y sin confirmar la disponibilidad real de los pesos.
- Fecha de creación futura (2026-11-28) respecto a la información habitual: conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jac-Zac/inkling-visit28-stream-lens-c18b3939
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Corrección pre-Coda citada: https://huggingface.co/Jac-Zac/inkling-null-space-pre-coda-39-2ad8aef1/tree/260c53995d1e191db79b21b082767258f998a333
