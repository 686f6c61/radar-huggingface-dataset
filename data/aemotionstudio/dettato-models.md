# AEmotionStudio/dettato-models

## Resumen

dettato es un sistema de transcripcion musical automatica (audio a MIDI) desarrollado por KobiMusic. Convierte una grabacion de audio en pistas MIDI etiquetadas por instrumento, ademas de una pista de bateria, mediante una cadena de cuatro modelos especializados: ajuste de afinacion, transcriptor, reparador de evidencia y agrupador, mas un modelo de bateria independiente para fuentes grabadas a 40 kHz o mas.

Este repositorio, `AEmotionStudio/dettato-models`, es un espejo (mirror) preparado por AEmotion Studio de los cuatro modelos upstream de KobiMusic, pensado para que el descargador integrado de la aplicacion MAESTRO tenga una fuente estable. Los ficheros son identicos byte a byte a los originales, ya en formato safetensors sin conversion alguna, y se acompanan de un `sha256.json` con el hash de cada fichero.

La relevancia de dettato radica en su enfoque multi-etapa para transcripcion multi-instrumento: en lugar de un unico modelo end-to-end, separa afinacion, transcripcion, correccion de evidencia y agrupacion por instrumento, lo que permite un pipeline modular y auditable. El tamano total del repositorio es de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de cuatro modelos: transcriber, evidence, grouper, drums) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo procesa audio, no texto) |
| Licencia | Apache-2.0 (pesos y codigo); el checkpoint beat_this es MIT |
| Formato de pesos | safetensors (identicos a upstream, sin conversion) |

## Arquitectura y entrenamiento

dettato no es un unico modelo sino un pipeline compuesto por cuatro componentes: `transcriber` (transcriptor principal), `evidence` (reparador de evidencia), `grouper` (agrupador por instrumento) y `drums` (modelo de bateria). El flujo descrito en la model card es: afinacion, transcripcion, reparacion de evidencia y agrupacion, con el modelo de bateria aplicado aparte para fuentes grabadas a 40 kHz o mas. El repositorio espejo incluye ademas en `shared/` un rastreador de pulso (`beat_this_final0.ckpt`, de CPJKU/beat_this, licencia MIT) que MAESTRO usa para calcular tempo y lineas de compas; este componente no forma parte de dettato.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO, ya que la model card del espejo remite a las tarjetas upstream. Si se indica que el grouper se entreno parcialmente con MUSDB18 e IRMAS (datasets de uso exclusivo para investigacion no comercial) y que la parte orquestal del modelo de bateria tambien vio grabaciones sin bateria de MUSDB18-HQ. La version de codigo de inferencia que ejecuta MAESTRO esta vendorizada desde GitHub `kobimusic/dettato` @097b0bd3 (v2.0.1).

## Capacidades

- Transcripcion automatica de musica (audio a MIDI).
- Salida multi-instrumento: genera pistas MIDI etiquetadas por nombre de instrumento.
- Generacion de pista de bateria independiente mediante el modelo `drums`, para fuentes de 40 kHz o superiores.
- Ajuste de afinacion previo a la transcripcion.
- Reparacion de evidencia en una etapa intermedia del pipeline.
- Agrupacion de notas por instrumento mediante el modelo `grouper`.
- Deteccion de tempo y lineas de compas a traves del rastreador de pulso `beat_this` (componente compartido, no parte de dettato).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.

## Casos de uso

