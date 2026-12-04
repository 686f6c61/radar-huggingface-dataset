# amkyawdev/nara-mini-v1-voices

## Resumen

Nara Mini v1 (voices) es un repositorio espejo que distribuye los paquetes de voces en formato ONNX del modelo de síntesis de voz Nara Mini v1, desarrollado por el colectivo Nara (autor del repositorio: amkyawdev). El modelo original, alojado en YeeNyunn/nara-mini-v1, es un sistema de text-to-speech orientado al birmano (myanmar) con soporte adicional de inglés, construido sobre la arquitectura Kokoro de hexgrad y con VoxCPM2 (OpenBMB) como fuente de habla sintética para el entrenamiento. Este repositorio concreto no contiene pesos nuevos: es una réplica sin modificaciones del directorio `onnx/` del modelo base, con hashes SHA-256 idénticos, pensada para que la aplicación Nara Studio y el motor Nara Voice Engine descarguen las voces desde una ubicación estable.

El interés práctico del repositorio reside en su formato de despliegue: cuatro voces empaquetadas (`shoon`, `thazin`, `ko-banyar`, `htet-myat`), cada una de 181 MB, con encoder en precisión completa y decoder cuantizado selectivamente a INT8, salida de audio mono a 24 kHz y un fichero `voice.json` que contiene el vocabulario de símbolos, siete vectores de estilo y los centros de bins de longitud. El tamaño total del repositorio ronda los 0,8 GB, lo que lo hace adecuado para integración en aplicaciones móviles Android mediante ONNX Runtime.

La relevancia actual es doble: por un lado, cubre una lengua con escasa representación en el ecosistema TTS open source como es el birmano; por otro, demuestra un patrón de distribución de modelos por paquetes de voz verificables criptográficamente, con licencia Apache-2.0 y sin dependencia de infraestructura propietaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en Kokoro (hexgrad), exportada a ONNX con encoder y decoder separados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | Encoder en precisión completa; decoder cuantizado selectivamente a INT8 |
| Idiomas soportados | birmano (my), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) + `voice.json` |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Kokoro, un diseño de TTS ligero que separa el proceso en un encoder y un decoder exportables de forma independiente a ONNX. En este repositorio, el encoder se distribuye en precisión completa y el decoder en INT8 selectivo, una combinación que reduce el peso del paquete a 181 MB por voz manteniendo la calidad del códec en la parte más sensible. Cada voz incluye siete vectores de estilo y centros de bins de longitud en `voice.json`, lo que permite controlar el estilo prosódico y ajustar la duración de la síntesis sin reentrenar el modelo.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, ni sobre si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica que VoxCPM2 (OpenBMB) se empleó como fuente de habla sintética y que Kokoro es la base arquitectónica, con las atribuciones completas recogidas en los ficheros `NOTICE` y `LICENSE`. La salida es audio mono a 24 kHz.

## Capacidades

- Síntesis de voz (text-to-speech) en birmano con soporte de inglés.
- Cuatro voces preentrenadas: `shoon`, `thazin`, `ko-banyar` y `htet-myat`.
- Control de estilo mediante siete vectores de estilo incluidos en `voice.json`.
- Ajuste de duración mediante centros de bins de longitud.
- Ejecución en dispositivo mediante ONNX Runtime (Python y Android/Kotlin).
- Integración con el motor Nara Voice Engine y la aplicación Nara Studio.
- Verificación de integridad de los paquetes mediante `SHA256SUMS`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de audio, no de texto.

## Casos de uso

- Aplicaciones móviles de accesibilidad para usuarios birmanos: el paquete ONNX de 181 MB por voz se descarga bajo demanda en Android y se ejecuta con ONNX Runtime en el propio dispositivo, sin conexión ni servidores externos, lo que permite lectura de pantalla y navegación por voz en teléfonos de gama media.
- Lectura de noticias y contenidos en birmano: el modelo sintetiza texto a audio a 24 kHz con control de estilo, adecuado para pipelines de publicación que convierten artículos en versiones escuchables para audiencias de Myanmar.
- Asistentes de voz para atención al ciudadano: integración en aplicaciones de servicios públicos que necesitan respuestas habladas en birmano con una latencia baja al ejecutarse localmente.
- Aprendizaje de idiomas: generación de material de escucha en birmano e inglés con distintas voces y estilos, útil para plataformas de enseñanza que necesitan variedad de hablantes sin coste por petición.
- Sistemas de navegación y avisos en vehículo: al ser un modelo pequeño y offline, puede generar indicaciones de voz en birmano dentro del vehículo sin depender de conectividad.
- Integración en aplicaciones de terceros vía Python: el motor `nara_engine` permite generar ficheros WAV desde línea de comandos, lo que facilita prototipado rápido y generación por lotes de audiolibros o pódcast en birmano.
- Distribución verificable de paquetes de voz: el repositorio sirve como espejo estable con hashes SHA-256, útil para equipos que necesitan una fuente fija de artefactos en sus pipelines de compilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS (Mean Opinion Score), tasas de error de pronunciación ni comparaciones cuantitativas con otros sistemas TTS en birmano.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del paquete (181 MB por voz, encoder en FP32 y decoder INT8), la huella en memoria es reducida y compatible con ejecución en CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX ligero, puede ejecutarse en CPU y en GPUs de consumo sin requisitos especiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre, aunque no se detalla en la documentación.
- Opciones de despliegue: ONNX Runtime (Python y Android/Kotlin), motor Nara Voice Engine y aplicación Nara Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Nara Mini v1 (voices) | TTS basado en Kokoro | my, en | 181 MB por voz | Apache-2.0 | ONNX |
| Kokoro (hexgrad) | TTS ligero | múltiples (incluye en) | no disponible | Apache-2.0 | ONNX / PyTorch |
| VoxCPM2 (OpenBMB) | TTS / voz sintética | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros estructurales y de licencia.

## Limitaciones y advertencias

- El repositorio es un espejo sin modificaciones del directorio `onnx/` del modelo base; no introduce mejoras ni correcciones respecto a YeeNyunn/nara-mini-v1.
- Solo cubre birmano e inglés; no hay soporte declarado para otras lenguas.
- No se han publicado evaluaciones objetivas de calidad (MOS, inteligibilidad, naturalidad), por lo que el rendimiento real en producción es incierto.
- Riesgo de alucinación y errores de pronunciación inherente a los sistemas TTS neuronales, especialmente en nombres propios, siglas y números en birmano.
- El decoder está cuantizado a INT8 de forma selectiva; puede haber una pérdida de calidad de audio frente a la versión en precisión completa, no cuantificada en la documentación.
- La licencia Apache-2.0 permite uso comercial, pero exige mantener los avisos de `NOTICE` y `LICENSE` y atribuir correctamente a Nara, Kokoro (hexgrad) y VoxCPM2 (OpenBMB).
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se documentan sesgos lingüísticos ni demográficos del corpus de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amkyawdev/nara-mini-v1-voices
- Modelo base: https://huggingface.co/YeeNyunn/nara-mini-v1
- Sitio web del proyecto: https://naraaudio.app
- Kokoro (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- VoxCPM2 (OpenBMB): https://huggingface.co/openbmb
