# getwavery/redimnet2

## Resumen

ReDimNet2-B6 en formato GGUF es una conversion del modelo de embeddings de hablante ReDimNet2-B6 de Palabra.ai, realizada por Wavery para su uso con audio.cpp. No es un modelo generativo: transforma audio de voz de una persona en un vector de 192 numeros (embedding) que puede compararse con otro mediante similitud coseno, lo que permite tareas de verificacion e identificacion de hablante.

El modelo original fue entrenado sobre VoxCeleb2 y esta pensado para procesar voz mono a 16 kHz. La relevancia de esta publicacion es practica: facilita la integracion de un modelo de speaker embedding en pipelines de audio en C++/audio.cpp sin depender de frameworks de Python, aunque el archivo conserva los pesos en punto flotante de 32 bits sin cuantizar y el propio autor advierte de que Palabra.ai no respalda esta conversion.

Con 12.604.450 parametros y un archivo de unos 50 MB, es un modelo ligero orientado a inferencia en CPU o GPU modesta, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings de hablante, no generativo) |
| Parametros totales | 12.604.450 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada mono a 16 kHz; duracion maxima no especificada) |
| Tipos de cuantizacion | ninguno; pesos en float32 sin cuantizar |
| Idiomas soportados | no disponible (el modelo opera sobre voz; no se especifican idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de ReDimNet2-B6 mas alla de su naturaleza de modelo de speaker embedding con salida de 192 dimensiones. El checkpoint de origen es `b6-vox2-lm.pt`, entrenado sobre VoxCeleb2, un corpus de audio de voz de celebridades ampliamente usado en tareas de verificacion de hablante.

La conversion a GGUF consiste en cambiar el formato del archivo y renombrar los tensores a los nombres que lee audio.cpp, manteniendo los pesos en float32 sin cuantizacion. No se documentan en la informacion proporcionada detalles sobre datos de entrenamiento adicionales, tecnicas de aumento, funciones de perdida ni procesos de ajuste fino.

## Capacidades

- Extraccion de embeddings de hablante: convierte voz de una persona en un vector de 192 dimensiones.
- Verificacion de hablante: comparacion de dos embeddings mediante similitud coseno para determinar si pertenecen a la misma persona.
- Identificacion de hablante: comparacion de un embedding contra una base de embeddings de referencia.
- Procesamiento de audio mono a 16 kHz.
- Integracion con audio.cpp en C++.
- No es un modelo generativo: no produce texto, codigo ni respuestas conversacionales.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio generativo ni modo de pensamiento.

## Casos de uso

- Verificacion de identidad por voz en aplicaciones de acceso: se extrae el embedding de una frase de prueba y se compara por similitud coseno con el embedding de referencia del usuario; el modelo es adecuado por su tamano reducido y su salida compacta de 192 dimensiones.
- Autenticacion en call centers: permite comprobar si la voz del cliente coincide con la registrada previamente, integrandose en el flujo de atencion mediante audio.cpp sin dependencias de Python.
- Diarizacion de hablantes: combinado con un segmentador de voz, los embeddings permiten agrupar segmentos de audio por hablante en grabaciones de reuniones o entrevistas.
- Deteccion de suplantacion o fraude telefonico: la comparacion de embeddings entre llamadas puede senalar discrepancias entre la voz declarada y la voz real.
- Indexacion y busqueda de archivos de audio: generar un embedding por locutor y almacenarlo permite recuperar grabaciones por hablante mediante busqueda vectorial.
- Control de calidad en datasets de voz: detectar si un mismo hablante aparece etiquetado con identidades distintas o si varias personas se han mezclado en una misma etiqueta.
- Integracion en dispositivos con recursos limitados: su tamano de unos 50 MB y la ausencia de cuantizacion lo hacen viable en CPU y en sistemas embebidos con audio.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado que el archivo de pesos ocupa unos 50 MB en float32 y el modelo tiene 12,6 millones de parametros.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente y una CPU moderna puede ejecutarlo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: audio.cpp; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDimNet2-B6 (GGUF, esta ficha) | 12.604.450 | no disponible | no disponible | MIT | Hugging Face, audio.cpp |
| Otros modelos de speaker embedding (p. ej. ECAPA-TDNN, WavLM-based) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento ni de especificaciones de modelos alternativos, por lo que la comparativa queda limitada a la categoria funcional.

## Limitaciones y advertencias

- No es un modelo generativo: no debe esperarse generacion de texto, codigo ni respuestas.
- Los pesos estan en float32 sin cuantizar, por lo que no se aprovechan las ventajas de tamano de las cuantizaciones GGUF habituales.
- La conversion la realiza Wavery y Palabra.ai no respalda ni este archivo ni a Wavery, segun la propia model card.
- La model card indica que un archivo publicado nunca cambia y que las nuevas versiones reciben un nombre nuevo; conviene fijar la version concreta y verificar el SHA-256.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion disponible.
- La duracion maxima de audio de entrada no esta especificada.
- El modelo original se entrena sobre VoxCeleb2, por lo que su comportamiento fuera de dominios similares (audio telefonico, ruido, acentos no representados) no esta documentado.
- La licencia MIT permite uso comercial, modificacion y redistribucion con la inclusion del aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/getwavery/redimnet2
- Repositorio de audio.cpp: https://github.com/0xShug0/audio.cpp
- Checkpoint original ReDimNet2-B6 (b6-vox2-lm.pt): https://github.com/PalabraAI/redimnet2/releases/download/v1.0.0/b6-vox2-lm.pt
- Repositorio ReDimNet2 de Palabra.ai: https://github.com/PalabraAI/redimnet2
