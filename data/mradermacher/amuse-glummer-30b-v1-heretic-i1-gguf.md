# mradermacher/Amuse-Glummer-30B-v1-heretic-i1-GGUF

## Resumen
Amuse-Glummer-30B-v1-heretic-i1-GGUF es la publicación de cuantizaciones GGUF con calibración por imatrix del modelo coder3101/Amuse-Glummer-30B-v1-heretic, realizada por el cuantizador mradermacher. El modelo base es una variante "heretic" (abliterated o decensored) de la familia Amuse-Glummer de 30B, según los tags del repositorio, orientada al uso conversacional en inglés y con pesos de 27.854.794.240 parámetros según los metadatos del Hub.

El principal valor de este repositorio es que ofrece el modelo en formato GGUF en un rango muy amplio de niveles de cuantización, desde IQ1_S (6,6 GB) hasta Q6_K (23,0 GB), lo que permite ejecutarlo en GPU de consumo, estaciones de trabajo o CPU mediante llama.cpp y sus derivados. El tamaño total del repositorio es de 303,4 GB debido a la cantidad de archivos de cuantización incluidos.

La model card indica que se trata de un modelo de visión ("This is a vision model"), y que los archivos mmproj correspondientes, si existen, se encuentran en el repositorio de cuantizaciones estáticas, no en este. No se proporcionan datos sobre arquitectura interna, longitud de contexto, licencia ni idiomas más allá del inglés listado en los metadatos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, según el pipeline de transformers declarado) |
| Parametros totales | 27.854.794.240 (según metadatos del Hub; etiquetado como 30B por el autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; más el archivo imatrix |
| Idiomas soportados | inglés (en los metadatos de la model card); no disponible para el resto |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con imatrix, etiquetado i1) |

## Arquitectura y entrenamiento
No hay información publicada en la model card sobre la arquitectura del modelo base: no se detalla si es un transformer denso, MoE o híbrido, ni la composición de los datos de entrenamiento, el número de tokens o si se aplicaron técnicas de alineamiento como RLHF o DPO. El modelo se etiqueta como "abliterated", "uncensored" y "decensored", lo que indica que ha sido modificado para eliminar mecanismos de rechazo, pero no se documenta el procedimiento.

Las cuantizaciones de este repositorio emplean calibración con imatrix (etiqueta i1), generadas mediante el flujo de cuantización de mradermacher con versión de cuantización 2 y conversión desde Hugging Face. La model card proporciona una tabla con tamaños por archivo y notas de calidad y velocidad, pero no describe innovaciones técnicas de la arquitectura original.

## Capacidades
- Generación de texto conversacional en inglés, según el tag "conversational" y el idioma declarado.
- Reducción o eliminación de mecanismos de rechazo, por los tags "heretic", "abliterated", "uncensored" y "decensored".
- Capacidad de visión declarada por el autor ("This is a vision model"), con archivos mmproj, si existen, en el repositorio estático.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (thinking mode): no disponible.

## Casos de uso
- Ejecución local en GPU de consumo: usar las variantes Q4_K_M (17,0 GB) o IQ4_XS (15,3 GB) en tarjetas de 24 GB como la RTX 4090 o la RTX 3090 para inferencia conversacional sin dependencia de la nube.
- Despliegue en servidores con poca VRAM o en CPU: las variantes IQ2_M (9,9 GB) o IQ3_XS (12,1 GB) permiten ejecutar el modelo en estaciones de trabajo modestas mediante llama.cpp, a costa de calidad.
- Documentación y procesamiento de imágenes: si se descargan los archivos mmproj del repositorio estático, el modelo puede analizar imágenes para describir contenido, transcribir gráficos o extraer información de capturas, consultando el tamaño de las cuantizaciones de visión disponibles.
- Evaluación de investigación sobre modelos sin censura: usar el modelo en estudios controlados de seguridad, sesgos o comportamiento de modelos abliterated, comparando su respuesta con la del modelo base original.
- Creación de cuantizaciones propias: el archivo imatrix (0,1 GB) incluido permite generar cuantizaciones personalizadas con el flujo de llama.cpp para ajustar tamaño y calidad a necesidades concretas.
- Integración en pipelines de generación de texto con endpoints compatibles: el tag endpoints_compatible facilita conectarlo a servidores tipo API para tareas de generación en lote.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: según el tamaño del archivo de cuantización más los tensores de contexto; aproximadamente 6,6 GB (IQ1_S) hasta 23,0 GB (Q6_K) de pesos.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más para cuantizaciones Q4_K_M, Q5_K_M y Q6_K; las variantes IQ2 o IQ3 también caben en tarjetas de 12 y 16 GB.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para cuantizaciones de 4 a 6 bits; GPUs de datacenter como A100 u H100 solo si se trabaja con cuantizaciones altas o los pesos originales en bf16 (no incluidos en este repositorio).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores basados en GGUF; también etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-heretic-i1-GGUF (este) | 27,85B | no disponible | GGUF imatrix | no disponible | Hugging Face, 4665 descargas |
| coder3101/Amuse-Glummer-30B-v1-heretic (base) | 27,85B | no disponible | safetensors (según Hub) | no disponible | Hugging Face |
| mradermacher/Amuse-Glummer-30B-v1-heretic-GGUF (estático) | 27,85B | no disponible | GGUF estático | no disponible | Hugging Face |

No se dispone de datos de rendimiento de benchmarks para comparar; la tabla se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias
- La ausencia de documentación sobre entrenamiento y datos impide evaluar sesgos conocidos; el carácter "abliterated" suele asociarse a una reducción de garantías de seguridad, por lo que no se recomienda para aplicaciones orientadas al público general sin revisión adicional.
- El modelo está declarado solo en inglés; el comportamiento en castellano u otros idiomas no está documentado.
- Al ser una variante decensored, el riesgo de generar contenido inapropiado, sensible o dañino es mayor que en el modelo original; conviene filtrar la salida en producción.
- No hay datos de alucinación ni de longitud de contexto; las respuestas de cuantizaciones muy bajas (IQ1, IQ2) degradan la calidad de forma notable, según las notas del propio autor.
- Licencia no disponible: no puede confirmarse si se permite el uso comercial.
- El repositorio ocupa 303,4 GB; conviene descargar solo el archivo de cuantización deseado en lugar del repositorio completo.
- Los archivos de visión (mmproj) no están en este repositorio; sin ellos, las capacidades multimodales no estarán activas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Amuse-Glummer-30B-v1-heretic-i1-GGUF
- Modelo base: https://huggingface.co/coder3101/Amuse-Glummer-30B-v1-heretic
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Amuse-Glummer-30B-v1-heretic-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Amuse-Glummer-30B-v1-heretic-i1-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
