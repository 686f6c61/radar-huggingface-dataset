# mrryoutchengdev/khmer-voice-tts-small

## Resumen

Khmer Voice TTS Small (ONNX) es un paquete de modelos de síntesis de voz (text-to-speech) en jemer (khmer) distribuido en formato ONNX por el usuario mrryoutchengdev, pensado para inferencia offline en CPU y para su integración en la aplicación Android khmer-voice. No es un modelo entrenado desde cero: el repositorio reagrupa y exporta a ONNX varios modelos VITS existentes (una voz femenina y una voz masculina heredadas, más un paquete multi-hablante de seis voces derivado de Lykheang/khmer_vits_tts_v1).

El componente principal, `khmer_multi_v1.onnx`, es un VITS multi-hablante con 10 identificadores de hablante en el mapa de metadatos y audio mono a 22.050 Hz, exportado con ejes dinámicos y entradas de escalas VITS nativas (`length_scale`, `noise_scale`, `noise_scale_w`). Los modelos heredados son `model.onnx` (voz femenina, 22.050 Hz) y `male.onnx` (voz masculina, 16.000 Hz). El repositorio ocupa 0,5 GB en total.

Su relevancia es práctica: permite TTS en jemer completamente offline en dispositivos Android con ONNX Runtime, sin depender de servicios en la nube, algo poco común para un idioma con recursos limitados como el jemer. La licencia CC-BY-SA-4.0 condiciona el uso comercial y exige atribución y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech condicional de extremo a extremo, con generador neuronal y decodificador de flujo) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS; la longitud de entrada depende del texto y de `length_scale`) |
| Tipos de cuantizacion | No disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Jemer (km) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (`khmer_multi_v1.onnx`, `model.onnx`, `male.onnx`), acompañados de metadatos JSON |

Otros datos relevantes del paquete: frecuencia de muestreo de 22.050 Hz mono para los modelos multi-hablante y femenino, y 16.000 Hz mono para el masculino; vocabulario de 81 símbolos para el paquete multi-hablante; mapa de hablantes con identificadores 0..9; escalas VITS por defecto documentadas para la voz femenina heredada (`length_scale=1.15`, `noise_scale=0.5`, `noise_scale_w=0.6`); tamaño del repositorio, 0,5 GB.

## Arquitectura y entrenamiento

Todos los modelos del paquete son VITS (Kim et al., 2021), una arquitectura de TTS de extremo a extremo que combina una red de codificación de texto, un prior variacional condicionado por alineamiento monótono y un generador adversarial de audio, lo que permite sintetizar formas de onda directamente sin vocoder separado. En el paquete conviven tres exportaciones ONNX: `khmer_multi_v1.onnx` (multi-hablante, exportado desde Lykheang/khmer_vits_tts_v1 con ejes dinámicos y entradas `sid` y escalas VITS), `model.onnx` (reempaquetado desde sengtha/khmer-tts-female-v2, entrenado con Coqui TTS sobre el corpus DDD-Cambodia) y `male.onnx` (exportado desde sengtha/khmer-tts-male-v2, implementación VITS de Transformers a 16 kHz).

Los datos de entrenamiento documentados corresponden a los modelos de origen: el paquete multi-hablante se entrenó sobre el Khmer ASR Cultural Dataset de Digital Divide Data (36,6 horas, 10 hablantes), y la voz femenina sobre el corpus DDD-Cambodia. No se indican el número total de tokens, la composición completa del dataset ni si hubo etapas de ajuste fino o preferencias; tampoco se documenta RLHF, DPO ni innovaciones técnicas adicionales más allá de la propia exportación a ONNX con ejes dinámicos para inferencia en dispositivo.

## Capacidades

- Síntesis de voz (text-to-speech) en jemer a partir de texto en grafemas jemeres.
- Voz multi-hablante en `khmer_multi_v1.onnx`: selección de hablante mediante el identificador `sid` (mapa 0..9 en `khmer_multi_v1_meta.json`).
- Control de prosodia y velocidad mediante las escalas VITS (`length_scale`, `noise_scale`, `noise_scale_w`).
- Dos voces adicionales heredadas: femenina a 22.050 Hz y masculina a 16.000 Hz, con sus metadatos de vocabulario y frecuencia de muestreo.
- Inferencia offline en CPU mediante ONNX Runtime, orientada a integración Android (`OfflineKhmerTts.kt` en el proyecto khmer-voice).
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni otras modalidades; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de notificaciones y mensajes en Android: la aplicación khmer-voice puede descargar `khmer_multi_v1.onnx` y `khmer_multi_v1_meta.json` desde URLs directas del repositorio y sintetizar en el dispositivo sin conexión, con latencia baja al ejecutarse en ONNX Runtime sobre CPU.
- Accesibilidad para personas con discapacidad visual: un lector de pantalla en jemer puede invocar el modelo femenino o masculino para leer contenidos de interfaz; el mapa de hablantes permite ofrecer voces alternativas al usuario.
- Navegación y avisos en aplicaciones rurales o sin cobertura: al ser un paquete de 0,5 GB descargable una sola vez, funciona íntegramente offline donde no hay conectividad fiable.
- Aprendizaje de idiomas y alfabetización: el vocabulario de 81 símbolos jemeres y las voces múltiples permiten generar ejemplos de pronunciación para materiales educativos.
- Audiolibros y lectura de artículos cortos en jemer: la entrada de texto en grafemas con inserción automática de símbolo en blanco (`@`) simplifica la normalización de corpus de texto para generar locuciones.
- Integración en pipelines de accesibilidad web o kioscos: se puede exponer mediante un servicio local con ONNX Runtime y devolver WAV a 22.050 Hz, sin costes de API externa, con la obligación de cumplir CC-BY-SA-4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay métricas objetivas documentadas (MOS, WER, RTF, latencia) para ninguno de los tres modelos del paquete.

