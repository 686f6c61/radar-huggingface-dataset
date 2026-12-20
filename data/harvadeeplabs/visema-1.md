# harvadeeplabs/Visema-1

## Resumen

Visema-1 es un sistema de reconocimiento visual del habla (VSR, *visual speech recognition*) de extremo a extremo desarrollado por Asimov Super Intelligence Lab (publicado bajo el usuario `harvadeeplabs` en Hugging Face). Transcribe video silencioso de un único hablante a partir del movimiento de labios y boca, sin usar la pista de audio en ningún momento. El modelo cuenta con aproximadamente 250,4 millones de parámetros (`250.383.410`) y se distribuye con licencia Apache-2.0.

La arquitectura combina un frontend visual ResNet 3D/2D, un codificador Conformer de 12 bloques (`d=768`, 12 cabezas de atención) y un decodificador híbrido formado por un Transformer de 6 capas más un scorer CTC de prefijos, con un vocabulario de 5.049 subtokens SentencePiece. El pipeline incluye detección de puntos faciales con MediaPipe, alineación afín de la boca en una sola pasada y recorte a 96×96 píxeles (entrada normalizada de 88×88) a 25 fps.

Su relevancia actual radica en que es un sistema completo, offline y sin telemetría, orientado a accesibilidad y comunicación asistiva, con evaluación de WER y adaptación ligera incluidas en el propio paquete. El repositorio ocupa 1,0 GB e incluye código fuente, CLI, WebUI (Visema Studio) y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: frontend visual ResNet 3D/2D + codificador Conformer (12 bloques) + decodificador Transformer (6 capas) con scorer CTC de prefijos |
| Parametros totales | 250.383.410 (~250,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema híbrido CTC/atención propio de los sistemas ASR modernos. El frontend visual es un ResNet 3D+2D que extrae características de 512 dimensiones por fotograma, proyectadas a 768 dimensiones. Estas se procesan mediante 12 bloques Conformer con 12 cabezas de atención, 3.072 unidades en la red feed-forward y una convolución depthwise de kernel 31. La decodificación combina un Transformer de 6 capas con peso 0,9 y un scorer CTC de prefijos con peso 0,1, sobre un vocabulario de 5.049 tokens SentencePiece unigram, mediante búsqueda por haces (`BatchBeamSearch`, haz por defecto de 8, configurable entre 1 y 40).

El preprocesado de video remuestrea a 25 fps con PyAV (grafos de filtros de FFmpeg), detecta el rostro más grande con MediaPipe, interpola y suaviza las trayectorias de los puntos faciales, y deforma la región de la boca a 96×96 en escala de grises antes de recortar al centro a 88×88 y normalizar (μ=0,421, σ=0,165). El modelo incorpora además una modalidad opcional de *late fusion* de doble decodificador para re-puntuar hipótesis candidatas entre dos checkpoints o plugins de decodificador personalizados.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Reconocimiento visual del habla de extremo a extremo sobre video silencioso de un único hablante, sin dependencia de audio.
- Pipeline completo integrado: decodificación de video, detección facial con MediaPipe, alineación afín de la boca y normalización.
- Decodificación híbrida CTC/atención con búsqueda por haces configurable (1 a 40).
- Fusión tardía opcional de doble decodificador para re-puntuación de hipótesis.
- Evaluación de WER con separación por hablante (`visema-dataset`) y adaptación ligera de la proyección de salida guardada en `.safetensors`.
- Ejecución local y offline, sin telemetría ni descarga automática de recursos externos.
- Interfaz de línea de comandos (`visema`, `python -m visema`) y WebUI (Visema Studio, React + FastAPI) con constructor de ejecutable de escritorio para Windows.
- No dispone de generación de texto libre, tool calling, capacidades de agente, visión general ni soporte multilingüe (solo inglés).

## Casos de uso

- Subtitulado automático de video silencioso: el modelo transcribe directamente la pista visual a 25 fps sin necesitar audio, lo que permite generar subtítulos en grabaciones donde la pista de sonido está ausente o degradada.
- Comunicación asistiva para personas con discapacidad oral o laringectomizadas: al operar solo sobre el movimiento labial, ofrece una vía de transcripción para hablantes que no pueden producir voz audible.
- Transcripción de archivo en entornos con requisitos de privacidad: al ejecutarse completamente offline y sin telemetría, es adecuado para material grabado que no puede salir del equipo local.
- Investigación en reconocimiento visual del habla: el paquete incluye evaluación de WER con separación por hablante y adaptación de la proyección de salida, lo que facilita reproducir experimentos y comparar configuraciones de haz.
- Procesado por lotes en pipelines de video: la CLI `visema-dataset` permite automatizar la transcripción y evaluación sobre conjuntos de videos sin intervención manual.
- Prototipado y demostración interactiva: Visema Studio (React + FastAPI) y el ejecutable de escritorio para Windows permiten desplegar una interfaz de uso sin escribir código.
- Mejora de hipótesis mediante fusión de modelos: la modalidad de *late fusion* permite combinar dos checkpoints o plugins de decodificador para re-puntuar candidatos y reducir errores en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (250,4 M de parámetros), los pesos en precisión completa ocuparían aproximadamente 1 GB, pero no se han publicado cifras oficiales de consumo de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si cabe en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: el repositorio incluye CLI (`visema`), módulo Python (`python -m visema`), WebUI (Visema Studio con FastAPI) y ejecutable de escritorio para Windows. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Visema-1 | 250,4 M | No disponible | No disponible | Apache-2.0 | Hugging Face (`harvadeeplabs/Visema-1`) |
| Alternativas VSR | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (reconocimiento visual del habla) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay soporte multilingüe documentado.
- Diseñado para video de un único hablante; no se especifica comportamiento con múltiples hablantes simultáneos.
- Depende de la detección facial con MediaPipe; rostros ocluidos, perfiles extremos o iluminación deficiente pueden degradar la precisión.
- Riesgo de alucinación y errores de transcripción inherente a los sistemas VSR, especialmente en palabras homófonas visualmente ambiguas; no se han publicado tasas de WER en la información disponible.
- Sesgos conocidos: no se documentan en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor publica guías no vinculantes de uso ético y privacidad (ETHICS.md, PRIVACY.md) que no modifican la licencia.
- Al procesar video de personas, el sistema trata datos biométricos (puntos faciales); el propio autor recomienda revisar sus guías de privacidad antes de desplegarlo en producción.
- No se han publicado requisitos de hardware ni cifras de latencia, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/harvadeeplabs/Visema-1
- Documentación de arquitectura: `docs/architecture.md` (en el repositorio)
- Recursos de ejecución: `docs/assets.md` (en el repositorio)
- Fusión tardía: `docs/fusion.md` (en el repositorio)
- Reproducción y evaluación: `docs/reproducing.md` (en el repositorio)
- Licencia: `LICENSE` (Apache-2.0, en el repositorio)
- Guías éticas y de privacidad: `ETHICS.md`, `PRIVACY.md` (en el repositorio)
