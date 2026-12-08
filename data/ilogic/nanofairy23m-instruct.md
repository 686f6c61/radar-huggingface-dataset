# ilogic/NanoFairy23M-Instruct

## Resumen

NanoFairy23M-Instruct es un modelo de lenguaje de 23 millones de parametros entrenado desde cero por el desarrollador independiente ilogic. Se trata de un transformer decoder-only con el diseno clasico de GPT-2 (`GPT2LMHeadModel`), pensado para mantener conversaciones cortas interpretando un personaje definido por el usuario mediante un mensaje de sistema con frases en primera persona. No es un asistente de proposito general: el sufijo "Instruct" hace referencia a un ajuste fino sobre dialogo de personajes, no a seguir instrucciones generales.

El modelo resuelve un problema muy acotado: demostrar de forma barata y reproducible el ciclo completo de preentrenamiento y ajuste conversacional en una unica GPU T4, en aproximadamente una hora para la fase de preentrenamiento. Su interes es formativo y experimental, ya que cabe en CPU y su checkpoint en float32 ocupa unos 92 MB. La ventana de contexto es de solo 256 tokens, compartida entre persona, historial y respuesta.

La relevancia de esta ficha es acotada: sirve como referencia de lo que un modelo de este tamano puede y no puede hacer, y como ejemplo didactico de pipeline de entrenamiento. No debe confundirse con un modelo de chat general ni evaluarse con los mismos criterios que modelos de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, diseno GPT-2 (`GPT2LMHeadModel`) |
| Parametros totales | 23.033.856 (unos 12,3 M corresponden a la tabla de embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (compartidos entre persona, historial y respuesta) |
| Tipos de cuantizacion | no disponible de forma oficial; al ser un checkpoint GPT-2 estandar es convertible a GGUF para llama.cpp |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` en float32 (unos 92 MB); tag de repo `gguf` |
| Capas / cabezas / anchura | 6 / 6 / 384 (tamano de cabeza 64, anchura MLP 1.536) |
| Vocabulario | 32.000 tokens, BPE byte-level, entrenado sobre el texto de preentrenamiento |
| Codificacion posicional | posiciones absolutas aprendidas |
| Otros detalles | Pre-LayerNorm, GELU exacta, embeddings de entrada y salida compartidos (tied) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 6 capas con 6 cabezas de atencion, anchura 384 y MLP de 1.536, con Pre-LayerNorm y activacion GELU exacta. Usa embeddings de entrada y salida compartidos y posiciones absolutas aprendidas, sin atencion lineal ni decodificacion especulativa. El tokenizador es un BPE byte-level de 32.000 tokens entrenado especificamente sobre el corpus de preentrenamiento.

El entrenamiento se divide en dos fases. La primera es un preentrenamiento sobre los primeros aproximadamente 300 millones de tokens del subconjunto `sample-10BT` de FineWeb, con `<|endoftext|>` entre documentos, una sola pasada de 36.758 pasos con 32 secuencias de 256 tokens, optimizador AdamW (beta 0,9 y 0,95), weight decay 0,1 solo en matrices de pesos, clipping de gradiente 1,0, learning rate pico de 6e-4 con decaimiento coseno hasta 6e-5, 500 pasos de warmup, sin dropout y en una NVIDIA T4 con precision mixta float16 durante aproximadamente una hora. La segunda fase es un ajuste fino conversacional sobre PersonaChat en su version true-cased (`bavard/personachat_truecased`), con unas 131.000 conversaciones de ejemplo, 2 epocas, learning rate 1e-4 decayendo a 1e-5, 100 pasos de warmup y dropout 0,1. La perdida se enmascara para entrenar solo sobre la respuesta del personaje y el token de fin, de modo que el modelo aprende a responder y no a escribir el turno del usuario. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional breve en ingles, en estilo casual y en personaje.
- Interpretacion de persona mediante mensaje de sistema con 3 a 5 frases en primera persona.
- Conversaciones multi-turno cortas, limitadas por la ventana de 256 tokens.
- Capacidad de mencionar hechos sobre el usuario incluidos en la persona.
- Soporte de plantilla de chat integrada (`apply_chat_template`) y del formato `Persona: / User: / Assistant:`.
- No entrena ni declara soporte de tool calling ni function calling.
- No entrena ni declara capacidades de agente ni razonamiento multi-paso.
- No dispone de modo thinking ni de etiquetas think.
- No tiene vision ni audio.
- No esta entrenado para responder preguntas factuales, escribir codigo, resolver matematicas ni dar consejos.

## Casos de uso

- Prototipado de personajes conversacionales: definir una persona con unas pocas frases y obtener respuestas coherentes con ella en ingles, util para validar guiones o flujos antes de invertir en modelos mayores.
- Docencia y aprendizaje de pipelines de LLM: el modelo permite recorrer tokenizacion, preentrenamiento, ajuste con enmascarado de perdida y despliegue en una sola GPU T4 en tiempos de laboratorio.
- Demos locales en CPU: al ocupar unos 92 MB en float32 y ser convertible a GGUF, puede ejecutarse en portatiles sin GPU para talleres o charlas.
- Generacion de dialogos de relleno en videojuegos o prototipos narrativos: conversaciones de small talk con NPCs donde la latencia y el coste importan mas que la precision factual.
- Pruebas de integracion de plantillas de chat: validar el formato `Persona/User/Assistant` y el manejo de historial truncado en frameworks propios.
- Experimentos de investigacion sobre olvido de contexto: su ventana de 256 tokens permite estudiar como degrada la coherencia al descartar turnos antiguos, con coste computacional minimo.
- Benchmark educativo de cuantizacion: comparar calidad de salida entre float32 y variantes GGUF en un modelo pequeno y rapido de evaluar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card deja ademas la perdida de validacion final del preentrenamiento como campo pendiente (`[TODO: fill in]`), por lo que no hay cifras de calidad comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (checkpoint de unos 92 MB mas activaciones y cache KV); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; el entrenamiento documentado se hizo en una NVIDIA T4.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3050 y superiores; tambien en CPU.
- Opciones de despliegue: `transformers` (referencia oficial), llama.cpp con GGUF y `--ctx-size 256`, y servidores compatibles con endpoints (tag `endpoints_compatible`). El conversor de llama.cpp requiere un ajuste manual porque no reconoce el hash del pre-tokenizer del vocabulario, y debe usarse la configuracion GPT-2.
- Latencia y throughput: no disponibles de forma medida; por tamano y contexto, la generacion es del orden de milisegundos por token en GPU moderna y viable en CPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoFairy23M-Instruct | 23 M | 256 | Dialogo de personaje en ingles | MIT | Hugging Face |
| GPT-2 small | 124 M | 1.024 | Modelo base de lenguaje | MIT | Hugging Face |
| DistilGPT-2 | 82 M | 1.024 | Modelo base destilado | Apache 2.0 | Hugging Face |
| Modelos tipo TinyStories (no verificado) | decenas de M | variable | Generacion de cuentos infantiles | variable | no disponible |

La comparativa es orientativa: NanoFairy23M-Instruct es aproximadamente cinco veces menor que GPT-2 small y esta especializado en dialogo de personaje con una ventana muy reducida, mientras que los modelos base citados no estan ajustados para conversacion. No se dispone de datos de rendimiento comparables entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un asistente general: no responde preguntas factuales, no da consejos medicos, legales ni financieros, no escribe codigo y no razona.
- Ventana de contexto de solo 256 tokens: tras pocos turnos se descartan los mensajes mas antiguos y el modelo olvida el historial.
- Solo ingles; no hay soporte multilingue declarado.
- Riesgo alto de alucinacion y de respuestas incoherentes, especialmente con temperaturas altas o personas fuera del estilo de entrenamiento.
- Sesgos heredados de FineWeb y PersonaChat, sin filtrado ni mitigacion documentada.
- No apto para usos criticos para la seguridad ni para produccion donde un error cause dano.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El tokenizador personalizado requiere un workaround en el conversor de llama.cpp, lo que puede complicar despliegues automatizados.
- La perdida de validacion del preentrenamiento no esta publicada, lo que impide verificar la calidad base del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ilogic/NanoFairy23M-Instruct
- Dataset de preentrenamiento FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset de ajuste PersonaChat true-cased: https://huggingface.co/datasets/bavard/personachat_truecased
- Paper de PersonaChat (Zhang et al., 2018): https://arxiv.org/abs/1801.07243
- Referencia arXiv 2406.17557 citada en los tags del repo: https://arxiv.org/abs/2406.17557