## Requisitos de hardware

- VRAM: no aplica de forma directa; el objetivo declarado es inferencia en CPU con ONNX Runtime. No se documenta el tamaño en memoria de cada grafo ONNX.
- GPU recomendadas: no disponibles; al ser un modelo VITS de tamaño reducido, cualquiera es potencialmente válida si se ejecuta con el proveedor CUDA de ONNX Runtime, pero no hay datos del autor.
- GPU de consumo: el modelo está diseñado para ejecutarse en dispositivos Android, por lo que se asume que cabe en hardware móvil actual, aunque no se publican requisitos mínimos concretos.
- Opciones de despliegue: ONNX Runtime (Python y Android), con instrucciones directas de uso en Python y clases para Android (`OfflineKhmerTts.kt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; no se indican tiempos de inferencia ni de streaming.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Voces | Frecuencia | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| mrryoutchengdev/khmer-voice-tts-small | VITS (ONNX) | Jemer | 6+ (paquete multi) y 2 heredadas | 22.050 Hz y 16.000 Hz | ONNX + JSON | CC-BY-SA-4.0 | Hugging Face |
| Lykheang/khmer_vits_tts_v1 | VITS | Jemer | Multi-hablante | 22.050 Hz | Originales | CC-BY-SA-4.0 | Hugging Face |
| sengtha/khmer-tts-female-v2 | VITS (Coqui TTS) | Jemer | 1 femenina | 22.050 Hz | Originales | CC-BY-SA-4.0 | Hugging Face |
| sengtha/khmer-tts-male-v2 | VITS (Transformers) | Jemer | 1 masculina | 16.000 Hz | Originales | No especificada en origen | Hugging Face |

La ventaja diferencial de este paquete frente a los modelos de origen es exclusivamente operativa: todo está exportado a ONNX con ejes dinámicos y metadatos listos para consumo, lo que simplifica la integración en Android y en inferencia CPU. No hay diferencias de calidad demostradas porque no existe benchmark comparativo.

## Limitaciones y advertencias

- Solo cubre jemer; textos en otros idiomas o con caracteres fuera del vocabulario de 81 símbolos se filtran o se mapean a símbolos desconocidos, con riesgo de pronunciación incorrecta.
- Riesgo de artefactos y errores de pronunciación propios de VITS en textos largos, dibujos de alineamiento largos y números, siglas o extranjerismos no normalizados.
- El modelo masculino heredado procede de una fuente cuya licencia no está especificada en origen; su uso comercial puede ser problemático y conviene verificarlo con el autor original.
- La licencia CC-BY-SA-4.0 obliga a atribución y a compartir bajo la misma licencia las obras derivadas, lo que puede afectar a la distribución de la aplicación que lo integre.
- La voz femenina proviene de un único corpus (DDD-Cambodia) y puede arrastrar sesgos de registro y de locutor propios del dataset.
- No hay cuantizaciones documentadas ni pruebas publicadas de latencia o calidad (MOS), por lo que el rendimiento real en producción debe medirse.
- El repositorio mezcla un paquete multi-hablante y dos modelos heredados con frecuencias de muestreo distintas (22.050 y 16.000 Hz); es necesario respetar los metadatos JSON de cada variante para evitar reutilizar el vocabulario equivocado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrryoutchengdev/khmer-voice-tts-small
- Repositorio de aplicación Android: https://github.com/mrryoutchengdev/khmer-voice
- Modelo base declarado: https://huggingface.co/sengtha/khmer-tts-female-v2
- Voz masculina heredada: https://huggingface.co/sengtha/khmer-tts-male-v2
- Paquete multi-hablante de origen: https://huggingface.co/Lykheang/khmer_vits_tts_v1
- Código del paquete multi-hablante: https://github.com/LykheangPeng/Khmer_VITs_TTS
- Descarga directa del modelo multi-hablante: https://huggingface.co/mrryoutchengdev/khmer-voice-tts-small/resolve/main/khmer_multi_v1.onnx
- Metadatos del modelo multi-hablante: https://huggingface.co/mrryoutchengdev/khmer-voice-tts-small/resolve/main/khmer_multi_v1_meta.json
