# Convergent-ch/Quasar-Hybor3.8

## Resumen
Quasar-Hybor3.8 (abreviado Hybor 3.8) es el primer modelo de mezcla de expertos (MoE) del laboratorio independiente suizo Convergent. Se creo mediante "upcycling" del modelo denso Zynthos-1: cada MLP de la red original se dividio en un experto compartido siempre activo y ocho expertos enrutados, manteniendo el mismo tamano total que el modelo de partida pero activando menos pesos por token.

El modelo tiene 246.131.712 parametros totales, de los que unos 173M estan activos por token, con arquitectura Qwen2-MoE de 18 capas, hidden size 1024 y 16 cabezas de atencion con 8 cabezas KV. Su ventana de contexto es de solo 2.048 tokens y trabaja exclusivamente en ingles, con un vocabulario de 32.768 tokens heredado del tokenizer de Zynthos-1.

Es relevante como experimento abierto: el propio autor lo publica con la advertencia explicita de que no supera claramente a su modelo denso equivalente (Quasar 3.2-246M) en su bateria de chat, sino que queda aproximadamente a la par. Su interes practico reside en que documenta con detalle el proceso de upcycling a MoE y en que permite ejecucion local en CPU gracias a su tamano reducido y a las cuantizaciones publicadas (GGUF Q8_0 de 329 MB).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2-MoE (transformer MoE, 18 capas, hidden size 1024, 16 cabezas de atencion y 8 KV) |
| Parametros totales | 246.131.712 |
| Parametros activos | Aproximadamente 173M por token |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible la lista completa; se publica GGUF Q8_0 (329 MB) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF |

## Arquitectura y entrenamiento
La arquitectura es Qwen2-MoE con un experto compartido siempre activo (1.056 neuronas) y 8 expertos enrutados de 220 neuronas cada uno, con enrutamiento top-2. Los pesos de enrutamiento top-k no se normalizan (`norm_topk_prob: false`), por lo que el modelo produce resultados equivalentes en Transformers y en llama.cpp / Ollama. El vocabulario es de 32.768 tokens, reutilizando el tokenizer de Zynthos-1.

El entrenamiento se realizo en cuatro fases: primero, un upcycling por division de cada MLP de Zynthos-1 (2.816 neuronas) en un experto compartido formado por las 1.056 neuronas mas activas y 8 expertos enrutados de 220 neuronas agrupados por coactivacion, ajustando el router a las activaciones de cada grupo. Segundo, pretraining continuado con 0,75B tokens de texto web educativo, matematicas, libros de texto, soluciones matematicas y codigo probado (la loss de validacion bajo de 3,75 a 3,03 en web, de 2,83 a 1,45 en matematicas y de 3,51 a 2,25 en libros de texto). Tercero, un chat fine-tune de 67M tokens de la mezcla de chat de Quasar 3.2 (conversaciones, instrucciones, matematicas paso a paso, codigo y ejemplos de tool-call), con loss solo en las respuestas del modelo (la loss de validacion bajo de 2,02 a 1,47). Cuarto, un ajuste de identidad de 65 pasos (unos 4M tokens) con una pequena proporcion de replay del resto de chats. No se menciona uso de RLHF ni DPO.

## Capacidades
- Generacion de texto conversacional en ingles con formato de chat `<|user|>\n...<|end|>\n<|assistant|>\n` (plantilla incluida).
- Razonamiento matematico paso a paso, con un rendimiento relativamente mejor que el modelo denso equivalente en aritmetica (13/24 frente a 11/24).
- Edicion y reescritura de texto, donde obtiene resultados claramente superiores al modelo denso (13/15 frente a 10/15).
- Generacion de codigo, con datos de codigo probado en la mezcla de entrenamiento y ejemplos de tool-call en el chat fine-tune.
- Soporte de ejemplos de tool-call en los datos de ajuste; no se documentan capacidades de agentes o razonamiento multi-paso verificadas.
- Capacidades multilingues: no disponibles; el modelo esta entrenado y evaluado solo en ingles.
- Modo de thinking: no disponible.

## Casos de uso
- Experimentacion e investigacion sobre upcycling denso a MoE: el modelo documenta de forma detallada las cuatro fases de entrenamiento, por lo que es un caso de estudio replicable para investigadores que quieran convertir un transformer denso en un MoE con un presupuesto de computo reducido.
- Inferencia local en CPU: con las cuantizaciones GGUF y un modelo de 246M parametros, puede ejecutarse en equipos sin GPU para tareas de generacion de texto breve en ingles, como resumenes o reescritura de parrafos cortos.
- Reescritura y edicion de textos breves: es su punto mas fuerte segun la evaluacion del autor (13/15 en edicion y reescritura), por lo que puede emplearse como asistente para corregir, reformular o condensar parrafos de menos de 2.048 tokens.
- Generacion asistida de codigo en local con tool-call: al incluir ejemplos de tool-call en el chat fine-tune y ejecutarse via Ollama o llama.cpp, sirve para prototipos de integracion de codigo en entornos air-gapped donde la privacidad de los datos es critica.
- Entrenamiento de modelos de chat a bajo coste: la ventana de contexto corta y el tamano reducido permiten usar el modelo como base para fine-tuning rapido en estaciones de trabajo con una sola GPU.
- Prototipado de asistentes conversacionales de un solo turno: el formato de chat incluido y el ajuste con conversaciones e instrucciones permiten montar demos de chatbot en ingles con Ollama en minutos.

