# ICTNLP/HybridEmo

## Resumen

HybridEmo es un modelo de conversion texto-a-voz (TTS) con control emocional instruccional, desarrollado por el grupo ICTNLP mediante post-entrenamiento sobre CosyVoice 3 (FunAudioLLM/Fun-CosyVoice3-0.5B-2512). Su aportacion principal es modelar emociones de forma hibrida: permite tanto trayectorias emocionales secuenciales dentro de una misma locucion (por ejemplo, empezar neutro y derivar hacia enfado) como mezclas simultaneas de varias emociones en un mismo fragmento de audio.

El modelo hereda la arquitectura de CosyVoice 3, un TTS de aproximadamente 0,5B de parametros, y anade capacidades de seguimiento de instrucciones emocionales en lenguaje natural. Se distribuye en Hugging Face con pesos en safetensors y ONNX bajo licencia Apache 2.0, con un repositorio de 8,7 GB. El proyecto incluye paper (arXiv 2608.30325, aceptado en AAAI 2027), repositorio de codigo y demo de audio publica.

Su relevancia actual radica en que cubre un caso poco resuelto en TTS expresivo: el control fino y dinamico de la emocion a lo largo del tiempo, algo necesario para doblaje, agentes conversacionales y contenido narrativo donde la emocion no es estatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en CosyVoice 3 (modelo base Fun-CosyVoice3-0.5B-2512), con post-entrenamiento para control emocional instruccional |
| Parametros totales | ~0,5B (segun el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y ONNX) |
| Idiomas soportados | ingles (segun la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

HybridEmo se construye mediante post-entrenamiento del modelo CosyVoice 3 de 0,5B de parametros (FunAudioLLM/Fun-CosyVoice3-0.5B-2512). La innovacion tecnica declarada es el modelado hibrido de emociones: el modelo acepta instrucciones que especifican trayectorias emocionales secuenciales (cambios de emocion a lo largo de una locucion) y mezclas simultaneas de emociones (varias emociones combinadas en el mismo tramo). Esto se enmarca en el paradigma de TTS con seguimiento de instrucciones (instruction-following TTS).

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones concretas de decodificacion. El paper asociado (arXiv 2608.30325, "HybridEmo: Multi-Emotion Modeling for Instruction-Following TTS", Zhou, Hong y Feng, AAAI 2027) es la referencia para esos detalles.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles.
- Control emocional instruccional: el usuario especifica la emocion deseada mediante instrucciones en lenguaje natural.
- Trayectorias emocionales secuenciales: la emocion puede evolucionar dentro de una misma locucion.
- Mezcla simultanea de emociones: combinacion de varias emociones en un mismo fragmento.
- Seguimiento de instrucciones (instruction-following) aplicado al estilo emocional de la voz.
- Distribucion en formatos safetensors y ONNX, lo que facilita despliegue en entornos con y sin GPU.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es un modelo especificamente de TTS.

## Casos de uso

- Doblaje y localizacion de contenido audiovisual: el modelo permite generar locuciones donde la emocion cambia a lo largo de una frase (por ejemplo, una frase que empieza calmada y termina irritada), algo util para doblar actuaciones con arco emocional.
- Agentes conversacionales de voz: un asistente puede modular la emocion de sus respuestas segun el estado de la conversacion, usando instrucciones emocionales en cada turno.
- Audiolibros y narracion: la trayectoria emocional secuencial permite narrar dialogos y escenas con transiciones emocionales dentro de un mismo parrafo sin fragmentar la sintesis.
- Publicidad y locucion expresiva: la mezcla simultanea de emociones (por ejemplo, entusiasmo con ternura) permite generar tonos matizados dificiles de obtener con etiquetas emocionales discretas.
- Prototipado de experiencias de voz en videojuegos: con ~0,5B de parametros y exportacion ONNX, el modelo es ligero enough para integrarse en pipelines de generacion de voces de personajes con estados emocionales dinamicos.
- Investigacion en TTS expresivo: el modelo sirve como linea base reproducible (licencia Apache 2.0, paper y demo publicos) para estudiar control emocional continuo y mezcla de emociones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~0,5B de parametros, la inferencia en precision completa (fp32) rondaria los 2 GB de pesos, y en fp16/bf16 aproximadamente 1 GB, sin contar el vocoder ni los buffers de audio.
- GPU recomendadas: no disponible. Por tamano, el modelo deberia ejecutarse en GPU consumer (RTX 3060, RTX 4090) y en GPU de datacenter (A100, H100); no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano de ~0,5B, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: el repositorio incluye pesos en safetensors y ONNX; la model card remite al repositorio de GitHub para instrucciones de entorno e inferencia. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HybridEmo (ICTNLP) | ~0,5B (base CosyVoice 3) | no disponible | TTS con emociones secuenciales y mezcla | Apache 2.0 | Hugging Face, safetensors/ONNX |
| CosyVoice 3 0.5B (FunAudioLLM) | ~0,5B | no disponible | TTS multilingue base | no disponible en la informacion | Hugging Face |
| Otros TTS expresivos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base CosyVoice 3, del que HybridEmo deriva; no se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de un modelo base de TTS, puede heredar los sesgos acusticos y de voces del mismo.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto factual, pero si existe riesgo de prosodia o emocion no fiel a la instruccion, no cuantificado en la informacion disponible.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; no hay datos sobre longitud maxima de texto por inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base CosyVoice 3, cuya licencia no se detalla en la informacion disponible.
- Caveats para produccion: el modelo tiene 0 descargas y 4 likes en el momento de la consulta, lo que sugiere que es reciente y poco validado por la comunidad; no hay benchmarks publicados en la informacion disponible; las instrucciones de despliegue remiten al repositorio de GitHub, sin integraciones documentadas con servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/ICTNLP/HybridEmo
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Paper: https://arxiv.org/abs/2608.30325
- Repositorio GitHub: https://github.com/ictnlp/HybridEmo
- Demo de audio: https://zhouyan19.github.io/HybridEmo-demo/
- Coleccion en Hugging Face: https://huggingface.co/collections/ICTNLP/hybridemo
