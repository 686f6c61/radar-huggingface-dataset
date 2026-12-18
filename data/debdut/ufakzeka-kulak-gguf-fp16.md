# debdut/ufakzeka-kulak-gguf-fp16

## Resumen

ufakzeka-kulak-gguf-fp16 es una conversión al formato GGUF (precisión F16) del modelo de reconocimiento automático de voz ufakzeka-kulak, publicado por el usuario debdut en Hugging Face a partir del modelo upstream ufakai/ufakzeka-kulak. El modelo implementa una arquitectura FastConformer-TDT (Transducer) orientada a la transcripción de audio en turco (tr), y está empaquetado específicamente para su uso con el motor transcribe-cpp.

Con aproximadamente 31,3 millones de parámetros y un tamaño en disco de 63,3 MB, se trata de un modelo compacto pensado para inferencia rápida y ligera en local. La model card reporta un RTFx de 37,2, un WER del 8,76 % y un CER del 2,44 % en turco, además de un tiempo de carga de 0,10 s. Su relevancia actual radica en que ofrece una alternativa de despliegue en C++ sin dependencias pesadas para transcripción en turco, un idioma con menos cobertura que el inglés en el ecosistema ASR open source.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se dispone de información sobre licencia, pipeline declarado ni otros idiomas distintos del turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Transducer) |
| Parametros totales | 31.307.142 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; la duración de audio procesable no se especifica) |
| Tipos de cuantizacion | F16 (GGUF); no se indican otras cuantizaciones en el repositorio |
| Idiomas soportados | Turco (tr) |
| Licencia | no disponible |
| Formato de pesos | GGUF (F16) |
| Tamano en disco | 63,3 MB |
| Motor de inferencia | transcribe-cpp |
| Modelo upstream | ufakai/ufakzeka-kulak |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer-TDT, una variante del encoder Conformer optimizada para reconocimiento de voz que combina capas de atención y convolución, acoplada a un decodificador de tipo Transducer con predicción TDT (Token-and-Duration Transducer). Esta arquitectura permite transcribir audio de forma no autorregresiva por bloques y con decodificación conjunta de tokens y duraciones, lo que explica el alto RTFx reportado (37,2) y el reducido tamaño del modelo (31,3 M de parámetros).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF/DPO u otras técnicas de ajuste, ni sobre innovaciones técnicas adicionales más allá de las propias de la arquitectura FastConformer-TDT. La model card únicamente indica el modelo upstream y el formato de exportación.

## Capacidades

- Transcripción automática de voz (ASR) en turco.
- Decodificación TDT (Token-and-Duration Transducer) con predicción conjunta de tokens y duraciones.
- Ejecución ligera mediante transcribe-cpp en formato GGUF F16.
- Carga rápida (0,10 s reportados).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- Capacidades multilingües: únicamente turco (tr) según la model card.

## Casos de uso

- Transcripción de reuniones en turco: el modelo puede convertir grabaciones de audio en texto con un WER del 8,76 %, adecuado para actas y resúmenes internos en entornos donde el turco es el idioma principal.
- Subtitulado de vídeo en turco: con un CER del 2,44 %, el modelo es utilizable para generar subtítulos automáticos en plataformas de contenido en turco, con revisión humana posterior.
- Integración en aplicaciones de escritorio en C++: al estar empaquetado para transcribe-cpp en GGUF, puede embeberse en aplicaciones nativas sin dependencias de Python ni de frameworks de deep learning pesados.
- Procesamiento en dispositivos con recursos limitados: con 63,3 MB en disco y 31,3 M de parámetros, es viable en CPUs y dispositivos edge, lo que permite transcripción local sin conexión.
- Atención al cliente por voz en turco: puede servir como primer paso de un pipeline ASR para transcribir llamadas y alimentar sistemas de análisis o enrutamiento.
- Archivado y búsqueda de audio: transcripción masiva de archivos de audio en turco para indexación y búsqueda por texto en repositorios documentales.
- Evaluación comparativa de motores ASR: el formato GGUF y el motor transcribe-cpp facilitan pruebas de rendimiento (RTFx, WER, CER) frente a otros modelos en el mismo idioma.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 63,3 MB |
| Memoria pico | no disponible |
| Tiempo de carga | 0,10 s |
| RTFx | 37,2 |
| WER global | 8,76 % |
| CER global | 2,44 % |
| WER turco (tr) | 8,76 % |
| CER turco (tr) | 2,44 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F16 dado el tamaño de 63,3 MB y los 31,3 M de parámetros; la memoria pico no está reportada.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: transcribe-cpp (motor para el que está empaquetado); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTFx de 37,2 y tiempo de carga de 0,10 s reportados; no se indica latencia por segmento.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de ASR compacto para turco basado en FastConformer-TDT, pero no se han encontrado datos de alternativas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ufakzeka-kulak-gguf-fp16 | 31,3 M | no disponible | WER 8,76 % / CER 2,44 % (tr) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta; en ASR el riesgo se manifiesta como errores de transcripción (WER 8,76 % en turco).
- Limitaciones de idioma: solo se soporta turco (tr); no hay evidencia de funcionamiento en otros idiomas.
- Limitaciones de contexto: no se especifica la duración máxima de audio procesable por segmento.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial sin consultar el modelo upstream (ufakai/ufakzeka-kulak).
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que sugiere una adopción nula o muy reciente; el pipeline no está declarado en el Hub y la documentación se limita a la model card.
- Dependencia de transcribe-cpp: el formato GGUF está orientado a ese motor concreto; la compatibilidad con otros motores GGUF no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/ufakzeka-kulak-gguf-fp16
- Modelo upstream: https://huggingface.co/ufakai/ufakzeka-kulak
- Motor transcribe-cpp: no disponible (no se proporciona URL en la información)
