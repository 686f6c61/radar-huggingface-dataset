# kiritts/kiri-asr-small

## Resumen

Kiri ASR Small es un modelo de reconocimiento automatico del habla (ASR) en streaming desarrollado por kiritts, disenado especificamente para camboyano (khmer) e ingles. Se trata de un transductor Zipformer causal de solo 23,8 millones de parametros que transcribe audio mientras la persona sigue hablando, sin necesidad de esperar al final de la grabacion. Su propuesta principal es un rendimiento en tiempo real muy alto: segun el autor, funciona aproximadamente 20 veces mas rapido que el tiempo real en CPU de portatil y puede ejecutarse integramente en un navegador web sin servidor.

El modelo se distribuye en formato ONNX (con pesos PyTorch en safetensors reconstruidos a partir de los checkpoints de entrenamiento) y con licencia Apache 2.0, lo que facilita su integracion en aplicaciones comerciales y su despliegue en entornos sin GPU. La relevancia actual radica en la escasez de modelos ASR ligeros y verdaderamente en streaming para idiomas de bajos recursos como el khmer, un idioma con poca representacion en los grandes sistemas ASR multilingues.

Esta es la version comunitaria, compartida libremente; el autor mantiene una version Pro en kiritts.com orientada a uso en produccion. El modelo incluye un decodificador sin estado, un joiner y un paso de busqueda que realimenta cada token generado, lo que permite generar texto de forma incremental con un contexto izquierdo de 2,56 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer causal (streaming), encoder de 6 stacks de 2 capas |
| Parametros totales | 23.756.374 (23,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | chunk de 320 ms con contexto izquierdo de 2,56 s (streaming) |
| Tipos de cuantizacion | no disponible (distribucion principal en ONNX; el autor no detalla variantes cuantizadas) |
| Idiomas soportados | khmer (km), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (principal) y safetensors (pesos PyTorch reconstruidos) |

## Arquitectura y entrenamiento

Kiri ASR Small es un transductor Zipformer en streaming. La entrada de audio se convierte en caracteristicas log-mel de 80 bins a 100 frames por segundo, muestreadas a 16 kHz mono. El encoder es un Zipformer causal organizado en 6 stacks de 2 capas cada uno, con anchos de encoder de 192, 256, 256, 256, 256 y 256, y anchos de feed-forward de 512, 768, 768, 768, 768 y 768. El encoder procesa el audio en fragmentos de 320 ms manteniendo memoria de lo ya escuchado y produce un vector por cada 40 ms de audio. El decodificador es sin estado y solo observa los dos ultimos tokens escritos; el joiner combina la salida del encoder con la del decodificador y puntua cada posible siguiente token, incluido el token de "nada todavia". Un paso de busqueda selecciona los tokens y cada uno se realimenta al decodificador. La salida usa 500 piezas SentencePiece compartidas entre khmer e ingles.

No se detalla en la informacion disponible el numero de horas de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que los pesos PyTorch en `model.safetensors` se reconstruyeron a partir de los checkpoints de entrenamiento y son cercanos, pero no identicos, a los pesos ONNX. La innovacion tecnica destacable es la causalidad completa del encoder, que permite transcripcion incremental con baja latencia sin ver el final de la grabacion.

## Capacidades

- Reconocimiento de voz en streaming para khmer e ingles, con generacion de transcripcion parcial mientras se habla.
- Transcripcion de ficheros completos en formatos wav, flac, ogg y mp3, con cualquier frecuencia de muestreo (se remuestrea a 16 kHz).
- Decodificacion greedy y beam search (el autor reporta CER con ambas).
- Procesamiento de audio en vivo desde microfono, llamada telefonica o websocket mediante `create_stream()` y `feed()`.
- Ejecucion en navegador y en Node mediante la libreria JavaScript `kiri-asr-js`, con decodificacion de audio en el dispositivo y sin envio a servidor.
- Ejecucion en CPU de portatil a aproximadamente 20 veces el tiempo real (dato del autor).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido; es un modelo exclusivamente ASR.

## Casos de uso

- Subtitulado en vivo de reuniones y clases en khmer o ingles: el modelo genera texto incremental con chunks de 320 ms, adecuado para mostrar subtitulos mientras se habla sin esperar al final de la intervencion.
- Transcripcion de llamadas telefonicas o atencion al cliente: la API de streaming permite alimentar chunks PCM desde un websocket y obtener la transcripcion en tiempo real, con contexto izquierdo de 2,56 s para mantener coherencia entre fragmentos.
- Aplicaciones web de dictado sin servidor: gracias a `kiri-asr-js`, el audio se procesa en el navegador, lo que reduce costes de infraestructura y mejora la privacidad al no enviar audio a un backend.
- Indexacion y busqueda de archivos de audio: la transcripcion por lotes de ficheros wav, flac, ogg y mp3 permite generar transcripciones para motores de busqueda o sistemas de gestion documental en entornos khmer/ingles.
- Herramientas de accesibilidad para personas con discapacidad auditiva: el bajo coste computacional (23,8 M de parametros) permite ejecutar el modelo en dispositivos modestos y portatiles, generando subtitulos en tiempo real.
- Asistentes de voz en el borde (edge computing): al ejecutarse en CPU a unas 20 veces el tiempo real, puede integrarse en dispositivos sin GPU para comandos de voz o dictado en khmer e ingles.
- Preprocesamiento de audio para pipelines de NLP: transcripcion previa de contenido hablado antes de aplicar traduccion, resumen o analisis de sentimiento en un pipeline de datos.

## Benchmarks y rendimiento

Resultados de CER (character error rate) reportados por el autor sobre el split de test de FLEURS en modo streaming, con espacios y puntuacion eliminados antes de la evaluacion:

| Conjunto de test | Clips | Greedy | Beam search |
|---|---|---|---|
| FLEURS Khmer (`km_kh`) test | 771 | 11,50 % | 10,74 % |
| FLEURS English (`en_us`) test | 647 | 14,80 % | 14,69 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. Tampoco se aportan comparaciones directas con otros sistemas ASR en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo principal; el modelo esta pensado para CPU. Con 23,8 M de parametros, los pesos ocupan del orden de decenas de MB (el repositorio completo pesa 0,2 GB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo no requiere GPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero el caso de uso declarado es CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer actual, aunque no es necesario.
- Opciones de despliegue: ONNX Runtime (formato principal), libreria Python `kiri-asr` (instalable desde el repositorio de GitHub) y libreria JavaScript `kiri-asr-js` para navegador y Node. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: el autor indica ejecucion en CPU de portatil a aproximadamente 20 veces el tiempo real, y latencia de streaming con chunks de 320 ms y contexto izquierdo de 2,56 s. No se aportan cifras de throughput en GPU ni de latencia por token.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparaciones directas con otros modelos ASR. A continuacion se indican alternativas de categoria comparable de forma cualitativa, sin datos de rendimiento verificados en esta ficha:

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiri ASR Small | 23,8 M | Streaming, chunk 320 ms, contexto izq. 2,56 s | km, en | Apache 2.0 | Hugging Face, GitHub, npm |
| Whisper (variantes small/base) | 39 M - 244 M | No nativo en streaming (ventanas) | Multilingue (99 idiomas) | MIT | OpenAI, Hugging Face |
| Modelos Zipformer de Icefall | Variable (10 M - 100 M+) | Streaming nativo | Segun receta (p. ej. en, multi) | Apache 2.0 | GitHub (icefall), Hugging Face |

No se han publicado en la informacion disponible resultados comparativos de CER entre Kiri ASR Small y estos modelos.

## Limitaciones y advertencias

- Solo cubre khmer e ingles; no es un modelo multilingue general y su rendimiento en otros idiomas no esta documentado.
- Al ser un modelo de 23,8 M de parametros, su capacidad de modelado es limitada en comparacion con sistemas ASR grandes; el CER en ingles (14,69 % con beam search) es relativamente alto.
- Riesgo de errores en audio con ruido, acentos no vistos, habla solapada o vocabulario tecnico fuera del dominio de entrenamiento; no se documentan evaluaciones en condiciones adversas.
- El modo streaming impone un contexto izquierdo limitado (2,56 s), lo que puede degradar la coherencia en frases largas o dependientes de contexto lejano.
- Los pesos PyTorch en safetensors son reconstruidos y no identicos a los ONNX; pueden existir diferencias de comportamiento entre ambas distribuciones.
- La version compartida es la comunitaria; el autor remite a una version Pro de pago para uso en produccion, sin que se detallen en la model card las diferencias funcionales o de rendimiento entre ambas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones de la version Pro y de las dependencias (ONNX Runtime, SentencePiece) antes de desplegar en produccion.
- No se documentan sesgos especificos ni evaluaciones de equidad; como modelo entrenado en FLEURS y datos no detallados, puede heredar sesgos de esos corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiritts/kiri-asr-small
- Demo en vivo: https://kiriasr.blizzer.tech/
- Codigo fuente: https://github.com/mrrtmob/kiri-asr
- Version Pro (autor): https://www.kiritts.com
- Libreria JavaScript `kiri-asr-js`: referenciada en la model card, sin URL directa en la informacion disponible
- Paper o blog tecnico: no disponible en la informacion proporcionada
