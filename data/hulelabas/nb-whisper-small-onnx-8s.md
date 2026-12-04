# hulelabas/nb-whisper-small-onnx-8s

## Resumen

nb-whisper-small-onnx-8s es una exportación a ONNX del modelo de reconocimiento automático del habla NbAiLab/nb-whisper-small, desarrollado originalmente por la Biblioteca Nacional de Noruega (Nasjonalbiblioteket) bajo licencia Apache 2.0. La conversión la realizó Bilal en el marco de un proyecto de fin de grado (Eleanor) y el repositorio aquí descrito es una copia de los ficheros fp32 mantenida por Human Learning Lab para que la aplicación no dependa de una cuenta personal.

El modelo está pensado para su ejecución en el navegador mediante transformers.js con WebGPU y precisión fp32. La particularidad principal frente al modelo base es que el codificador se ha recortado a una ventana de 8 segundos y el decodificador se ha exportado con caché (`-with-past`), lo que reduce el coste computacional por llamada a cambio de limitar la duración del audio procesable en cada invocación.

Es relevante para desarrolladores que necesiten transcripción de noruego (bokmål, nynorsk y noruego genérico) íntegramente en cliente, sin enviar audio a un servidor, aceptando la restricción de segmentar el audio en trozos de 8 segundos o menos. El tamaño del repositorio es de 1,1 GB y el modelo acumula 31 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), exportado a ONNX con caché de decodificador |
| Parametros totales | no disponible (el modelo base Whisper small ronda los 244 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 8 segundos por llamada (codificador recortado); longitud de contexto textual no disponible |
| Tipos de cuantizacion | fp32 (los ficheros de este repositorio son fp32); otras cuantizaciones no disponibles |
| Idiomas soportados | noruego (no), bokmål (nb), nynorsk (nn) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small, un transformer encoder-decoder orientado a reconocimiento automático del habla, adaptado al noruego por la Biblioteca Nacional de Noruega en el modelo NbAiLab/nb-whisper-small. Sobre esa base, esta exportación aplica dos modificaciones: la inclusión de la caché del decodificador (`-with-past`), que evita recalcular estados pasados en la generación autorregresiva, y el recorte del codificador a una ventana de 8 segundos.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La conversión a ONNX no implica reentrenamiento: se trata de una transformación de formato y de una modificación estructural de la ventana de entrada del codificador. El recorte a 8 segundos es la innovación técnica destacable de esta variante, orientada a reducir latencia y memoria en inferencia en navegador.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en noruego.
- Cobertura de las variantes bokmål, nynorsk y noruego genérico.
- Ejecución en navegador mediante transformers.js con WebGPU y fp32.
- Exportación ONNX con caché de decodificador para generación autorregresiva más eficiente.
- Procesamiento de audio en segmentos de hasta 8 segundos por llamada.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en el navegador con privacidad por diseño: al ejecutarse en cliente con transformers.js y WebGPU, el audio no sale del dispositivo, lo que encaja en aplicaciones donde el envío de grabaciones a un servidor no es aceptable.
- Subtitulado de reuniones o notas de voz en noruego: dividiendo el audio en fragmentos de 7,5 s con 0,5 s de solape (el esquema que usa la aplicación Eleanor), se obtiene una transcripción continua sin depender de infraestructura de servidor.
- Dictado en aplicaciones web: integración directa en un editor o formulario que transcribe cada pulsación o frase corta, aprovechando que la ventana de 8 segundos cubre intervenciones breves.
- Herramientas educativas y de accesibilidad: transcripción de fragmentos cortos de clase o de mensajes de voz para personas con dificultades auditivas, con coste de infraestructura nulo al ejecutarse en el cliente.
- Prototipado rápido de funcionalidades de voz: al ser un modelo ONNX servible con transformers.js, permite validar una función de voz en una web sin montar un backend de inferencia.
- Aplicaciones offline o de baja conectividad: una vez descargado el modelo (repositorio de 1,1 GB), la transcripción puede funcionar sin conexión en el navegador, útil en entornos con red limitada.
- Investigación en procesamiento de voz noruega: sirve como punto de partida reproducible para comparar variantes de ventana y cuantización sobre el modelo base de la Biblioteca Nacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,1 GB en fp32, por lo que el consumo de memoria en ejecución será del orden de esa cifra o superior, sin dato confirmado.
- GPU recomendadas: no se especifican; el modelo está orientado a WebGPU en el navegador, por lo que la GPU del equipo cliente determina el rendimiento.
- Compatibilidad con GPU de consumo: al ejecutarse vía WebGPU en el navegador, puede funcionar en GPU integradas y dedicadas de consumo que soporten WebGPU, sin cifras de rendimiento publicadas.
- Opciones de despliegue: transformers.js (WebGPU, fp32) es el camino documentado; otros entornos como vLLM, llama.cpp, Ollama o TGI no están indicados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hulelabas/nb-whisper-small-onnx-8s | no disponible (base Whisper small) | 8 s por llamada | no, nb, nn | Apache 2.0 | ONNX |
| NbAiLab/nb-whisper-small | no disponible (Whisper small) | ventana estándar de Whisper (no confirmada aquí) | no, nb, nn | Apache 2.0 | safetensors y otros |
| bilalgcm/nb-whisper-small-onnx-8s | no disponible | 8 s por llamada | no, nb, nn | no disponible | ONNX |

La diferencia principal frente al modelo base es la ventana de 8 segundos y el formato ONNX con caché de decodificador; frente al repositorio original de Bilal, esta copia se mantiene bajo la organización Human Learning Lab para no depender de una cuenta personal. No se dispone de datos de rendimiento comparado entre estas variantes.

## Limitaciones y advertencias

- El audio de más de 8 segundos por llamada no se procesa: es imprescindible segmentar en trozos de 8 s o menos (la aplicación de referencia usa 7,5 s con 0,5 s de solape), lo que puede introducir errores en las fronteras entre segmentos.
- Cobertura lingüística limitada al noruego; no se documenta soporte para castellano ni otras lenguas.
- Al ser una exportación fp32 sin cuantizar, el repositorio ocupa 1,1 GB, lo que supone una descarga inicial considerable para uso en navegador.
- No se han publicado benchmarks ni métricas de calidad (WER) en la información disponible, por lo que el rendimiento real en producción debe validarse con datos propios.
- Riesgo de alucinación y de transcripciones incorrectas inherente a los modelos Whisper, especialmente con audio ruidoso o acentos no representados en el entrenamiento; no hay datos específicos de sesgos en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base NbAiLab/nb-whisper-small y del repositorio original de Bilal antes de un despliegue en producción.
- El modelo está pensado para transformers.js y WebGPU; el rendimiento depende del navegador y de la GPU del cliente, sin garantías de latencia publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hulelabas/nb-whisper-small-onnx-8s
- Modelo base: https://huggingface.co/NbAiLab/nb-whisper-small
- Repositorio original de la conversión: https://huggingface.co/bilalgcm/nb-whisper-small-onnx-8s
