# clickup/parakeet-tdt-0.6b-v3-onnx-int4

## Resumen

Parakeet TDT 0.6B v3 ONNX int4 es una distribucion empaquetada del modelo de reconocimiento automatico del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, reexportado a ONNX y cuantizado a cuatro bits en su codificador. El modelo original resuelve transcripcion de voz a texto en 25 idiomas europeos con marcas de tiempo a nivel de palabra, gracias a una arquitectura NeMo Conformer con decodificador TDT (Token-and-Duration Transducer). Esta variante concreta la publica el equipo de ClickUp para uso interno en su producto Creative Studio, y la replica byte a byte desde el repositorio de efederici.

La relevancia de esta ficha esta en el formato: al estar en ONNX con el codificador en int4 (390 MB) y el decodificador conjunto en int8 (18 MB), el modelo se puede ejecutar en navegador o en CPU sin depender de CUDA ni de frameworks de NVIDIA. El repositorio completo ocupa 0,4 GB, lo que lo hace viable para despliegues ligeros y para inferencia en el cliente.

No se trata de un modelo nuevo entrenado por ClickUp, sino de una copia de pesos con licencia CC-BY-4.0 que conserva la atribucion a NVIDIA, efederici e istupakov (proyecto onnx-asr). La fecha de creacion del repositorio es diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer (FastConformer) con decodificador TDT (Token-and-Duration Transducer) y red de prediccion LSTM |
| Parametros totales | 0,6 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | Codificador int4 (MatMulNBits, bloques de 64); decodificador conjunto int8 |
| Idiomas soportados | 25: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`encoder-model.int4.onnx`, `decoder_joint-model.int8.onnx`), vocabulario SentencePiece en `vocab.txt` y `config.json` |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de NVIDIA: un codificador Conformer con atencion por bloques que procesa caracteristicas log-mel y devuelve representaciones acusticas junto con las longitudes codificadas. Sobre el se monta un decodificador TDT, que combina una red de prediccion LSTM con un modulo conjunto (joint) que emite simultaneamente puntuaciones de token y de duracion; ese mecanismo de duracion es lo que permite al modelo producir marcas de tiempo por palabra sin un alineamiento forzado posterior. El vocabulario es SentencePiece, con `<blk>` como token de relleno.

Esta variante no aporta entrenamiento nuevo: reutiliza los pesos de `nvidia/parakeet-tdt-0.6b-v3` y solo cambia el formato. El codificador se recuantiza a cuatro bits con `MatMulNBits` en bloques de 64, mientras que el decodificador conjunto y el vocabulario se copian del export int8 del proyecto onnx-asr sin modificacion. El layout de entrada y salida sigue el contrato de onnx-asr: el codificador recibe `audio_signal` y `length` y devuelve `outputs` y `encoded_lengths`; el decodificador recibe `encoder_outputs`, `targets`, `target_length` y dos estados LSTM, y devuelve puntuaciones de token y duracion junto con los estados siguientes. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO en la informacion disponible.

## Capacidades

- Transcripcion de voz a texto en 25 idiomas europeos con un unico modelo.
- Marcas de tiempo a nivel de palabra gracias al decodificador TDT con puntuaciones de duracion.
- Procesamiento de audio en formato log-mel mediante el codificador FastConformer.
- Ejecucion en ONNX Runtime, lo que permite inferencia en CPU y en navegador.
- Modelo compacto (0,4 GB en total) apto para despliegues con recursos limitados.
- No dispone de tool calling, function calling ni capacidad de agentes: es un modelo puramente ASR.
- No soporta vision, audio generativo ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a los 25 idiomas listados; no cubre idiomas fuera de ese conjunto.

## Casos de uso

