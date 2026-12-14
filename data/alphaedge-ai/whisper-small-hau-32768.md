# alphaedge-ai/whisper-small-hau-32768

## Resumen

`whisper-small-hau-32768` es una version recortada (trimmed) de `openai/whisper-small`, publicada por alphaedge-ai y optimizada para el idioma hausa (`ha`). El modelo aplica la tecnica de trimming descrita por Loïck Bourdois en el blog de Hugging Face, que consiste en reducir el vocabulario del tokenizer de 51.865 a 32.768 tokens eliminando aquellos poco relevantes para el idioma objetivo, lo que reduce el numero de parametros del modelo de 241.734.912 a 227.068.416 (un 6,07% menos) y disminuye la huella de memoria.

El modelo mantiene la arquitectura Whisper original (encoder-decoder transformer para reconocimiento automatico del habla) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en que permite desplegar ASR en hausa con un modelo mas ligero que el original, a costa de perder capacidad multilingue: al eliminar tokens del vocabulario, el rendimiento en otros idiomas puede degradarse.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card proporcionada; no se han publicado resultados de benchmarks ni datos de entrenamiento adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | hausa (`ha`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un transformer encoder-decoder disenado para reconocimiento automatico del habla, entrenado originalmente con supervision debil a gran escala (paper arXiv:2212.04356). Sobre esa base, alphaedge-ai aplica trimming de vocabulario: se reduce el tokenizer de 51.865 a 32.768 tokens, lo que elimina 19.097 entradas y reduce el tamano del modelo en 6,07%.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se especifica si hubo reentrenamiento posterior al trimming, ni datos sobre RLHF, DPO o ajuste fino adicional. El modelo se etiqueta como `base_model_relation: quantized`, lo que indica que la reduccion de parametros se trata como una forma de cuantizacion estructural del modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hausa, con tarea `transcribe` y `translate` segun la API de Whisper.
- Procesamiento de audio a 16 kHz (frecuencia de muestreo requerida por Whisper).
- Ventanas de audio de hasta 30 segundos por inferencia, segun el diseno estandar de Whisper.
- Integracion con la libreria `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline`.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de audio en hausa para servicios de atencion al cliente: el modelo convierte grabaciones de llamadas a texto en hausa con una huella de memoria reducida, adecuado para despliegues en servidores modestos.
- Subtitulado automatico de contenido audiovisual en hausa: se puede integrar en pipelines de transcripcion por lotes usando la API de `pipeline` de `transformers` a 16 kHz.
- Generacion de transcripciones para corpus linguisticos: util para investigadores que construyen datasets de hausa a partir de audio, dado el menor tamano del modelo frente a whisper-small original.
- Despliegue en dispositivos con recursos limitados: al reducir parametros un 6,07%, el modelo es mas facil de servir en entornos con VRAM o RAM restringidas que la version completa.
- Integracion en aplicaciones moviles o edge con backend Python: el formato safetensors y la compatibilidad con `transformers` facilitan su carga en pipelines existentes.
- Prototipado rapido de ASR en hausa: util para validar ideas antes de escalar a modelos mayores, gracias a su menor coste de inferencia y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 227 millones de parametros en fp32 el modelo ocupa aproximadamente 0,9 GB en memoria de pesos, y menos en fp16 o cuantizacion.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPU consumer como RTX 3060, RTX 4060 o superiores, asi como en A100, H100 o T4 para produccion.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2 GB de VRAM en fp16 (dato estimado, no confirmado por el autor).
- Opciones de despliegue: `transformers` (pipeline de `automatic-speech-recognition`), endpoints del Hub; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-hau-32768 | 227.068.416 | 30 s (estandar Whisper) | ha | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | 30 s (estandar Whisper) | multilingue | apache-2.0 | Hugging Face |
| openai/whisper-base | no disponible en la informacion | 30 s (estandar Whisper) | multilingue | apache-2.0 | Hugging Face |

El modelo recortado reduce parametros y vocabulario respecto a `openai/whisper-small`, pero pierde cobertura multilingue. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del hausa: el autor advierte que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens del vocabulario.
- Sesgos: no documentados por el autor; hereda los sesgos del modelo base Whisper.
- Riesgo de alucinacion: no documentado; Whisper es conocido por generar texto plausible en silencios o audio ruidoso, pero no hay evaluacion especifica para esta version.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveat de produccion: el modelo solo cubre hausa y no se han publicado benchmarks ni evaluaciones de calidad; conviene validar su rendimiento en el dominio concreto antes de desplegarlo.
- Dependencia de audio a 16 kHz: requiere remuestreo previo, como se muestra en el ejemplo de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-hau-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
