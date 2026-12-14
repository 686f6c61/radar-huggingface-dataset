# alphaedge-ai/whisper-large-v3-turbo-uzs-16384

## Resumen

`whisper-large-v3-turbo-uzs-16384` es una version recortada (trimmed) de `openai/whisper-large-v3-turbo`, publicada por el usuario `alphaedge-ai`, especializada en reconocimiento automatico del habla (ASR) en uzbeko (`uzs`). El recorte se ha realizado mediante reduccion del vocabulario del tokenizador: de 51.865 tokens del modelo original se pasa a 16.384, lo que elimina el 68,41 % de las entradas del vocabulario y reduce el numero de parametros un 5,61 %, hasta 763.461.120.

El modelo conserva la arquitectura encoder-decoder de Whisper y el pipeline `automatic-speech-recognition` de `transformers`, por lo que es compatible con el codigo estandar de inferencia de Whisper. La motivacion practica es reducir la huella de memoria y el tamano del repositorio (1,5 GB) manteniendo un rendimiento cercano al original en uzbeko, a costa de degradar el reconocimiento en otros idiomas cuyos tokens han sido eliminados.

Es relevante para despliegues de ASR en uzbeko con recursos limitados, ya que permite servir un modelo Whisper grande con un vocabulario mucho menor y sin cambiar la interfaz de uso. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 763.461.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como `quantized` en metadatos) |
| Idiomas soportados | uzbeko (`uzs`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-large-v3-turbo`: un encoder y un decoder transformer con atencion, disenados para transcripcion de audio de hasta 30 segundos por ventana, con soporte de tareas de transcripcion y traduccion. El modelo original fue entrenado por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356).

La modificacion respecto al original es el recorte de vocabulario. Segun la model card, se usaron 20.805 textos del dataset `lbourdois/fineweb-2-trimming` para minar los tokens relevantes del uzbeko y conservar solo 16.384 entradas del vocabulario. No se indica en la informacion disponible si hubo reentrenamiento adicional de los pesos tras el recorte, ni datos sobre RLHF, DPO o fine-tuning supervisado.

## Capacidades

- Reconocimiento automatico del habla en uzbeko (`uzs`), con tareas de transcripcion y traduccion segun los `generate_kwargs` de Whisper.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers` y con `AutoProcessor`.
- Entrada de audio a 16 kHz (requisito de Whisper).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.
- Capacidad multilingue limitada: la model card advierte explicitamente de que el rendimiento puede degradarse en otros idiomas distintos del uzbeko.

## Casos de uso

- Transcripcion de audio en uzbeko para subtitulado: el modelo convierte audio a 16 kHz en texto mediante el pipeline estandar de Whisper, adecuado por su especializacion en `uzs` y su menor huella de memoria frente al modelo original.
- Atencion al cliente en uzbeko: transcripcion de llamadas o mensajes de voz para alimentar sistemas de analitica o respuesta, aprovechando la licencia Apache 2.0 para uso comercial.
- Generacion de subtitulos para medios en uzbeko: procesado por ventanas de 30 segundos propias de Whisper, con un repositorio de 1,5 GB que simplifica el despliegue.
- Investigacion en ASR de bajos recursos: punto de partida recortado para experimentos de ajuste fino en uzbeko, con un vocabulario reducido que acelera el entrenamiento.
- Despliegue en entornos con memoria limitada: al reducir el vocabulario un 68,41 % y los parametros un 5,61 %, el modelo ocupa menos memoria que `whisper-large-v3-turbo` completo.
- Integracion en pipelines de transcripcion batch: uso con `transformers` y procesado de grabaciones por lotes en servidores con GPU modestas.
- Prototipado de asistentes de voz en uzbeko: base para sistemas de dictado o comandos de voz, siempre que el idioma de entrada sea uzbeko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia rendir de forma similar al original" en uzbeko, sin cifras de WER ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 763 millones de parametros en fp32 serian aproximadamente 3 GB de pesos, y en fp16/bf16 alrededor de 1,5 GB, mas memoria para activaciones y audio.
- GPU recomendadas: no disponible; por tamano, cabe en GPU consumer como RTX 3090 o RTX 4090 y en GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: si, por el tamano de 763 millones de parametros y el repositorio de 1,5 GB.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), compatible con `endpoints_compatible` segun los tags; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-large-v3-turbo-uzs-16384` | 763.461.120 | 16.384 | uzbeko | Apache 2.0 | Recorte del turbo para uzbeko |
| `openai/whisper-large-v3-turbo` | 808.878.080 | 51.865 | multilingue | Apache 2.0 | Modelo base original |
| `openai/whisper-large-v3` | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Version no turbo de Whisper large |

La ventaja del modelo recortado es el menor tamano (5,61 % menos parametros y 68,41 % menos vocabulario) y la especializacion en uzbeko; la desventaja es la perdida de cobertura multilingue.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento fuera del uzbeko puede degradarse notablemente, segun advierte la model card.
- Riesgo de alucinacion inherente a los modelos Whisper en audio ruidoso o silencioso; no se documentan medidas especificas en esta version.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben respetar las condiciones de la licencia del modelo base.
- El modelo tiene solo 31 descargas y 0 likes, por lo que no hay validacion comunitaria extensa.
- No se documentan datos de entrenamiento adicionales ni evaluaciones de calidad tras el recorte.
- La longitud de contexto y los tipos de cuantizacion no estan disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-uzs-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