- Subtitulado en navegador: el formato ONNX y el tamano reducido permiten ejecutar el modelo con ONNX Runtime Web para generar subtitulos en tiempo real dentro del cliente, sin enviar audio a un servidor. Es el escenario para el que ClickUp lo empaqueta (plugin `@time-loop/scene-studio-plugin-transcribe-parakeet`).
- Transcripcion de reuniones en 25 idiomas: un unico modelo cubre equipos multilingues en Europa, con marcas de tiempo por palabra que facilitan la navegacion por la transcripcion.
- Generacion de subtitulos SRT/VTT: las marcas de tiempo por palabra permiten construir ficheros de subtitulos con sincronizacion precisa sin post-procesado de alineamiento.
- Dictado y notas de voz en aplicaciones moviles o de escritorio: el modelo int4 cabe en dispositivos con poca memoria y se puede ejecutar en CPU, lo que reduce el coste frente a APIs en la nube.
- Indexacion y busqueda de contenido audiovisual: transcribir archivos de audio o video para alimentar un indice de busqueda textual, con marcas de tiempo que permiten saltar al fragmento exacto.
- Analitica de llamadas y atencion al cliente: transcripcion por lotes de grabaciones para extraer palabras clave, sentimiento o cumplimiento, ejecutando el modelo en CPU en pipelines de procesamiento.
- Accesibilidad: generacion de subtitulos automaticos en directo para personas con discapacidad auditiva en entornos web, aprovechando la ejecucion en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de error de palabra (WER), latencia ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; al ser ONNX int4/int8, el modelo puede ejecutarse en CPU. En GPU, el peso combinado ronda los 0,4 GB, por lo que cabe en cualquier GPU consumer con 2 GB o mas de memoria.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o DirectML), incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no aprovecha la capacidad de estas GPU por su tamano, pero se ejecuta sin problema.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web, JS), onnx-asr, y cualquier runtime compatible con ONNX. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 ONNX int4 (este) | 0,6 B | no disponible | 25 europeos | CC-BY-4.0 | ONNX int4/int8 |
| nvidia/parakeet-tdt-0.6b-v3 (original) | 0,6 B | no disponible | 25 europeos | CC-BY-4.0 | NeMo / safetensors |
| efederici/parakeet-tdt-0.6b-v3-onnx-int4 | 0,6 B | no disponible | 25 europeos | CC-BY-4.0 | ONNX int4/int8 |
| Whisper large-v3 (referencia de la categoria) | 1,55 B | 30 s de audio | ~99 idiomas | MIT | safetensors, GGUF, ONNX |

La comparativa con Whisper se ofrece como referencia de categoria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. La ventaja de este modelo frente al original de NVIDIA es el formato ONNX cuantizado, que reduce el peso y permite ejecucion en navegador y CPU; la desventaja es que hereda las limitaciones del export y no anade mejoras de precision.

## Limitaciones y advertencias

- Es una copia de pesos, no un modelo entrenado por ClickUp; la calidad depende enteramente del modelo original de NVIDIA y del export de efederici y onnx-asr.
- La cuantizacion int4 del codificador puede degradar la precision frente al modelo en precision completa; no se documenta la magnitud de esa perdida.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo ASR, puede tener sesgos de acento, dialecto y dominio.
- Riesgo de alucinacion: los modelos ASR pueden generar texto plausible en segmentos con ruido o silencio; no se documentan mitigaciones.
- Limitaciones de idioma: solo cubre los 25 idiomas europeos listados; no soporta idiomas fuera de ese conjunto.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion a NVIDIA, efederici e istupakov; es necesario conservar esa atribucion.
- El repositorio declara que los ficheros no cambian y que una nueva exportacion sera un nombre de fichero nuevo; conviene fijar el commit `9828da0021d81df726b3d5ddb2d6d04354942749` para reproducibilidad.
- No se documentan requisitos de ventana de audio ni latencia, lo que dificulta planificar despliegues en tiempo real sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clickup/parakeet-tdt-0.6b-v3-onnx-int4
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Export int4 de referencia: https://huggingface.co/efederici/parakeet-tdt-0.6b-v3-onnx-int4
- Proyecto onnx-asr: https://github.com/istupakov/onnx-asr
- Perfil de istupakov: https://huggingface.co/istupakov
- Perfil de efederici: https://huggingface.co/efederici
- ClickUp: https://clickup.com/
