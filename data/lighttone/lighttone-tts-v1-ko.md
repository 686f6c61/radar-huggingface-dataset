# LightTone/lighttone-TTS-v1-ko

## Resumen

LightTone TTS v1 KO es un modelo de síntesis de voz (text-to-speech) especializado exclusivamente en coreano, desarrollado por LightTone. Se trata de un modelo ligero de aproximadamente 47,2 millones de parametros, entrenado durante 200.000 pasos sobre unas 170.000 muestras de dialogo en coreano, orientado a la generacion de audio de habla natural a partir de texto con voz clonada o predefinida.

Su relevancia practica radica en su despliegue: el modelo se distribuye en formato ONNX y TensorRT, lo que permite ejecutar inferencia en CPU sin necesidad de PyTorch, ademas de acelerar la generacion en GPU. Incluye voces predefinidas (femenina y masculina) y un mecanismo de registro de voz de alta precision que mejora la similitud con la voz de referencia. El modelo se publica bajo licencia BigScience OpenRAIL-M, con restricciones de uso derivadas de sus clausulas de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de sintesis de voz basado en difusion con pasos de sintesis configurables; detalles internos no especificados) |
| Parametros totales | aproximadamente 47,2 millones |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en ONNX y TensorRT) |
| Idiomas soportados | coreano (ko) |
| Licencia | BigScience OpenRAIL-M (pesos); MIT (codigo de inferencia) |
| Formato de pesos | ONNX, TensorRT; voces en formato propietario .ltv |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que se trata de un modelo TTS ligero de unos 47,2 millones de parametros, entrenado con aproximadamente 170.000 muestras de dialogo en coreano durante 200.000 pasos. El modelo emplea un esquema de generacion por pasos configurables: se ofrecen configuraciones de 4 y 16 pasos de sintesis, lo que permite intercambiar calidad por velocidad. En la configuracion de 16 pasos, con registro de voz de alta precision, se reporta una similitud media de hablante de 0,773 frente a la voz de referencia original.

El repositorio se centra en la distribucion del modelo para produccion: pesos en ONNX y TensorRT, codigo de inferencia con interfaz en Python (`portable.Portable`) y ficheros de voz predefinidos (`ko-f.ltv`, `ko-m.ltv`). No se especifican en la informacion disponible datos sobre composicion del dataset, tecnicas de alineamiento o si se empleo RLHF/DPO.

## Capacidades

- Sintesis de voz a partir de texto en coreano con salida de audio WAV a 44,1 kHz.
- Control del numero de pasos de sintesis (4 y 16 pasos documentados), con impacto directo en velocidad y calidad.
- Registro de voz con dos modos documentados: registro normal y registro de alta precision, con mayor similitud al hablante en el segundo.
- Voces predefinidas incluidas: F1 (femenina) y M1 (masculina), con audios de referencia y muestras sinteticas.
- Ejecucion en CPU mediante ONNX Runtime sin necesidad de PyTorch.
- Ejecucion acelerada en GPU mediante TensorRT.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni multilingue (solo coreano).

## Casos de uso

- Narracion de contenido en coreano: el modelo genera locuciones a 44,1 kHz con voces predefinidas, adecuado para articulos, audiolibros o boletines informativos en coreano.
- Asistentes de voz y sistemas de IVR: al ejecutarse en CPU con ONNX Runtime sin PyTorch, permite integrar sintesis de voz en entornos de servidor con recursos limitados y sin GPU dedicada.
- Interfaces conversacionales y chatbots: puede generar respuestas habladas de baja latencia aprovechando la configuracion de 4 pasos, que alcanza 44 RPS en una T4.
- Clonacion de voz controlada: el registro de voz de alta precision (similitud media de 0,773) permite construir voces personalizadas a partir de una voz de referencia, util en avatares y locuciones de marca.
- Generacion de audio por lotes en pipelines: el rendimiento documentado de 15 RPS con 16 pasos en una Tesla T4 permite procesar volumenes altos de texto en tareas de preproduccion o accesibilidad.
- Sistemas de accesibilidad: lectura en voz alta de contenido en coreano para aplicaciones de lectura asistida o dispositivos de bajo consumo, ya que el modelo funciona en CPU.
- Prototipos y demos de producto: el tamano del repositorio (0,6 GB) y la instalacion mediante `huggingface_hub` simplifican la puesta en marcha de pruebas de concepto de TTS en coreano.

## Benchmarks y rendimiento

Los datos de la model card provienen de un conjunto de pruebas en una unica Tesla T4 con frases coreanas de 100 caracteres en modo batch:

