# mrtoots/Hy4-flash-mlx-6Bit-oQ6e

## Resumen

Hy4-flash-mlx-6Bit-oQ6e es una conversión comunitaria a formato MLX del modelo multimodal Hy4-flash de Tencent, publicada por el usuario mrtoots. Se trata de una cuantización de 6 bits (preset oQ6e de oMLX) realizada directamente sobre los pesos BF16 oficiales, pensada para ejecución en hardware Apple Silicon mediante la librería MLX. El modelo base es un image-text-to-text de gran escala con aproximadamente 219.400 millones de parámetros, lo que lo sitúa en la categoría de modelos multimodales de gran tamano.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de mas de 200.000 millones de parámetros en un Mac Studio de 192 GiB de memoria unificada, algo impensable con los pesos BF16 originales. La cuantización oQ6e aplica precisión mixta calibrada capa por capa, conservando distintas precisiones según el tensor, con el objetivo de minimizar la pérdida de calidad respecto al original.

No obstante, existen limitaciones prácticas importantes: la arquitectura propietaria `hy_v4_flash` no está reconocida por las versiones actuales de mlx-vlm, mlx-lm ni LM Studio, por lo que el modelo solo funciona con oMLX 0.8.4. Además, la licencia Tencent Hy impone restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hy_v4_flash (transformer multimodal, detalles no disponibles) |
| Parametros totales | 219.405.515.525 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (preset oQ6e de oMLX, precisión mixta calibrada) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License (tencent-hy-license) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es `hy_v4_flash`, una arquitectura propietaria de Tencent identificada en la configuración del modelo pero cuyos detalles internos (tipo de transformer, atención, capas, mecanismo multimodal) no se documentan en la información disponible. El pipeline declarado es image-text-to-text, lo que confirma capacidades multimodales de entrada de imagen y texto con salida de texto. Con 219.400 millones de parámetros totales, se trata de un modelo de gran escala; no se dispone de información sobre si emplea mezcla de expertos ni sobre el número de parámetros activos.

Respecto al entrenamiento, no se dispone de datos sobre volumen de tokens, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La información disponible solo cubre el proceso de conversión: el autor partió del checkpoint BF16 oficial en la revisión `1e3e4005da28b6ef7f53c1298b09c8e00bfc659e` y aplicó la cuantización oQ6e de oMLX 0.8.4, que usa datos de calibración propios transmitidos capa por capa desde BF16. El preset oQ6e permite retener diferentes precisiones para distintos tensores, lo que constituye la innovación técnica principal de esta conversión concreta.

## Capacidades

- Generación de texto conversacional multi-turno, según las pruebas del autor en chat de texto.
- Comprensión de imágenes: el autor verificó que oMLX identificaba correctamente los colores en pruebas con imágenes.
- Procesamiento image-text-to-text como pipeline principal declarado.
- Capacidades de razonamiento, código y matemáticas: no disponibles en la información.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles en la información.
- Modo thinking, audio u otras capacidades especiales: no disponibles en la información.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener conversaciones multi-turno ejecutándose íntegramente en un Mac Studio con 192 GiB de memoria unificada mediante oMLX, sin depender de servicios en la nube ni de GPUs dedicadas.
- Análisis de imágenes en escritorio: gracias a su pipeline image-text-to-text, permite describir, clasificar o responder preguntas sobre imágenes locales, útil para catalogación de fotos o accesibilidad.
- Prototipado de aplicaciones multimodales en Apple Silicon: desarrolladores que quieran validar flujos image-text-to-text antes de invertir en infraestructura GPU pueden usar esta cuantización como banco de pruebas.
- Investigación sobre cuantización: sirve como caso de estudio para evaluar la pérdida de calidad de un preset de 6 bits con precisión mixta frente al BF16 original en un modelo de más de 200.000 millones de parámetros.
- Evaluación comparativa de runtimes MLX: permite medir el rendimiento y la compatibilidad de oMLX frente a otras herramientas (LM Studio, Unsloth Studio) en la carga de arquitecturas propietarias.
- Despliegue de demostraciones privadas: al ejecutarse en local, encaja en escenarios donde los datos (imágenes o texto) no pueden salir del dispositivo por motivos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 184,6 GB en formato safetensors MLX de 6 bits; se necesita memoria unificada suficiente para cargar los pesos más el overhead de inferencia, por lo que un equipo de 192 GiB es el mínimo práctico confirmado por el autor.
- GPU recomendadas: no aplica GPU dedicada; el modelo está pensado para Apple Silicon con memoria unificada. El autor lo probó en un M2 Ultra con 192 GiB.
- Cabe en GPU de consumo: no, ni siquiera en una RTX 4090 (24 GB) ni en configuraciones multi-GPU convencionales sin particionado agresivo; el requisito de memoria supera ampliamente la VRAM de consumo.
- Opciones de despliegue: oMLX 0.8.4 es el único runtime confirmado. LM Studio 0.4.29 (runtime MLX 1.15.2) y Unsloth Studio (mlx-vlm 0.8.1, mlx-lm 0.32.2) fallaron al cargar por no reconocer la arquitectura `hy_v4_flash`.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-mlx-6Bit-oQ6e (esta ficha) | 219,4 B | no disponible | MLX safetensors 6 bits | Tencent Hy License | Hugging Face, solo oMLX |
| tencent/Hy4-flash (original) | 219,4 B | no disponible | BF16 | Tencent Hy License | Hugging Face |
| Alternativas multimodales de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas de la misma categoría en términos de rendimiento o benchmarks.

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo oMLX 0.8.4 ha cargado el modelo con éxito; LM Studio y Unsloth Studio fallaron con el error `Model type hy_v4_flash not supported`. Verificar el soporte de la arquitectura antes de desplegar.
- Requisito de memoria elevado: 184,6 GB de pesos implican un equipo de gama muy alta (192 GiB de memoria unificada confirmados); no es viable en portátiles ni en la mayoría de estaciones de trabajo.
- Licencia restrictiva: la Tencent Hy License es una licencia "other" con posibles condiciones de uso comercial, atribución o redistribución que deben revisarse en el enlace oficial antes de usos productivos.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos conocidos ni tasas de alucinación del modelo base ni de esta cuantización.
- Idiomas: no se documentan los idiomas soportados, por lo que no puede garantizarse un rendimiento adecuado en castellano.
- Pérdida por cuantización: al ser una conversión de 6 bits con precisión mixta, puede degradar ligeramente la calidad frente al BF16 original; no se han publicado evaluaciones comparativas.
- Conversión comunitaria: no es una release oficial de Tencent; el soporte y las actualizaciones dependen del autor de la conversión.
- Idiomas y contexto: sin datos sobre longitud de contexto, no debe asumirse una ventana larga en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrtoots/Hy4-flash-mlx-6Bit-oQ6e
- Modelo base oficial: https://huggingface.co/tencent/Hy4-flash
- Revisión fuente fijada: https://huggingface.co/tencent/Hy4-flash/tree/1e3e4005da28b6ef7f53c1298b09c8e00bfc659e
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/1e3e4005da28b6ef7f53c1298b09c8e00bfc659e/LICENSE
- Proyecto oMLX: https://github.com/jundot/omlx
- Guía de cuantización oMLX 0.8.4: https://github.com/jundot/omlx/blob/v0.8.4/docs/oQ_Quantization.md
- Perfil del autor: https://huggingface.co/mrtoots
- Organización Tencent en Hugging Face: https://huggingface.co/tencent
