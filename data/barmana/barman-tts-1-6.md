# Barmana/Barman-TTS-1.6

## Resumen

Barman TTS 1.6 es un modelo de síntesis de voz (text-to-speech) en inglés, publicado por Barmana como un único archivo GGUF derivado del modelo upstream tiny-voca de n4ze3m. Se trata de un modelo muy compacto, de aproximadamente 4,54 millones de parámetros, pensado para síntesis local y offline con una tasa de muestreo de 24 kHz y dos voces integradas (`M2` masculina y `F2` femenina).

El modelo no introduce cambios en los tensores respecto al archivo F16 original de tiny-voca: el trabajo de Barmana consiste en el empaquetado en GGUF v3 (unos 14,9 MB), la actualización de metadatos y el cambio del identificador de familia embebido a `Barman-tts-1.6-300m`. Su relevancia radica en que permite ejecutar TTS en inglés en entornos con recursos muy limitados mediante el runtime audio.cpp, sin dependencias de red.

Es importante señalar que se trata de un repackaging sin evaluación independiente: el autor remite a la model card de tiny-voca para arquitectura, datos de entrenamiento y calidad de síntesis, y advierte de que la síntesis end-to-end con el archivo renombrado aún no está verificada en audio.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; la model card remite a la documentación de tiny-voca) |
| Parámetros totales | Aproximadamente 4,54 millones (según el upstream) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF v3 (un único archivo, unos 14,9 MB); el resto de cuantizaciones no está disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 |
| Voces | Dos voces fijas: `M2` (masculina) y `F2` (femenina) |
| Frecuencia de muestreo | 24.000 Hz |
| Controles de voz | Selección de voz, velocidad de habla y tono (pitch) |
| Modelo base | n4ze3m/tiny-voca |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: la model card de este repositorio remite explícitamente a la model card de tiny-voca para la arquitectura, los datos de entrenamiento y la evaluación de calidad de la voz. Lo único que se indica es que los tensores y los datos del fonemizador incluidos son idénticos al archivo F16 upstream, y que el modelo tiene aproximadamente 4,54 millones de parámetros.

El proceso de este release es exclusivamente de empaquetado: conversión a GGUF v3, actualización de nombre de archivo, identidad y metadatos del paquete, y cambio del identificador de familia embebido de `tiny_voca` a `Barman-tts-1.6-300m`. No se documenta ningún entrenamiento adicional, ajuste fino ni proceso de RLHF/DPO en este repositorio. Los avisos de licencia de los datos del fonemizador incluidos se conservan dentro del propio GGUF.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida de audio a 24 kHz.
- Dos voces predefinidas: `M2` (masculina) y `F2` (femenina).
- Control de velocidad de habla y de tono (pitch) además de la selección de voz.
- Ejecución local y offline mediante el runtime audio.cpp, sin llamadas a servicios externos.
- Fonemización integrada: los datos del fonemizador viajan dentro del archivo GGUF.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni otros idiomas distintos del inglés.

## Casos de uso

- Narración local en inglés: generar locuciones para vídeos, audiolibros o contenidos formativos ejecutando el GGUF con audio.cpp en una máquina sin GPU dedicada, gracias a los 4,54 millones de parámetros y al archivo de 14,9 MB.
- Herramientas de lectura en voz alta (read-aloud): integrar el modelo en lectores de documentos o navegadores para leer texto en inglés en tiempo real, con control de velocidad ajustable por el usuario.
- Prototipado de TTS: validar pipelines de síntesis, formatos de entrada y flujos de audio antes de migrar a modelos mayores, usando las dos voces fijas para pruebas A/B de tono y velocidad.
- Sistemas embebidos y dispositivos de borde: el tamaño reducido del GGUF permite incluir síntesis de voz en dispositivos con poca memoria, sin conexión a internet.
- Accesibilidad: convertir avisos, notificaciones o contenido de aplicaciones en audio en inglés para usuarios con discapacidad visual, con despliegue totalmente local por privacidad.
- Generación de avisos y mensajes pregrabados dinámicos: producir clips de audio en inglés bajo demanda (por ejemplo, avisos de estado o confirmaciones) en lugar de almacenar grabaciones estáticas, eligiendo voz, velocidad y tono según el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que este repackaging no cuenta con resultados de evaluación independientes y remite a la model card de tiny-voca para la evaluación de calidad de la voz del modelo upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 4,54 millones de parámetros y un GGUF de 14,9 MB, el modelo está diseñado para ejecutarse en CPU y en equipos con memoria muy limitada.
- GPU recomendadas: no se especifican; por el tamaño del modelo no requiere GPU dedicada, y cualquier GPU consumer sería suficiente en caso de usarse.
- Cabida en GPU consumer: sí, con amplio margen, dado el tamaño del archivo (14,9 MB); también es viable en CPU.
- Opciones de despliegue: audio.cpp (runtime documentado para la familia `tiny_voca`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles.
- Advertencia de compatibilidad: el identificador de familia embebido se cambió a `Barman-tts-1.6-300m`; las builds de audio.cpp que seleccionan el runtime por familia pueden necesitar mapear el nuevo identificador al backend de tiny-voca, y la síntesis end-to-end con este archivo renombrado aún no está verificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Barman TTS 1.6 | ~4,54 M | Inglés | no disponible | Apache 2.0 | GGUF v3 | Repackaging de tiny-voca; 2 voces; 24 kHz |
| n4ze3m/tiny-voca (upstream) | ~4,54 M | Inglés | no disponible | Apache 2.0 | F16 y GGUF | Modelo original con evaluación documentada |
| Otras alternativas TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

La única comparación documentada es con el propio modelo upstream tiny-voca, del que este release hereda tensores, fonemizador y licencia, diferenciándose solo en el empaquetado GGUF y los metadatos.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe documentado.
- Solo ofrece dos voces fijas (`M2` y `F2`); no se documenta clonación de voz ni voces adicionales.
- Sin evaluación independiente: la calidad de la síntesis no está verificada para este repackaging y se remite a la evaluación del upstream.
- Riesgo de incompatibilidad en runtime: el cambio del identificador de familia a `Barman-tts-1.6-300m` puede romper builds de audio.cpp que seleccionen el backend por familia; la síntesis end-to-end con el archivo renombrado no está verificada.
- El sufijo `300m` del nombre de archivo no refleja el tamaño real del modelo (aproximadamente 4,54 millones de parámetros), lo que puede inducir a error al estimar requisitos.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse las atribuciones y los avisos de licencia del proyecto upstream tiny-voca y de los datos del fonemizador incluidos en el GGUF.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de longitud de texto de entrada; al ser un modelo TTS, el riesgo principal es la calidad de la pronunciación y la naturalidad, no verificadas en este release.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Barmana/Barman-TTS-1.6
- Descarga directa del GGUF: https://huggingface.co/Barmana/Barman-TTS-1.6/resolve/main/Barman-tts-1.6-300m.gguf?download=true
- Modelo base (tiny-voca): https://huggingface.co/n4ze3m/tiny-voca
- Archivos GGUF del upstream: https://huggingface.co/n4ze3m/tiny-voca/tree/main/gguf
- Licencia del upstream: https://huggingface.co/n4ze3m/tiny-voca/blob/main/LICENSE
- Guía de audio.cpp para tiny-voca: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/tiny_voca.md
