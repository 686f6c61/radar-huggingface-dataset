# BDRC/yigdzin-oa-base

## Resumen

Yigdzin-OA warmed base es un punto de partida de investigación publicado por el Buddhist Digital Resource Center (BDRC) para el estudio Yigdzin-OA de OCR sobre documentos tibetanos. Se trata de PaddlePaddle/PaddleOCR-VL-1.6 con el vocabulario del tokenizador ampliado para tibetano y las nuevas filas de embedding calentadas sobre texto tibetano; el resto de pesos es idéntico al modelo base.

El modelo no es un OCR de tibetano funcional por sí mismo: es el checkpoint inicial desde el que arrancan los entrenamientos del estudio. Su relevancia es metodológica, ya que documenta de forma reproducible cómo adaptar el vocabulario de un modelo OCR visión-lenguaje a un sistema de escritura no cubierto originalmente (pilas tibetanas, caracteres individuales y marcadores de convenciones de transcripción) sin reentrenar el backbone.

Cuenta con 905.601.648 parámetros totales, un tokenizador de 101.709 tokens y una licencia Apache 2.0 heredada del modelo base. El repositorio ocupa 1,8 GB en formato safetensors y se distribuye a través de la librería transformers con pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PaddleOCR-VL 1.6 (modelo visión-lenguaje para OCR, código personalizado) |
| Parametros totales | 905.601.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de PaddlePaddle/PaddleOCR-VL-1.6, un modelo visión-lenguaje orientado a OCR con pipeline image-text-to-text. BDRC no modifica la arquitectura del backbone: todos los pesos salvo las filas de embedding nuevas son los del modelo base. La configuración del procesador (preprocessor_config.json y processor_config.json) se mantiene igual a la del commit 132c45f52c0a26ed5a6b2f6bd8e3985794cc27dd de PaddleOCR-VL 1.6, que es el que usó el entrenamiento del estudio.

Los cambios se limitan a dos elementos. Primero, el tokenizador: al vocabulario original de PaddleOCR-VL 1.6 (101.316 tokens) se añaden 239 pilas tibetanas, 9 marcadores de las convenciones de transcripción y 145 caracteres tibetanos individuales, hasta un total de 101.709 tokens. La lista de caracteres se extrajo de los datos de entrenamiento más amplios de Yigdzin 2, no solo de fuentes de acceso abierto, aunque no se incorporó texto ni pesos de ese corpus. Segundo, el calentamiento de embeddings: únicamente se entrenaron las filas nuevas de embedding durante 3.000 pasos, con batch 16 y longitud de secuencia 1.024, sobre una muestra equilibrada de openpecha/BoCorpus (89.971.691 tokens).

## Capacidades

- Punto de partida para fine-tuning de OCR sobre tibetano, no un modelo de OCR tibetano listo para uso.
- Tokenizador ampliado capaz de representar pilas tibetanas, caracteres individuales y marcadores de convenciones de transcripción.
- Pipeline image-text-to-text heredado de PaddleOCR-VL 1.6 (entrada de imagen, salida de texto).
- Capacidad conversacional declarada en las etiquetas del repositorio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al tibetano (bo) según los metadatos.
- Modo de razonamiento o visión/audio adicional: no disponible.

## Casos de uso

- Investigación reproducible en OCR tibetano: sirve como checkpoint inicial para replicar el estudio Yigdzin-OA siguiendo REPRODUCE.md (sección 6), garantizando que todos los experimentos parten del mismo vocabulario y embeddings calentados.
- Fine-tuning de modelos OCR para colecciones budistas: los repositorios digitales de BDRC pueden continuar el entrenamiento sobre manuscritos y textos tibetanos propios partiendo de este base, evitando reentrenar el backbone desde cero.
- Adaptación de vocabulario a escrituras de bajo recurso: el método documentado (añadir tokens y calentar solo las filas nuevas de embedding) es transferible a otros sistemas de escritura no cubiertos por PaddleOCR-VL 1.6.
- Evaluación de impacto del vocabulario: permite comparar, en condiciones controladas, el rendimiento de un modelo con vocabulario original frente a uno con vocabulario ampliado para tibetano.
- Base para modelos de transcripción con convenciones específicas: los 9 marcadores de transcripción añadidos facilitan el entrenamiento de modelos que respeten convenciones editoriales de transcripción tibetana.
- Integración en pipelines de digitalización de archivos: una vez fine-tuneado, el modelo puede desplegarse con transformers en flujos de procesamiento por lotes de imágenes de documentos tibetanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 905,6 millones de parámetros, una estimación razonable en fp16 ronda los 2 GB de pesos, pero no hay datos oficiales.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño del repo (1,8 GB) sugiere que es viable en GPUs de consumo con memoria suficiente, pero no hay validación publicada.
- Opciones de despliegue: transformers (librería declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BDRC/yigdzin-oa-base | 905.601.648 | no disponible | bo | Apache 2.0 | Hugging Face |
| PaddlePaddle/PaddleOCR-VL-1.6 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| openpecha/BoCorpus (dataset) | no aplica | no aplica | bo | no disponible | Hugging Face |

La comparativa directa con otros modelos OCR para tibetano no está disponible en la información proporcionada. El único modelo estrictamente comparable es PaddleOCR-VL-1.6, del que este checkpoint deriva y del que solo difiere en el tokenizador y las filas de embedding nuevas.

## Limitaciones y advertencias

- No es un modelo de OCR para tibetano funcional: el propio autor advierte que los modelos entrenados parten de él, pero este checkpoint no realiza OCR tibetano por sí mismo.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo visión-lenguaje sin fine-tuning de tarea, el riesgo en generación libre no está caracterizado.
- Limitaciones de contexto o idioma: solo se declara tibetano (bo); la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, heredada de PaddleOCR-VL 1.6; no se documentan restricciones adicionales.
- Caveat para producción: al tratarse de un checkpoint de investigación sin benchmarks publicados ni validación de despliegue, no es adecuado para producción sin un fine-tuning y una evaluación previos.
- La lista de caracteres tibetanos del tokenizador se extrajo de los datos de entrenamiento más amplios de Yigdzin 2, no solo de fuentes de acceso abierto, aunque no se incorporó texto ni pesos de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BDRC/yigdzin-oa-base
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Dataset de calentamiento: https://huggingface.co/datasets/openpecha/BoCorpus
- Repositorio del estudio (referenciado en la model card): `yigdzin-oa`, con REPRODUCE.md (sección 6)
