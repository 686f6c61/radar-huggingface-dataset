# alphaedge-ai/whisper-small-eng-32768

## Resumen
`alphaedge-ai/whisper-small-eng-32768` es una version podada (trimmed) de `openai/whisper-small` optimizada para transcripcion automatica de voz en ingles. El autor, alphaedge-ai, ha aplicado la tecnica de trimming de vocabulario para reducir el tamano del vocabulario de 51.865 a 32.768 tokens, lo que se traduce en una reduccion del 36,82 % en vocabulario y del 6,07 % en parametros totales (de 241.734.912 a 227.068.416).

El modelo mantiene la arquitectura encoder-decoder transformer original de Whisper (familia de modelos de reconocimiento de voz de OpenAI presentada en 2022) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en que ofrece una huella de memoria menor que el modelo original manteniendo un rendimiento esperado similar en ingles, lo que facilita el despliegue en entornos con recursos limitados.

El modelo esta etiquetado como compatible con endpoints y con region EU en el Hub, y ha sido creado en mayo de 2026 y actualizado en diciembre del mismo ano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Whisper de OpenAI: un transformer encoder-decoder disenado para reconocimiento automatico del habla mediante supervision debil a gran escala (Radford et al., 2022). Sobre esa base, alphaedge-ai ha aplicado el metodo de trimming descrito en el blog de Hugging Face "Introduction to Trimming", que consiste en reducir el vocabulario del tokenizer eliminando los tokens menos relevantes para el idioma objetivo.

El proceso de minado se realizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Como resultado, el vocabulario pasa de 51.865 a 32.768 tokens, lo que reduce el numero total de parametros en 6,07 %. No se especifica en la informacion disponible si hubo reentrenamiento adicional, fine-tuning o ajuste con RLHF/DPO tras el trimming.

## Capacidades
- Reconocimiento automatico del habla (ASR) en ingles: transcripcion de audio a texto.
- Tareas de traduccion y transcripcion propias de la familia Whisper (segun el `task` configurado en el pipeline, aunque el modelo esta optimizado para ingles).
- Integracion con el pipeline `automatic-speech-recognition` de la libreria transformers.
- Entrada de audio a 16 kHz, segun los requisitos estandar de Whisper.
- Soporte de `generate_kwargs` para fijar idioma y tarea (por ejemplo, `language: english`, `task: transcribe`).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion estandar.

## Casos de uso
- Transcripcion de reuniones y llamadas en ingles: el modelo puede procesar audio a 16 kHz y devolver texto plano, adecuado para generar actas o subtitulos en entornos con memoria limitada gracias a su reduccion del 6,07 % de parametros.
- Subtitulado de contenido audiovisual en ingles: se integraria en un pipeline de ASR para generar transcripciones que luego se sincronizan con video.
- Atencion al cliente con voz en ingles: transcripcion de llamadas o mensajes de voz para alimentar sistemas de analitica o busqueda, aprovechando la licencia Apache 2.0 para uso comercial.
- Procesamiento por lotes en servidores modestos: al tener una huella menor que `openai/whisper-small`, es adecuado para despliegues en CPU o GPU de gama media con requisitos de memoria ajustados.
- Investigacion en tecnicas de trimming de vocabulario: sirve como referencia reproducible para estudiar el impacto de la reduccion de vocabulario en modelos ASR.
- Integracion en aplicaciones de dictado o notas de voz en ingles: el pipeline de transformers permite cargar el modelo y transcribir audio de forma directa con pocas lineas de codigo.
- Prototipado de sistemas de transcripcion en regiones con requisitos de residencia de datos en la UE, dado el tag `region:eu` del repositorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,5 GB en disco, por lo que la inferencia en precision completa cabe en GPUs consumer con 2-4 GB de VRAM.
- GPU recomendadas: no se especifican; por tamano, cabe en RTX 3060, RTX 4060, RTX 4090 y tambien en GPUs de datacenter como A100 o H100 sin problemas.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo (227 millones de parametros).
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), y por compatibilidad con el formato safetensors y el ecosistema Hugging Face, potencialmente otros runtimes que soporten Whisper; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-eng-32768 | 227.068.416 | 32.768 | en | Apache 2.0 | Version podada para ingles |
| openai/whisper-small | 241.734.912 | 51.865 | multilingue | Apache 2.0 | Modelo base original |
| openai/whisper-base | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Alternativa de menor tamano de la familia Whisper |
| openai/whisper-medium | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Alternativa de mayor tamano de la familia Whisper |

## Limitaciones y advertencias
- El modelo esta optimizado exclusivamente para ingles; el propio autor advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinacion inherente a los modelos Whisper en segmentos de audio con ruido, silencios o habla no inteligible.
- No se han publicado benchmarks que verifiquen que el rendimiento se mantiene respecto al modelo original; la afirmacion de rendimiento similar es una expectativa del autor, no un dato medido en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion correspondiente.
- El modelo tiene un numero muy bajo de descargas (33) y cero likes en el momento de la consulta, lo que limita la evidencia comunitaria sobre su calidad en produccion.
- No se documentan procesos de mitigacion de sesgos ni evaluaciones de robustez especificas.
- El contexto de audio maximo y otras limitaciones tecnicas de Whisper no se detallan en la informacion proporcionada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-eng-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Imagen de estadisticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/whisper-small-32768.png
