# alphaedge-ai/whisper-large-v3-turbo-ukr-16384

## Resumen

`whisper-large-v3-turbo-ukr-16384` es una variante recortada (trimmed) de `openai/whisper-large-v3-turbo`, publicada por alphaedge-ai y especializada en reconocimiento automatico del habla (ASR) en ucraniano. El modelo aplica la tecnica de trimming sobre el vocabulario del tokenizer: reduce el vocabulario de 51.865 a 16.384 tokens (un 68,41% menos) conservando solo los tokens relevantes para el ucraniano, lo que reduce el numero de parametros de 808.878.080 a 763.461.120 (un 5,61% menos) y el peso del repositorio a 1,5 GB.

La relevancia practica esta en el despliegue: al eliminar tokens no utilizados en ucraniano, el modelo ocupa menos memoria y mantiene, segun el autor, un rendimiento similar al original en esa lengua. Es una opcion util para pipelines de transcripcion en ucraniano con restricciones de VRAM o de almacenamiento, siempre que no se necesite multilingue.

El modelo se distribuye en formato safetensors para la libreria transformers, con licencia Apache 2.0 y pipeline `automatic-speech-recognition`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text), variante large-v3-turbo |
| Parametros totales | 763.461.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper de 30 segundos) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un encoder-decoder transformer de Whisper entrenado con supervision debil a gran escala (paper arXiv:2212.04356, Radford et al., 2022). La modificacion aplicada es el trimming del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en ucraniano y se recorto el vocabulario de 51.865 a 16.384 tokens. El modelo resultante conserva la arquitectura y los pesos del original, pero con una capa de embeddings y una proyeccion de salida mas pequenas.

No se ha realizado un reentrenamiento completo del modelo: la reduccion de parametros (5,61%) proviene unicamente del recorte del vocabulario. El autor indica que el rendimiento deberia ser similar al original en ucraniano, pero advierte de que el modelo puede degradarse en otros idiomas porque se han eliminado tokens poco frecuentes en la lengua objetivo. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones tecnicas adicionales mas alla del propio trimming.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en ucraniano.
- Traduccion de audio a texto mediante la tarea `translate` de Whisper (soporte no verificado tras el trimming).
- Procesamiento de audio a 16 kHz, con ventana estandar de 30 segundos por segmento.
- Integracion con el pipeline `automatic-speech-recognition` de transformers.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- Capacidad multilingue limitada al ucraniano por el recorte de vocabulario.

## Casos de uso

- Transcripcion de reuniones y llamadas en ucraniano: el modelo convierte audio de 16 kHz en texto con un footprint reducido, adecuado para servicios internos que procesan horas de audio sin GPU de gran capacidad.
- Subtitulado automatico de video en ucraniano: se puede integrar en un pipeline que segmenta el audio en bloques de 30 segundos y genera subtitulos con el pipeline de transformers.
- Atencion al cliente con voz: transcripcion de llamadas entrantes en ucraniano para alimentar un sistema de analisis o enrutamiento, aprovechando el menor consumo de memoria frente al modelo original.
- Archivado y busqueda de contenido audiovisual: indexacion de grabaciones en ucraniano para busqueda por texto, con despliegue en CPU o GPU consumer gracias al tamano reducido.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido en ucraniano, con latencia baja en GPUs de gama media.
- Investigacion en ASR de bajos recursos: punto de partida para experimentos de trimming y evaluacion de vocabularios reducidos en ucraniano, con una huella de 1,5 GB facil de versionar.
- Despliegue en el borde (edge): el modelo cabe en dispositivos con poca VRAM o en CPU con cuantizacion, lo que permite transcripcion local sin enviar audio a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,5-2 GB para los pesos (763 M de parametros) mas overhead de activaciones; el modelo original de 808 M requiere algo mas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, incluidas RTX 3050, RTX 4060, RTX 4090, A100 y H100; el modelo es pequeno para su categoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien es viable en CPU con cuantizacion.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints de inferencia de Hugging Face; no se mencionan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-ukr-16384 | 763.461.120 | 30 s por segmento | ucraniano | apache-2.0 | Hugging Face (alphaedge-ai) |
| openai/whisper-large-v3-turbo | 808.878.080 | 30 s por segmento | multilingue | apache-2.0 | Hugging Face (openai) |
| whisper-large-v3 | no disponible en la informacion | 30 s por segmento | multilingue | apache-2.0 | Hugging Face (openai) |

La ventaja del modelo recortado es un 5,61% menos de parametros y un vocabulario un 68,41% menor, a cambio de perder cobertura multilingue. Frente a `whisper-large-v3-turbo` original, el rendimiento en ucraniano deberia ser equivalente segun el autor, pero no hay benchmarks publicados que lo confirmen.

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento en idiomas distintos del ucraniano; no usar como modelo multilingue.
- No hay benchmarks publicados que validen la equivalencia de rendimiento con el modelo original en ucraniano.
- Riesgo de alucinacion en segmentos de audio con ruido, silencios largos o habla no ucraniana, comportamiento heredado de Whisper.
- La ventana de audio de Whisper es de 30 segundos; audios mas largos requieren segmentacion externa.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base de OpenAI.
- El modelo tiene 55 descargas y 0 likes en el momento de la consulta; es un artefacto poco validado por la comunidad.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre soporte en runtimes distintos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-ukr-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
