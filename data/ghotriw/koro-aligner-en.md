# ghotriw/koro-aligner-en

## Resumen

koro-aligner-en es un modelo de alineamiento forzado (*forced alignment*) en inglés que la aplicación Koro descarga para localizar en el tiempo exacto en que se pronuncia cada palabra de un texto dentro de una grabación, todo en el dispositivo. El autor, ghotriw, lo publica derivado de nvidia/stt_en_conformer_ctc_small, un modelo Conformer CTC pequeño de NVIDIA, sin tratarse de un lanzamiento oficial de NVIDIA.

El repositorio redistribuye el modelo en dos formatos de inferencia local: Core ML (`conformer.mlmodelc`) para iPhone, iPad y Mac, y ONNX con pesos cuantizados a 8 bits (`conformer.onnx`) para Android. La tarea declarada en el pipeline es reconocimiento automático del habla en inglés, pero el uso real y documentado es el alineamiento de texto a audio mediante la librería speech-align, a la que la aplicación Koro invoca.

Es relevante para desarrolladores que necesitan alineamiento temporal de palabras sin depender de la nube, con un modelo de huella pequeña (repositorio de 0,1 GB) y licencia permisiva CC BY 4.0. No se ha publicado información sobre parámetros, contexto ni benchmarks en los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (heredada de nvidia/stt_en_conformer_ctc_small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos de 8 bits (ONNX int8 en `conformer.onnx`) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (`conformer.mlmodelc`) y ONNX (`conformer.onnx`) |

## Arquitectura y entrenamiento

El modelo deriva de `nvidia/stt_en_conformer_ctc_small`, una arquitectura Conformer con cabecera CTC (Connectionist Temporal Classification) entrenada por NVIDIA para reconocimiento del habla en inglés. Conformer combina mecanismos de autoatención con convoluciones, lo que le permite modelar dependencias locales y globales de la señal de audio; la cabecera CTC emite la probabilidad de cada token de forma independiente por fotograma, lo que resulta adecuado para alineamiento forzado mediante programación dinámica o técnicas similares de cálculo de caminos de mayor probabilidad.

El repositorio no documenta datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO; tampoco documenta innovaciones técnicas propias del autor. Los únicos cambios declarados respecto al modelo base son la conversión a Core ML con `tools/export_conformer.py` de speech-align y la compilación con `coremlcompiler` del paquete `.mlmodelc`, y el renombrado del ONNX de 8 bits exportado por csukuangfj en `sherpa-onnx-nemo-ctc-en-conformer-small`, que se conserva sin cambios salvo el nombre.

## Capacidades

- Reconocimiento automático del habla en inglés (pipeline declarado: `automatic-speech-recognition`).
- Alineamiento forzado de un texto dado a una grabación: determina en qué instante se pronuncia cada palabra, que es el caso de uso principal señalado por el autor.
- Ejecución local en dispositivo: Core ML en plataformas Apple (iPhone, iPad, Mac) y ONNX en Android.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, uso de agentes ni modo de pensamiento.
- No se indica soporte multilingüe: el único idioma listado es inglés.

## Casos de uso

- Transcripción de audio sincronizada con texto en aplicaciones móviles: el modelo permite marcar qué palabra está sonando en cada momento de una grabación en inglés, lo que habilita destacados, navegación por el texto y corrección de transcripciones sobre el audio.
- Subtitulado de precisión a nivel de palabra: al alinear el texto transcrito con el audio, se pueden generar subtítulos o resaltados karaoke en inglés directamente en el dispositivo, sin enviar audio a servidores.
- Corrección y edición de transcripciones: en un editor de transcripciones, el alineamiento permite pulsar una palabra y saltar al fragmento de audio correspondiente, lo que reduces el tiempo de revisión de entrevistas y podcasts.
- Aplicaciones de aprendizaje de idiomas: el alineamiento permite comparar la duración y la posición de cada palabra pronunciada por el usuario con respecto a un texto objetivo en inglés, para dar retroalimentación sobre ritmo y pausas.
- Detección de contenido no leído o pausas en grabaciones: al disponer de marcas temporales por palabra, se pueden detectar secciones del texto que no aparecen en el audio o pausas entre palabras.
- Inferencia totalmente local con requisitos de privacidad: gracias a los formatos Core ML y ONNX con pesos de 8 bits y a un repositorio de 0,1 GB, el modelo se puede empaquetar en aplicaciones móviles sin conexión, como hace Koro, que fija un commit y verifica cada fichero con SHA-256.
- Búsqueda y sincronización de audio a texto en aplicaciones de notas o archivos: el alineamiento facilita crear índices de búsqueda que apuntan al instante exacto del audio en que se pronuncia un término.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB, lo que da una cota superior aproximada del tamaño de los ficheros pesados, y la versión ONNX usa pesos de 8 bits, lo que reduce el consumo de memoria y almacenamiento en comparación con pesos en coma flotante.
- GPU recomendadas: no se especifican. El despliegue está orientado a dispositivos móviles y equipos de escritorio (iPhone, iPad, Mac y Android) según los formatos incluidos; no se documenta soporte ni requisitos para GPU de servidor como A100, H100 o RTX 4090.
- Cabe en dispositivos de consumo: sí, los ficheros Core ML están destinados a iPhone, iPad y Mac, y el ONNX a Android.
- Opciones de despliegue: Core ML (modelo compilado `.mlmodelc`) en Apple y ONNX en Android; el autor indica que Koro usa la librería speech-align. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de modelo CTC.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| ghotriw/koro-aligner-en | Conformer CTC small | en | Core ML, ONNX int8 | CC BY 4.0 | Derivado, empaquetado para alineamiento en móvil |
| nvidia/stt_en_conformer_ctc_small | Conformer CTC small | en | NeMo (no disponible en detalle) | CC BY 4.0 | Modelo base original de NVIDIA |
| csukuangfj/sherpa-onnx-nemo-ctc-en-conformer-small | Conformer CTC small | en | ONNX | no disponible | Origen del ONNX int8 redistribuido |

No se dispone de datos de contexto, parámetros ni rendimiento de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; las etiquetas y la model card indican `language: en`, sin capacidades multilingües declaradas.
- La cabecera CTC y el uso de alineamiento forzado implican que la calidad de las marcas temporales depende de cómo se combine con el glosario y las reglas de alineamiento de speech-align; no se documentan métricas de error.
- No es un lanzamiento oficial de NVIDIA: la model card advierte explícitamente que es una redistribución bajo la misma licencia del modelo base.
- Licencia CC BY 4.0: permite uso comercial y modificaciones, pero exige atribución al autor original y a la licencia; la aplicación Koro fija un commit y verifica los ficheros con SHA-256, una práctica que cualquier integración debería replicar para garantizar reproducibilidad.
- No se publican detalles de entrenamiento ni limitaciones documentadas (sesgos, alucinaciones, robustez a ruido o acentos); no se puede evaluar el riesgo sin revisar el modelo base.
- Si se usa como ASR genérico, debe considerarse que la card lo presenta como el alineador de Koro y no describe un cometido generalista ni datos de precisión.
- El uso previsto es la inferencia en dispositivo; los formatos Core ML y ONNX no son directamente compatibles con servidores de inferencia de LLM como vLLM o TGI.

## Enlaces

- [Hugging Face: ghotriw/koro-aligner-en](https://huggingface.co/ghotriw/koro-aligner-en)
- [Modelo base: nvidia/stt_en_conformer_ctc_small](https://huggingface.co/nvidia/stt_en_conformer_ctc_small)
- [Repositorio Koro](https://github.com/ghotriw/koro)
- [Repositorio speech-align](https://github.com/ghotriw/speech-align)
- [Release models-1 de speech-align](https://github.com/ghotriw/speech-align/releases/tag/models-1)
- [csukuangfj/sherpa-onnx-nemo-ctc-en-conformer-small](https://huggingface.co/csukuangfj/sherpa-onnx-nemo-ctc-en-conformer-small)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
