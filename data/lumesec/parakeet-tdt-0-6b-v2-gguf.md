# lumesec/parakeet-tdt-0.6b-v2-gguf

## Resumen

Parakeet TDT 0.6B v2 (GGUF, Q8_0) es una version cuantizada y empaquetada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) Parakeet TDT 0.6B v2 desarrollado originalmente por NVIDIA. Este repositorio, publicado por LumeSec Technologies GmbH, no introduce cambios en los pesos mas alla de la conversion de formato y la cuantizacion Q8_0, y esta pensado para inferencia en dispositivo dentro de la aplicacion LumeSec Minutes.

El modelo resuelve el problema de transcripcion de voz a texto en ingles con un tamano compacto de aproximadamente 618 millones de parametros, lo que lo hace adecuado para despliegues locales y entornos con recursos limitados. La arquitectura subyacente es un modelo TDT (Token-and-Duration Transducer), una variante de los transducers RNN que predice conjuntamente tokens y duraciones, lo que permite decodificacion no autorregresiva eficiente.

Su relevancia actual radica en que ofrece una alternativa ligera y con licencia permisiva (CC BY 4.0) para transcripcion en ingles, empaquetada en GGUF para su uso con runtimes de inferencia locales. El repositorio tiene un tamano de 0,7 GB y registra 178 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), modelo base nvidia/parakeet-tdt-0.6b-v2 |
| Parametros totales | 617.869.958 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un TDT (Token-and-Duration Transducer) de NVIDIA, una evolucion de los transducers que predice simultaneamente el token de salida y su duracion, lo que reduce el numero de pasos de decodificacion frente a los transducers clasicos y mejora la eficiencia en inferencia. Con 617.869.958 parametros, se situa en la gama compacta de modelos ASR.

Esta version concreta es una conversion a GGUF con cuantizacion Q8_0 realizada por LumeSec. La model card indica explicitamente que los pesos no se han modificado mas alla de la conversion de formato y la cuantizacion. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o ajuste fino adicional en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles: transcripcion de audio a texto.
- Decodificacion TDT no autorregresiva, que predice tokens y duraciones conjuntamente.
- Inferencia en dispositivo mediante formato GGUF.
- Verificacion de integridad: los archivos estan fijados por revision y verificados por SHA-256 en la aplicacion LumeSec Minutes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplicable (modelo ASR).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo esta integrado en LumeSec Minutes para convertir audio en texto en ingles, con verificacion SHA-256 de los pesos en la aplicacion.
- Subtitulado local de contenido en ingles: al ser un modelo compacto de 0,6B en GGUF, puede ejecutarse en dispositivos sin conexion para generar subtitulos.
- Dictado por voz en aplicaciones de escritorio: su tamano reducido permite integrarlo en herramientas de productividad que requieran transcripcion en tiempo real en ingles.
- Procesamiento por lotes de archivos de audio: la decodificacion TDT no autorregresiva reduce los pasos de inferencia, lo que lo hace adecuado para transcribir grandes volumenes de audio en pipelines locales.
- Asistentes de voz en entornos con recursos limitados: al caber en equipos de consumo, puede desplegarse en portatiles o mini-PC para transcripcion en ingles.
- Investigacion en ASR: sirve como punto de partida para experimentos con modelos TDT cuantizados en GGUF, comparando calidad frente a la version original de NVIDIA.
- Herramientas de accesibilidad: generacion de transcripciones en ingles para personas con discapacidad auditiva en aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q8_0 y ~618M parametros, se estima en torno a 0,7-1 GB de memoria, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, por el tamano del modelo (0,7 GB en repo).
- Opciones de despliegue: formato GGUF, compatible con runtimes de inferencia GGUF (llama.cpp y derivados); no se especifican otros backends en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| lumesec/parakeet-tdt-0.6b-v2-gguf | 617.869.958 | no disponible | CC BY 4.0 | GGUF (Q8_0) | Hugging Face, 178 descargas |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6B | no disponible | CC BY 4.0 (segun modelo base) | safetensors (original) | Hugging Face |
| Alternativas ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no se indica soporte multilingue.
- Es un modelo ASR, no un modelo de lenguaje general: no realiza generacion de texto libre, razonamiento ni tool calling.
- La cuantizacion Q8_0 puede introducir una ligera perdida de precision frente a los pesos originales en safetensors, aunque la model card afirma que los pesos no se han modificado mas alla de la conversion y cuantizacion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en transcripcion ni limitaciones de contexto.
- Licencia CC BY 4.0: permite uso comercial con atribucion a NVIDIA Corporation y a LumeSec Technologies GmbH; es necesario conservar los creditos indicados.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real frente al modelo original no esta documentado en este repositorio.
- La integridad de los archivos se verifica por SHA-256 dentro de la aplicacion LumeSec Minutes; fuera de ella, el usuario debe verificar manualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lumesec/parakeet-tdt-0.6b-v2-gguf
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Aplicacion LumeSec Minutes: https://lumesec.ai/minutes
