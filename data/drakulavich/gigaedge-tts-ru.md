# drakulavich/gigaedge-tts-ru

## Resumen

GigaEdge TTS RU es una conversión a ONNX de las voces en ruso del modelo GigaEdge de ai-sage, empaquetada por el usuario drakulavich para su uso en el kit de voz kesha-voice-kit. No se trata de un modelo nuevo entrenado desde cero, sino de una adaptación de inferencia: se han exportado los grafos de síntesis de voz a formato ONNX a 24 kHz y se ha modificado únicamente la tabla de hablantes para añadir una tercera voz masculina.

El paquete ocupa 280 MB (0,3 GB en el repositorio) y contiene tres voces en ruso: dos publicadas originalmente (femenina y masculina) y una tercera masculina añadida mediante interpolación lineal de los embeddings de hablante. La relevancia de esta ficha radica en que permite ejecutar síntesis de voz en ruso con un runtime ONNX ligero, sin necesidad de infraestructura de entrenamiento ni de GPU dedicada.

Es importante señalar que no es un lanzamiento oficial de los autores de GigaEdge y que estos no lo respaldan. La licencia es mixta (MIT para los grafos de voz y otras licencias para los ficheros auxiliares), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafos ONNX de síntesis de voz: text_qf0, full_text, flow y decoder) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-speech) |
| Tipos de cuantizacion | No disponible (formato ONNX; no se detallan niveles de cuantización) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Mixta: MIT para los grafos de voz; Apache-2.0, MIT, CC BY-SA 4.0, BSD-style y CC0 para ficheros auxiliares (ver NOTICE) |
| Formato de pesos | ONNX (.onnx y .onnx.data) |
| Frecuencia de muestreo | 24 kHz |
| Tamano del repositorio | 0,3 GB (280 MB) |
| Modelo base | ai-sage/GigaEdge-Models (revision d73a095e41605a0c943b3058d37b63e62c77fb5f) |
| Voces disponibles | 3 (femenina, masculina original, masculina añadida) |

## Arquitectura y entrenamiento

El modelo base GigaEdge es un sistema de síntesis de voz del que este repositorio extrae únicamente la parte de TTS en ruso. La inferencia se organiza en cuatro grafos ONNX: `text_qf0`, `full_text`, `flow` y `decoder`. No se dispone de información sobre la arquitectura interna del modelo original (tipo de red, número de capas, mecanismo de atención o vocoder empleado), ya que la model card no la detalla.

No se ha realizado ningún entrenamiento ni se han usado grabaciones de personas para crear esta versión. El único cambio respecto a los ficheros originales es la ampliación de la tabla de hablantes `emb_g.weight` en los cuatro grafos: se añade una tercera fila calculada como `1.3 * fila 1 - 0.3 * fila 0`, que desplaza la voz masculina original alejándola de la femenina. La tabla de tres filas se añade a cada fichero `.onnx.data` y cada `.onnx` apunta a ella. Con ruido cero, las filas 0 y 1 reproducen las mismas muestras que los ficheros fuente en tres frases de prueba; los otros 44 ficheros son idénticos byte a byte a los originales.

## Capacidades

- Síntesis de voz (text-to-speech) en ruso a 24 kHz.
- Tres voces seleccionables mediante la fila de la tabla de hablantes: fila 0 (femenina, publicada), fila 1 (masculina, publicada) y fila 2 (masculina añadida, voz por defecto de kesha-voice-kit).
- Inferencia mediante runtime ONNX, sin dependencia de frameworks de entrenamiento.
- Procesamiento de texto con componentes auxiliares incluidos: modelo ruBert-base (primera capa), RUAccent y Silero Stress para acentuación, diccionarios `yo.dict` y `morph.dict`, CMU Pronouncing Dictionary y datos de Wikidata.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Lectura de textos en ruso en aplicaciones de accesibilidad: el modelo convierte texto a voz a 24 kHz con tres voces disponibles, adecuado para lectores de pantalla y narración de documentos en ruso.
- Generación de audiolibros y narración: las tres voces permiten alternar narradores en un mismo proyecto, y el formato ONNX facilita la ejecución en servidores sin GPU.
- Asistentes de voz para aplicaciones en ruso: la integración con kesha-voice-kit y los componentes de acentuación (RUAccent, Silero Stress) mejoran la pronunciación de palabras rusas con estrés léxico.
- Sistemas de atención telefónica automatizada: la síntesis en tiempo de ejecución con ONNX permite generar respuestas habladas en ruso dentro de flujos IVR.
- Locución de contenido educativo y avisos: el tamaño reducido (280 MB) permite desplegar el modelo en dispositivos con recursos limitados para generar anuncios o material didáctico en ruso.
- Prototipado de interfaces conversacionales: los desarrolladores pueden evaluar distintas voces (femenina y dos masculinas) modificando la fila de la tabla de hablantes sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una verificación de fidelidad: con ruido cero, las filas 0 y 1 producen las mismas muestras que los ficheros fuente en tres frases de prueba, y 44 ficheros son idénticos byte a byte a los originales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 280 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; al ejecutarse en ONNX, puede correr en CPU o en GPU compatibles con ONNX Runtime.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del paquete, aunque no se documentan requisitos concretos.
- Opciones de despliegue: ONNX Runtime (el formato del repositorio es ONNX); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base ai-sage/GigaEdge-Models es el origen de estas voces, pero no se detallan sus parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- No es un lanzamiento oficial de los autores de GigaEdge y estos no lo respaldan; el soporte y la evolución dependen del autor del repositorio (drakulavich).
- La voz añadida (fila 2) se obtiene por interpolación lineal de embeddings, no por entrenamiento ni grabaciones; su calidad y naturalidad no están evaluadas más allá de la comprobación de fidelidad de las filas 0 y 1.
- Solo soporta ruso; no hay capacidades multilingües documentadas.
- Licencia mixta: los grafos de voz son MIT, pero los ficheros auxiliares tienen licencias Apache-2.0, MIT, CC BY-SA 4.0, BSD-style y CC0. Es obligatorio revisar `NOTICE` y `licenses/` antes de un uso comercial, especialmente por la cláusula CC BY-SA 4.0 de los diccionarios.
- No se documentan sesgos, tasas de alucinación ni límites de longitud de texto de entrada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se especifican requisitos de versión de ONNX Runtime ni compatibilidad con plataformas concretas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/drakulavich/gigaedge-tts-ru
- Modelo base GigaEdge: https://huggingface.co/ai-sage/GigaEdge-Models
- Kit de voz kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit
- Fichero NOTICE con licencias por fichero: https://huggingface.co/drakulavich/gigaedge-tts-ru/blob/main/NOTICE
