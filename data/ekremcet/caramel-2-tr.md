# ekremcet/caramel-2-tr

## Resumen

Caramel-2 TR es un ajuste fino en turco de naklecha/caramel-2, un modelo de texto a voz (TTS) de 1.100 millones de parámetros y 48 kHz desarrollado por Cloudy y destilado de openbmb/VoxCPM2. El modelo está pensado para síntesis de voz en streaming y funciona sin conexión en Apple Silicon mediante MLX, lo que lo convierte en una opción práctica para aplicaciones de voz locales en macOS con chips de la serie M.

El ajuste, publicado por ekremcet, añade cuatro voces en turco (una femenina y tres masculinas), seis tonos de entrega, etiquetas de pausa (`<p:200>`, `<p:500>`, `<p:900>`) y vacilaciones naturales. Incluye además un normalizador de texto en turco activado por defecto que expande cifras, fechas, horas, porcentajes y moneda antes de la síntesis, un detalle relevante porque el turco tiene morfología y convenciones de lectura de números que suelen degradar la calidad en modelos TTS multilingües.

La relevancia actual del modelo radica en su combinación de resolución de 48 kHz, streaming de baja latencia en fragmentos de 320 ms y ejecución offline en hardware de consumo, algo poco habitual en modelos TTS de calidad comparable. La versión descrita en la model card es la v4.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS en streaming; destilado de openbmb/VoxCPM2) |
| Parametros totales | 1.100.845.632 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de texto a voz, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors para MLX) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Frecuencia de muestreo | 48 kHz |
| Voces | 4 (1 femenina, 3 masculinas) |
| Tonos de entrega | 6 |
| Tamano del repositorio | 6,9 GB |
| Libreria | mlx |
| Modelo base | naklecha/caramel-2 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se sabe que Caramel-2 es un modelo TTS en streaming de 1,1B parámetros a 48 kHz desarrollado por Cloudy y destilado de openbmb/VoxCPM2. El ajuste en turco se realizó sobre los pesos base de naklecha/caramel-2 (relación `finetune`), aunque no se especifican el número de tokens de audio, la composición del dataset ni si hubo etapas de RLHF o DPO.

Los detalles técnicos que sí se documentan son de inferencia y control: generación en streaming con fragmentos de 320 ms de muestras mono a 48 kHz, decodificación con selección best-of-N (por defecto `best-of 4`, donde se generan cuatro candidatos y se conserva el mejor), etiquetas de pausa insertables en el texto y un normalizador turco que expande dígitos, fechas, horas, porcentajes y moneda antes de la síntesis. La model card menciona que en la demo se eligió el mejor de varios seeds según precisión de Whisper y tono (pitch), lo que sugiere que la selección best-of se apoya en métricas de calidad de audio.

## Capacidades

- Síntesis de voz en turco a 48 kHz con cuatro voces diferenciadas: `caramel-2-tr-female-2` (femenina, F0 mediana de 216 Hz), `caramel-2-tr-male` (barítono, 93 Hz), `caramel-2-tr-narrator` (narrador grave, 136 Hz) y `caramel-2-tr-assistant-m` (masculina estilo asistente, 122 Hz).
- Seis tonos de entrega, entre ellos `normal`, `happy`, `serious`, `excited` y `shout` (los restantes no se enumeran en la información disponible).
- Etiquetas de pausa explícitas en el texto: `<p:200>`, `<p:500>` y `<p:900>`.
- Vacilaciones naturales del habla (por ejemplo, "Şey...").
- Normalizador de texto en turco activado por defecto: expande cifras, fechas, horas, porcentajes y moneda.
- Generación en streaming de baja latencia en fragmentos de 320 ms.
- Selección best-of-N para mejorar la calidad de cada toma.
- Ejecución offline en Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Audiolibros y narración en turco: la voz `caramel-2-tr-narrator` con tono `serious` y etiquetas de pausa permite generar capítulos completos con ritmo controlado, y la salida a 48 kHz evita artefactos en reproducción de alta fidelidad.
- Asistentes de voz locales en macOS: el modelo corre offline con MLX y streaming en fragmentos de 320 ms, adecuado para integrarse en aplicaciones de escritorio que no pueden enviar audio a la nube por privacidad o latencia.
- Atención al cliente automatizada en turco: la voz `caramel-2-tr-assistant-m` y el normalizador integrado permiten leer importes, fechas y horarios correctamente en respuestas de un bot telefónico o de chat con voz.
- Generación de avisos y locuciones con cifras: el normalizador convierte "1.850,50 TL" o "14 Mayıs 2026 saat 15:30" en la lectura hablada correcta, lo que simplifica la producción de anuncios de precios, horarios y recordatorios.
- Doblaje y contenido para redes sociales: los seis tonos de entrega y las vacilaciones naturales permiten producir diálogos con expresividad (por ejemplo, tono `happy` o `excited`) sin grabar locutores.
- Sistemas de accesibilidad: lectura en voz alta de notificaciones, correos o documentos en turco para usuarios con discapacidad visual, con control de pausas para separar secciones.
- Prototipado de interfaces conversacionales: la API de Python (`CaramelEngine`) y la CLI `caramel.py` permiten generar muestras rápidas con distintas voces y tonos para evaluar experiencias de voz antes de invertir en grabación profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, WER, MMLU u otros) en la información disponible. La model card incluye métricas internas de consistencia de género por voz sobre 50 clips de un benchmark propio:

