# Henil1/hinglish-voice-typing-GGUF

## Resumen

Hinglish voice typing es un paquete de dos modelos pequenos derivados de Qwen3 (0,6B y 1,7B) afinados para convertir el habla de un teclado de voz en la India en el texto exacto que deberia escribirse. Desarrollado por el usuario Henil1, el modelo resuelve el problema del dictado code-mixed: una persona puede hablar en hindi, en ingles o mezclando ambos (hinglish), y el sistema genera el mensaje final listo para enviar, ya sea en ingles, en hinglish romanizado o reescrito a partir de una seleccion previa.

La relevancia actual reside en su enfoque on-device: se distribuye en formato GGUF con cuantizacion Q4_K_M, con tamanos de 397 MB (0,6B) y 1,1 GB (1,7B), lo que permite ejecutarlo en dispositivos con recursos limitados. Incluye un protocolo de prompting especifico para voz (`<speech>`, ``, `<received>`) y fue evaluado con 100 frases no vistas leidas por voces sinteticas y transcritas con Sravaani 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), afinado supervisado |
| Parametros totales | 596.049.920 (variante 0,6B); no disponible para la variante 1,7B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Hindi (hi) e ingles (en), con salida en hinglish romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Ambos modelos parten de checkpoints Qwen3 (Qwen3-0.6B y Qwen3-1.7B), que son transformers decoder-only densos, y se han afinado de forma supervisada sobre un conjunto de 57.551 ejemplos cortos, mayoritariamente sinteticos generados con Gemma 4 26B y GPT-OSS 20B. El dataset incorpora ademas AI4Bharat BPCC (CC BY 4.0), handy-dictation-editing (CC BY 4.0), Hinglish-TOP de Google Research (Apache 2.0) y Hinglish-Everyday-Conversations-1M (MIT).

El entrenamiento no menciona RLHF ni DPO. La innovacion principal es el diseno de tareas: el modelo aprende a transformar transcripciones habladas en texto final, usando etiquetas XML-like en el prompt para indicar si la entrada es habla directa, texto seleccionado para reescribir o un mensaje recibido al que responder. Los autores recomiendan usar el formato chat de Qwen3 con el modo de razonamiento desactivado ("thinking off") y temperatura 0.

## Capacidades

- Dictado de voz a texto final: convierte transcripciones en hindi, ingles o hinglish en el mensaje que debe escribirse.
- Traduccion de comandos hablados: una frase como "escribele a RR que necesito un certificado de experiencia" se convierte en un mensaje en ingles.
- Dictado hinglish romanizado: transcribe habla hindi directamente a texto latinizado (por ejemplo, "la leche hirvio, apaga el gas").
- Reescritura de texto seleccionado: mediante la etiqueta ``, reescribe pasajes existentes.
- Respuesta a mensajes recibidos: mediante la etiqueta `<received>`, genera respuestas contextualizadas.
- Soporte multilingue limitado a hindi e ingles.
- No dispone de tool calling, vision, audio nativo ni razonamiento declarado en la informacion disponible.

## Casos de uso

- Teclado de voz movil en la India: el modelo convierte dictados hablados en mensajes listos para enviar en un smartphone, gracias a los 397 MB de la variant Q4_K_M que cabe en memoria de telefono.
- Mensajeria instantanea con respuesta agil: usando `<received>`, el usuario puede dictar la respuesta a un mensaje recibido y obtener un borrador pulido en ingles o hinglish.
- Redaccion de correos en contexto laboral: frases habladas como solicitar un certificado de experiencia se transforman en correos formales en ingles.
- Edicion de texto dictada: con ``, el modelo reescribe fragmentos seleccionados con instrucciones verbales, util para corregir y reformular mensajes.
- Asistentes sobre dispositivos de bajo consumo: los tamanos y la cuantizacion permiten ejecutar el modelo con llama.cpp en Raspberry Pi, navegadores o telefonos.
- Entornos con conectividad limitada: al ser on-device, el dictado funciona sin conexion en zonas rurales de la India.
- Prototipado de interfaces de voz para desarrolladores que ya usan Qwen3, dado que heredan el formato de chat.

## Benchmarks y rendimiento

Los datos publicados por el autor se basan en 100 frases no vistas en entrenamiento, leidas por 3 voces sinteticas y transcritas con Sravaani 1.0. La metrica cuenta aciertos manuales basados en preservar el significado.

| Tarea | Qwen3-0.6B | Qwen3-1.7B |
|---|---|---|
| Comando hindi a mensaje en ingles (240 intentos) | 162/240 | 175/240 |
| Dictado hindi a hinglish (60 intentos) | 46/60 | 50/60 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 500-700 MB para el modelo 0,6B en Q4_K_M; alrededor de 1,5-2 GB para el 1,7B en Q4_K_M, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 2 GB o mas de memoria; no requiere aceleradores de gama alta.
- Cabe en GPU consumer: si, en GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en Apple Silicon (M1 y posteriores) y en CPU.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF nativo); tambien es compatible con endpoints que acepten pesos GGUF. vLLM y TGI no soportan GGUF de forma directa en todas sus versiones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| Hinglish voice typing 0,6B / 1,7B | 0,6B (596M) / 1,7B | no disponible | Apache 2.0 | GGUF en HF, descargas bajas | Dictado code-mixed hindi/ingles |
| Qwen3-0.6B (base) | 0,6B | no disponible | Apache 2.0 | Amplia | Generacion general multilingue |
| Qwen3-1.7B (base) | 1,7B | no disponible | Apache 2.0 | Amplia | Generacion general multilingue |
| Whisper (por OpenAI) | Variable (39M-1,5B) | 30 s de audio | Libre | Amplia | ASR, no dictado a texto final |

La diferencia clave frente a Whisper es que este modelo no realiza el reconocimiento de voz: assume una transcripcion de entrada y la transforma en texto final. Frente a Qwen3 base, la ventaja es el formato de prompt para dictado y la evaluacion especifica en hinglish.

## Limitaciones y advertencias

- Alrededor de uno de cada cuatro comandos puede salir incorrecto; los propios autores recomiendan revisar cada mensaje antes de enviarlo.
- La variante de 0,6B es debil reescribiendo texto seleccionado y puede alterar detalles como horas o fechas.
- La evaluacion se ha realizado unicamente con voces sinteticas, no con hablantes reales; el rendimiento con acentos o ruido real no esta verificado.
- El modelo asume una transcripcion de voz previa (por ejemplo, Sravaani 1.0) y no incluye ASR integrado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en traduccion o reescritura cuando la entrada es ambigua.
- Uso comercial permitido por la licencia Apache 2.0, pero la calidad actual puede ser insuficiente para produccion sin validacion humana.
- El historial de descargas (0) sugiere un modelo recien publicado y sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Henil1/hinglish-voice-typing-GGUF
- Qwen3-0.6B (base): https://huggingface.co/Qwen/Qwen3-0.6B
- Qwen3-1.7B (base): https://huggingface.co/Qwen/Qwen3-1.7B
- Sravaani 1.0 (transcriptor usado en la evaluacion): https://huggingface.co/Henil1/Sravaani-1.0-GGUF
- AI4Bharat BPCC: https://huggingface.co/datasets/ai4bharat/BPCC
- handy-dictation-editing: https://huggingface.co/datasets/MagicNoThief/handy-dictation-editing
- Hinglish-TOP (Google Research): https://github.com/google-research-datasets/Hinglish-TOP-Dataset
- Hinglish-Everyday-Conversations-1M: https://huggingface.co/datasets/Abhishekcr448/Hinglish-Everyday-Conversations-1M
