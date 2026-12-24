# My-Name-Is-Jeff/vitrine-sing

## Resumen
Vitrine-sing es un repositorio de modelos de separación de fuentes de audio orientados a la reproducción de karaoke en iPhone mediante Core ML. El autor, My-Name-Is-Jeff, lo publica como espejo de Darkkos/spoti-sing para que la aplicación Vitrine pueda descargar los ficheros compilados `.mlmodelc` con verificación de tamaño y SHA-256.

El modelo principal es un separador vocal basado en Mel-Band RoFormer (checkpoint vocal de KimberleyJensen) exportado a Core ML con ventanas de 2 segundos. Se ofrecen tres variantes: separación vocal estándar (CPU/GPU), una versión optimizada para Neural Engine con cuantización a 6 bits y una versión ligera basada en BS-RoFormer de 17,9M parámetros, además de un modelo SCNet para separar batería y bajo.

El interés práctico está en que todo el procesamiento se ejecuta en el dispositivo y ninguna muestra de audio sale del teléfono. Esto permite aplicaciones de karaoke en tiempo real con latencias medidas en cientos de milisegundos en un iPhone 15 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (modelo principal): BS-RoFormer (modelo ligero, 17,9M) y SCNet base (modelo de stems) |
| Parametros totales | No disponible en detalle; el modelo ligero son 17,9M |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana de 2 segundos por inferencia en el modelo principal; STFT de 2048 puntos con hop 441 |
| Tipos de cuantizacion | Float32 (modelo principal), Float16 con pesos paletizados a 6 bits en `separator-ane.mlmodelc`; salida Float16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Core ML compilado (`model.mlmodelc`), `weight.bin`, `model.mil`, `metadata.json` |

## Arquitectura y entrenamiento
El modelo principal es Mel-Band RoFormer con el checkpoint vocal de KimberleyJensen, exportado por Vitrine con coremltools 9 como un núcleo espectral que recibe un tensor `spectrum` de forma `[1, 2050, 201, 2]` en Float32 y devuelve `vocals_spectrum` con la misma forma. El STFT se delega en la aplicación. La variante `separator-ane.mlmodelc` reorganiza los tensores al layout de Neural Engine (B, C, 1, S), usa convoluciones 1x1 para las capas lineales, integra el embedding rotacional en las proyecciones, divide las filas por su máximo antes de aplicar RMSNorm para evitar desbordamiento en fp16 y paletiza los pesos a 6 bits agrupados de 16 en 16.

El modelo ligero es el stem vocal de Mini-BS-RoFormer-18M de HiDolen (17,9M parámetros, entrenado sobre MUSDB18-HQ), exportado manteniendo solo el estimador de máscara vocal. El modelo de stems utiliza SCNet base con el checkpoint MUSDB18-HQ de ZFTurbo/Music-Source-Separation-Training. No hay información disponible sobre datos de entrenamiento concretos más allá de la referencia a MUSDB18-HQ.

## Capacidades
- Separación de la pista vocal de una canción mezclada en el iPhone.
- Reducción del volumen de voces en tiempo real para modo karaoke.
- Separación adicional de batería, bajo y resto del tema con el modelo SCNet.
- Ejecución completamente en el dispositivo: no se envía audio a servidores.
- Funcionamiento en Neural Engine para liberar GPU y reducir temperatura del teléfono.
- Selección de variante según el dispositivo (modelo principal en CPU/GPU, ANE en equipos con Neural Engine, versión ligera en iPhones antiguos).
- Contrato de entrada/salida común entre todas las variantes: `spectrum` → `vocals_spectrum`.

## Casos de uso
- Karaoke en directo en iPhone: la app carga `separator.mlmodelc` y aplica el modelo sobre ventanas de 2 segundos de la canción mientras suena, bajando la pista vocal sin salir del dispositivo. Apropiado porque la latencia en ANE (226–359 ms por 1,5 s de audio) permite interactuar con la reproducción.
- Reducción de voz en escucha offline: uso en un reproductor musical que atenúa voces sin requerir red, ya que el modelo pesa unos 209–489 MB y se descarga y verifica con SHA-256.
- Aplicaciones en dispositivos antiguos: la variante `separator-light.mlmodelc` (30 MB de pesos, ~0,3 GB de RAM) permite ofrecer separación básica en iPhones con menos recursos, a cambio de algo menos de calidad.
- Panel de niveles por instrumento: el modelo SCNet `separator-stems.mlmodelc` permite mostrar en la UI niveles de voz, batería, bajo y resto, útil en apps de práctica musical o visualización.
- Mezclas personalizadas para ensayo: con stems separados se pueden silenciar o realzar pistas concretas en un ensayo desde el móvil sin servidores.
- Herramientas de edición de audio para desarrolladores: reutilizar los `.mlmodelc` y el contrato de `spectrum`/`vocals_spectrum` para construir utilidades de enhaced de karaoke o extracción de voces en apps propias sobre iOS 18.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, etc.) en la información disponible. Sí se aportan métricas específicas de separación:

