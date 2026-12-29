# mrryoutchengdev/khmer-asr-small

## Resumen

`mrryoutchengdev/khmer-asr-small` es un modelo de reconocimiento automático del habla (ASR) en streaming para jemer (khmer) e inglés, con 24 millones de parámetros y arquitectura Zipformer-Transducer. Lo publica el usuario `mrryoutchengdev` como espejo en formato ONNX del modelo original `kiritts/kiri-asr-small`, perteneciente al proyecto Kiri ASR. El problema que resuelve es la transcripción de voz en tiempo real en un idioma de bajos recursos como el jemer, donde los modelos multilingües generalistas suelen ofrecer una cobertura pobre.

Su relevancia práctica radica en el empaquetado: se distribuye con pesos `fp32` y cuantizados `int8` (unos 26 MB en total para la variante cuantizada), lo que permite ejecución en CPU y en dispositivos Android sin conexión. Además, viene integrado con la librería `khmer-asr` v1.0.0 y una APK Android offline, lo que reduce la barrera de despliegue en aplicaciones reales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer-Transducer (encoder, decoder y joiner) |
| Parametros totales | 24 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | jemer (km) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joiner.onnx` y versiones `.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Zipformer-Transducer con tres componentes separados: encoder, decoder y joiner. El decoder y el joiner son ligeros, lo que hace viable la inferencia en streaming picando tramas de audio a medida que llegan. La distribucion en tres grafos ONNX independientes permite cuantizar cada uno por separado; los ficheros `int8` ocupan unos 26 MB en total.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de RLHF o DPO, ni innovaciones tecnicas especificas mas alla del patron Zipformer. El modelo deriva de `kiritts/kiri-asr-small` del proyecto Kiri ASR, cuyos creditos de entrenamiento y pesos pertenecen a los autores originales. El repositorio de `mrryoutchengdev` es un espejo en ONNX bajo Apache-2.0.

## Capacidades

- Reconocimiento automático del habla en jemer e inglés.
- Transcripción en streaming, apta para audio que llega en tiempo real.
- Ejecución offline en CPU y en Android mediante la APK empaquetada.
- Integración directa con la librería Python `khmer-asr` (`KhmerASR().transcribe(...)`).
- Interfaz web local mediante `pip install 'khmer-asr[ui]'` y `khmer-asr ui`.
- Metricas declaradas en la model card: CER (tasa de error de caracteres); no se publican valores.

## Casos de uso

- Transcripción de audio en jemer para atención al cliente: el modelo está entrenado específicamente en jemer y se ejecuta en CPU, por lo que puede desplegarse en servidores modestos para convertir llamadas o mensajes de voz en texto.
- Subtitulado en streaming de vídeo o podcast: su naturaleza de transducer en streaming permite consumir audio por tramas y emitir transcripciones parciales en tiempo real sin esperar al final del fichero.
- Aplicación móvil de dictado offline en Android: la APK incluye los pesos `int8` y funciona sin conexión, útil en zonas con conectividad limitada.
- captura de notas de voz en aplicaciones bilingües jemer-inglés: el modelo cubre los dos idiomas declarados, lo que resulta útil para entornos donde se mezclan ambos.
- Sistema de accesibilidad en kioscos o aplicaciones de atención pública: al ejecutarse en CPU con 26 MB de pesos `int8`, cabe en hardware de bajo coste para transcripción en directo.
- Pipeline de ASR para investigación sobre jemer: al ser un modelo Apache-2.0 con pesos ONNX y vocabulario (`tokens.txt`, `bpe.model`), facilita la evaluación y comparación de sistemas ASR para un idioma de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la metrica CER, pero no incluye valores numéricos ni comparaciones.

## Requisitos de hardware

- VRAM estimada: con 24 M de parámetros, los pesos `fp32` rondan los 96 MB (el repo completo ocupa 0.1 GB con ambos formatos y ficheros de vocabulario); la versión `int8` ocupa unos 26 MB. La huella en memoria es mínima.
- GPU recomendadas: no son necesarias; el modelo está pensado para inferencia en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) lo ejecutaría holgadamente, aunque no aporta ventaja significativa.
- Cabe en consumer GPU: sí, en cualquier GPU con memoria disponible, e incluso en dispositivos sin GPU.
- Opciones de despliegue: la librería `khmer-asr` (Python), la interfaz web incluida, la APK Android y ejecución directa con ONNX Runtime al usar los ficheros `.onnx`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La variante `int8` se describe como "fast, compact", pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `mrryoutchengdev/khmer-asr-small` | 24 M | no disponible | jemer, ingles | Apache-2.0 | ONNX |
| `kiritts/kiri-asr-small` (origen) | no disponible | no disponible | no disponible | Apache-2.0 (según el espejo) | no disponible |
| Whisper (variantes pequeñas) | no disponible en esta ficha | no disponible | multilingüe | MIT (referencia, fuera de la búsqueda) | no disponible |

No hay datos suficientes en la información proporcionada para comparar rendimiento, y el modelo upstream (`kiritts/kiri-asr-small`) es el único comparable documentado. Los datos de las alternativas generalistas no están disponibles.

## Limitaciones y advertencias

- La model card no publica errores (CER) ni evaluación en conjuntos estándar, por lo que el rendimiento real es desconocido.
- Cobertura limitada a jemer e inglés; no se documenta comportamiento en otros idiomas.
- La longitud de contexto y la gestión de audio largo no están documentadas.
- El modelo es un espejo del proyecto Kiri ASR; cualquier problema de calidad de los pesos debe rastrearse al modelo base `kiritts/kiri-asr-small`.
- Licencia Apache-2.0 permisible para uso comercial, pero con obligación de mantener la atribución y el aviso de licencia.
- Al ser un modelo de ASR, puede producir transcripciones incorrectas con ruido de fondo, acentos no vistos o vocabulario específico del dominio; no se documentan sesgos.
- Para producción conviene validar la precisión sobre el corpus propio antes de sustituir un sistema existente.

## Enlaces

- [Hugging Face: mrryoutchengdev/khmer-asr-small](https://huggingface.co/mrryoutchengdev/khmer-asr-small)
- [Modelo base: kiritts/kiri-asr-small](https://huggingface.co/kiritts/kiri-asr-small)
- [Repositorio kiri-asr](https://github.com/mrrtmob/kiri-asr)
- [Repositorio khmer-asr](https://github.com/mrryoutchengdev/khmer-asr)
- [Release khmer-asr v1.0.0](https://github.com/mrryoutchengdev/khmer-asr/releases/tag/v1.0.0)
- [APK Android offline](https://github.com/mrryoutchengdev/khmer-asr/releases/download/v1.0.0/khmer-asr-debug.apk)
