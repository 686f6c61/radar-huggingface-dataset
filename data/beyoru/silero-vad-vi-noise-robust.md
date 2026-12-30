# beyoru/silero-vad-vi-noise-robust

## Resumen

`beyoru/silero-vad-vi-noise-robust` es un fine-tune del detector de actividad de voz (VAD) Silero VAD en su version 6.3, publicado por el usuario `beyoru` y orientado a agentes de voz en vietnamita. El modelo mantiene exactamente las mismas entradas, salidas y tamano que el ONNX original (2,2 MB), por lo que funciona como sustituto directo (drop-in replacement) en cualquier pipeline que ya use Silero VAD.

Su proposito es mejorar la robustez frente a ruido de fondo y voces de personas presentes que no son el usuario, un escenario tipico en agentes conversacionales desplegados en entornos reales. El coste de esa mejora es un cierre de turno mas lento: la mediana pasa de 0,21 s a 0,58 s y el p90 de 0,37 s a 0,98 s.

Es relevante porque el ajuste se limita a la ruta de 16 kHz y se distribuye bajo licencia MIT con formato ONNX, lo que permite integrarlo en despliegues existentes sin cambios de infraestructura. El repositorio no tiene descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente (LSTM) propia de Silero VAD 6.3, exportada a ONNX |
| Parametros totales | No disponible (tamano del fichero ONNX: 2,2 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa frames de 512 muestras a 16 kHz (32 ms por frame) |
| Tipos de cuantizacion | No disponible; se distribuye un unico fichero ONNX (`silero_vad_noise_robust.onnx`) |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | MIT (Copyright (c) 2020-present Silero Team) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de Silero VAD 6.3, un detector de actividad de voz basado en LSTM que opera sobre frames de audio de 512 muestras a 16 kHz y devuelve una probabilidad de voz por frame. El fine-tune de `beyoru` conserva la misma arquitectura, interfaz y tamano del fichero, de modo que la inferencia se realiza mediante la clase `OnnxWrapper` de la libreria `silero_vad` con `force_onnx_cpu=True`.

No se dispone de informacion sobre el numero de tokens o horas de audio empleados en el ajuste, la composicion del dataset, ni sobre el uso de tecnicas de alineacion o refuerzo. La model card unicamente indica que el objetivo del ajuste es ignorar mejor el ruido de fondo y las voces de terceros, y que la ruta de 8 kHz no fue ajustada: en esa frecuencia el modelo devuelve la misma salida que Silero 6.3 original.

## Capacidades

- Deteccion de actividad de voz en tiempo real por frames de 512 muestras a 16 kHz.
- Salida de timestamps de voz mediante `get_speech_timestamps`, con umbrales configurables (`threshold` y `neg_threshold`).
- Robustez mejorada frente a ruido de fondo y habla de personas presentes distintas del hablante principal.
- Funcionamiento en streaming dentro de agentes de voz conversacionales.
- Compatibilidad directa con el flujo de trabajo y la API de Silero VAD.
- Procesamiento en CPU mediante ONNX.
- No soporta generacion de texto, vision, tool calling ni funciones de agente mas alla de la deteccion de voz.

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo permite cerrar turnos de forma fiable en llamadas con ruido ambiental, a costa de una latencia de cierre de turno mediana de 0,58 s.
- Transcripcion con deteccion de voz en vietnamita: se puede segmentar el audio antes de alimentar un ASR, filtrando musica o ruido de fondo con los umbrales recomendados (0,6 para voz y 0,3 para silencio).
- Interfaz de voz en dispositivos embebidos: el fichero ONNX de 2,2 MB puede ejecutarse en CPU con muy poca memoria, lo que lo hace apto para Raspberry Pi o similar.
- Pipelines de grabacion y diarizacion: usar el VAD como etapa previa para marcar segmentos con voz y reducir el coste de modelos posteriores.
- Asistentes en entornos abiertos (oficinas, coches): el ajuste frente a habla de terceros reduce las falsas activaciones cuando hay conversaciones en segundo plano.
- Sistemas de escucha activa y wake-word: el modelo puede encadenarse antes de un detector de palabra de activacion para descartar silencio y ruido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye cifras de latencia de cierre de turno obtenidas en pruebas internas:

| Metrica | Silero VAD 6.3 original | Este fine-tune |
|---|---|---|
| Cierre de turno, mediana | 0,21 s | 0,58 s |
| Cierre de turno, p90 | 0,37 s | 0,98 s |

Las condiciones exactas de la comparacion (ajustes de umbrales del modelo original) no fueron registradas por el autor, por lo que las cifras deben tomarse con cautela.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta pensado para ejecutarse via ONNX en CPU; el autor recomienda `force_onnx_cpu=True`.
- VRAM: no requiere GPU; el modelo ocupa 2,2 MB en disco y su huella de memoria en CPU es minima.
- GPU recomendadas: cualquiera con soporte de ONNX Runtime, aunque no es necesario.
- Cabe sobradamente en GPU de consumo y en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime, mediante la libreria `silero_vad` (clase `OnnxWrapper`).
- Latencia: frame de 32 ms a 16 kHz; cierre de turno con 10 frames de silencio (320 ms), con mediana observada de 0,58 s y p90 de 0,98 s.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Licencia | Enfoque | Cierre de turno |
|---|---|---|---|---|---|
| Silero VAD 6.3 (original) | 2,2 MB | ONNX | MIT | VAD generico | 0,21 s mediana / 0,37 s p90 |
| beyoru/silero-vad-vi-noise-robust | 2,2 MB | ONNX | MIT | VAD robusto al ruido en vietnamita (16 kHz) | 0,58 s mediana / 0,98 s p90 |
| Otros VAD open source (WebRTC VAD, Ten VAD, etc.) | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada por el autor es frente a Silero VAD 6.3, del que este modelo es una variante afinada. No se dispone de datos de otros detectores de voz.

## Limitaciones y advertencias

- Solo se ha ajustado la ruta de 16 kHz; la ruta de 8 kHz produce la misma salida que Silero VAD 6.3 original.
- El cierre de turno es mas lento que el modelo base (mediana 0,58 s frente a 0,21 s), lo que puede penalizar agentes que necesiten respuestas muy rapidas.
- El autor recomienda no activar el reinicio periodico del LSTM, ya que empeora el rendimiento del modelo.
- No hay informacion sobre sesgos, composicion del dataset de ajuste ni evaluacion de falsos positivos/negativos.
- La licencia MIT permite uso comercial, pero al derivar de Silero VAD mantiene la atribucion al Silero Team.
- El repositorio no tiene descargas ni likes y el autor no aporta documentacion de validacion externa, por lo que conviene evaluarlo en el dominio de despliegue antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/beyoru/silero-vad-vi-noise-robust
- Repositorio de Silero VAD: https://github.com/snakers4/silero-vad
