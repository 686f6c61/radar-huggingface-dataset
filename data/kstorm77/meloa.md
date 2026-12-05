# kstorm77/meloa

## Resumen

Meloa es un repositorio agregador publicado por el usuario kstorm77 que reúne, en un único lugar, todos los modelos que las aplicaciones Meloa descargan en tiempo de ejecución. No se trata de un modelo entrenado por el autor, sino de una colección de pesos de terceros organizados por carpetas, cada una con los ficheros originales sin modificar, su licencia y avisos legales, y un README con el tamano y el SHA-256 de cada fichero. Las apps verifican cada archivo contra ese hash antes de usarlo, lo que convierte al repositorio en una suerte de manifiesto de integridad para el despliegue de la aplicación.

El contenido apunta a un producto de transcripción de reuniones con procesamiento local: los modelos cubren transcripción en inglés y danés, detección de idioma, segmentación y reconocimiento de hablantes, restauración de puntuación y generación de actas. La carpeta `notes/qwen3.5-4b/` es la que explica el dato de parámetros reportado por Hugging Face (4.326.350.848 parámetros en safetensors), correspondiente a un modelo de lenguaje de aproximadamente 4,3 mil millones de parámetros bajo licencia Apache-2.0.

El repositorio tiene 14,2 GB de tamano, 204 descargas y ningún like, con licencia "other" (denominada `per-folder`), lo que significa que cada modelo conserva su propia licencia y Meloa no licencia nada por sí misma. Es relevante para desarrolladores que quieran replicar el pipeline de una app de notas de reuniones o auditar qué modelos descarga una aplicación de escritorio o móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: modelos ASR (Parakeet TDT, Whisper, Granite Speech), diarización (pyannote, TitaNet), restauración de puntuación (BERT) y un LLM (Qwen3.5-4B) |
| Parametros totales | 4.326.350.848 (dato de safetensors, correspondiente al LLM `notes/qwen3.5-4b`); el resto de carpetas tiene tamanos propios no detallados |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (carpetas `whisper-base-q5_1`, `whisper-small-q5_1`); ONNX (carpetas sherpa-onnx); safetensors en el resto |
| Idiomas soportados | Inglés y danés de forma nativa; cualquier otro idioma vía `other-languages/whisper-large-v3` |
| Licencia | `other` / `per-folder`: cada carpeta mantiene su licencia (CC BY 4.0, Apache-2.0, MIT, MIT or Apache-2.0) |
| Formato de pesos | safetensors, GGUF y ONNX según la carpeta |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: agrega artefactos ya publicados por sus autores originales. La carpeta de transcripción en inglés incluye `parakeet-tdt-0.6b-v2` (arquitectura FastConformer con decodificador TDT, 0,6 B de parámetros, CC BY 4.0) para equipos con menor capacidad de cómputo y `granite-speech-4.1-2b` (Apache-2.0) para equipos más potentes. Para danés se ofrecen `whisper-small-danish` (MIT) y `edda-v0.2` (Apache-2.0), más `bert-punct-restoration-da` para insertar comas y puntos en transcripciones.

El resto del pipeline se compone de `sherpa-onnx-whisper-base` y `whisper-base-q5_1` para detección de idioma (en escritorio y en móvil respectivamente), `pyannote-segmentation-3.0` (MIT) para localizar turnos de habla, `titanet-small` (Apache-2.0) para identificar hablantes por voz, `whisper-large-v3` para el resto de idiomas, `whisper-small-q5_1` para transcripción en el propio teléfono y `qwen3.5-4b` (Apache-2.0) para redactar las actas de reunión. No se documentan en la información disponible detalles de datasets, número de tokens de entrenamiento ni procesos de RLHF/DPO, ya que corresponden a los modelos originales y no al agregador.

## Capacidades

- Transcripción de audio a texto en inglés con dos niveles de calidad según el hardware (`parakeet-tdt-0.6b-v2` y `granite-speech-4.1-2b`).
- Transcripción en danés con dos niveles de calidad (`whisper-small-danish` y `edda-v0.2`).
- Restauración de puntuación en transcripciones danesas mediante un modelo BERT específico.
- Detección automática del idioma de una reunión, con variante para escritorio y variante cuantizada para teléfono.
- Segmentación de hablantes (diarización) y reconocimiento de hablantes por huella de voz.
- Transcripción multilingüe mediante `whisper-large-v3` para idiomas distintos de inglés y danés.
- Transcripción en el propio dispositivo móvil con `whisper-small-q5_1`.
- Generación de actas de reunión con el LLM `qwen3.5-4b`.
- Verificación de integridad de cada fichero descargado mediante SHA-256 antes de su uso.
- Compatibilidad con endpoints (`endpoints_compatible`) y uso conversacional según los tags del repositorio.

## Casos de uso

