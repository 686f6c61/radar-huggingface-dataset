# jk-jin/ReCA-SAM3

## Resumen

ReCA-SAM3 es un modelo de segmentación semántica de imágenes de teledetección (remote sensing) con vocabulario abierto, construido sobre SAM3 y guiado por RemoteCLIP. Lo desarrolla el usuario jk-jin y se distribuye a través de Hugging Face bajo una licencia compuesta denominada `reca-sam3-component-licenses`. El modelo resuelve el problema de segmentar categorías de cobertura del suelo no fijadas de antemano, aprovechando la alineación texto-imagen de RemoteCLIP para generalizar a clases descritas en lenguaje natural.

El repositorio ocupa 5,1 GB e incluye los pesos completos de los checkpoints, que integran tanto los parámetros de SAM3 como los de RemoteCLIP. La model card es muy escueta y no detalla arquitectura interna, número de parámetros, longitud de contexto ni datos de entrenamiento, por lo que gran parte de las especificaciones de esta ficha deben marcarse como no disponibles.

Su relevancia radica en combinar un segmentador de propósito general (SAM3) con un encoder visual-lingüístico especializado en imágenes aéreas y satelitales (RemoteCLIP), lo que permite flujos de segmentación zero-shot en dominios de observación de la Tierra sin reentrenar por cada nueva clase. No obstante, la ausencia de benchmarks publicados y de documentación técnica limita seriamente su evaluación objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como SAM3 con guiado RemoteCLIP) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | reca-sam3-component-licenses (licencia compuesta; ver LICENSES/README.md) |
| Formato de pesos | no disponible (repo de 5,1 GB; formato no especificado en la model card) |

## Arquitectura y entrenamiento

La model card describe ReCA-SAM3 como un modelo de segmentación semántica de teledetección con vocabulario abierto, construido sobre SAM3 con guiado de RemoteCLIP. Esto sugiere una arquitectura de segmentación que combina el backbone y el mecanismo de prompts de SAM3 con representaciones visuales y textuales alineadas de RemoteCLIP, lo que permitiría condicionar la segmentación mediante descripciones textuales de clases. No se detalla el tipo exacto de transformer ni si emplea mecanismos adicionales.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas más allá de la integración SAM3 + RemoteCLIP. Tampoco se especifican los datos de preentrenamiento de los componentes originales ni el procedimiento de ajuste que da lugar a ReCA-SAM3.

## Capacidades

- Segmentación semántica de imágenes de teledetección con vocabulario abierto (open-vocabulary), permitiendo definir clases mediante texto en lugar de un conjunto cerrado predefinido.
- Segmentación guiada por texto gracias a la integración de RemoteCLIP, encoder alineado con imágenes aéreas y satelitales.
- Segmentación de propósito general heredada de SAM3 (prompts de segmentación).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): orientado a visión por computador (segmentación de imágenes); sin otras capacidades documentadas.

## Casos de uso

- Cartografía de cobertura del suelo: definir clases como "zona urbana", "cultivo" o "masa de agua" mediante texto y segmentarlas en ortoimágenes, aprovechando la alineación de RemoteCLIP con vocabulario abierto.
- Monitorización agrícola: segmentar parcelas y tipos de cultivo en imágenes satelitales para estimar superficies y detectar cambios entre fechas.
- Análisis de cambio urbano: comparar segmentaciones de imágenes multitemporales para identificar expansión de núcleos urbanos o nuevas infraestructuras.
- Gestión de riesgos naturales: delimitar cuerpos de agua, zonas inundadas o áreas quemadas en imágenes aéreas para apoyo a la respuesta de emergencias.
- Actualización de bases de datos geoespaciales: generar capas vectoriales a partir de la segmentación para alimentar sistemas de información geográfica (SIG).
- Investigación en teledetección: servir como baseline zero-shot para comparar con modelos supervisados por clase, evaluando la generalización del vocabulario abierto.
- Preetiquetado para anotación: producir máscaras iniciales que aceleren el etiquetado manual en proyectos de segmentación semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 5,1 GB, lo que da una referencia del tamaño en disco de los pesos, pero no se especifica la VRAM necesaria ni la cuantización soportada.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repo (5,1 GB) sugiere que podría caber en GPUs de consumo con suficiente memoria, pero no hay confirmación oficial.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama, TGI ni frameworks de segmentación concretos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReCA-SAM3 | Segmentación semántica teledetección, vocabulario abierto | no disponible | no disponible | reca-sam3-component-licenses | Hugging Face (jk-jin/ReCA-SAM3) |
| SAM3 (Meta) | Segmentación de propósito general | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible en esta ficha |
| RemoteCLIP | Encoder visual-lingüístico para teledetección | no disponible en esta ficha | no disponible | no disponible en esta ficha | no disponible en esta ficha |

No se dispone de datos comparativos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La model card es extremadamente escueta: no documenta arquitectura interna, parámetros, datos de entrenamiento, benchmarks ni instrucciones de uso, lo que dificulta una evaluación rigurosa.
- Licencia compuesta (`reca-sam3-component-licenses`): los checkpoints incluyen parámetros de SAM3 y RemoteCLIP, cada uno con su propia licencia. Es imprescindible revisar `LICENSES/README.md` antes de cualquier uso comercial, ya que las condiciones pueden variar según el componente.
- Riesgo de alucinación y falsos positivos en la segmentación: al ser un modelo de vocabulario abierto, puede asignar máscaras a clases descritas en texto que no estén realmente presentes en la imagen.
- Sesgos potenciales heredados de los datos de entrenamiento de RemoteCLIP y SAM3 (distribución geográfica, tipo de sensores, resoluciones), no documentados.
- Idiomas soportados no disponibles; el comportamiento multilingüe de los prompts de texto no está especificado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas supervisadas o zero-shot.
- Sin garantías de soporte, mantenimiento ni actualizaciones por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/jk-jin/ReCA-SAM3
- Licencias y atribución de componentes: https://huggingface.co/jk-jin/ReCA-SAM3/blob/main/LICENSES/README.md
