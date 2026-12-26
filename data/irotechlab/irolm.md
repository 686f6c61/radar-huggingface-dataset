# irotechlab/IROLM

## Resumen

IROLM es un modelo de lenguaje de 13,9 millones de parametros entrenado desde cero por IROTechLab para conversacion cotidiana en hinglish (hindi romanizado mas ingles), hindi en escritura devanagari e ingles. Se distribuye unicamente como GGUF cuantizado en Q4_K_M (unos 12 MB) y esta pensado para ejecutarse en llama.cpp, tanto en modo interactivo como en servidor.

El modelo emplea una arquitectura transformer de estilo GPT con 6 capas, d_model de 384, 6 cabezas de atencion y un vocabulario de 8192 tokens BPE entrenado sobre el propio corpus de dialogos. Su ventana de contexto es de solo 256 tokens (aproximadamente 150 palabras), por lo que esta orientado a intercambios breves de small talk y no a tareas de conocimiento.

Su relevancia radica en su naturaleza didactica y experimental: es un ejemplo reproducible de entrenamiento from-scratch en seis fases (13.450 pasos en total) con un modelo base muy pequeno, util para estudiar pipelines de preentrenamiento, tokenizacion adaptada al hinglish y despliegue en llama.cpp con un coste de hardware minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-style, 6 capas, d_model 384, 6 cabezas |
| Parametros totales | 13.891.584 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 256 tokens (~150 palabras) |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Hinglish (hindi romanizado + ingles), hindi (devanagari), ingles |
| Licencia | MIT |
| Formato de pesos | GGUF (~12 MB); tokenizer en JSON |

## Arquitectura y entrenamiento

IROLM es un transformer autoregresivo de estilo GPT con 6 capas, dimension de modelo de 384 y 6 cabezas de atencion. El tokenizador es un BPE propio de 8192 tokens entrenado sobre el corpus de dialogos, lo que reduce el numero de tokens necesario para representar hinglish y hindi romanizado frente a tokenizadores orientados solo a ingles.

El entrenamiento se realizo desde cero en seis fases que suman 13.450 pasos: 6.000 pasos sobre el corpus base de dialogos, 4.000 de entrenamiento continuado, 2.000 con learning rate bajo, 600 de ajuste centrado en saludos, 250 de correccion de errores y 600 de fragmentos y jerga. El checkpoint final es `irolm-scratch2f-step600`. El corpus procede de conjuntos permisivos y atribuidos: `Abhishekcr448/Hinglish-Everyday-Conversations-1M` (MIT), `DSMJ910/hinglish-instruct-10k` (Apache-2.0), `3nesdeniz/english-daily-dialogues-10k` (CC-BY-4.0), pares filtrados de estilo Alpaca en hindi y dialogos semilla escritos a mano para la identidad del modelo ("IROLM, creado por IROTechLab"). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional breve en hinglish, hindi y ingles.
- Small talk: saludos, presentaciones, preguntas basicas de identidad.
- Modo completado y modo chat mediante plantilla Jinja integrada en el GGUF (`User: ... / Assistant:`).
- Despliegue en llama.cpp en modos CLI, completion y servidor.
- Capacidad de mantener intercambios multi-turno muy cortos, limitados por la ventana de 256 tokens.
- No es un modelo instruct: sigue el formato de transcripcion y puede continuar generando tras la respuesta del asistente.
- Sin capacidades documentadas de tool calling ni function calling.
- Sin capacidades documentadas de agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada a los tres idiomas objetivo, siendo el hindi devanagari la lengua mas debil.

## Casos de uso

- Prototipado de chatbots de small talk en hinglish: el modelo responde con el formato `User: / Assistant:` y permite validar rapidamente un pipeline de chat sobre llama.cpp con apenas 12 MB de disco y sin GPU.
- Estudio academico de entrenamiento from-scratch: su configuracion (13,9 M de parametros, 6 capas, vocabulario BPE de 8192) permite reproducir el entrenamiento en hardware de consumo y analizar el efecto de cada fase de fine-tuning.
- Demostracion de tokenizacion adaptada al hinglish: comparar la eficiencia del BPE propio frente a tokenizadores internacionales en texto romano hindi.
- Educacion y talleres sobre despliegue de LLM locales: el GGUF Q4_K_M corre en CPU con llama.cpp, ideal para ensenar cuantizacion, plantillas de chat y servidores de inferencia.
- Evaluacion de riesgos de modelos base: util para ilustrar derivas tematicas, repeticiones y continuaciones no deseadas en modelos no instruct.
- Generacion de respuestas simples en aplicaciones de bajos recursos: saludos y respuestas de identidad en entornos embebidos, Raspberry Pi o contenedores sin acelerador.
- Pruebas de integracion de API de servidor llama.cpp con endpoints `/completion` usando prompts cortos de conversacion cotidiana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El archivo `eval.txt` del repositorio contiene 10 generaciones de muestra cualitativas sin metricas, y el autor advierte explicitamente de que no debe interpretarse como benchmark.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en cuantizacion Q4_K_M; el modelo puede ejecutarse completamente en CPU y en memoria RAM.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090); tambien funciona en Raspberry Pi y contenedores de bajos recursos.
- Cabe en cualquier GPU consumer actual y en practicamente cualquier CPU x86/ARM con 256 MB de RAM libre.
- Opciones de despliegue: llama.cpp (LLaMA CLI, llama-completion, servidor llama-server), y cualquier runtime compatible con GGUF. No es compatible con el pipeline de transformers al distribuirse solo en GGUF.
- Latencia y throughput estimados: no disponibles; el autor recomienda `-n 64 --temp 0.7 -t 4` para generacion tipica.
- Configuracion recomendada de muestreo: temperatura 0,6-0,8, top_k ~40 y respuestas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| IROLM (IROTechLab) | 13,9 M | 256 tokens | MIT | GGUF en Hugging Face | Base LM en hinglish/hindi/ingles |
| GPT-2 small | 124 M | 1024 tokens | MIT | Transformers | Base en ingles, no entrenado en hinglish |
| TinyLlama 1.1B | 1.100 M | 2048 tokens | Apache-2.0 | Transformers, GGUF | Mucho mayor, mejor conocimiento general |
| No disponible | - | - | - | - | No se han identificado alternativas especificas para hinglish a esta escala |

## Limitaciones y advertencias

- Sin conocimiento factual: es un modelo de small talk; no responde preguntas fuera de conversacion cotidiana.
- Hindi (devanagari) es el idioma mas debil; las respuestas suelen estar incompletas o fuera del tema.
- Las respuestas de identidad en hindi son poco fiables: por ejemplo, "Aapka naam kya hai?" puede devolver quien lo creo en lugar de su nombre.
- Repeticion literal en saludos frecuentes como "hello".
- Deriva tematica en generaciones largas.
- Contexto de solo 256 tokens: los prompts largos se truncan.
- Comportamiento de modelo base: puede continuar generando e inventar un turno `User:` siguiente; conviene cortar en la primera linea que empiece por `User:`.
- `eval.txt` no es una evaluacion cuantitativa.
- Licencia MIT: uso comercial y redistribucion permitidos con atribucion y conservacion de la licencia; no se imponen restricciones especificas adicionales documentadas.
- No apto para produccion con requisitos de exactitud, cobertura de conocimiento o multi-turno largo.

## Enlaces

- Hugging Face: https://huggingface.co/irotechlab/IROLM
- GitHub: https://github.com/IROTECHLAB
- Telegram: https://t.me/irotechdev
