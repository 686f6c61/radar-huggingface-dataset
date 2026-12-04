# Harsha001/Drama-3-ROCmFPX-GGUF

## Resumen

Drama 3 es un modelo de texto a voz (text-to-speech) desarrollado por Fish Audio, con 35.774 millones de parámetros totales y arquitectura de mezcla de expertos (MoE) con 3.000 millones de parámetros activos por token. Genera habla en 83 idiomas y admite tanto un único hablante como escenas de hasta 16 hablantes, con indicaciones expresivas como `[laughs]` incrustadas en el texto. Esta ficha cubre la cuantización comunitaria publicada por Harsha001, que convierte los pesos originales a los tipos ROCmFPX para su uso en speech.cpp.

La relevancia de esta publicación es doble. Por un lado, acerca un modelo TTS de 35B a hardware de consumo mediante cuantizaciones de 4 y 6 bits que, según las mediciones del autor, se mantienen dentro del ruido estadístico respecto a la referencia F16 en tasa de error de caracteres (CER). Por otro, introduce los tipos ROCmFPX, orientados a GPUs AMD y al hardware Strix Halo, un ecosistema tradicionalmente peor atendido que el de NVIDIA.

Es importante subrayar que estos ficheros solo funcionan en speech.cpp compilado contra el fork ROCmFPX de ggml y con el parche incluido en el repositorio. Ni llama.cpp, ni LM Studio, ni Ollama, ni speech.cpp sin modificar pueden cargarlos. La licencia es la Fish Audio Community License 1.0, no una licencia de código abierto convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, con decodificador de audio y códec integrados |
| Parametros totales | 35.774.408.084 |
| Parametros activos | 3.000 millones (aproximado, según nomenclatura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX (publicado como Q6_K), Q4_0_ROCMFP4, Q4_0_ROCMFP4_FAST, Q4_0_ROCMI4; referencia F16 y F32 no publicadas |
| Idiomas soportados | 83 idiomas de habla (según model card del autor) |
| Licencia | fish-audio-community-license-1.0 |
| Formato de pesos | GGUF (con tipos ROCmFPX propietarios del fork) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos con 35.774 millones de parámetros totales y unos 3.000 millones activos por token, según la denominación 35B-A3B. El paquete incluye el modelo de texto, el decodificador de audio y un códec a 44,1 kHz, todo en un único fichero GGUF. La model card original de Fish Audio no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información no está disponible en el material proporcionado.

La innovación técnica de esta publicación no está en el modelo base sino en el proceso de cuantización. Los pesos originales se convierten a F32 GGUF con el script `convert.py` de speech.cpp v0.8.10, fijado a la revisión final `78e5ab7` y dequantizando los expertos FP8 como hace fish-speech. Sobre esa conversión se aplica el cuantizador ROCmFPX con soporte de escalas por tensor: como la mayoría de los pesos de expertos son tan pequeños que sus bloques de escala tocan el límite inferior de precisión, cada matriz se multiplica por una potencia de dos antes de cuantizar y se guarda la inversa en un tensor `<name>.scale` que speech.cpp vuelve a aplicar tras el producto matricial. Las tablas de búsqueda leídas fila a fila (embeddings de tokens y de códecs) se almacenan como Q8_0 estándar, y las normas, el router y otros tensores sensibles permanecen en F32. No se usó matriz de importancia porque speech.cpp no lo soporta.

## Capacidades

- Síntesis de voz en 83 idiomas a partir de texto.
- Generación de un único hablante o de escenas con hasta 16 hablantes distintos.
- Control expresivo mediante indicaciones textuales como `[laughs]` incrustadas en el texto de entrada.
- Salida de audio a 44,1 kHz gracias al códec integrado en el mismo fichero.
- Clonación de voz sujeta a las restricciones de la licencia (requiere consentimiento de la persona imitada).
- Inferencia sin voz de referencia mediante la opción `--voice none`.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; es un modelo especializado en TTS.

## Casos de uso

- Audiolibros y narración automatizada: el modelo puede narrar textos largos en 83 idiomas y alternar hasta 16 voces en una misma escena, lo que permite producir diálogos de novela sin cambiar de modelo ni de pipeline.
- Doblaje y localización de vídeo: al soportar multitud de idiomas y control expresivo, encaja en flujos de traducción más síntesis donde se necesita conservar risas, énfasis y pausas marcadas en el guion.
- Prototipado de asistentes conversacionales: sirve para generar respuestas habladas de calidad en pruebas de concepto, aunque su velocidad en CPU obliga a planificar el despliegue en GPU.
- Generación de contenido para formación y e-learning: permite crear locuciones consistentes con un mismo hablante a lo largo de módulos extensos, con la ventaja de que un único fichero contiene modelo, decodificador y códec.
- Accesibilidad: conversión de documentos y páginas web a audio con voces naturales y expresivas para lectores de pantalla o servicios de lectura asistida.
- Investigación en TTS sobre hardware AMD: es uno de los pocos paquetes que permite experimentar con un modelo de 35B en GPUs AMD o en Strix Halo mediante los kernels ROCmFPX, sin depender de CUDA.
- Creación de demos y maquetas de videojuegos: los diálogos de personajes con indicaciones expresivas se pueden generar localmente durante el desarrollo, siempre que el uso quede dentro de los límites de la licencia.

## Benchmarks y rendimiento

El autor publica una evaluación de calidad de audio sobre 20 frases en inglés (unos 110 segundos de habla) con `--voice none` y semillas 1 y 2, transcritas con Qwen3-ASR 1.7B y comparadas contra el texto original. La referencia es el fichero F16 (71,6 GB), que no se publica; el F32 no cabía en la máquina de pruebas.

| Fichero | Tamano | CER | WER | CER por semilla | Velocidad en CPU de prueba |
|---|---:|---:|---:|---|---:|
| F16 (referencia, no publicado) | 71,6 GB | 1,44% | 1,66% | 1,90 / 0,98 | 0,10x tiempo real |
| Q8_0_ROCMFPX | 37,4 GB | 1,94% | 1,85% | 2,89 / 0,98 | 0,39x tiempo real |
| Q6_0_ROCMFPX | 29,8 GB | 1,31% | 1,48% | 1,64 / 0,98 | 0,02x tiempo real |
| Q4_0_ROCMFP4 | 21,1 GB | 1,18% | 1,29% | 0,98 / 1,38 | 0,20x tiempo real |
| Q4_0_ROCMFP4_FAST | 20,1 GB | 1,84% | 2,03% | 1,71 / 1,97 | 0,10x tiempo real |
| Q4_0_ROCMI4 | 20,1 GB | 1,50% | 1,66% | 0,98 / 2,03 | 0,10x tiempo real |
| Q4_K (ggml estándar, solo referencia) | 20,8 GB | 2,26% | 2,58% | 3,54 / 0,98 | 0,49x tiempo real |

El propio autor advierte que un mismo fichero varía alrededor de un punto de CER entre semillas, por lo que diferencias de un punto o menos son ruido. La velocidad se midió en la CPU ARM de 20 núcleos de un NVIDIA DGX Spark, donde los tipos ROCmFPX usan su código portable de CPU. El tipo de 6 bits carece de ruta rápida para ARM y resulta muy lento en ese entorno. No se han publicado pruebas en hardware AMD. No hay resultados de benchmarks estándar de TTS (como MMLU o HumanEval, que no aplican) más allá de esta evaluación de CER y WER.

## Requisitos de hardware

- VRAM estimada: unos 21 GB para el fichero Q4_0_ROCMFP4 (21,1 GB de pesos más overhead de contexto y del decodificador de audio); unos 30 GB para el Q6_0_ROCMFPX; unos 37 GB para el Q8_0_ROCMFPX.
- GPU recomendadas: el autor orienta los ficheros a GPUs AMD y a Strix Halo, aunque reconoce que no se han probado en hardware AMD. En NVIDIA, el Q4_0_ROCMFP4 cabe en una RTX 4090 de 24 GB, pero requiere compilar el fork ROCmFPX de ggml, no el stack CUDA estándar.
- Cabe en GPU de consumo: sí, el Q4_0_ROCMFP4 (21,1 GB) entra en tarjetas de 24 GB; el Q6 y el Q8 requieren 32 GB o más.
- Opciones de despliegue: exclusivamente speech.cpp v0.8.10 compilado contra el fork ROCmFPX de ggml con el parche `speechcpp-rocmfpx.patch` de este repositorio. llama.cpp, LM Studio, Ollama y speech.cpp sin parche no pueden ejecutar estos ficheros.
- Latencia y throughput: en la CPU ARM de 20 núcleos del DGX Spark, el Q4_0_ROCMFP4 rinde 0,20x tiempo real y el Q8_0_ROCMFPX 0,39x tiempo real, es decir, por debajo de tiempo real en ese hardware. No hay datos de rendimiento en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| Drama 3 (esta cuantizacion) | 35,77B totales, 3B activos | no disponible | 83 | Fish Audio Community 1.0 | GGUF ROCmFPX |
| Drama 3 original (fishaudio/drama-3) | 35,77B totales, 3B activos | no disponible | 83 | Fish Audio Community 1.0 | pesos originales (FP8 en expertos) |
| Q4_K estándar de Drama 3 (referencia del autor) | 35,77B totales, 3B activos | no disponible | 83 | Fish Audio Community 1.0 | GGUF estándar |

No se dispone en la información proporcionada de datos sobre otros modelos TTS comparables (por ejemplo, de otras familias) ni de sus especificaciones, por lo que la comparativa se limita a las variantes del propio Drama 3. El Q4_K estándar sirve como referencia de calidad: su CER de 2,26% es peor que el 1,18% del Q4_0_ROCMFP4 recomendado.

## Limitaciones y advertencias

- Los ficheros solo funcionan con speech.cpp parcheado contra el fork ROCmFPX de ggml; cualquier otro runtime fallará al cargarlos.
- No se han probado en hardware AMD pese a estar orientados a él; el rendimiento real en GPUs AMD es desconocido.
- En la CPU ARM de prueba, todos los ficheros van por debajo de tiempo real (0,02x a 0,39x), lo que los hace inviables para síntesis interactiva en ese hardware.
- El tipo de 6 bits no tiene ruta rápida en ARM y es extremadamente lento allí (0,02x tiempo real).
- La licencia Fish Audio Community License 1.0 permite uso gratuito solo para investigación y fines no comerciales; el uso comercial se limita a empresas con ingresos anuales inferiores a 500.000 USD, y no se permite ofrecer un servicio alojado de habla o clonación de voz sin un acuerdo aparte.
- Está prohibido imitar la voz de una persona real sin su consentimiento.
- No es un modelo oficial de Fish Audio: la cuantización es comunitaria y no está patrocinada ni respaldada por la empresa.
- La evaluación de calidad se limita a 20 frases en inglés; el comportamiento en los otros 82 idiomas no está medido.
- El ruido entre semillas de aproximadamente un punto de CER impide distinguir con fiabilidad diferencias pequeñas entre ficheros.
- Riesgo de alucinación y de pronunciación incorrecta en textos con nombres propios, siglas o dominios especializados; no se documentan sesgos específicos.
- Los ficheros de la primera subida (20 de octubre de 2026) provenían de pesos de vista previa y deben descargarse de nuevo; los nombres de fichero no cambiaron.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Harsha001/Drama-3-ROCmFPX-GGUF
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Licencia: https://huggingface.co/Harsha001/Drama-3-ROCmFPX-GGUF/blob/main/LICENSE
- Repositorio ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Transcriptor usado en la evaluación: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
