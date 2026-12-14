# alphaedge-ai/whisper-large-v3-turbo-yor-16384

## Resumen

`whisper-large-v3-turbo-yor-16384` es una version podada (trimmed) de `openai/whisper-large-v3-turbo`, publicada por `alphaedge-ai`, especializada en reconocimiento automatico del habla (ASR) en yoruba (`yo`). El modelo aplica la tecnica de trimming de vocabulario: reduce el vocabulario del tokenizador original de 51.865 a 16.384 tokens (un 68,41% menos), conservando los tokens relevantes para el idioma yoruba y eliminando el resto. El resultado es un modelo un 5,61% mas pequeno en parametros (763.461.120 frente a 808.878.080) y con menor huella de memoria, manteniendo un comportamiento esperado similar al original en yoruba.

La relevancia practica es directa: permite desplegar un Whisper large-v3-turbo en entornos con restricciones de memoria o para un unico idioma de baja representacion, sin cargar el vocabulario multilingue completo. La seleccion de tokens se mino sobre 67.447 textos del dataset `lbourdois/fineweb-2-trimming`. Se distribuye con licencia Apache 2.0, en formato safetensors, compatible con la libreria `transformers` y con el pipeline `automatic-speech-recognition`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 763.461.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base figura como `quantized` en metadatos) |
| Idiomas soportados | yoruba (`yo`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder transformer de Whisper large-v3-turbo, disenada para transcripcion de audio a 16 kHz con ventanas de 30 segundos. La innovacion respecto al modelo base no esta en el entrenamiento, sino en la poda del vocabulario: se minaron 67.447 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para yoruba y se recorto el vocabulario de 51.865 a 16.384 tokens. Esto reduce el numero de parametros en 5,61% y disminuye la memoria necesaria para la capa de embeddings y la proyeccion de salida.

No se dispone de informacion sobre el numero de tokens de audio empleados en el preentrenamiento original, la composicion completa del dataset de Whisper, ni si hubo etapas de RLHF o DPO. Tampoco se detalla el procedimiento exacto de remapeo de indices tras el recorte del vocabulario. La model card indica que el modelo deberia comportarse de forma similar al original en yoruba, pero advierte que puede degradarse en otros idiomas al haberse eliminado tokens poco usados en yoruba.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en yoruba.
- Transcripcion de audio a 16 kHz con ventanas de 30 segundos propias de Whisper.
- Soporte de la tarea `transcribe` mediante `generate_kwargs={"language": "yoruba", "task": "transcribe"}`.
- Integracion con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de inferencia (`endpoints_compatible` en metadatos).
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de contenido audiovisual en yoruba: el modelo convierte audio de entrevistas, podcasts o videos en texto, aprovechando que el vocabulario podado reduce el consumo de memoria frente al Whisper completo.
- Subtitulado de medios para comunidades yoruba-hablantes: se alimenta audio a 16 kHz y se obtienen transcripciones que pueden sincronizarse como subtitulos, con un modelo mas ligero que el original.
- Archivado y busqueda de audio historico en yoruba: transcripcion de grabaciones para indexar y hacer busqueda textual sobre el contenido, usando el pipeline de `transformers`.
- Sistemas de atencion al cliente en yoruba: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutamiento, con menor huella de memoria que el modelo multilingue completo.
- Generacion de datasets de texto en yoruba: transcripcion masiva de audio para construir corpus de entrenamiento o evaluacion en un idioma de bajos recursos.
- Despliegue en entornos con GPU limitada: al tener 763 millones de parametros y un vocabulario reducido, el modelo cabe en GPUs consumer de gama media-alta y permite servir ASR en yoruba sin cargar el Whisper large-v3-turbo completo.
- Evaluacion comparativa de tecnicas de trimming: util como referencia para medir el impacto de la poda de vocabulario en calidad de transcripcion frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 763 millones de parametros en safetensors (repo de 1,5 GB), la inferencia en precision completa ronda los 3-4 GB de VRAM, y en cuantizacion de 8 bits o 4 bits puede bajar a 1-2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 4 GB o mas de VRAM en precision completa y menos en cuantizacion.
- Opciones de despliegue: `transformers` con pipeline `automatic-speech-recognition`; compatible con endpoints de inferencia. No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-large-v3-turbo-yor-16384 | 763.461.120 | 16.384 | yoruba | apache-2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 808.878.080 | 51.865 | multilingue | apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Hugging Face |

El modelo podado reduce parametros y vocabulario respecto a `openai/whisper-large-v3-turbo`, a costa de perder cobertura multilingue. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo esta especializado en yoruba; la model card advierte que puede rendir mal en otros idiomas porque se eliminaron tokens poco usados en yoruba.
- Riesgo de alucinacion y errores de transcripcion propio de los modelos Whisper, especialmente en audio ruidoso o con acentos no representados.
- No se han publicado benchmarks que confirmen que el rendimiento en yoruba iguala al del modelo base; la afirmacion de la model card es una expectativa, no un resultado medido.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/whisper-large-v3-turbo` y del dataset `lbourdois/fineweb-2-trimming`.
- El proceso de trimming puede introducir degradaciones sutiles en tokens frontera o en variantes dialectales del yoruba.
- No se documentan requisitos de hardware ni latencias, por lo que el despliegue en produccion requiere validacion propia.
- El modelo tiene 46 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-yor-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
