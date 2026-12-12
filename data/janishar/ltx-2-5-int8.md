# Janishar/LTX-2.5-int8

## Resumen

LTX-2.5-int8 es una cuantización a int8 del modelo LTX-2.5 de Lightricks, un modelo generativo de vídeo texto-a-vídeo. La versión publicada por Janishar está empaquetada en formato MLX, la librería de Apple para ejecutar modelos de aprendizaje automático de forma nativa sobre silicio de la serie M (M1, M2, M3, M4). El objetivo de esta conversión es reducir el peso en memoria del modelo original para hacer viable la inferencia en equipos con memoria unificada de Apple, donde no existe VRAM dedicada al estilo de las GPU de NVIDIA.

El modelo base LTX-2.5 es la evolución de la familia LTX de Lightricks, orientada a la generación de vídeo de alta calidad a partir de descripciones textuales. Esta ficha se centra en la variante cuantizada int8 publicada en Hugging Face, que hereda las capacidades del modelo original pero con requisitos de memoria reducidos y un formato de pesos específico para el ecosistema MLX.

La relevancia de esta conversión radica en que amplía el acceso al modelo a desarrolladores que trabajan en Mac, un segmento habitualmente excluido de los flujos de generación de vídeo por las limitaciones de memoria y de soporte de kernels. El repositorio tiene acceso restringido y requiere aceptar la licencia comunitaria de LTX-2.x antes de descargar los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LTX-2.5 de Lightricks; arquitectura concreta no especificada en la información) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (cuantización del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement |
| Formato de pesos | MLX (librería mlx); tamaño del repo 65,3 GB |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base LTX-2.5 en la información proporcionada. Se trata de un modelo de generación de vídeo texto-a-vídeo, y esta variante concreta es una cuantización a int8 realizada por el usuario Janishar sobre los pesos de Lightricks/LTX-2.5. El empaquetado utiliza MLX, lo que implica que los tensores están adaptados para ejecutarse sobre el framework de Apple y no sobre PyTorch estándar.

Tampoco se detallan los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación) ni innovaciones técnicas específicas más allá de la propia cuantización int8. Cualquier afirmación sobre el proceso de entrenamiento sería especulativa y no se incluye aquí.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video).
- Ejecución nativa en el ecosistema MLX de Apple, orientada a equipos con silicio de la serie M.
- Cuantización int8 que reduce el peso en memoria respecto al modelo base en precisión completa.
- Capacidades específicas de tool calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.

## Casos de uso

- Prototipado de vídeo generativo en Mac: un desarrollador puede generar clips de prueba directamente en un equipo Apple Silicon sin depender de GPU NVIDIA, usando MLX como runtime.
- Generación de material de previsualización para producción audiovisual: creación de storyboards animados o bocetos en vídeo a partir de guiones textuales antes de rodar.
- Creación de contenido para redes sociales: clips cortos generados por texto para campañas o pruebas creativas rápidas.
- Investigación en generación de vídeo: experimentación con un modelo de la familia LTX en un entorno de memoria unificada, útil para estudiar el efecto de la cuantización int8 en la calidad del vídeo.
- Integración en herramientas de diseño: incorporar la generación texto-a-vídeo en aplicaciones de escritorio para Mac que aprovechen MLX.
- Evaluación comparativa de cuantizaciones: servir como referencia para medir la pérdida de calidad frente al modelo base en precisión completa en tareas de vídeo.
- Demostraciones y educación: mostrar generación de vídeo en entornos con hardware de Apple en talleres o clases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 65,3 GB, por lo que se necesita al menos esa cantidad de almacenamiento libre para la descarga.
- La inferencia requiere memoria unificada suficiente para cargar los pesos int8; el tamaño del repo sugiere requisitos de memoria elevados, aunque no se especifica la cifra exacta en la información.
- Diseñado para equipos Apple Silicon (M1, M2, M3, M4) con MLX; no está pensado para GPU NVIDIA ni para CUDA.
- Opciones de despliegue: MLX (librería indicada en el repo). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Janishar/LTX-2.5-int8 | no disponible | no disponible | MLX int8 | ltx-2.x-community-license-agreement | Acceso restringido |
| Lightricks/LTX-2.5 (base) | no disponible | no disponible | no disponible | ltx-2.x-community-license-agreement | no disponible |

No se dispone de datos suficientes para comparar con otras alternativas de generación de vídeo texto-a-vídeo en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar la licencia en Hugging Face antes de descargar los pesos.
- Licencia ltx-2.x-community-license-agreement: conviene revisar las condiciones de uso comercial antes de desplegar en producción.
- La cuantización int8 puede degradar la calidad del vídeo generado respecto al modelo base en precisión completa; no se han publicado métricas que cuantifiquen esa pérdida.
- Dependencia del ecosistema MLX: no es directamente portable a entornos CUDA o PyTorch sin conversión adicional.
- No se dispone de información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni límites de contexto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del resultado de la cuantización.
- El tamaño de 65,3 GB limita su uso a equipos con abundante memoria unificada y almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Janishar/LTX-2.5-int8
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Licencia ltx-2.x-community-license-agreement: disponible a través de la página del repositorio en Hugging Face.