- Notas de reuniones en local: la app descarga `whisper-small-q5_1` o `whisper-large-v3` para transcribir, `pyannote-segmentation-3.0` y `titanet-small` para atribuir turnos y `qwen3.5-4b` para redactar el acta, todo sin enviar audio a la nube.
- Transcripción en inglés en portátiles modestos: `parakeet-tdt-0.6b-v2` ofrece un modelo de 0,6 B parámetros pensado explícitamente para equipos con menor puntuación de rendimiento.
- Transcripción en inglés en estaciones de trabajo: `granite-speech-4.1-2b` se selecciona cuando el equipo tiene mayor capacidad y se prioriza calidad sobre velocidad.
- Reuniones en danés: el par `whisper-small-danish`/`edda-v0.2` más `bert-punct-restoration-da` permite obtener transcripciones legibles con puntuación correcta en danés.
- Detección de idioma previa a la transcripción: `sherpa-onnx-whisper-base` en escritorio y `whisper-base-q5_1` en móvil permiten enrutar el audio al modelo adecuado sin intervención del usuario.
- Transcripción en el teléfono sin conexión: la variante cuantizada q5_1 de Whisper Small permite ejecutar ASR en el propio dispositivo con un consumo de memoria reducido.
- Auditoría de cadena de suministro de modelos: un equipo de seguridad puede revisar el repositorio para conocer exactamente qué pesos, versiones y licencias descarga una aplicación de escritorio o móvil antes de aprobar su uso corporativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 14,2 GB, pero cada carpeta se descarga por separado según el perfil de hardware de la app.
- `parakeet-tdt-0.6b-v2` (0,6 B parámetros) está pensado para equipos con menor capacidad; `granite-speech-4.1-2b` (2 B) para equipos con mayor capacidad, según la propia model card.
- `whisper-small-q5_1` y `whisper-base-q5_1` son variantes cuantizadas GGUF orientadas a ejecución en teléfonos.
- `qwen3.5-4b` (4,3 B parámetros) requiere una GPU con VRAM suficiente para un modelo de ese tamano; el dato exacto de VRAM no está disponible en la información proporcionada.
- No se especifican GPUs concretas (A100, H100, RTX 4090) ni cifras de latencia o throughput en la información disponible.
- Opciones de despliegue: los formatos incluidos (safetensors, GGUF, ONNX) son compatibles con llama.cpp, Ollama y ONNX Runtime; no se confirma compatibilidad con vLLM o TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Meloa (agregador) | 4,3 B en la carpeta LLM; resto variable | no disponible | per-folder | Hugging Face, 204 descargas |
| Whisper (OpenAI) | 39 M - 1,55 B según variante | 30 s de audio por ventana | MIT | Hugging Face, ampliamente desplegado |
| Parakeet TDT (NVIDIA) | 0,6 B | no disponible | CC BY 4.0 | Hugging Face |
| Qwen3.5-4B | 4,3 B | no disponible | Apache-2.0 | Hugging Face |

La comparación directa con un único modelo no es posible porque Meloa es un agregador y no un modelo entrenado; la comparativa real se establece carpeta a carpeta con los modelos originales que replica.

## Limitaciones y advertencias

- El repositorio no entrena ni publica un modelo propio: cualquier evaluación de calidad debe hacerse sobre los modelos originales referenciados en cada carpeta.
- La licencia es `per-folder`: el uso comercial depende de la licencia de cada carpeta (CC BY 4.0, Apache-2.0, MIT), no de una licencia única del repositorio.
- La model card no detalla sesgos, tasas de alucinación ni limitaciones idiomáticas de los modelos subyacentes.
- La cobertura idiomática nativa se limita a inglés y danés; el resto de idiomas depende de `whisper-large-v3`, con la calidad propia de ese modelo.
- No se documentan longitudes de contexto ni límites de audio por segmento en la información disponible.
- El repositorio tiene 0 likes y 204 descargas, lo que sugiere una adopción limitada y poca validación comunitaria.
- La fecha de creación indicada (2026-10-26) y la de actualización (2026-11-29) deben tratarse con cautela, ya que no es posible verificarlas con la información proporcionada.
- Para producción, conviene fijar versiones por SHA-256 (como hace la propia app) y revisar las licencias de cada carpeta antes de redistribuir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kstorm77/meloa
- README y licencia del repositorio: https://huggingface.co/kstorm77/meloa/blob/main/README.md
- Carpeta `notes/qwen3.5-4b`: https://huggingface.co/kstorm77/meloa/tree/main/notes/qwen3.5-4b
- Carpeta `english/parakeet-tdt-0.6b-v2`: https://huggingface.co/kstorm77/meloa/tree/main/english/parakeet-tdt-0.6b-v2
- Carpeta `english/granite-speech-4.1-2b`: https://huggingface.co/kstorm77/meloa/tree/main/english/granite-speech-4.1-2b
- Carpeta `danish/whisper-small-danish`: https://huggingface.co/kstorm77/meloa/tree/main/danish/whisper-small-danish
- Carpeta `danish/edda-v0.2`: https://huggingface.co/kstorm77/meloa/tree/main/danish/edda-v0.2
- Carpeta `speakers/pyannote-segmentation-3.0`: https://huggingface.co/kstorm77/meloa/tree/main/speakers/pyannote-segmentation-3.0
- Carpeta `speakers/titanet-small`: https://huggingface.co/kstorm77/meloa/tree/main/speakers/titanet-small
- Carpeta `other-languages/whisper-large-v3`: https://huggingface.co/kstorm77/meloa/tree/main/other-languages/whisper-large-v3
- Carpeta `phone/whisper-small-q5_1`: https://huggingface.co/kstorm77/meloa/tree/main/phone/whisper-small-q5_1