## Benchmarks y rendimiento
Evaluacion del autor sobre su bateria fija de chat: 60 prompts con 111 comprobaciones automaticas, tres semillas, temperatura 0.3, top_p 0.9 y penalizacion de repeticion 1.15. Ambos modelos evaluados con el mismo script.

| Test | Quasar 3.2-246M (denso) | Quasar-Hybor3.8 |
|---|---|---|
| Chat test, todas las comprobaciones | 54 / 111 | 53 / 111 |
| Chat test, sin comprobaciones de identidad | 48 / 105 | 50 / 105 |
| Conocimiento | 22 / 36 | 20 / 36 |
| Matematicas | 11 / 24 | 13 / 24 |
| Seguimiento de instrucciones | 5 / 30 | 4 / 30 |
| Edicion y reescritura | 10 / 15 | 13 / 15 |
| Identidad (comprobacion por palabra clave) | 6 / 6 | 3 / 6 |
| Bucles infinitos (de 180 respuestas) | 16 | 9 |
| Longitud media de respuesta | 137 palabras | 140 palabras |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El propio autor resume que el modelo queda aproximadamente a la par del denso Quasar 3.2-246M: una comprobacion menos en total, dos mas sin las comprobaciones de identidad, y con muchos menos bucles repetitivos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra oficial; el unico dato concreto es el GGUF Q8_0 de 329 MB, que indica un modelo muy ligero en disco. El modelo puede cargarse en bfloat16 con Transformers, aunque el autor no publica el consumo de memoria exacto.
- GPU recomendadas: no se especifican. Por tamano (246M parametros), cabe en cualquier GPU consumer con unos pocos GB de VRAM; no requiere A100 ni H100.
- Cabida en GPU consumer: si; por tamano cabria en cualquier GPU de escritorio con 4 GB o mas. El autor enfatiza el uso en CPU.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`, torch_dtype bfloat16), llama.cpp, Ollama (mediante Modelfile que carga el GGUF Q8_0 y fija temperatura 0.3, top_p 0.9 y repeat_penalty 1.15). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros totales | Activos por token | Contexto | Licencia | Disponibilidad | Rendimiento en chat test del autor |
|---|---|---|---|---|---|---|
| Quasar-Hybor3.8 | 246.131.712 | Aprox. 173M | 2.048 | Apache 2.0 | Hugging Face, GGUF, Ollama | 53/111 |
| Quasar 3.2-246M (denso, mismo autor) | 246M (segun el nombre) | No disponible | No disponible | No disponible en la informacion | No disponible | 54/111 |

No se han identificado modelos comparables externos en la informacion disponible; el unico punto de comparacion documentado es el modelo denso del mismo autor.

## Limitaciones y advertencias
- El propio autor admiten que no es claramente superior a Quasar 3.2-246M y que conoce menos hechos generales: el upcycling incremento la loss de validacion de 3,41 a 4,12 y los 0,75B tokens de entrenamiento adicional no bastaron para recuperar esa perdida.
- Ventana de contexto muy corta (2.048 tokens) y modelo entrenado unicamente en ingles.
- Riesgo de alucinacion alto en un modelo de 246M parametros: inventa hechos, nombres y numeros, y comete errores aritmeticos. El autor recomienda verificar cualquier dato importante.
- Tiende a repetirse en respuestas largas: se registraron 9 bucles infinitos en 180 respuestas, aunque menos que los 16 del modelo denso.
- No tiene ajuste de seguridad mas alla de los datos de chat.
- Licencia Apache 2.0: no impone restricciones relevantes para uso comercial, pero el modelo es experimental y no esta validado para produccion.
- En la comprobacion de identidad falla por palabra clave: contesta "I am Hybor 3.8, a language model made by Convergent", lo que es correcto pero no incluye la palabra "Quasar" que busca el test.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Hybor3.8
- Modelo base Zynthos-1: https://huggingface.co/Convergent-ch/Zynthos-1
- Pagina del modelo: https://convergent-web.vercel.app/models/hybor-3-8
- Guia de ejecucion local: https://convergent-web.vercel.app/run-locally
- Listado de modelos: https://convergent-web.vercel.app/models
- Acerca de Convergent: https://convergent-web.vercel.app/about
- Datasets citados en la model card: HuggingFaceFW/fineweb-edu, HuggingFaceTB/finemath, HuggingFaceTB/smollm-corpus, nvidia/OpenMathInstruct-2, nvidia/OpenCodeInstruct
