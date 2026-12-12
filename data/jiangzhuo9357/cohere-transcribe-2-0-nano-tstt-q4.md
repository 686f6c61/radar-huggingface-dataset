# jiangzhuo9357/cohere-transcribe-2.0-nano-tstt-q4

## Resumen

cohere-transcribe-2.0-nano-tstt-q4 es una conversión cuantizada a 4 bits del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollado originalmente por CohereLabs y redistribuido por el usuario jiangzhuo9357. El modelo resultante se empaqueta como un único fichero de 257.186.172 bytes en formato `.tstt`, el formato propietario de la herramienta tstt (spelabs.ai), pensado para inferencia de ASR en dispositivo (on-device). No guarda relación oficial con Cohere ni está respaldado por la compañía.

El problema que resuelve es el de llevar un modelo de transcripción multilingüe a entornos con recursos limitados: al reducir las matrices grandes a 4 bits con grupos de 32 y escala float16, el peso total baja a unos 0,3 GB, lo que permite ejecutarlo en navegador o en hardware de gama baja. Cubre 14 idiomas (inglés, alemán, francés, italiano, español, portugués, griego, neerlandés, polaco, árabe, vietnamita, chino, japonés y coreano) y mantiene la licencia Apache-2.0 del modelo original.

Es relevante ahora porque el ecosistema de ASR en abierto está migrando hacia formatos empaquetados y cuantizados que simplifican el despliegue en cliente, y este repositorio ejemplifica esa tendencia: un solo fichero verificable por partes mediante manifiesto con SHA-256. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo base es limitada en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de transcripción de voz Cohere Transcribe 2.0 Nano) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en grupos de 32 con escala float16 por grupo; embedding y proyección de salida en 8 bits con escala por fila; resto de tensores en float32 |
| Idiomas soportados | en, de, fr, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tstt` (formato de tstt), distribuido en 11 partes de 24 MiB más manifiesto JSON |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Cohere Transcribe 2.0 Nano; se trata de un modelo de reconocimiento automático del habla (pipeline `automatic-speech-recognition`) del que no se especifican capa a capa ni tipo de encoder/decoder. Lo que sí se documenta es el proceso de conversión: se partió de la revisión `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8` del repositorio original y se aplicó el conversor `convert_cohere.py` de tstt con `--quant q4 --group 32`. Las matrices grandes quedan en 4 bits con escala float16 por grupo de 32; el embedding de tokens (atado a la proyección de salida) se mantiene en 8 bits con escala por fila; el resto de tensores permanece en float32.

Una decisión técnica destacable es la exclusión de las cabezas de timestamps y alineación, lo que implica que esta conversión no proporciona marcas temporales ni alineamiento a nivel de palabra. El fichero se entrega troceado en 11 partes para permitir descarga y caché progresiva en navegador, con verificación individual de cada parte contra el manifiesto (tamaño y SHA-256). No se aportan datos sobre volumen de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Transcripción de voz a texto en 14 idiomas, incluidos español, inglés, alemán, francés, italiano, portugués, neerlandés, polaco, griego, árabe, vietnamita, chino, japonés y coreano.
- Inferencia en dispositivo (on-device) gracias al empaquetado en un único fichero de ~257 MB y a la cuantización 4 bits.
- Ejecución potencial en navegador mediante descarga por partes y verificación con manifiesto SHA-256.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la propia transcripción.
- No se documentan modos especiales como thinking mode ni etiquetas think.
- No se documenta soporte de marcas temporales ni alineación, ya que esas cabezas fueron eliminadas en la conversión.

## Casos de uso

- Subtitulado automático en directo para vídeo o streaming: el modelo transcribe audio en uno de los 14 idiomas soportados y, al caber en ~0,3 GB, puede ejecutarse en el propio equipo de captura o en un servidor modesto, reduciendo la latencia de ida y vuelta.
- Dictado por voz en aplicaciones de escritorio o web: al ser un fichero único descargable por partes y verificable, encaja en clientes que necesitan transcripción local sin enviar audio a la nube, con implicaciones claras de privacidad.
- Transcripción de reuniones y notas de voz: útil para generar actas o resúmenes posteriores en entornos corporativos donde el audio no puede salir del perímetro; la ausencia de timestamps obliga a post-procesar si se necesitan marcas temporales.
- Accesibilidad para personas con discapacidad auditiva: conversión de audio a texto en tiempo real en dispositivos de gama baja, incluidos móviles o navegadores, gracias al tamaño reducido del modelo.
- Asistentes de voz embebidos en dispositivos IoT o edge: el formato `.tstt` y la cuantización 4 bits permiten integrar ASR en hardware con poca memoria, como Raspberry Pi o sistemas empotrados.
- Pre-procesado de datasets de audio multilingües: transcripción por lotes de corpus en los 14 idiomas cubiertos para tareas de etiquetado, búsqueda o análisis, ejecutando el modelo en CPU o GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el fichero pesa 257.186.172 bytes (~0,24 GiB), por lo que el peso en memoria ronda los 0,25-0,3 GB más el overhead del runtime.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 1-2 GB de memoria libre debería poder alojarlo, pero no se documenta compatibilidad con modelos concretos.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en cualquier GPU de consumo moderna (GTX 1050 en adelante, RTX 20/30/40, etc.), aunque no se confirma en la información disponible.
- Opciones de despliegue: el formato `.tstt` es específico de la herramienta tstt (tstt.spelabs.ai); no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros runners de ASR convencionales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-tstt-q4 | no disponible | no disponible | 14 | Apache-2.0 | `.tstt` (4 bits) |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | 14 | Apache-2.0 | safetensors (pesos originales) |
| Whisper large-v3 (referencia de la categoría) | ~1.550 M | 30 s de audio | ~99 | MIT | safetensors, GGUF, etc. |

La comparación con Whisper large-v3 se ofrece solo como referencia de categoría; no se dispone de datos de rendimiento del modelo Cohere que permitan una comparación cuantitativa. No se han identificado en la información proporcionada otros modelos comparables de la misma familia o tamaño.

## Limitaciones y advertencias

- No es un modelo oficial de Cohere: la model card indica explícitamente que no está afiliado ni respaldado por Cohere.
- Ausencia de cabezas de timestamps y alineación: no se pueden obtener marcas temporales ni alineamiento a nivel de palabra con esta conversión.
- Formato propietario `.tstt`: requiere la herramienta tstt de spelabs.ai; no es un formato estándar y limita la portabilidad a otros runners.
- Riesgo de alucinación y errores de transcripción inherentes al modelo base; no se documentan tasas de error por idioma.
- Sesgos conocidos del modelo base no documentados en la información disponible; al ser un modelo multilingüe, el rendimiento puede variar notablemente entre idiomas.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE.txt` y `NOTICE` para conocer los cambios declarados por el autor de la conversión.
- Descargas y likes a cero en el momento de la consulta: repositorio sin validación comunitaria, lo que desaconseja su uso en producción sin pruebas propias.
- El proceso de descarga exige concatenar 11 partes y verificar el SHA-256; un error en la concatenación produce un fichero inválido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jiangzhuo9357/cohere-transcribe-2.0-nano-tstt-q4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Herramienta tstt: https://tstt.spelabs.ai
