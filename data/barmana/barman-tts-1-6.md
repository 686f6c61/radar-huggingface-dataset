# Barmana/Barman-TTS-1.6

## Resumen

Barman TTS 1.6 es un empaquetado en formato GGUF del modelo de síntesis de voz `n4ze3m/tiny-voca`, publicado por el usuario Barmana. Se trata de un modelo de text-to-speech (TTS) en inglés, orientado a la síntesis local y offline, con dos voces integradas (M2 masculina y F2 femenina) y audio de salida a 24 kHz. El modelo base fue desarrollado por Nazeem y este repositorio solo modifica el nombre del archivo, la identidad GGUF y los metadatos del paquete; los tensores y los datos del fonemizador son idénticos al archivo F16 original.

Con aproximadamente 4,54 millones de parámetros y un archivo GGUF v3 de unos 14,9 MB, es un modelo extremadamente ligero pensado para narración en inglés, herramientas de lectura en voz alta y prototipado de TTS en entornos locales. Su relevancia ahora radica en que permite ejecutar síntesis de voz completamente offline en hardware muy modesto mediante el runtime Audio.cpp, aunque el identificador de familia renombrado en este GGUF puede requerir mapeo manual en builds de Audio.cpp que seleccionan el backend por familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; la model card remite a la del modelo base para detalles) |
| Parametros totales | aproximadamente 4,54 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (archivo v3, aproximadamente 14,9 MB); el archivo incluido se describe como idéntico al F16 upstream |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3) |

Otros datos relevantes: frecuencia de muestreo de audio de 24.000 Hz, dos voces fijas (`M2` masculina y `F2` femenina), controles de selección de voz, velocidad de habla y tono. El sufijo `300m` del nombre del archivo forma parte del nombre de release y no refleja el tamaño real del modelo.

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura ni el entrenamiento: remite explícitamente a la model card del modelo base `n4ze3m/tiny-voca` para los datos de entrenamiento, la arquitectura y la evaluación de calidad de voz. Este empaquetado no incluye resultados de evaluación independientes.

Lo que sí se documenta es que el GGUF contiene los tensores y los datos del fonemizador idénticos al archivo F16 upstream, y que se ha cambiado el identificador de familia embebido a `Barman-tts-1.6-300m`. La guía de Audio.cpp para la familia `tiny_voca` documenta el runtime upstream; las builds de Audio.cpp que seleccionan el runtime por familia pueden necesitar que el nuevo identificador se mapee al backend de tiny-voca, y la síntesis de extremo a extremo con este archivo renombrado aún no ha sido verificada.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con salida de audio a 24 kHz.
- Dos voces integradas y fijas: `M2` (masculina) y `F2` (femenina).
- Controles de voz: selección de voz, velocidad de habla y tono.
- Ejecución local y offline mediante el runtime Audio.cpp.
- Distribución en un único archivo GGUF v3 de aproximadamente 14,9 MB.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni multilingüismo más allá del inglés.

## Casos de uso

- Narración local en inglés: el modelo puede generar voz a 24 kHz para lectura de artículos, documentación o libros en aplicaciones de escritorio, gracias a su ejecución completamente offline y su tamaño de 14,9 MB.
- Herramientas de lectura en voz alta: integrable en lectores de pantalla o extensiones de navegador que necesiten síntesis de voz en inglés sin conexión a servicios en la nube, con control de velocidad y tono.
- Prototipado de TTS: su tamaño reducido y su formato GGUF permiten probar pipelines de síntesis de voz en máquinas sin GPU dedicada antes de migrar a modelos mayores.
- Sistemas embebidos y dispositivos con recursos limitados: al ocupar menos de 15 MB en disco y tener 4,54 millones de parámetros, es candidato para dispositivos con poca memoria o almacenamiento.
- Generación de avisos y locuciones en aplicaciones de escritorio: dos voces fijas (masculina y femenina) cubren casos de notificaciones, tutoriales o mensajes de sistema en inglés.
- Evaluación comparativa de runtimes TTS: sirve como caso de prueba ligero para validar el backend `tiny_voca` de Audio.cpp y el mapeo del identificador de familia renombrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que este empaquetado no tiene evaluación independiente y remite a la evaluación upstream de `n4ze3m/tiny-voca`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo GGUF ocupa aproximadamente 14,9 MB y el modelo tiene unos 4,54 millones de parámetros, por lo que cabe holgadamente en cualquier GPU consumer y probablemente en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sería más que suficiente, y también es viable la inferencia en CPU.
- Cabe en consumer GPU: sí, en cualquier GPU consumer actual y en muchos sistemas sin GPU.
- Opciones de despliegue: runtime Audio.cpp (familia `tiny_voca`, con posible necesidad de mapear el identificador `Barman-tts-1.6-300m` al backend tiny-voca). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Barman TTS 1.6 | aprox. 4,54 millones | no disponible | sin evaluación independiente; remite a upstream | Apache 2.0 | GGUF en Hugging Face |
| n4ze3m/tiny-voca (upstream) | aprox. 4,54 millones | no disponible | evaluación documentada en su model card | Apache 2.0 | F16 y GGUF en Hugging Face |
| Otros modelos TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa más directa es con el modelo base `n4ze3m/tiny-voca`: comparten tensores y fonemizador idénticos, y difieren en el nombre del archivo, la identidad GGUF y los metadatos del paquete. No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Solo ofrece dos voces fijas (`M2` y `F2`); no se documenta clonación de voz ni voces adicionales.
- La síntesis de extremo a extremo con este archivo renombrado aún no ha sido verificada; las builds de Audio.cpp que seleccionan el runtime por familia pueden requerir mapear `Barman-tts-1.6-300m` al backend tiny-voca.
- No hay evaluación independiente de calidad de voz para este empaquetado; la evaluación disponible es la del modelo upstream.
- El sufijo `300m` del nombre del archivo puede inducir a error: el modelo real tiene aproximadamente 4,54 millones de parámetros.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y los avisos de los datos del fonemizador incluidos en el GGUF.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Barmana/Barman-TTS-1.6
- Descarga directa del GGUF: https://huggingface.co/Barmana/Barman-TTS-1.6/resolve/main/Barman-tts-1.6-300m.gguf?download=true
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Release F16 upstream (GGUF): https://huggingface.co/n4ze3m/tiny-voca/tree/main/gguf
- Licencia upstream: https://huggingface.co/n4ze3m/tiny-voca/blob/main/LICENSE
- Guía de Audio.cpp para tiny-voca: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/tiny_voca.md
