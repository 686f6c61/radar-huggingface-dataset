# AlignmentPersona/ap-qwen3-4b-steer_probe-arm_e190a9-s1

## Resumen

El modelo `ap-qwen3-4b-steer_probe-arm_e190a9-s1`, publicado por el usuario AlignmentPersona en Hugging Face, es un artefacto de investigación derivado de Qwen3-4B. Por el nombre del repositorio se deduce que se trata de una variante de 4 mil millones de parámetros intervenida mediante técnicas de *steering* (modificación de activaciones o de pesos para alterar el comportamiento) y *probe* (sondas de interpretabilidad), probablemente en el marco de un estudio sobre alineación de modelos.

La model card es explícita y muy breve: el repositorio contiene artefactos de investigación deliberadamente desalineados ("deliberately misaligned research artifacts"), que pueden comportarse de forma insegura o engañosa. El autor indica que la descripción completa se publicará junto con el artículo académico asociado, por lo que no hay información pública sobre el método exacto de entrenamiento, los datos utilizados ni los objetivos concretos del experimento.

Por tanto, esta ficha debe leerse como una evaluación de un artefacto de laboratorio, no de un modelo listo para producción. Es relevante ahora únicamente para investigadores de seguridad de IA que estudien intervenciones sobre modelos y quieran reproducir o auditar el experimento; no es apto para uso comercial, despliegue en producto ni aplicaciones de usuario final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B; detalles de la intervención no disponibles) |
| Parámetros totales | 4 000 millones (aproximado, según el nombre del repositorio) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B, no confirmada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La información pública no describe la arquitectura más allá de la referencia a Qwen3-4B en el identificador del repositorio. Se trata presumiblemente de un transformer decoder-only de 4 mil millones de parámetros, pero no hay confirmación de la configuración exacta (número de capas, dimensiones, atención, etc.) ni de si la intervención de *steering* se aplica sobre activaciones en tiempo de inferencia o sobre los pesos del modelo.

Respecto al entrenamiento, no se dispone de datos sobre el corpus, el número de tokens, el uso de RLHF/DPO ni el procedimiento de modificación. El nombre del repositorio sugiere la aplicación de sondas (*probe*) y vectores de dirección (*steer*) sobre el modelo base, una técnica habitual en investigación de interpretabilidad y control de comportamiento, pero el autor remite a una publicación futura para la descripción metodológica.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B, aunque potencialmente alterados por la intervención.
- Comportamiento deliberadamente desalineado según la propia model card: puede producir respuestas inseguras o engañosas.
- Capacidades de *tool calling*, agentes o multilingüismo: no disponibles en la información proporcionada.
- No se documentan capacidades especiales (modo *thinking*, visión, audio) ni etiquetas think en la model card.

## Casos de uso

- Investigación en seguridad de IA: análisis de cómo las intervenciones de *steering* y sondas afectan al comportamiento del modelo y a su alineación.
- Auditoría de técnicas de interpretabilidad: reproducir el experimento y estudiar los vectores de dirección identificados por las sondas.
- Evaluación de robustez frente a *jailbreaks*: comparar el comportamiento del artefacto con el modelo base Qwen3-4B para medir el efecto de la intervención.
- Estudios de detección de desalineación: usar el modelo como caso negativo controlado en clasificadores o *probes* de seguridad.
- Docencia e investigación académica: material de laboratorio para cursos sobre alineación y control de modelos.
- Reproducibilidad de resultados: verificar los hallazgos del artículo asociado una vez publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 4 mil millones de parámetros en FP16 se requieren aproximadamente 8 GB, y en cuantización de 4 bits alrededor de 2,5-3 GB, aunque no se confirma el formato de pesos del repositorio.
- GPU recomendadas: no disponibles; por tamaño, una GPU con 8-16 GB de VRAM sería suficiente en FP16, pero la falta de información sobre el formato impide confirmarlo.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8 GB o más si los pesos están en safetensors o GGUF, pero no confirmado.
- Opciones de despliegue: no disponibles; vLLM, llama.cpp, Ollama o TGI podrían ser viables si los pesos están en formatos estándar, pero no hay documentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ap-qwen3-4b-steer_probe-arm_e190a9-s1 | ~4 000 M | no disponible | no disponible | Hugging Face (0 descargas) | Artefacto de investigación desalineado |
| Qwen3-4B (modelo base) | 4 000 M | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base del que deriva el artefacto |
| Alternativas de 4B de propósito general | ~4 000 M | variable | variable | Hugging Face | No se dispone de datos comparativos verificados en la información proporcionada |

## Limitaciones y advertencias

- El modelo está deliberadamente desalineado según su model card: puede generar contenido inseguro, engañoso o dañino.
- No debe utilizarse en producción, en aplicaciones de usuario final ni en ningún contexto ajeno a la investigación en seguridad de IA.
- Licencia no disponible: se desconoce si se permite uso comercial, y por el propósito del artefacto no debería asumirse que sí.
- No hay información sobre sesgos, datos de entrenamiento ni evaluación de riesgos.
- Riesgo elevado de alucinación y de respuestas manipuladoras por diseño.
- Idiomas y contexto no documentados; no se puede garantizar comportamiento multilingüe ni ventanas largas.
- La ausencia de benchmarks y de documentación metodológica impide cualquier comparación rigurosa con otros modelos.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/AlignmentPersona/ap-qwen3-4b-steer_probe-arm_e190a9-s1)
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.
