# ArtMidnight/azvox-models

## Resumen

AZVox models es un conjunto de pesos en formato ONNX publicado por el desarrollador independiente ArtMidnight para AZVox, una aplicación gratuita y offline de ruido y voz para Windows. El repositorio contiene tres ficheros (`encoder.onnx`, `synth.onnx`, `vocoder.onnx`) que implementan una funcionalidad experimental de conversion de acento: reconstruye el habla con sonidos del ingles americano manteniendo la voz del hablante original. El modelo se ejecuta en la CPU del equipo del usuario con una latencia declarada de aproximadamente 0,2 segundos, y ningun audio sale del dispositivo.

Se trata de una version preliminar ("preview") que todavia no se ofrece dentro de la aplicacion. El pipeline combina un codificador, un sintetizador y un vocoder basado en Vocos a 24 kHz; los datos de entrenamiento provienen de LibriSpeech, LibriTTS-R y Mozilla Common Voice en ingles. No se publican parametros, longitud de contexto ni resultados de benchmarks, y la licencia es propietaria (AZVox License), limitada al uso con la propia aplicacion.

Su relevancia es acotada: no es un modelo de lenguaje ni un sistema de sintesis general, sino un componente de conversion de voz orientado a un producto concreto, con distribucion cerrada y sin metricas publicas de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline neuronal de conversion de voz en tres etapas (encoder + sintetizador + vocoder Vocos a 24 kHz); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio, no texto) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX (precision no especificada) |
| Idiomas soportados | en (ingles) |
| Licencia | AZVox License (propietaria; `license: other` en Hugging Face) |
| Formato de pesos | ONNX (`encoder.onnx`, `synth.onnx`, `vocoder.onnx`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del codificador ni del sintetizador. Lo unico confirmado es que el sistema se compone de tres modelos ONNX encadenados y que la etapa de sintesis final utiliza un vocoder Vocos con checkpoint mel a 24 kHz (MIT License, Copyright (c) 2023 Charactr Inc.). El objetivo funcional es la conversion de acento: tomar habla de entrada y regenerarla con patrones foneticos del ingles americano preservando la identidad vocal del hablante.

El entrenamiento se apoyo en tres corpus publicos en ingles: LibriSpeech ASR (Panayotov et al., CC BY 4.0), LibriTTS-R (Koizumi, Zen, Karita et al., Google, CC BY 4.0) y Mozilla Common Voice en ingles (CC0). No se especifican el numero de horas de audio, el volumen de tokens ni si se aplicaron tecnicas de ajuste fino adicionales, RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Conversion de acento de ingles a ingles americano preservando la voz del hablante.
- Procesamiento de audio en tiempo real sobre CPU, con latencia declarada de aproximadamente 0,2 segundos.
- Ejecucion completamente offline: el audio no abandona el equipo del usuario.
- Integracion prevista como funcionalidad dentro de la aplicacion AZVox para Windows.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Procesamiento de voz en la propia aplicacion AZVox: el modelo se descarga y ejecuta desde la app para aplicar el acento americano a grabaciones del usuario, sin conexion a internet y sin enviar audio a servidores externos.
- Edicion de locuciones para creadores de contenido en ingles: un hablante puede regenerar su voz con acento americano para podcasts o videos, manteniendo su timbre y trabajando en local.
- Prototipado de funciones de voz en escritorio Windows: al distribuirse como ONNX, permite probar el pipeline encoder-synth-vocoder en entornos .NET o Python con ONNX Runtime sin dependencias de GPU.
- Evaluacion de tecnicas de conversion de acento en investigacion: sirve como referencia de un sistema ligero que corre en CPU con baja latencia para experimentos comparativos.
- Pruebas de accesibilidad y doblaje interno: util para generar versiones con acento americano de material hablado en ingles dentro de flujos de trabajo cerrados y no comerciales.
- Demostraciones de privacidad por diseno: caso de uso en el que el requisito es que ningun dato de audio salga del dispositivo, algo que este modelo cumple por su ejecucion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es una latencia de aproximadamente 0,2 segundos en CPU para la conversion en tiempo real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta disenado para ejecutarse en CPU.
- GPU recomendadas: no aplica segun la documentacion; no se menciona aceleracion por GPU.
- Compatibilidad con GPU de consumo: no documentada; el enfasis esta en ejecucion local en CPU.
- Opciones de despliegue: ONNX Runtime (los pesos se distribuyen como ficheros `.onnx`); la integracion oficial es la aplicacion AZVox para Windows.
- Latencia y throughput estimados: aproximadamente 0,2 segundos de retardo declarado en CPU; throughput no disponible.
- Tamano del repositorio: 0,1 GB, lo que sugiere un modelo ligero apto para equipos de escritorio convencionales.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de conversion de acento ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Version preliminar ("preview"): el autor indica que sigue en pruebas y aun no se ofrece en la aplicacion.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No se publican parametros, arquitectura interna detallada ni metricas de calidad, lo que impide evaluar su fidelidad de conversion.
- Licencia propietaria AZVox: uso libre solo con la aplicacion AZVox; prohibida la redistribucion, reventa o integracion en otros productos.
- Riesgo de uso indebido en suplantacion de voz: al preservar la identidad del hablante, requiere consentimiento explicito y controles de uso.
- Posibles sesgos derivados de los corpus de entrenamiento (LibriSpeech, LibriTTS-R, Common Voice), que no representan toda la variabilidad de hablantes y acentos del ingles.
- Sin informacion sobre robustez ante ruido, solapamiento de habla o audio de baja calidad.
- No apta para produccion fuera del ecosistema AZVox mientras permanezca en estado preview.

## Enlaces

- Hugging Face: https://huggingface.co/ArtMidnight/azvox-models
- Repositorio de la aplicacion AZVox: https://github.com/artmidnight/AZVox-releases
- Vocoder Vocos: https://github.com/gemelo-ai/vocos
- LibriSpeech ASR corpus: no disponible enlace directo en la informacion proporcionada
- LibriTTS-R: no disponible enlace directo en la informacion proporcionada
- Mozilla Common Voice: no disponible enlace directo en la informacion proporcionada
