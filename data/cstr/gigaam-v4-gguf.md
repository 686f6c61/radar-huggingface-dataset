# cstr/gigaam-v4-GGUF

## Resumen

GigaAM-v4 GGUF es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) ai-sage/GigaAM-v4, publicada por el usuario cstr para su uso con el motor CrispASR. No se trata de un modelo de lenguaje generativo, sino de un sistema especializado de transcripción de audio a texto con arquitectura encoder-decoder y dos cabezas de decodificación alternativas: CTC y RNNT. El modelo base lo desarrolla el equipo de ai-sage (Sber) y se distribuye bajo licencia MIT, lo que facilita su integración tanto en proyectos comerciales como de investigación.

Con aproximadamente 237,7 millones de parámetros, el modelo está pensado para transcripción de audio en ruso e inglés con un coste computacional muy contenido. La conversión GGUF incluye ocho ficheros que combinan dos tipos de cabeza (e2e y raw) con dos niveles de cuantización (f16 y q8_0), permitiendo elegir entre salida con puntuación y mayúsculas (e2e) o texto en minúsculas sin puntuación (raw). El tamaño de cada fichero oscila entre 256 MB y 485 MB, lo que lo hace desplegable en hardware muy modesto.

La relevancia actual de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo ASR ruso de calidad en entornos locales o de borde mediante GGUF y CrispASR, sin depender de servicios en la nube. La verificación de equivalencia numérica realizada por el autor (CER 0.0 frente a la decodificación PyTorch original en audio inglés y ruso) aporta garantías sobre la fidelidad de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (Conformer/Transformer, segun modelo base); cabezas CTC y RNNT |
| Parametros totales | 237.696.429 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de entrada no especificada) |
| Tipos de cuantizacion | f16 y q8_0 (GGUF) |
| Idiomas soportados | Ruso e ingles (segun tags y verificacion del autor) |
| Licencia | MIT |
| Formato de pesos | GGUF (ocho ficheros: e2e/raw x ctc/rnnt x f16/q8_0) |

## Arquitectura y entrenamiento

El modelo base ai-sage/GigaAM-v4 es un sistema ASR con arquitectura encoder-decoder. La conversión GGUF expone dos variantes de decodificación: CTC (Connectionist Temporal Classification), que produce alineamientos frame a frame, y RNNT (Recurrent Neural Network Transducer), que modela de forma autorregresiva la secuencia de salida. Cada variante se ofrece con dos cabezas de salida: e2e, que genera texto con puntuación y mayúsculas, y raw, que produce texto en minúsculas sin puntuación. Los ficheros GGUF contienen una sola cabeza por fichero, de modo que el usuario elige el comportamiento deseado seleccionando el fichero adecuado.

