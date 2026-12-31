# hoanglinhn0/DongLao-TTS-v1-onnx-655-giong-doc

## Resumen

DongLao-TTS-v1-onnx-655-giong-doc es una variante cuantizada y exportada a ONNX del modelo de síntesis de voz DongLao-TTS-v1, desarrollado por el usuario hoanglinhn0 sobre la base de DongLao/DongLao-TTS-v1. Se trata de un modelo text-to-speech (TTS) de tipo student, con 28,6 millones de parámetros, orientado a inferencia en CPU sin dependencia de PyTorch, que permite clonación de voz zero-shot a partir de una muestra de audio de unos 5 segundos.

El modelo soporta vietnamita, inglés y code-switching entre ambos idiomas, y se distribuye con 655 voces sintéticas predefinidas que pueden invocarse por identificador sin necesidad de grabar una muestra. Su relevancia radica en que ofrece streaming con un time-to-first-audio inferior a 50 ms y un rendimiento de 18 a 28 veces el tiempo real sobre 4 hilos de CPU, con un consumo de memoria de aproximadamente 430 MiB en formato ONNX, lo que lo hace apto para despliegues en entornos sin GPU.

La ficha corresponde a un repositorio de 0,5 GB, con licencia MIT, publicado el 31 de diciembre de 2026 y con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS student (arquitectura concreta no disponible) |
| Parametros totales | 28,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de referencia de voz de hasta 5 s) |
| Tipos de cuantizacion | ONNX (variante cuantizada del modelo base); GGUF mencionado en la documentacion del proyecto |
| Idiomas soportados | vietnamita (vi), ingles (en), code-switching vi-en |
| Licencia | MIT |
| Formato de pesos | ONNX (repo de 0,5 GB); GGUF disponible en el proyecto asociado |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo student más allá de su naturaleza TTS y su tamaño de 28,6 millones de parámetros. El modelo base DongLao-TTS-v1 se entrenó sobre los datasets DongLao/DongLaoAudio-Vi-5000h (5000 horas de audio en vietnamita) y DongLao/DongLaoAudio-Vi-En-2000h (2000 horas de audio vi-en), según los metadatos del repositorio. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta de los datasets ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable es la exportación a ONNX con soporte de streaming y ejecución en CPU sin PyTorch, con un time-to-first-audio inferior a 50 ms y un rendimiento de 18 a 28 veces el tiempo real en 4 hilos de CPU. El proyecto menciona también una variante teacher de mayor calidad y una opción de superresolución de audio (DongLao-AudioSR) para obtener salida a 48 kHz frente a los 24 kHz por defecto.

## Capacidades

- Generación de voz a partir de texto (text-to-speech) en vietnamita e inglés.
- Clonación de voz zero-shot a partir de una muestra de audio de 3 a 10 segundos (se usan hasta 5 segundos, recortados en el silencio más cercano).
- Code-switching vi-en: síntesis de frases que mezclan ambos idiomas en una misma locución.
- Streaming de audio con baja latencia (TTFA inferior a 50 ms).
- 655 voces sintéticas predefinidas invocables por identificador, filtrables por idioma, género y región (bac, trung, nam).
- Ejecución en CPU sin PyTorch mediante la librería donglaotts con extra `[onnx]`.
- Salida de audio a 24 kHz por defecto y opción de 48 kHz mediante DongLao-AudioSR.
- No se menciona soporte de tool calling, agentes, visión ni audio de entrada más allá de la muestra de referencia.

## Casos de uso

- Atención al cliente automatizada en vietnamita: el modelo puede generar respuestas habladas con una voz concreta a partir de una muestra de 5 segundos, integrándose en un IVR o chatbot telefónico que corre en servidores sin GPU.
- Audiolibros y narración de contenidos: con 655 voces predefinidas y streaming de baja latencia, es adecuado para narrar textos largos en vietnamita o inglés con una voz consistente y sin necesidad de grabar locuciones.
- Sistemas de megafonía y avisos en tiempo real: el TTFA inferior a 50 ms y el rendimiento de 18 a 28 veces el tiempo real permiten generar avisos dinámicos en CPU en entornos embebidos o de bajo coste.
- Contenido educativo con code-switching: la capacidad de mezclar vietnamita e inglés en una misma frase lo hace útil para materiales de aprendizaje de idiomas o tutoriales técnicos bilingües.
- Accesibilidad y lectura de pantalla: la clonación zero-shot permite que un usuario aporte su propia voz o una voz preferida para leer texto en aplicaciones de accesibilidad.
- Prototipado y demos en local: al no requerir PyTorch ni GPU y consumir unos 430 MiB en ONNX (87-178 MiB en GGUF), es viable ejecutarlo en portátiles y contenedores ligeros para pruebas de producto.
- Generación de locuciones para vídeo y redes: la combinación de voces predefinidas y clonación permite producir pistas de voz para piezas cortas sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de eficiencia: TTFA inferior a 50 ms en streaming, 18-28 veces el tiempo real en 4 hilos de CPU, y consumo de memoria de 87-178 MiB en GGUF y aproximadamente 430 MiB en ONNX.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en GPU no se proporcionan cifras, pero con 28,6 M de parámetros el modelo es muy ligero y cabría en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y no requiere GPU.
- Cabe en GPU consumer: sí, por tamaño (28,6 M de parámetros), aunque el diseño apunta a ejecución en CPU.
- Opciones de despliegue: librería donglaotts con extra `[onnx]` (pip install "donglaotts[onnx]"), variante GGUF con C++ según el proyecto, y el repositorio GitHub DongLaoAI/donglao-tts que incluye REST API y interfaz web.
- Latencia y throughput: TTFA inferior a 50 ms en streaming; 18-28 veces el tiempo real en 4 hilos de CPU; consumo de 87-178 MiB (GGUF) o ~430 MiB (ONNX).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría (TTS zero-shot multilingüe vi-en). La comparativa con alternativas como XTTS, F5-TTS o modelos TTS de otros proveedores no puede elaborarse sin inventar datos, por lo que se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DongLao-TTS-v1-onnx-655-giong-doc | 28,6 M (student) | no disponible | TTFA <50 ms; 18-28x RT en CPU | MIT | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al tratarse de un modelo entrenado con datasets de audio en vietnamita e inglés, puede reflejar sesgos de los datos de origen.
- Riesgo de alucinación: en TTS el riesgo se manifiesta como pronunciación incorrecta, entonación anómala o artefactos; la model card advierte que el ruido en la muestra de referencia se propaga a la voz generada.
- Limitaciones de contexto o idioma: solo vietnamita e inglés; no se mencionan otros idiomas. La muestra de voz se limita a 5 segundos útiles.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; no obstante, la model card exige usar únicamente voces de personas que hayan dado su consentimiento, lo que es una restricción ética y legal relevante en clonación de voz.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, por lo que su validación comunitaria es nula; la documentación está mayoritariamente en vietnamita; la arquitectura interna no está detallada; el rendimiento reportado se midió en condiciones concretas (4 hilos de CPU) que conviene reproducir antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/hoanglinhn0/DongLao-TTS-v1-onnx-655-giong-doc
- Modelo base: https://huggingface.co/DongLao/DongLao-TTS-v1
- Repositorio GitHub: https://github.com/DongLaoAI/donglao-tts
- Lista de voces (voices.json): https://github.com/DongLaoAI/donglao-tts/blob/main/src/donglaotts/voices/voices.json
- Datasets: https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h y https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h
- Papers referenciados en los tags (arXiv): 2509.06926, 2306.06546, 2505.18825, 2406.11838, 2104.09864, 2505.16932, 2506.04152