| Modelo | Pasos de sintesis | RPS | Latencia p95 |
|---|---|---|---|
| LightTone TTS v1 KO | 4 | 44 | 406 ms |
| Supertonic 3 | 4 | 30 | 535 ms |
| LightTone TTS v1 KO | 16 | 15 | 506 ms |

| Modo de registro | Pasos de sintesis | Similitud media al hablante de referencia |
|---|---|---|
| Normal | 16 | 0,631 |
| Alta precision | 16 | 0,773 |

No se han publicado resultados de benchmarks estandar (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible; las metricas reportadas son de rendimiento de inferencia y similitud de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 47,2 millones de parametros y pesos distribuidos en ONNX/TensorRT, el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo (estimacion orientativa basada en el tamano del repositorio, de 0,6 GB).
- GPU recomendadas: se documenta y mide sobre Tesla T4; no se especifican requisitos minimos para otras GPU.
- Ejecucion en GPU de consumo: el tamano de los pesos (repositorio de 0,6 GB) permite su ejecucion en GPU de consumo y en CPU; no se detallan requisitos concretos por modelo.
- Opciones de despliegue: ONNX Runtime (CPU, sin PyTorch) y TensorRT (GPU); el repositorio incluye codigo Python de inferencia con la clase `Portable`.
- Latencia y throughput documentados: 44 RPS y 406 ms p95 con 4 pasos; 15 RPS y 506 ms p95 con 16 pasos, ambos en una Tesla T4.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Pasos de sintesis | RPS en T4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LightTone TTS v1 KO | aprox. 47,2 M | Coreano | 4 / 16 | 44 (4 pasos) | BigScience OpenRAIL-M | Hugging Face |
| Supertonic 3 | no disponible | no disponible (comparado en coreano) | 4 | 30 | no disponible | no disponible |

Los unicos datos comparativos publicados en la informacion disponible son los de Supertonic 3 frente a LightTone en throughput con 4 pasos. No se dispone de mas alternativas comparables documentadas.

## Limitaciones y advertencias

- El modelo solo soporta coreano; no se documenta ningun otro idioma.
- La licencia BigScience OpenRAIL-M impone restricciones de uso responsable en las clausulas 5 y apendice A; es necesario revisar el texto de la licencia antes de un uso comercial.
- Al compartir audio sintetico, el autor pide que se indique explicitamente que el audio ha sido generado por IA.
- No se detallan sesgos conocidos ni tasas de error de pronunciacion o naturalidad; no hay evaluaciones subjetivas publicadas (MOS).
- La clonacion de voz a partir de registros de referencia plantea riesgos de uso indebido (suplantacion, falsificacion de voz); deben aplicarse controles de consentimiento y deteccion.
- No se especifica la arquitectura interna detallada, la ventana de contexto textual maxima ni las cuantizaciones disponibles, lo que limita la planificacion de despliegues con requisitos muy especificos.
- Con 0 descargas y 0 likes en el momento de la consulta, el modelo carece de validacion por parte de la comunidad; conviene evaluarlo internamente antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LightTone/lighttone-TTS-v1-ko
- Voces predefinidas del repositorio: https://huggingface.co/LightTone/lighttone-TTS-v1-ko/tree/main/voices
- Demo en video (25 s): https://huggingface.co/LightTone/lighttone-TTS-v1-ko/resolve/main/media/intro.mp4
- Imagen de portada: https://huggingface.co/LightTone/lighttone-TTS-v1-ko/resolve/main/media/hero.png
- Grafico de benchmark: https://huggingface.co/LightTone/lighttone-TTS-v1-ko/resolve/main/media/benchmark.png
- Grafico de calidad: https://huggingface.co/LightTone/lighttone-TTS-v1-ko/resolve/main/media/quality.png
- Licencia del modelo: https://huggingface.co/LightTone/lighttone-TTS-v1-ko/blob/main/LICENSE
- Licencia del codigo (MIT): https://huggingface.co/LightTone/lighttone-TTS-v1-ko/blob/main/LICENSE-CODE
- Notas de terceros: https://huggingface.co/LightTone/lighttone-TTS-v1-ko/blob/main/THIRD_PARTY_NOTICES.md
- Guia de ejecucion en GPU y configuracion: https://huggingface.co/LightTone/lighttone-TTS-v1-ko/blob/main/USAGE.md
- Fuentes de las voces: https://huggingface.co/LightTone/lighttone-TTS-v1-ko/blob/main/VOICES.md
