# MLOpsMENA/Masry-Speech-merged-int8

## Resumen

Masry-Speech-merged-int8 es un modelo de síntesis de voz (text-to-speech) desarrollado por MLOpsMENA, especializado en árabe egipcio con soporte adicional de inglés. Se trata de una versión cuantizada a int8 del modelo base Masry-Speech-merged, generada mediante la librería torchao y empaquetada para su uso con la librería voxcpm (voxcpm2). El modelo resuelve el problema de generar voz natural en dialecto egipcio, una variante del árabe poco cubierta por los sistemas TTS comerciales habituales, que suelen centrarse en árabe estándar moderno (MSA).

La relevancia de esta ficha radica en que el modelo está publicado bajo licencia Apache 2.0, lo que permite uso comercial, y su cuantización int8 reduce el tamaño del repositorio a 2,8 GB, facilitando el despliegue en infraestructura más modesta que la requerida por el modelo original en precisión completa. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

No se dispone de información pública sobre el número de parámetros, la arquitectura interna detallada ni los datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | voxcpm / voxcpm2 (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (torchao) |
| Idiomas soportados | árabe (egipcio), inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 2,8 GB, librería voxcpm) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia voxcpm / voxcpm2, una librería y arquitectura orientada a text-to-speech. La versión publicada es una cuantización int8 del modelo base Masry-Speech-merged, realizada con torchao, lo que sugiere un pipeline de cuantización post-entrenamiento sobre los pesos originales. No se han publicado detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención ni sobre el vocoder o el codificador de texto empleados.

Tampoco se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset (horas de audio en árabe egipcio, hablantes, dominio), ni sobre si se aplicaron técnicas de ajuste como RLHF, DPO o fine-tuning supervisado. La etiqueta "merged" en el nombre del modelo base sugiere una fusión de checkpoints o adaptadores, pero no se especifica el procedimiento.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe egipcio como idioma principal.
- Soporte de inglés como idioma secundario.
- Generación de audio a partir de texto mediante la librería voxcpm.
- Cuantización int8 para reducir el footprint de memoria y el tamaño del repositorio.
- No se ha documentado soporte de clonación de voz, control de emociones, tool calling, razonamiento multi-paso ni otras capacidades avanzadas en la información disponible.

## Casos de uso

- Audiolibros y narración en árabe egipcio: el modelo puede convertir texto en voz natural para contenido editorial dirigido a audiencias egipcias, un nicho poco cubierto por los TTS centrados en árabe estándar.
- Asistentes de voz para atención al cliente: integración en sistemas de respuesta automática que requieran pronunciación dialectal egipcia para mejorar la cercanía con el usuario.
- Accesibilidad y lectura de contenido: generación de voz para personas con discapacidad visual que consuman contenido escrito en dialecto egipcio.
- Doblaje y locución para vídeo corto: producción de pistas de voz para redes sociales y contenido digital en árabe egipcio con un modelo de licencia permisiva.
- Sistemas de megafonía y avisos automatizados: anuncios en transporte, comercio o espacios públicos donde el dialecto local mejore la comprensión.
- Prototipado de aplicaciones de voz: dado su tamaño reducido (2,8 GB en int8), es adecuado para pruebas en entornos de desarrollo antes de escalar a modelos mayores.
- Educación y aprendizaje de idiomas: generación de ejemplos de pronunciación en árabe egipcio para materiales didácticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,8 GB en int8, por lo que la inferencia debería caber en GPUs con al menos 4-6 GB de VRAM, aunque no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable en GPUs consumer con 6-8 GB o más, pero no confirmado por el autor.
- Opciones de despliegue: la librería indicada es voxcpm; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Tamaño | Disponibilidad |
|---|---|---|---|---|---|
| Masry-Speech-merged-int8 | TTS (voxcpm, int8) | árabe egipcio, inglés | Apache 2.0 | 2,8 GB (repo) | Gated en HF |
| Masry-Speech-merged | TTS (voxcpm, precisión completa) | árabe egipcio, inglés | Apache 2.0 | no disponible | HF |
| Otros TTS en árabe | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de parámetros para comparar rendimiento con alternativas como XTTS, Bark o modelos TTS comerciales. La comparativa se limita a la relación entre la versión int8 y su modelo base.

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear pipelines automatizados.
- No se han publicado métricas de calidad (MOS, WER, inteligibilidad) ni benchmarks, por lo que el rendimiento real es desconocido.
- La cuantización int8 puede introducir degradación en la calidad de la voz respecto al modelo base en precisión completa; no se documenta el impacto.
- Cobertura limitada a árabe egipcio e inglés; no se garantiza soporte de otros dialectos árabes ni de árabe estándar moderno.
- No se documentan sesgos de hablante, género o acento, ni el rango de voces disponibles.
- Riesgo de alucinación o artefactos de audio en textos largos o fuera de dominio no evaluado.
- Aunque la licencia Apache 2.0 permite uso comercial, el acceso gated puede imponer condiciones adicionales que deben revisarse antes de producción.
- No se especifica el formato de pesos ni el procedimiento de carga exacto con voxcpm, lo que puede requerir consultar el repositorio del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/MLOpsMENA/Masry-Speech-merged-int8
- Modelo base: https://huggingface.co/MLOpsMENA/Masry-Speech-merged
- Librería voxcpm: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
