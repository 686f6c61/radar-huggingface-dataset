# DecapodLabsAI/abaxi

## Resumen
abaxi es un repositorio de modelo publicado por DecapodLabsAI en Hugging Face el 1 de enero de 2027 bajo licencia Apache 2.0. La model card disponible se reduce a la declaración de licencia, sin texto descriptivo, y los metadatos de la plataforma no incluyen pipeline, idiomas soportados ni etiquetas técnicas más allá de la licencia y la región.

Por este motivo, no se dispone de información verificable sobre arquitectura, tamaño de parámetros, longitud de contexto ni proceso de entrenamiento. La ficha se redacta indicando explícitamente "no disponible" en todos los campos que la model card no cubre, sin inferir datos a partir del nombre del repositorio ni del autor.

El interés actual del modelo es, por tanto, limitado y condicionado: se trata de un artefacto recién publicado, sin descargas ni interacciones registradas, y sin documentación técnica que permita evaluarlo. Antes de considerarlo en producción conviene consultar el repositorio por si el autor añade especificaciones detalladas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura del modelo: la model card no describe si se trata de un transformer, un modelo de mezcla de expertos (MoE), un SSM o una arquitectura híbrida, ni indica dimensiones de capas, número de cabezas de atención o mecanismo de atención empleado.

Tampoco consta información sobre datos de entrenamiento (número de tokens, composición del dataset, filtrado, datos sintéticos) ni sobre etapas de ajuste como RLHF o DPO. No se puede confirmar el uso de técnicas de decodificación especulativa ni de optimizaciones de atención.

## Capacidades
No se han documentado capacidades en la información disponible. En concreto, no está confirmado lo siguiente:
- Generación de texto, razonamiento, código, matemáticas o vision.
- Soporte de tool calling o function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidad multilingüe.
- Modo de razonamiento con etiquetas think u otras funcionalidades especiales.
- Capacidades de audio o multimodalidad.

## Casos de uso
No se pueden proponer casos de uso concretos con base en la información proporcionada, ya que se desconoce el tipo de modelo, su tamaño, su ventana de contexto y sus capacidades. Cualquier aplicación sugerida sería especulativa. Se recomienda consultar la model card actualizada o contactar con el autor antes de plantear escenarios de uso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
No se dispone de datos para estimar requisitos de hardware, al desconocerse el número de parámetros y el formato de los pesos. En consecuencia:
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No es posible establecer una comparativa porque no se conocen la arquitectura, el tamaño ni el rendimiento del modelo. No hay modelos comparables identificables con los datos disponibles.

## Limitaciones y advertencias
- Ausencia total de documentación técnica: la model card solo contiene la licencia, lo que impide evaluar el modelo con criterios de ingeniería.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluable sin información sobre entrenamiento y evaluaciones.
- Limitaciones de contexto o idioma: no disponible.
- Licencia: Apache 2.0 permite uso comercial, modificación y distribución, siempre que se conserve el aviso de licencia y los avisos de atribución correspondientes; no obstante, no se dispone de avisos de terceros ni de detalles sobre los datos de entrenamiento que puedan afectar a su uso.
- En producción: no se recomienda desplegar el modelo sin verificar previamente el contenido actualizado del repositorio y los archivos de pesos.
- Estado del repositorio: sin descargas ni valoraciones registradas en el momento de la consulta.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/DecapodLabsAI/abaxi
- Página del autor en Hugging Face: https://huggingface.co/DecapodLabsAI
- Texto completo de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
