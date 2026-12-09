# aksugator/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-int8_convrot

## Resumen

El identificador `aksugator/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-int8_convrot` corresponde a un repositorio alojado en Hugging Face por el usuario aksugator. El propio nombre del repositorio combina referencias a varios modelos (DeepSeek-V4-Pro, Qwen3.5-9B) junto con etiquetas como "UNCENSORED", "heretic" e "int8_convrot", lo que sugiere una fusión o derivado de modelos existentes con un proceso de cuantización a int8. No obstante, la model card publicada no contiene ninguna descripción técnica, ficha de entrenamiento ni documentación sobre el proceso seguido.

La información disponible en Hugging Face se limita a los metadatos del repositorio: licencia Apache 2.0, región "us", cero descargas y cero "likes" en el momento de la consulta, y fechas de creación y actualización idénticas (9 de diciembre de 2026). No se declara pipeline, ni idiomas soportados, ni arquitectura, ni tamaño real de parámetros más allá de lo que sugiere el nombre.

Dado que la model card está vacía y no hay documentación adicional, esta ficha se limita a reflejar los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no puede confirmarse. Cualquier uso en producción requeriría una evaluación directa del modelo por parte del usuario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere un transformer derivado de Qwen3.5, sin confirmar) |
| Parámetros totales | no disponible (el nombre indica "9B", sin confirmar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (según el sufijo "int8_convrot" del nombre; sin detalles del método) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF ni otro formato) |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura del modelo. El nombre del repositorio sugiere una combinación de un modelo de la familia Qwen3.5 con 9B de parámetros y referencias a DeepSeek-V4-Pro, junto con un proceso de cuantización a int8 identificado como "convrot". No se documenta si se trata de una fusión de pesos (merge), un fine-tuning, una destilación o una simple conversión de cuantización.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. El término "heretic" en el nombre se asocia habitualmente en la comunidad a procesos de ablación de direcciones de rechazo, pero no hay documentación que confirme qué metodología concreta se aplicó ni con qué parámetros.

## Capacidades

- No se documentan capacidades específicas en la model card.
- Por el nombre del repositorio, podría tratarse de un modelo de generación de texto con posible soporte de razonamiento y código, pero no está confirmado.
- No hay información sobre soporte de tool calling, function calling ni uso como agente.
- No hay información sobre capacidades multilingües.
- No hay información sobre modo de razonamiento explícito, visión, audio ni otras modalidades.
- El sufijo "UNCENSORED" sugiere que se han reducido o eliminado filtros de rechazo, pero no se especifica el alcance ni el método.

## Casos de uso

Dada la ausencia de documentación, no es posible recomendar casos de uso concretos con garantías. Cualquier aplicación práctica requeriría una evaluación previa del modelo. A modo orientativo, y solo si la evaluación directa confirma las capacidades sugeridas por el nombre:

- Experimentación en investigación sobre alineación y filtros de rechazo: el modelo podría servir para estudiar el efecto de procesos de ablación sobre el comportamiento de rechazo, comparándolo con el modelo base.
- Pruebas de cuantización int8: útil para medir la degradación de calidad frente al modelo original en tareas controladas.
- Generación de texto en entornos de investigación: con la debida supervisión, para tareas de generación creativa o exploratoria.
- Evaluación comparativa de fusiones de modelos: como caso de estudio de merges entre familias distintas (Qwen y DeepSeek).
- Prototipado interno sin requisitos de cumplimiento estricto: solo tras verificar el comportamiento real del modelo.
- Análisis de sesgos y comportamientos no filtrados: para documentar qué tipos de contenido genera un modelo sin alineación de rechazo.

En todos los casos, el uso en producción exigiría auditoría previa, control de calidad y revisión legal, dado que no hay información sobre el proceso de entrenamiento ni sobre los datos utilizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Si el modelo tiene 9B parámetros en int8, la inferencia requeriría aproximadamente 9-10 GB solo para los pesos, más overhead de activaciones y caché KV.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer con 12-16 GB de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) si la cuantización int8 es efectiva y el contexto es moderado.
- Opciones de despliegue: no documentadas. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato de pesos no está especificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No es posible establecer una comparativa rigurosa sin datos verificables del modelo. Como referencia orientativa, si se confirma que deriva de Qwen3.5-9B:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio | no confirmado (~9B según nombre) | no disponible | Apache 2.0 | Hugging Face, sin descargas |
| Qwen3.5-9B (hipotético base) | 9B | no disponible | no disponible | no disponible |
| Alternativas de 7-9B de la comunidad | 7-9B | variable | variable | amplia |

No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- La model card está vacía: no hay información sobre entrenamiento, datos, evaluación ni uso previsto.
- El repositorio tiene cero descargas y cero "likes", lo que indica que no ha sido validado por la comunidad.
- El término "UNCENSORED" implica que el modelo puede generar contenido sin filtros de seguridad; esto supone un riesgo relevante en producción y puede incumplir políticas de plataformas o normativa aplicable.
- No se confirma la procedencia de los pesos ni si el proceso de fusión o cuantización preserva la calidad del modelo original.
- Riesgo elevado de alucinación y de comportamientos no documentados al no existir evaluación publicada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre la legalidad del proceso de derivación.
- No hay información sobre sesgos, idiomas ni limitaciones de contexto.
- Se recomienda auditar el modelo antes de cualquier uso, y evitar su despliegue en aplicaciones orientadas a usuarios finales sin supervisión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aksugator/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-int8_convrot
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
