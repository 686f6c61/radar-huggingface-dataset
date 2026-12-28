# mukowaty/faster-whisper-int8

## Resumen

`mukowaty/faster-whisper-int8` es un repositorio de conversión de los modelos Whisper de OpenAI (y variantes como Distil-Whisper y CrisperWhisper 2.0) al formato CTranslate2 con cuantización INT8. Lo mantiene el usuario mukowaty y su objetivo es ofrecer pesos ya convertidos y optimizados para inferencia rápida mediante `faster-whisper`, evitando al desarrollador tener que ejecutar el proceso de conversión por su cuenta.

El repositorio agrupa múltiples tamaños de modelo (tiny, base, small, medium, large-v2, large-v3, large-v3-turbo) junto con versiones destiladas y variantes de CrisperWhisper 2.0. Su relevancia radica en que permite desplegar reconocimiento automático del habla en CPU y GPU con menor huella de memoria que los pesos originales en punto flotante, manteniendo el soporte multilingüe de cerca de un centenar de idiomas declarados en los metadatos.

Arquitectura: transformer encoder-decoder (Whisper original) convertido a CTranslate2. El tamaño del repositorio (14,1 GB) refleja que contiene varios modelos en lugar de uno solo. No se indica en los metadatos qué versión concreta corresponde a cada carpeta, por lo que los parámetros exactos dependen del modelo de origen seleccionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a CTranslate2 |
| Parametros totales | Depende del modelo de origen (rango aprox. 39M en tiny hasta 1550M en large-v3; no especificado por variante en el repo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de 30 segundos de audio) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Cerca de 100 idiomas declarados en metadatos, entre ellos es, en, zh, de, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, etc. |
| Licencia | MIT (los metadatos indican MIT; las variantes CrisperWhisper 2.0 tienen licencia no comercial de nyra health, ver seccion de limitaciones) |
| Formato de pesos | CTranslate2 (binarios propios de CTranslate2), con `tokenizer.json` copiado |

## Arquitectura y entrenamiento

Los modelos subyacentes son los Whisper de OpenAI, un transformer encoder-decoder diseñado para reconocimiento automático del habla y traducción de voz a texto. La conversión a CTranslate2 no reentrena los pesos: aplica una cuantización INT8 mediante la herramienta `ct2-transformers-converter` para reducir el tamaño y acelerar la inferencia. El encoder procesa espectrogramas mel de audio en ventanas de 30 segundos y el decoder genera los tokens de transcripción de forma autorregresiva.

El repositorio no documenta los datos de entrenamiento de los modelos originales ni procesos de RLHF o DPO; esa información corresponde a las publicaciones de OpenAI, Distil-Whisper y CrisperWhisper, no a este repositorio de conversión. No se han documentado innovaciones técnicas propias por parte del autor más allá de la cuantización INT8 y la consolidación de múltiples variantes en un único repositorio.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Soporte multilingüe amplio (cerca de 100 idiomas en los metadatos).
- Traducción de voz a texto entre idiomas en modelos Whisper que lo soportan.
- Variantes destiladas (Distil-Whisper) optimizadas para velocidad en inglés.
- Variantes CrisperWhisper 2.0 que, según el autor, están orientadas a transcripción de verbatim y precisión de timestamps (no detallado en la model card).
- Ejecución mediante `faster-whisper` / CTranslate2 con cuantización INT8.
- No incluye generación de texto general, tool calling, agentes, visión ni modo razonamiento (es exclusivamente un modelo ASR).

## Casos de uso

- Transcripción de reuniones y conferencias: ejecutar `faster-whisper` con estos pesos INT8 para transcribir grabaciones largas en CPU o GPU con menor memoria que los originales.
- Subtitulado automático de vídeo: usar las variantes large-v3 o large-v3-turbo para generar subtítulos con marcas de tiempo en varios idiomas.
- Sistemas de atención al cliente con voz: integrar el modelo en pipelines de transcripción en tiempo real sobre infraestructura de baja VRAM.
- Análisis de llamadas y Compliance: procesar lotes de audio para extracción de texto y posterior inspección con NLP.
- Búsqueda y accesibilidad: indexar audio (pódcasts, archivos de audio) en motores de búsqueda tras transcripción.
- Dictado y entrada por voz en aplicaciones: usar modelos tiny/base o small cuantizados para aplicaciones de escritorio o móviles con recursos limitados.
- Traducción de voz a texto: aprovechar las variantes large-v3 para traducir speech entre idiomas en aplicaciones de interpretación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es una conversión y no incluye métricas propias de WER ni comparativas.

