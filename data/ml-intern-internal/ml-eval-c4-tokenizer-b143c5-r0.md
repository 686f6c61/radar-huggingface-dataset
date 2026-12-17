# ml-intern-internal/ml-eval-c4-tokenizer-b143c5-r0

## Resumen

`ml-eval-c4-tokenizer-b143c5-r0` no es un modelo de lenguaje, sino un repositorio de Hugging Face que contiene el script de entrenamiento (`train_tokenizer.py`) para construir un tokenizador BPE a nivel de byte con un vocabulario de 32.000 tokens sobre 1.000.000 de documentos en ingles del corpus `allenai/c4` (config `en`, split `train`). El autor es `ml-intern-internal`, un espacio interno generado por la herramienta ML Intern de Hugging Face.

El estado actual del repositorio es explicito: el tokenizador **no esta entrenado todavia**. Solo se publica el script; al ejecutarlo se generan y suben `tokenizer.json`, `tokenizer_config.json` y `special_tokens_map.json`. El script exige `tokenizers<1.0` porque la API de entrenamiento en Python (`tokenizers.trainers`, `train_from_iterator`) fue eliminada en la version 1.0.

Su relevancia es acotada: sirve como pieza reproducible de evaluacion o como base para entrenar un tokenizador BPE de 32k sobre C4 en ingles. No es un artefacto listo para produccion ni un modelo con pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte (byte-level BPE); no es un modelo neuronal |
| Parametros totales | no disponible (no aplica: tokenizador) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible en el repo; los datos de origen (`allenai/c4`) son ODC-BY |
| Formato de pesos | `tokenizer.json` (BPE), `tokenizer_config.json`, `special_tokens_map.json`; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El tokenizador objetivo es un BPE a nivel de byte con pre-tokenizacion `ByteLevel`, alfabeto completo de 256 bytes sembrado al inicio y un vocabulario de exactamente 32.000 tokens. Incluye cuatro tokens especiales con ids 0-3: `<pad>`, `<unk>`, `<bos>` y `<eos>`. El script verifica antes de subir que el tamano del vocabulario es el esperado y que la ida y vuelta encode→decode es sin perdidas, incluyendo texto no ASCII.

El entrenamiento se realiza sobre 1.000.000 de documentos en ingles de `allenai/c4` (aproximadamente 2-3 GB de texto) en CPU, con una duracion estimada de 20-40 minutos. Hay un modo de prueba rapida (`TARGET_DOCS=5000 VOCAB_SIZE=1000 PUSH=false`) que no sube artefactos. El proceso requiere `datasets`, `tokenizers<1.0` y `huggingface_hub`, ademas de un `HF_TOKEN` con permisos de escritura sobre el repositorio de destino. No hay datos sobre tecnicas adicionales de entrenamiento, normalizacion Unicode ni pre-tokenizacion mas alla de `ByteLevel`.

## Capacidades

- Tokenizacion y detokenizacion de texto en ingles con BPE a nivel de byte.
- Cobertura de cualquier cadena de bytes gracias al alfabeto de 256 bytes, incluidos caracteres no ASCII, con ida y vuelta sin perdidas verificada por el script.
- Vocabulario fijo de 32.000 tokens y tokens especiales `<pad>`, `<unk>`, `<bos>`, `<eos>`.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni agentes.
- No tiene modo thinking ni capacidades multimodales.
- Capacidad multilingue limitada al ingles del corpus C4; no hay evaluacion multilingue.

## Casos de uso

