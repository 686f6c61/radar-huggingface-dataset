# namuguru/graft-400m-skew-s1235-6k

## Resumen

`namuguru/graft-400m-skew-s1235-6k` es un artefacto de investigación publicado por el usuario namuguru en Hugging Face, etiquetado como crosscoder y sparse-autoencoder dentro del ámbito de la interpretabilidad de modelos y la dinámica de entrenamiento. No se trata de un modelo generativo de propósito general, sino de un componente de análisis (un crosscoder entrenado sobre representaciones internas) asociado al dataset `namuguru/canopy-crosscoder`. El nombre sugiere un entrenamiento de 400 millones de parámetros con una configuración de sesgo ("skew") concreta, ejecución o semilla `s1235` y una ventana o paso de 6k, aunque estos detalles no están confirmados en la información disponible.

El repositorio ocupa 0,9 GB y su acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face para descargarlo. No consta pipeline declarado, ni idiomas soportados, ni métricas de rendimiento publicadas. Su relevancia es acotada: interesa a equipos que estudian cómo evolucionan las representaciones durante el entrenamiento y comparan codificadores dispersos entre checkpoints o modelos.

Dada la ausencia de model card detallada en la información proporcionada, varios campos de esta ficha se marcan como "no disponible" en lugar de inferirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según etiquetas del repo); detalles internos no disponibles |
| Parametros totales | 400M (según el identificador del repositorio; no confirmado en documentación) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje con ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (condiciones no especificadas; acceso gated) |
| Formato de pesos | no disponible (repo de 0,9 GB; formato concreto no indicado) |

## Arquitectura y entrenamiento

Las etiquetas del repositorio indican `crosscoder`, `sparse-autoencoder`, `interpretability` y `training-dynamics`. Un crosscoder es una variante de autoencoder disperso diseñada para entrenarse conjuntamente sobre las activaciones de dos o más modelos o checkpoints, de modo que las características aprendidas queden alineadas entre ellos y permitan comparar representaciones. En este caso, el dataset asociado es `namuguru/canopy-crosscoder`, lo que apunta a un experimento de seguimiento de dinámica de entrenamiento sobre la familia "canopy".

El sufijo `skew-s1235-6k` sugiere una variante con sesgo (posiblemente en la inicialización, en la distribución de activaciones o en la función de pérdida), una semilla o ejecución identificada como `s1235` y un horizonte de 6k (pasos o tokens). No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (poco probable en un crosscoder) ni innovaciones técnicas concretas más allá de la propia naturaleza del crosscoder.

## Capacidades

- Extracción de características dispersas a partir de activaciones internas de modelos, orientada a interpretabilidad.
- Comparación de representaciones entre checkpoints o modelos distintos (propósito habitual de un crosscoder).
- Análisis de dinámica de entrenamiento: seguimiento de la evolución de características a lo largo del entrenamiento.
- No es un modelo de generación de texto: no se le atribuyen capacidades de razonamiento, código, matemáticas ni visión.
- Soporte de tool calling / function calling: no disponible (no aplica a este tipo de artefacto).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Análisis de interpretabilidad comparada: entrenar o cargar el crosscoder para obtener un diccionario de características alineado entre dos checkpoints de un modelo base y estudiar qué características aparecen, persisten o desaparecen durante el entrenamiento.
- Auditoría de cambios entre versiones de un modelo: usar las características extraídas para localizar representaciones que cambian tras un ajuste fino o una etapa de RLHF, y priorizar qué capas revisar.
- Investigación en dinámica de entrenamiento: emplear el artefacto como punto de partida para reproducir el experimento `skew-s1235-6k` y comparar curvas de activación de características frente a otras configuraciones (semillas, sesgos, horizontes de 6k pasos).
- Detección de características asociadas a comportamientos concretos: proyectar activaciones de prompts específicos sobre el diccionario disperso para identificar qué características se activan y en qué magnitud.
- Base para experimentos de edición o steering: las direcciones de características obtenidas pueden emplearse como candidatas para intervenciones controladas sobre las activaciones del modelo analizado.
- Docencia y formación técnica: servir como ejemplo reproducible de un crosscoder de 400M parámetros para explicar autoencoders dispersos y alineamiento de representaciones en cursos o talleres de interpretabilidad.
- Benchmarking interno de métodos de extracción de características: comparar la calidad de las características de este crosscoder frente a SAEs independientes entrenados por separado sobre cada checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa para un artefacto de 400M parámetros, la carga en precisión completa rondaría los 1,6 GB en fp16 y unos 0,8 GB en int8, sin contar activaciones ni buffers del codificador; estas cifras son estimaciones basadas en el tamaño del identificador y no están confirmadas.
- GPU recomendadas: no disponibles. Por tamaño, el artefacto cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, así como en A100, H100 o L4 para experimentos por lotes.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0,9 GB) y el número de parámetros sugerido, aunque no hay requisitos oficiales publicados.
- Opciones de despliegue: no disponibles. Al no ser un modelo de lenguaje con pipeline declarado, no aplican servidores de inferencia como vLLM, TGI u Ollama; el uso habitual sería cargar los pesos en PyTorch para análisis offline.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con otros crosscoders o SAEs publicados (por ejemplo, artefactos de Anthropic, EleutherAI o Goodfire), ya que no constan métricas ni especificaciones detalladas de este repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-400m-skew-s1235-6k | 400M (según identificador) | no disponible | no disponible | other (gated) | Restringida, requiere aceptar condiciones |
| Crosscoders / SAEs comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de model card: no hay documentación sobre datos de entrenamiento, hiperparámetros, métricas de reconstrucción ni evaluación de características, lo que impide validar su calidad.
- Acceso restringido (gated): es obligatorio aceptar condiciones en Hugging Face; la licencia "other" no especifica si se permite uso comercial, redistribución o modificación.
- No es un modelo generativo: no debe emplearse para tareas de texto, código o razonamiento; su uso previsto es el análisis de representaciones.
- Riesgo de sobreinterpretación: las características de un crosscoder son aproximaciones; atribuirles significado semántico sin validación adicional puede llevar a conclusiones erróneas.
- Dependencia del modelo base: los resultados solo son válidos para los checkpoints y la configuración concretos con los que se entrenó; extrapolar a otros modelos no está justificado.
- Sesgos: no disponibles, pero heredables de los datos y del modelo subyacente sobre el que se extrajeron las activaciones.
- Alucinación: no aplica en el sentido habitual, aunque sí existe riesgo de interpretaciones espurias de características.
- Idiomas y contexto: no disponibles; no hay garantía de cobertura multilingüe en las características aprendidas.
- Reproducibilidad: sin información sobre semillas completas, versiones de código ni dataset exacto, la reproducción del experimento `s1235-6k` no está garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/namuguru/graft-400m-skew-s1235-6k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- Perfil del autor: https://huggingface.co/namuguru