## Requisitos de hardware

- VRAM estimada: variable según la variante. Como referencia general para Whisper en CTranslate2 con INT8, las variantes tiny/base/small pueden ejecutarse en menos de 1-2 GB de VRAM; medium/large-v3 requieren del orden de 1-3 GB en INT8 según el lote, aunque no hay mediciones en este repositorio.
- GPU recomendadas: cualquier GPU moderna de NVIDIA (RTX series, A100, H100) para aceleración; el formato CTranslate2 soporta CPU y GPU.
- Compatibilidad con consumer GPU: sí, en general las variantes pequeñas y medianas caben en GPUs de consumo (RTX 3060, RTX 4090, etc.), aunque el repositorio no publica requisitos exactos.
- Opciones de despliegue: `faster-whisper` (librería que consume estos pesos de CTranslate2), servidores que integren CTranslate2; también puede usarse CTranslate2 directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| mukowaty/faster-whisper-int8 | Depende de la variante (Whisper tiny–large + distil + CrisperWhisper) | Ventanas de 30 s | MIT (metadatos repo); CrisperWhisper 2.0 con licencia no comercial | Hugging Face, CTranslate2 |
| openai/whisper-large-v3 | ~1550M | Ventana de 30 s | MIT | Hugging Face |
| distil-whisper/distil-large-v3 | ~756M | Ventana de 30 s | MIT | Hugging Face |
| nyralabs/CrisperWhisper2.0_large | No especificado en la información | Ventana de 30 s | Licencia no comercial nyra health | Hugging Face |

La ventaja de este repositorio es ofrecer los pesos ya cuantizados y empaquetados para CTranslate2 con múltiples variantes en un mismo lugar; la contrapartida es que las variantes CrisperWhisper 2.0 heredan una licencia no comercial.

## Limitaciones y advertencias

- La licencia MIT de los metadatos del repositorio puede entrar en conflicto con las variantes CrisperWhisper 2.0, cuyos pesos están bajo la licencia "nyra health Non-Commercial Research License"; su uso comercial requiere licencia de nyra health GmbH.
- Es un modelo exclusivamente ASR: no debe esperarse generación de texto, tool calling ni razonamiento.
- La cuantización INT8 puede introducir diferencias de precisión (WER) frente a los modelos originales en punto flotante; no hay evaluación publicada en el repositorio.
- La model card no especifica qué carpeta corresponde a cada tamaño/versión; es necesario consultar la estructura del repo o los nombres de directorio antes de seleccionar pesos.
- El tamaño del repo (14,1 GB) implica descargar múltiples variantes si no se descarga selectivamente.
- Whisper tiene ventana fija de 30 segundos de audio por segmento; para audio largo se requiere segmentación que `faster-whisper` gestiona, pero no está documentado en este repo.
- Alucinaciones y sesgos propios de modelos Whisper (idiomas de bajos recursos, ruido de fondo) no están mitigados específicamente por esta conversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mukowaty/faster-whisper-int8
- CTranslate2 (GitHub): https://github.com/OpenNMT/CTranslate2
- Modelos fuente OpenAI Whisper:
  - https://huggingface.co/openai/whisper-tiny
  - https://huggingface.co/openai/whisper-base
  - https://huggingface.co/openai/whisper-small
  - https://huggingface.co/openai/whisper-medium
  - https://huggingface.co/openai/whisper-large-v2
  - https://huggingface.co/openai/whisper-large-v3
  - https://huggingface.co/openai/whisper-large-v3-turbo
- Distil-Whisper:
  - https://huggingface.co/distil-whisper/distil-small.en
  - https://huggingface.co/distil-whisper/distil-medium.en
  - https://huggingface.co/distil-whisper/distil-large-v2
  - https://huggingface.co/distil-whisper/distil-large-v3
  - https://huggingface.co/Aspik101/distil-whisper-large-v3-pl
- CrisperWhisper 2.0 (nyra health):
  - https://huggingface.co/nyralabs/CrisperWhisper2.0_large
  - https://huggingface.co/nyralabs/CrisperWhisper2.0_medium
  - https://huggingface.co/nyralabs/CrisperWhisper2.0_small
  - https://huggingface.co/nyralabs/CrisperWhisper2.0_turbo
  - Licencia: https://huggingface.co/nyralabs/CrisperWhisper2.0_large/blob/main/LICENSE.md