- Entrenamiento reproducible de un tokenizador base para experimentos de investigacion: ejecutar `train_tokenizer.py` con `REPO_ID` propio permite obtener un `tokenizer.json` de 32k tokens sobre C4 en ingles en menos de una hora en CPU, util como linea base en estudios de tokenizacion.
- Comparativa de vocabularios en evaluacion de modelos: disponer de un tokenizador BPE de 32k entrenado sobre C4 permite medir tasas de compresion y longitud de secuencia frente a tokenizadores como GPT-2 o Llama, en el mismo corpus.
- Pruebas de integracion de pipelines de tokenizacion: el script incluye un smoke test (`TARGET_DOCS=5000 VOCAB_SIZE=1000 PUSH=false`) que sirve para validar el entorno (`tokenizers<1.0`, `datasets`, `huggingface_hub`) antes de lanzar entrenamientos mayores.
- Base para tokenizadores de dominio: el mismo script puede reutilizarse cambiando el dataset y el `VOCAB_SIZE` para entrenar tokenizadores especializados (codigo, texto juridico, etc.) con la misma verificacion de round-trip.
- Docencia y formacion: el repositorio ilustra el flujo completo de entrenamiento de un tokenizador BPE con la API 0.x de `tokenizers`, incluyendo gestion de tokens especiales y publicacion en el Hub.
- Auditoria de procedencia de artefactos: el README documenta el origen del dataset (C4, ODC-BY) y la razon del cambio de namespace (`GuillaumeSalouHF` a `ml-intern-internal` por falta de permisos de escritura), lo que facilita la trazabilidad en entornos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un tokenizador entrenado, por lo que no existen metricas de compresion, perplejidad ni evaluaciones asociadas.

## Requisitos de hardware

- Inferencia: no aplica; un tokenizador BPE no requiere GPU ni VRAM.
- Entrenamiento: se ejecuta en CPU; el README indica 20-40 minutos para 1.000.000 de documentos (2-3 GB de texto) con `VOCAB_SIZE=32000`.
- Memoria: el script hace streaming de los documentos, por lo que el consumo de RAM depende del buffer de `datasets`, no del tamano total del corpus.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica (no usa GPU).
- Opciones de despliegue: carga mediante la libreria `tokenizers` (version 0.x para entrenamiento; para inferencia puede usarse cualquier version compatible con el `tokenizer.json` generado) o a traves de `transformers` si se integra en un pipeline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Metodo | Corpus de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-eval-c4-tokenizer-b143c5-r0` | 32.000 (objetivo) | BPE byte-level | C4 en (1M docs) | no disponible | Solo script; tokenizador no entrenado |
| GPT-2 tokenizer | 50.257 | BPE byte-level | WebText | MIT (segun repositorio de OpenAI) | Publicado y entrenado |
| Llama 2 / Llama 3 tokenizer | 32.000 / 128.256 | BPE byte-level | Corpus multilingue propietario | Llama Community License | Publicado y entrenado |
| T5 (SentencePiece) | 32.000 | Unigram | C4 (multilingue en version mT5) | Apache 2.0 | Publicado y entrenado |

La comparativa es estructural: el artefacto de este repositorio no esta entrenado, por lo que no es directamente intercambiable con los anteriores sin ejecutar el script.

## Limitaciones y advertencias

- El tokenizador no existe todavia: el repositorio solo contiene el script de entrenamiento. Cualquier uso en produccion requiere ejecutarlo primero.
- Dependencia critica de version: `tokenizers<1.0` es obligatorio; con la version 1.0 o superior el script falla porque se elimino la API de entrenamiento en Python.
- Solo ingles: el corpus C4 en ingles no cubre otros idiomas, por lo que el tokenizador tendra un rendimiento pobre en textos no ingleses.
- Licencia del repositorio no disponible; la licencia de los datos de origen (C4) es ODC-BY, lo que condiciona la redistribucion de derivados.
- El nombre del repositorio y el namespace (`ml-intern-internal`) indican un entorno interno de evaluacion; no hay garantia de mantenimiento, soporte ni estabilidad de la URL.
- No hay evaluacion de sesgos, tasas de compresion ni comparativas publicadas; cualquier afirmacion sobre su calidad seria especulativa.
- El proceso de entrenamiento consume ancho de banda y tiempo de CPU considerables (2-3 GB de descarga, 20-40 minutos), y requiere un token con permisos de escritura en el repositorio de destino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-c4-tokenizer-b143c5-r0
- Dataset C4: https://huggingface.co/datasets/allenai/c4
- Paper de C4 / T5: https://arxiv.org/abs/1910.10683
- Documentacion de `tokenizers` (roadmap de la version 1.0): https://huggingface.co/docs/tokenizers/v1.0.0/roadmap#building-and-training
- Herramienta ML Intern: https://hf.co/chat?mode=ml-intern