| Metrica | Valor |
|---|---|
| SDR del modelo ANE frente a voces reales (4 extractos MUSDB18) | 14,58 dB |
| SDR del modelo principal frente a voces reales (4 extractos MUSDB18) | 14,61 dB |
| Coincidencia del modelo ANE frente a la salida del principal | 34 dB |
| Coincidencia float32 de la versión ligera exportada con la publicada | 135 dB |
| Coincidencia fp16 Core ML de la versión ligera con la original en CPU | 53 dB |
| Latencia ANE (iPhone 15 Pro, 1,5 s de canción) | 226–359 ms |
| Latencia GPU del modelo principal (iPhone 15 Pro, 1,5 s) | 800–960 ms |
| Latencia del modelo ligero (iPhone 15 Pro) | ~500 ms CPU / 240–280 ms ANE |

## Requisitos de hardware
- Ejecución exclusiva en Apple Silicon/iOS 18: los `.mlmodelc` declaran iOS 18 (Core ML spec 9, op set `ios18`).
- Tamaño de pesos: 489 MB en el modelo principal, 209 MB en la variante ANE (6 bits) y 30 MB en la variante ligera.
- El modelo ligero se ha medido con ~0,3 GB de memoria en iPhone 15 Pro.
- No está pensado para GPU de escritorio (A100, H100, RTX 4090): no hay soporte CUDA ni ROCm en el formato Core ML.
- Primera carga del modelo ANE: compilación de unos 30 s; cargas posteriores por debajo de 0,5 s.
- Despliegue: dentro de una app iOS mediante Core ML; no aplica vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| vitrine-sing (Mel-Band RoFormer vocal) | no disponible | 2 s por ventana | MIT | Core ML / iOS |
| vitrine-sing ANE | no disponible | 2 s por ventana | MIT | Core ML / iOS con Neural Engine |
| Mini-BS-RoFormer-18M (HiDolen) | 17,9M | no disponible | no disponible en la info | Hugging Face |
| SCNet base (ZFTurbo) | no disponible | no disponible | no disponible en la info | GitHub y Hugging Face |

La ventaja de vitrine-sing es la disponibilidad de un formato compilado listo para iOS con verificación de integridad; sus alternativas originales son modelos PyTorch sin esa capa de despliegue en dispositivo.

## Limitaciones y advertencias
- El modelo principal no está optimizado para ejecutarse fuera de iOS/Core ML; convertirlo a otros formatos exige trabajo adicional.
- El modelo ligero tiene calidad inferior: deja pasar más voz y la música puede quedar por debajo de la voz.
- La ventana espectral es de 2 segundos, lo que limita la separación en pasajes con solapamientos complejos de voz e instrumentos.
- La versión ANE paletiza pesos a 6 bits y usa fp16, con una diferencia frente al modelo principal (34 dB de coincidencia, 14,58 frente a 14,61 dB SDR).
- Requiere iOS 18 y Core ML spec 9; no funciona en versiones anteriores del sistema.
- El repositorio se declara espejo de Darkkos/spoti-sing; conviene verificar si los ficheros siguen sincronizados con el origen.
- No hay información sobre sesgos ni sobre rendimiento multilingüe porque no se reportan.
- La licencia MIT cubre el repositorio, pero deben revisarse las licencias originales de los checkpoints subyacentes de KimberleyJensen, HiDolen y ZFTurbo antes de uso comercial.

## Enlaces
- Hugging Face: https://huggingface.co/My-Name-Is-Jeff/vitrine-sing
- Repositorio origen (espejo): https://huggingface.co/Darkkos/spoti-sing
- Proyecto Vitrine: https://github.com/My-Name-Is-Jeff/vitrine
- Mini-BS-RoFormer-18M: https://huggingface.co/HiDolen/Mini-BS-RoFormer-18M
- SCNet: https://github.com/starrytong/SCNet
- Music-Source-Separation-Training: https://huggingface.co/ZFTurbo/Music-Source-Separation-Training
- Paper de referencia (arXiv 2309.02612): https://arxiv.org/abs/2309.02612
