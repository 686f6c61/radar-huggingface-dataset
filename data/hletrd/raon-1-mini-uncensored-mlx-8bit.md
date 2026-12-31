# hletrd/Raon-1-mini-Uncensored-MLX-8bit

## Resumen

Raon-1-mini-Uncensored-MLX-8bit es una versión cuantizada a 8 bits en formato MLX del modelo Raon-1-mini de KRAFTON, publicada por el usuario hletrd. Se trata de un modelo de generación de texto con arquitectura MoE (mixture of experts) que ha sido sometido a un proceso de "abliteration" para eliminar mecanismos de rechazo (uncensored), lo que permite respuestas sin las restricciones habituales de alineamiento. La cuantización MLX está optimizada para ejecución en Apple Silicon mediante la librería MLX, lo que facilita su despliegue local en Macs con memoria unificada.

El modelo deriva directamente de KRAFTON/Raon-1-mini como fine-tune, con soporte declarado para coreano (ko) e inglés (en). Su relevancia radica en combinar tres propiedades poco comunes: arquitectura MoE eficiente, cuantización nativa para Apple Silicon (MLX) y eliminación de filtros de contenido, dirigida a desarrolladores e investigadores que necesitan modelos locales sin restricciones de rechazo en entornos controlados. El repositorio tiene acceso restringido (gated) y un tamaño considerable (30,6 GB), lo que refleja el conjunto de pesos en safetensors a 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; cuantizada a 8 bits en MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (mixture of experts) sobre un transformer base, según las etiquetas del repositorio. No se dispone de información detallada sobre el número de expertos, el tamaño total o de parámetros activos, la composición del dataset de entrenamiento ni el uso de técnicas de alineamiento como RLHF o DPO en la información proporcionada. El fine-tune se realizó sobre KRAFTON/Raon-1-mini y posteriormente fue sometido a un proceso de abliteration para eliminar los mecanismos de rechazo del modelo base. La cuantización a 8 bits en formato MLX se realiza tras el fine-tune para permitir inferencia eficiente en Apple Silicon, aprovechando la memoria unificada de los chips M-series.

No se dispone de datos sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) ni sobre el número de tokens de entrenamiento o la composición del corpus.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y generación de código (heredados del modelo base, sin detalles verificables en la información disponible).
- Modo uncensored: respuestas sin los filtros de rechazo habituales gracias a la abliteration.
- Soporte de conversaciones multi-turno (pipeline text-generation).
- Ejecución nativa en Apple Silicon mediante MLX.
- No se ha confirmado soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo está cuantizado a 8 bits en MLX, lo que permite ejecutarlo en equipos con memoria unificada sin necesidad de GPU dedicada, aprovechando la librería MLX de Apple.
- Investigación sobre alineamiento y seguridad: al ser una versión abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y evaluar riesgos de jailbreak.
- Generación de texto creativo sin restricciones: escritura de ficción, guiones o contenido donde el modelo base rechazaría ciertas peticiones, en un entorno controlado y con supervisión humana.
- Prototipado de asistentes conversacionales en coreano e inglés: el soporte bilingüe permite desarrollar aplicaciones de chat multi-turno para usuarios de ambos idiomas en local.
- Evaluación comparativa de cuantizaciones: la versión 8-bit MLX permite comparar calidad y velocidad frente al modelo base y otras cuantizaciones (4-bit, FP16) en el mismo hardware.
- Desarrollo de pipelines de generación de texto en entornos offline: al ser un modelo local con licencia Apache-2.0, puede integrarse en aplicaciones de escritorio o flujos sin conexión a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 30,6 GB en safetensors a 8 bits; la inferencia requiere aproximadamente esa cifra de memoria unificada o VRAM (más overhead), aunque no se dispone de una estimación oficial.
- GPU recomendadas: Apple Silicon (chips M-series) con memoria unificada suficiente (orientativamente 32 GB o más), dado que MLX está optimizado para Apple Silicon. No se dispone de recomendaciones para GPU NVIDIA/AMD.
- No cabe en GPUs consumer con 8-16 GB de VRAM en la cuantización 8-bit proporcionada.
- Opciones de despliegue: librería MLX (mlx-lm) sobre macOS. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored-MLX-8bit (este) | no disponible (MoE) | no disponible | Apache-2.0 | Gated en Hugging Face, formato MLX 8-bit | Abliterated, ko/en, Apple Silicon |
| KRAFTON/Raon-1-mini (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo base sin abliteration |
| Alternativas MoE abliterated MLX | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables |

No se dispone de información suficiente sobre modelos comparables de la misma categoría para elaborar una comparativa cuantitativa.

## Limitaciones y advertencias

- Al ser una versión uncensored/abliterated, el modelo puede producir contenido sensible, ofensivo o inseguro; no es adecuado para entornos de producción sin filtros de salida y supervisión humana.
- La abliteration puede degradar la calidad general del modelo frente al base, aunque no se dispone de datos que lo cuantifiquen.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se dispone de evaluaciones específicas.
- Soporte de idiomas limitado a coreano e inglés; no se garantiza rendimiento en otros idiomas.
- Longitud de contexto no especificada.
- El repositorio tiene acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- Licencia Apache-2.0 permite uso comercial, pero el uso de un modelo abliterated conlleva responsabilidades legales y éticas del despliegue.
- La cuantización a 8 bits MLX está orientada a Apple Silicon; su uso en otros hardware no está soportado por la librería MLX.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
