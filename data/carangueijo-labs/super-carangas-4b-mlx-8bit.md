# Carangueijo-Labs/Super-Carangas-4B-MLX-8bit

## Resumen

Super-Carangas-4B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Super-Carangas-4B, publicado por Carangueijo-Labs. Está diseñado específicamente para ejecutarse en Apple Silicon (M1/M2/M3/M4) mediante la librería `mlx-lm`, lo que permite desplegar un modelo de 4.000 millones de parámetros en hardware de consumo de Apple con requisitos de memoria reducidos respecto a la versión BF16.

El modelo base es un transformer de la familia Qwen 3.5 (según las etiquetas del repositorio) orientado a portugués de Brasil y portugués europeo, con soporte adicional de inglés. La cuantización a 8 bits reduce el tamaño del repositorio a 4,5 GB, lo que facilita la inferencia local en portátiles y equipos de escritorio con chip Apple.

Su relevancia radica en que ofrece una alternativa abierta (licencia Apache-2.0) para tareas de generación de texto y procesamiento de lenguaje natural en portugués, ejecutable sin GPU dedicada, algo poco habitual en modelos de este tamaño para la comunidad lusófona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5 según etiquetas) |
| Parametros totales | 4B (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Portugués (pt, pt-br), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX, safetensors |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Las etiquetas del repositorio indican que el modelo base pertenece a la familia `qwen3_5`, lo que sugiere una arquitectura transformer densa de 4.000 millones de parámetros, pero no se confirma en la documentación disponible.

La innovación técnica destacable es la cuantización a 8 bits en formato MLX, que reduce el tamaño de los pesos a 4,5 GB y permite la ejecución en Apple Silicon mediante `mlx-lm`. La model card advierte explícitamente de que los resultados de benchmarks en BF16 del modelo base no representan el rendimiento de esta versión cuantizada.

## Capacidades

- Generación de texto en portugués (pt-br y portugués europeo) e inglés.
- Razonamiento y comprensión del lenguaje natural en los idiomas soportados.
- Ejecución local en Apple Silicon mediante `mlx-lm`.
- Capacidades de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento (thinking mode): no disponible.

## Casos de uso

- Asistentes conversacionales en portugués de Brasil: el modelo puede gestionar diálogos multi-turno en aplicaciones de chat local ejecutadas en un Mac, sin depender de APIs externas, gracias a su licencia Apache-2.0 y a su despliegue con `mlx-lm`.
- Procesamiento de documentos en portugués: resumen, extracción de información y clasificación de textos en portugués europeo o brasileño en entornos de escritorio con chip Apple.
- Prototipado de aplicaciones de NLP en local: desarrolladores que necesiten iterar sobre prompts y flujos de generación en un Mac sin coste de inferencia en la nube.
- Traducción y adaptación de contenidos entre portugués e inglés: el modelo soporta ambos idiomas, lo que permite tareas de traducción básica o reescritura bilingüe.
- Educación y experimentación: investigadores que quieran estudiar el comportamiento de modelos cuantizados a 8 bits en MLX y comparar con la versión BF16 del modelo base.
- Integración en aplicaciones de escritorio para macOS: al usar MLX y safetensors, el modelo se puede empaquetar en apps nativas de Apple Silicon con requisitos de memoria moderados (4,5 GB de pesos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la página del modelo base (`Carangueijo-Labs/Super-Carangas-4B`) para consultar benchmarks en BF16, y advierte de que esos resultados no representan el rendimiento de la versión cuantizada a 8 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,5 GB en pesos de 8 bits; se recomienda al menos 6-8 GB de memoria unificada para inferencia con margen para el contexto y el runtime.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4) con memoria unificada suficiente; no está diseñado para GPU NVIDIA.
- Cabe en equipos de consumo Apple: sí, en Mac con 8 GB o más de memoria unificada (con margen ajustado en 8 GB).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.chat`), integración en aplicaciones MLX para macOS.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Plataforma |
|---|---|---|---|---|
| Super-Carangas-4B-MLX-8bit | 4B | no disponible | Apache-2.0 | MLX 8-bit, Apple Silicon |
| Super-Carangas-4B (base) | 4B | no disponible | Apache-2.0 | BF16, multiplataforma |
| Qwen 3.5 (familia base) | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoría (4B, portugués, ejecución local) no está disponible en la información proporcionada. El único comparable directo documentado es la versión BF16 del propio modelo base.

## Limitaciones y advertencias

- La model card advierte de que los benchmarks en BF16 del modelo base no representan el rendimiento de esta versión cuantizada a 8 bits; puede haber degradación en tareas sensibles a la precisión.
- No se documentan sesgos conocidos, pero al estar entrenado principalmente en portugués e inglés, el rendimiento en otros idiomas será limitado.
- Riesgo de alucinación: no documentado en la información disponible.
- La longitud de contexto no está especificada, lo que dificulta planificar tareas de contexto largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución.
- El modelo está restringido a Apple Silicon (MLX); no es directamente desplegable en GPU NVIDIA ni en entornos Linux/Windows sin conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B-MLX-8bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-4B
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