La conversión se realizó con el script models/convert-gigaam-v4-to-gguf.py, con opciones --head e2e|raw y --quant q8_0, a partir de las revisiones rnnt 9fe3ebf50c9e0cce5eed60d546938632238b6a96 y ctc 5b81216afa29c8b5a1a3e64c424c8416e18c1e5b. El autor verificó cada fichero contra la decodificación PyTorch original del checkpoint en audio en inglés (JFK) y en ruso (example.wav de GigaAM), obteniendo CER 0.0 en las 16 ejecuciones de prueba (run 46648024779 de CrispASR en modo heavy-cpu). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Transcripción de audio a texto (ASR) en ruso e inglés.
- Dos modos de salida: e2e (puntuación y mayúsculas) y raw (minúsculas sin puntuación).
- Dos estrategias de decodificación: CTC (más rápida, no autorregresiva) y RNNT (transducer, habitualmente con mejor precisión en secuencias).
- Verificación de equivalencia numérica frente al checkpoint PyTorch original con CER 0.0 en las pruebas del autor.
- Integración con el motor CrispASR mediante el backend gigaam (--backend gigaam).
- Ejecución local sin dependencia de servicios en la nube.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio generativo; es un modelo estrictamente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en ruso: el modelo e2e con RNNT genera texto puntuado y con mayúsculas directamente, adecuado para actas y resúmenes posteriores sin postprocesado.
- Subtitulado de vídeo en inglés y ruso: la variante raw con CTC produce texto plano en minúsculas, fácil de sincronizar con marcas de tiempo en pipelines de subtitulado.
- Asistentes de voz embebidos: con ficheros de 256 MB en q8_0, el modelo cabe en dispositivos de borde y permite reconocimiento de comandos y dictado sin conexión.
- Procesamiento por lotes de archivos de audio en servidores modestos: el bajo número de parámetros (237,7 M) permite transcribir grandes volúmenes con CPU o GPU de gama baja.
- Investigación en ASR multilingüe ruso-inglés: la disponibilidad de dos cabezas y dos cuantizaciones facilita experimentos comparativos de decodificación CTC frente a RNNT.
- Integración en aplicaciones de accesibilidad: dictado y transcripción en tiempo real para usuarios con dificultades motoras, ejecutándose localmente por privacidad.
- Verificación de pipelines de conversión GGUF: los hashes SHA-256 publicados y la comprobación CER 0.0 permiten usar estos ficheros como referencia en pruebas de regresión de herramientas de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta una verificación de equivalencia numérica frente a la decodificación PyTorch original: CER 0.0 en 16 ejecuciones sobre audio en inglés (JFK) y ruso (example.wav), ejecutadas en CrispASR en modo heavy-cpu (run 46648024779).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todos los formatos; los ficheros q8_0 ocupan 256-263 MB y los f16 478-485 MB, por lo que la memoria necesaria para los pesos es muy reducida.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; no se requiere A100 ni H100. Una GTX 1650, RTX 3050 o incluso GPU integrada puede ejecutar el modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo y en CPU.
- Opciones de despliegue: CrispASR con backend gigaam (comando crispasr -m fichero.gguf -f audio.wav); al ser GGUF, es compatible con el ecosistema GGUF en general, aunque la información proporcionada solo documenta CrispASR.
- Latencia y throughput: no disponibles en la información proporcionada; el autor cita una ejecución en modo heavy-cpu sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GigaAM-v4 GGUF (este) | 237,7 M | Ruso, ingles | GGUF (f16, q8_0) | MIT | Cabezas CTC y RNNT, salida e2e/raw |
| Whisper small | ~244 M | Multilingue (~99 idiomas) | Safetensors, GGUF, etc. | MIT | Mayor cobertura de idiomas, ecosistema amplio |
| Whisper base | ~74 M | Multilingue (~99 idiomas) | Safetensors, GGUF, etc. | MIT | Menor tamano, menor precision esperada |
| Vosk (modelos rusos) | Variable (decenas de M) | Ruso y otros | Propietario de Vosk | Apache 2.0 en varios | Enfoque Kaldi clasico, sin transformer |

La comparación con Whisper se ofrece como referencia de categoria (ASR de tamano similar); no se dispone de datos de benchmarks que permitan comparar precision entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Modelo estrictamente ASR: no genera texto libre, no razona y no admite instrucciones; cualquier uso fuera de transcripción de audio no es aplicable.
- Cobertura lingüística limitada a ruso e inglés según los tags y la verificación del autor; el rendimiento en otros idiomas no está documentado.
- No se dispone de información sobre sesgos acústicos, dialectos o calidad en audio con ruido; se recomienda validar con muestras propias antes de producción.
- Riesgo de errores de transcripción en nombres propios, términos técnicos y audio de baja calidad; el CER 0.0 reportado corresponde solo a dos muestras de prueba.
- La licencia MIT del modelo base y de la conversión permite uso comercial, pero conviene verificar las condiciones del modelo base ai-sage/GigaAM-v4 en su repositorio original.
- Solo se documenta compatibilidad con CrispASR; otros motores GGUF pueden no soportar la arquitectura GigaAM sin adaptaciones.
- La fecha de creación del repositorio (2026-12-01) y la ausencia de likes sugieren un proyecto reciente y poco validado por la comunidad; conviene contrastar los hashes SHA-256 publicados.
- No se especifican la ventana de audio de entrada ni los requisitos de muestreo; es necesario consultar la documentación de CrispASR o del modelo base.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/cstr/gigaam-v4-GGUF
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Motor CrispASR: https://github.com/CrispStrobe/CrispASR
- Ejecución de verificación citada por el autor: run 46648024779 de CrispASR (heavy-cpu)
