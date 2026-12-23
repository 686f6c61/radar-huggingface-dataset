# azaeldrm/roar-models

## Resumen

`azaeldrm/roar-models` es un repositorio espejo que agrupa los cuatro modelos de reconocimiento automatico del habla (ASR) que descarga Roar, un motor de transcripcion de voz que se ejecuta en el propio dispositivo (on-device). El repositorio no contiene modelos nuevos: son copias sin modificar de ficheros GGUF cuantizados a Q8_0, fijadas a revisiones concretas, de cuatro modelos base distintos.

Los cuatro modelos incluidos son `whisper-large-v3-turbo` y `whisper-small` (ambos de OpenAI) y `cohere-transcribe-2.0-nano` y `cohere-transcribe-2.0` (ambos de Cohere). Las conversiones a GGUF y la cuantizacion Q8_0 las realizo handy-computer para `transcribe.cpp`, sin reentrenamiento posterior.

Su relevancia es practica: centraliza en un unico lugar las revisiones exactas y los hashes SHA-256 de los pesos que el motor Roar necesita, lo que facilita la reproducibilidad de despliegues y la verificacion de integridad de las descargas. El repositorio no esta afiliado a OpenAI, Cohere ni handy-computer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos base de transcripcion de audio; se desconoce la arquitectura concreta de cada uno en la informacion proporcionada) |
| Parametros totales | 456.018.823 (suma de pesos de los cuatro ficheros segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion incluida) |
| Idiomas soportados | multilingue (etiqueta `multilingual`; no se detalla la lista de idiomas) |
| Licencia | MIT y Apache 2.0 (cada fichero conserva su licencia: MIT para whisper-large-v3-turbo; Apache 2.0 para whisper-small y ambos cohere-transcribe) |
| Formato de pesos | GGUF |

Desglose de ficheros:

| Fichero | Bytes | Licencia |
|---|---|---|
| `whisper-large-v3-turbo-Q8_0.gguf` | 886.381.728 | MIT |
| `whisper-small-Q8_0.gguf` | 269.751.136 | Apache 2.0 |
| `cohere-transcribe-2.0-nano-Q8_0.gguf` | 527.797.280 | Apache 2.0 |
| `cohere-transcribe-2.0-Q8_0.gguf` | 2.352.361.856 | Apache 2.0 |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura ni de entrenamiento en la informacion proporcionada. Los cuatro modelos son pesos de terceros convertidos a GGUF y cuantizados a Q8_0 por handy-computer para `transcribe.cpp`; no se reentrenaron ni se modificaron.

Los modelos base son `openai/whisper-large-v3-turbo`, `openai/whisper-small`, `CohereLabs/cohere-transcribe-2.0-nano` y `CohereLabs/cohere-transcribe-2.0`. Las figuras de precision y las demas cuantizaciones disponibles se encuentran en los repositorios de origen, no en este espejo.

## Capacidades

- Transcripcion automatica del habla (pipeline `automatic-speech-recognition`).
- Soporte multilingue (etiqueta `multilingual`; no se especifica la cobertura por idioma).
- Ejecucion en dispositivo mediante `transcribe.cpp` y ficheros GGUF.
- Cuatro variantes de distinto tamano para ajustar el equilibrio entre precision y recursos: desde `whisper-small` (unos 270 MB) hasta `cohere-transcribe-2.0` (unos 2,35 GB).
- No se documentan en la informacion disponible capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripcion local en aplicaciones de escritorio: el motor Roar descarga estos GGUF fijados a revisiones concretas, de modo que la aplicacion puede transcribir audio sin conexion y sin depender de servicios en la nube.
- Subtitulado y actas de reuniones: `cohere-transcribe-2.0` (2,35 GB) es la variante de mayor tamano del conjunto y la mas adecuada cuando se prioriza precision sobre consumo de recursos.
- Dispositivos con recursos limitados: `whisper-small` (270 MB) permite transcripcion en movil o equipos modestos donde no caben las variantes grandes.
- Punto intermedio: `whisper-large-v3-turbo` (886 MB) y `cohere-transcribe-2.0-nano` (528 MB) ofrecen un compromiso entre tamano y calidad para portatiles.
- Verificacion de integridad en pipelines de distribucion: los hashes SHA-256 publicados permiten comprobar cada descarga con `sha256sum -c SHA256SUMS` antes de empaquetar el modelo en una release.
- Reproducibilidad de despliegues: al fijar revisiones exactas de los GGUF de origen, un equipo puede garantizar que todos sus entornos usan los mismos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los repositorios de origen para las cifras de precision.

## Requisitos de hardware

- VRAM estimada para inferencia (Q8_0, aproximadamente 1 byte por parametro mas sobrecarga): unos 270 MB para `whisper-small`, 528 MB para `cohere-transcribe-2.0-nano`, 886 MB para `whisper-large-v3-turbo` y 2,35 GB para `cohere-transcribe-2.0`.
- Cabe en GPU de consumo: las cuatro variantes caben en tarjetas con 4 GB o mas de VRAM; `cohere-transcribe-2.0` requiere al menos 3 GB libres.
- GPU recomendadas: no disponible (no se especifican modelos concretos en la informacion proporcionada).
- Opciones de despliegue: `transcribe.cpp` es la libreria objetivo (tag `transcribe.cpp`); el formato GGUF es compatible con el ecosistema GGUF, aunque no se confirma el soporte en otras herramientas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (aprox.) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `whisper-large-v3-turbo` (Q8_0) | no disponible | no disponible | MIT | GGUF en este repo y en handy-computer |
| `whisper-small` (Q8_0) | no disponible | no disponible | Apache 2.0 | GGUF en este repo y en handy-computer |
| `cohere-transcribe-2.0-nano` (Q8_0) | no disponible | no disponible | Apache 2.0 | GGUF en este repo y en handy-computer |
| `cohere-transcribe-2.0` (Q8_0) | no disponible | no disponible | Apache 2.0 | GGUF en este repo y en handy-computer |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un espejo de terceros y no esta afiliado a OpenAI, Cohere ni handy-computer.
- Cada fichero tiene su propia licencia (MIT o Apache 2.0); es obligatorio revisar `LICENSE-MIT`, `LICENSE-APACHE-2.0` y `NOTICE` antes de redistribuir.
- Solo se ofrece la cuantizacion Q8_0; no hay versiones mas pequenas (Q4, Q5) en este repositorio.
- No se documentan sesgos, tasas de alucinacion ni cobertura concreta de idiomas en la informacion disponible.
- El repositorio no incluye datos de precision ni benchmarks; deben consultarse en los repositorios de origen.
- Los hashes SHA-256 publicados deben verificarse tras la descarga para evitar ficheros corruptos o manipulados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/azaeldrm/roar-models
- Motor Roar: https://github.com/azaeldrm/roar
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelos base:
  - https://huggingface.co/openai/whisper-large-v3-turbo
  - https://huggingface.co/openai/whisper-small
  - https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
  - https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversiones GGUF de origen:
  - https://huggingface.co/handy-computer/whisper-large-v3-turbo-gguf
  - https://huggingface.co/handy-computer/whisper-small-gguf
  - https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
  - https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
- Aviso de licencias y atribuciones: https://huggingface.co/azaeldrm/roar-models/blob/main/NOTICE
