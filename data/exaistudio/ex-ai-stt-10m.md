# EXAiStudio/EX-AI-STT-10M

## Resumen

EX-AI-STT-10M es un modelo de reconocimiento automatico del habla (ASR) para persa (farsi) desarrollado por EXAiStudio. Se trata de un Wav2Vec2ForCTC entrenado desde cero, sin partir de pesos preentrenados de ningun otro modelo de voz, lo que lo convierte en un ejercicio de investigacion sobre reconocimiento de habla de bajo coste computacional. Con aproximadamente 9,6 millones de parametros (el nombre "10M" es un redondeo) y un fichero de pesos de unos 36 MB, es un modelo deliberadamente pequeno orientado a prototipado y experimentacion.

El modelo resuelve la transcripcion de audio persa mono a 16 kHz en texto persa mediante decodificacion CTC. Su relevancia actual radica en que el persa es un idioma con relativamente pocos recursos ASR abiertos en comparacion con el ingles, y este modelo ofrece una base MIT de licencia permisiva y muy ligera que puede ejecutarse en hardware modesto. Fue entrenado con solo 8000 ejemplos del dataset Common Voice Speech 26.0 Persian Clean, en seis etapas (V1 a V6) sobre una unica Tesla T4 de 16 GB, con un tiempo total de entrenamiento de aproximadamente 7 horas.

Es importante subrayar que el propio autor lo clasifica explicitamente como modelo de investigacion, no de produccion, y desaconseja su uso en decisiones medicas, legales o de seguridad critica. Su soporte linguistico se limita al persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con decodificador CTC (Wav2Vec2ForCTC), entrenado desde cero |
| Parametros totales | 9.606.309 (aprox. 9,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan variantes GGUF/ONNX cuantizadas publicadas) |
| Idiomas soportados | persa (fa) unicamente |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, ~36 MB); tag ONNX presente en el repo |

## Arquitectura y entrenamiento

La arquitectura es un Wav2Vec2ForCTC clasico: un extractor de caracteristicas convolucional sobre audio crudo seguido de un codificador transformer y una cabeza de clasificacion CTC que emite directamente caracteres persas, sin modelo de lenguaje externo en la decodificacion descrita. La entrada debe ser audio mono a 16 kHz. El modelo se entreno desde cero, sin inicializacion a partir de pesos preentrenados de otros modelos de voz, lo que explica su tamano reducido y su dependencia de un dataset limitado.

El entrenamiento se realizo en seis etapas consecutivas (V1 a V6), cada una continuando desde el modelo final de la anterior. V1 uso 1 epoca y V2 a V6 usaron 5 epocas cada una, sumando 26 epocas sobre los mismos 8000 ejemplos (los primeros del split de entrenamiento de `pymmdrza/Common-Voice-Speech-26.0-Persian-Clean`, que contiene 33452 ejemplos en total). Todo el proceso se ejecuto en una NVIDIA Tesla T4 de 16 GB en aproximadamente 7 horas. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni etapas de RLHF/DPO.

## Capacidades

- Transcripcion de voz a texto en persa (farsi) a partir de audio mono a 16 kHz.
- Decodificacion CTC directa a caracteres persas, sin modelo de lenguaje externo declarado.
- Funcionamiento en hardware muy modesto gracias a sus ~9,6 M de parametros y 36 MB de pesos.
- Inferencia via `transformers` (pipeline de `automatic-speech-recognition` o carga directa de processor y modelo).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo generativo de texto).
- No soporta vision, audio de entrada mas alla de ASR, ni modo thinking.
- No soporta otros idiomas distintos del persa.

## Casos de uso

- Prototipado rapido de ASR persa: sirve como linea base ligera para experimentar con transcripcion en farsi antes de invertir en modelos mayores, gracias a su licencia MIT y su reducido tamano.
- Transcripcion de notas de voz cortas y claras: adecuado para audio limpio, mono y de corta duracion, que es el regimen donde el autor indica que rinde mejor.
- Investigacion academica sobre ASR de bajos recursos: util para comparar el efecto de entrenar desde cero frente a fine-tuning de modelos preentrenados en un idioma con pocos recursos.
- Educacion y aprendizaje: permite a estudiantes experimentar con arquitecturas Wav2Vec2 y CTC en un caso real y de bajo coste computacional.
- Preprocesado de corpus persa: transcripcion asistida de grabaciones claras para generar borradores de texto que luego se revisan manualmente.
- Despliegue en dispositivos con recursos limitados: su tamano permite ejecucion en CPU o GPU de gama baja para demos y pruebas de concepto.
- No es adecuado para atencion al cliente en produccion, subtitulado automatico de alta calidad ni entornos con ruido, multiples hablantes o audio largo, segun las propias advertencias del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye una tabla cualitativa de ejemplos donde la salida coincide exactamente con la referencia, sin metricas agregadas como WER o CER sobre un conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~9,6 M de parametros y pesos de ~36 MB, cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo se entreno en una NVIDIA Tesla T4 de 16 GB, muy por encima de lo necesario para inferencia.
- Cabe en GPU consumer: si, en practicamente todas (GTX/RTX de cualquier generacion con suficiente memoria para el runtime).
- Opciones de despliegue: `transformers` (pipeline o carga directa), y potencialmente ONNX Runtime dado el tag ONNX del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo ASR).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EX-AI-STT-10M | ~9,6 M | audio 16 kHz mono | persa | MIT | Hugging Face |
| Alternativas ASR persa de mayor tamano (p. ej. fine-tunes de wav2vec2/XLS-R) | no disponible | no disponible | multilingue o persa | variable | no disponible en la informacion |
| Whisper (OpenAI) | variable por tamano | audio hasta 30 s por ventana | multilingue (incluye persa) | MIT | Hugging Face / OpenAI |

No se dispone en la informacion proporcionada de datos de rendimiento comparativos con alternativas concretas; la comparativa anterior es orientativa y no incluye metricas de calidad.

## Limitaciones y advertencias

- Modelo de investigacion segun el autor: no debe usarse para decisiones medicas, legales, de seguridad ni de alto riesgo.
- Entrenado con solo 8000 ejemplos; el dataset completo tenia 33452, por lo que el modelo no aprovecha toda la fuente.
- Rendimiento degradado con audio ruidoso, habla rapida, acentos marcados, audio largo, hablantes solapados, musica, numeros, nombres propios y palabras poco frecuentes.
- Puede omitir o repetir caracteres en la transcripcion.
- Solo soporta persa; con audio en otros idiomas la salida no es fiable.
- Riesgo de alucinacion o transcripcion incorrecta inherente a un modelo pequeno sin modelo de lenguaje de decodificacion; se recomienda revision manual en cualquier uso relevante.
- La licencia MIT permite uso comercial, pero el autor desaconseja explicitamente el uso en produccion sin validacion.
- No se documentan sesgos especificos mas alla de los derivados del dataset Common Voice empleado.

## Enlaces

- Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-STT-10M
- Dataset de entrenamiento: https://huggingface.co/datasets/pymmdrza/Common-Voice-Speech-26.0-Persian-Clean