- Transcripcion de grabaciones para produccion musical: el pipeline completo convierte una mezcla en pistas MIDI separadas por instrumento, lo que permite importarlas en una DAW y editar cada parte de forma independiente.
- Extraccion de partituras a partir de grabaciones: el ajuste de afinacion y la reparacion de evidencia reducen errores de transcripcion antes de exportar el MIDI a notacion.
- Analisis musicologico y archivistico: la agrupacion por instrumento y la deteccion de tempo y compases via `beat_this` permiten estudiar grabaciones historicas de forma estructurada.
- Creacion de datasets MIDI etiquetados: el modelo `grouper` facilita la generacion de anotaciones por instrumento a partir de audio existente.
- Integracion en aplicaciones de escritorio: el espejo esta preparado especificamente para el descargador integrado de MAESTRO, lo que permite a una aplicacion ofrecer transcripcion musical local con una fuente de descarga estable.
- Separacion de la pista de bateria en fuentes de alta frecuencia de muestreo: el modelo `drums` se aplica a grabaciones de 40 kHz o mas para obtener una pista de bateria dedicada.
- Prototipado de pipelines de transcripcion modular: al estar separado en cuatro etapas, permite sustituir o evaluar componentes individuales (por ejemplo, probar solo el transcriber o solo el grouper).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo remite explicitamente a las tarjetas upstream y al repositorio de GitHub para benchmarks, limites y citacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano total del repositorio es de 0,2 GB, lo que sugiere requisitos moderados, pero no se documenta la VRAM exacta).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el tamano del repositorio (0,2 GB) indica que los pesos son pequenos, pero no se confirma el hardware minimo.
- Opciones de despliegue: codigo de inferencia vendorizado desde GitHub `kobimusic/dettato` @097b0bd3 (v2.0.1), ejecutado dentro de la aplicacion MAESTRO. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas con otros modelos de transcripcion musical en la informacion proporcionada. Los modelos upstream de referencia son los cuatro componentes de KobiMusic (`kobimusic/dettato`, `kobimusic/dettato-evidence`, `kobimusic/dettato-grouper`, `kobimusic/dettato-drums`), de los que este repositorio es un espejo byte a byte.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AEmotionStudio/dettato-models (espejo) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| kobimusic/dettato (transcriber) | no disponible | no disponible | Apache-2.0 | Hugging Face (upstream) |
| kobimusic/dettato-evidence | no disponible | no disponible | Apache-2.0 | Hugging Face (upstream) |
| kobimusic/dettato-grouper | no disponible | no disponible | Apache-2.0 | Hugging Face (upstream) |
| kobimusic/dettato-drums | no disponible | no disponible | Apache-2.0 | Hugging Face (upstream) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no disponible; al ser un modelo de transcripcion, el riesgo se traduce en notas o instrumentos mal atribuidos, pero no se documenta su magnitud.
- Limitaciones de contexto o idioma: no aplica en el sentido de contexto textual; no se documentan limitaciones sobre generos musicales, duracion maxima de audio ni idiomas.
- Restricciones de licencia para uso comercial: aunque los pesos y el codigo son Apache-2.0, los datos de entrenamiento conservan sus propias licencias. El grouper se entreno parcialmente con MUSDB18 e IRMAS, de uso exclusivo para investigacion no comercial, y la parte orquestal del modelo de bateria vio grabaciones sin bateria de MUSDB18-HQ. La licencia Apache-2.0 de los pesos no reemplaza esos terminos; la aplicacion MAESTRO muestra esta nota junto al modelo.
- El checkpoint `beat_this` en `shared/` es MIT y no forma parte de dettato.
- Este espejo no esta afiliado a KobiMusic.
- No se incluyen las imagenes `figures/` de las tarjetas originales.
- Para benchmarks, limites y citacion hay que consultar las tarjetas upstream (copiadas en cada carpeta) y el repositorio de GitHub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEmotionStudio/dettato-models
- Modelo upstream transcriber: https://huggingface.co/kobimusic/dettato
- Modelo upstream evidence: https://huggingface.co/kobimusic/dettato-evidence
- Modelo upstream grouper: https://huggingface.co/kobimusic/dettato-grouper
- Modelo upstream drums: https://huggingface.co/kobimusic/dettato-drums
- Repositorio de codigo: https://github.com/kobimusic/dettato
- Rastreador de pulso beat_this: https://github.com/CPJKU/beat_this
- Espejo de MuScriptor: https://huggingface.co/AEmotionStudio/muscriptor-models