| Voz | F0 mediana | Tomas con género consistente |
|---|---:|---:|
| `caramel-2-tr-female-2` | 216 Hz | 100 % (50/50) |
| `caramel-2-tr-male` | 93 Hz | 98 % (49/50) |
| `caramel-2-tr-narrator` | 136 Hz | 88 % (44/50) |
| `caramel-2-tr-assistant-m` | 122 Hz | 94 % (47/50) |

La métrica de consistencia de género cuenta los clips cuyo tono mediano permanece en el registro del hablante; en tono `shout` el umbral se relaja a 1,9× la referencia (y 230 Hz) para voces masculinas. La model card advierte de que la voz de narrador no siempre mantiene su registro grave.

## Requisitos de hardware

- El modelo está diseñado para Apple Silicon con MLX; se requiere un Mac con chip de la serie M, `uv` y `ffmpeg`.
- No se especifica VRAM ni memoria unificada mínima en la información disponible. El repositorio ocupa 6,9 GB, por lo que se necesita al menos esa cantidad de almacenamiento y memoria unificada suficiente para cargar los pesos.
- No hay datos sobre GPU NVIDIA (A100, H100, RTX 4090) ni sobre despliegue con vLLM, llama.cpp, Ollama o TGI; la librería declarada es MLX.
- El modo streaming entrega fragmentos de 320 ms de muestras mono a 48 kHz, lo que da una latencia mínima del orden de esos 320 ms más el tiempo de cómputo por fragmento.
- No se publican cifras de throughput (caracteres o segundos de audio por segundo de cómputo).
- La generación por defecto usa `best-of 4`, lo que multiplica el coste de cómputo respecto a una sola toma; `--best-of 1` reduce el coste a cambio de menor calidad media.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La referencia más directa es el modelo base del que deriva:

| Modelo | Parametros | Frecuencia | Idioma | Licencia | Notas |
|---|---:|---|---|---|---|
| caramel-2-tr (este modelo) | 1,1B | 48 kHz | Turco | Apache-2.0 | Ajuste fino con 4 voces, 6 tonos, pausas y normalizador turco; MLX |
| naklecha/caramel-2 | 1,1B | 48 kHz | no disponible | no disponible | Modelo base del ajuste; TTS en streaming de Cloudy |
| openbmb/VoxCPM2 | no disponible | no disponible | no disponible | no disponible | Modelo del que se destila Caramel-2 |

No se han encontrado en la información disponible comparativas con otros modelos TTS en turco (por ejemplo, familias multilingües de TTS open source); cualquier comparación de calidad requeriría evaluaciones MOS propias.

## Limitaciones y advertencias

- Solo soporta turco; no hay capacidades multilingües documentadas.
- La voz `caramel-2-tr-narrator` no siempre mantiene su registro grave: la consistencia de género es del 88 %, la más baja de las cuatro voces.
- La calidad depende de la selección best-of; con `--best-of 1` la calidad media puede degradarse.
- No se documentan sesgos específicos, pero al ser un ajuste sobre un dataset de voz turca no descrito, pueden existir sesgos de acento, género o registro no evaluados.
- Riesgo de alucinación en el sentido de prosodia o pronunciación incorrecta en texto fuera de dominio (nombres propios, siglas, extranjerismos), no mitigado por el normalizador.
- El normalizador cubre cifras, fechas, horas, porcentajes y moneda, pero no se detallan otros casos (abreviaturas, unidades, números romanos).
- La licencia Apache-2.0 permite uso comercial, pero la model card no detalla condiciones sobre los datos de entrenamiento ni sobre las voces clonadas o sintéticas.
- Requiere Apple Silicon y MLX; no hay soporte documentado para CUDA ni para servidores Linux con GPU.
- El repositorio pesa 6,9 GB y el flujo de instalación depende de `uv` y `ffmpeg`, lo que añade fricción en entornos gestionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/caramel-2-tr
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Modelo del que se destila: https://huggingface.co/openbmb/VoxCPM2
- Desarrollador de Caramel-2 (Cloudy): https://cloudy.so
- Demo de audio: https://huggingface.co/ekremcet/caramel-2-tr/resolve/main/demo.mp4
- Documentación de `uv`: https://docs.astral.sh/uv/
