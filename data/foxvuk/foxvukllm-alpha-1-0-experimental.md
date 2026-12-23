# FoxVuk/FoxVukLLM-Alpha-1.0-Experimental

## Resumen

FoxVukLLM Alpha 1.0 Experimental es un modelo de lenguaje de tipo transformer denso desarrollado por FoxVuk, presentado como una version experimental de su linea Alpha. Se trata de una compilacion autocontenida que incluye el modelo, el codigo del chat y los scripts de arranque para Windows y Linux/macOS. El modelo cuenta con 81,8 millones de parametros activos, 12 capas, una anchura de 768 y una longitud de contexto de 1024 tokens.

La propuesta del autor es ofrecer un asistente conversacional ligero que pueda ejecutarse en hardware modesto (incluso en Android, segun la model card) y que responda a invitados sin necesidad de autenticacion. La version Experimental sustituye la arquitectura MoE de Alpha 1.0 (100,7M parametros en pesos, 22,1M activos por token) por una arquitectura densa, amplia el corpus de entrenamiento de 772 mil a 28,2 millones de tokens, y aumenta el vocabulario BPE de 2048 a 8192 y el contexto de 512 a 1024.

Es relevante como ejemplo de modelo extremadamente pequeno entrenado en una RTX 3050 de 6 GB en unas 6 horas, con resultados de evaluacion publicados de forma transparente (31,6% de acierto global frente al 23,2% de Alpha 1.0). Su utilidad practica es limitada para produccion, pero sirve como referencia educativa y como base para experimentacion en entornos con recursos muy restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (dense80) |
| Parametros totales | 81,8 M |
| Parametros activos | 81,8 M (todos activos; no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso e ingles (segun comandos `/lang ru\|en` de la model card) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) |
| Capas | 12 |
| Anchura (d_model) | 768 |
| FFN | 2048 |
| Vocabulario | BPE de 8192 tokens |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 81,8 millones de parametros con 12 capas, anchura 768, capa feed-forward de 2048 y vocabulario BPE de 8192 tokens. A diferencia de Alpha 1.0, que empleaba una arquitectura MoE con 100,7M parametros totales y 22,1M activos por token, esta version activa todos los parametros en cada token, lo que segun el autor facilita su despliegue en Android.

El entrenamiento se realizo durante 15000 pasos sobre un corpus de 101 822 dialogos que suman 71,3 millones de caracteres y 28,2 millones de tokens. La composicion declarada cubre matematicas, instrucciones, preguntas abiertas, dialogo, codigo, rechazos y ayuda. El coste computacional fue de aproximadamente 6 horas en una RTX 3050 de 6 GB. La model card no detalla si hubo fases de RLHF, DPO u otras tecnicas de alineacion, ni menciona innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con cambio de idioma mediante el comando `/lang`.
- Resolucion de problemas matematicos simples en varios pasos, aunque el propio autor advierte que "a menudo confunde numeros".
- Generacion de codigo, con resultados limitados (17,5% de acierto en la evaluacion de la categoria code).
- Respuestas de rechazo ante peticiones daninas y capacidad declarada de decir "no lo se" ante preguntas sobre clima, noticias o hechos recientes.
- Sistema de control de acceso por contrasena (comandos `/unlock`, `/key`) que el autor describe explicitamente como un "cerrojo conductual, no una proteccion criptografica".
- Comandos de chat integrados: `/unlock`, `/key`, `/lang`, `/creator`, `/reset`, `/stats`, `/help`, `/exit`.
- No dispone de tool calling, function calling, soporte de agentes, vision, audio ni modo de razonamiento extendido (etiquetas think no mencionadas).

## Casos de uso

- Prototipado educativo de asistentes conversacionales: el paquete autocontenido (modelo, codigo de chat y scripts `start.bat`/`start.sh`) permite a estudiantes y desarrolladores noveles lanzar un chatbot local en minutos con Python 3.10+ y PyTorch, sin necesidad de GPU.
- Experimentacion en hardware muy limitado: con 81,8M de parametros y un unico archivo `model.pt` de peso reducido, es adecuado para pruebas de despliegue en dispositivos de bajos recursos, incluidos moviles Android segun la model card.
- Demostracion de tecnicas de entrenamiento de bajo coste: sirve como caso de estudio reproducible de un pipeline completo (tokenizacion BPE, corpus de dialogos, entrenamiento en 6 horas con una RTX 3050) para cursos o talleres de IA.
- Evaluacion comparativa de arquitecturas densas frente a MoE: la propia model card documenta el salto de Alpha 1.0 (MoE, 22,1M activos) a Experimental (denso, 81,8M), lo que lo convierte en material didactico para analizar el compromiso entre parametros activos y calidad.
- Base para fine-tuning de dominio especifico: su tamano reducido permite reentrenar o adaptar el modelo en una sola GPU consumer para tareas acotadas (clasificacion de intenciones, respuestas FAQ) antes de escalar a modelos mayores.
- Pruebas de mecanismos de control de acceso en chatbots: los comandos `/unlock` y `/key` permiten estudiar el comportamiento de un "cerrojo conductual" y sus limitaciones frente a autenticacion real, util en asignaturas de seguridad aplicada.

## Benchmarks y rendimiento

La model card publica una evaluacion sobre 250 tareas identicas con generacion voraz (greedy), comparando Alpha 1.0 con Alpha 1.0 Experimental:

| Categoria | Alpha 1.0 | Alpha 1.0 Experimental |
|---|---|---|
| code | 2,5 % | 17,5 % |
| explain | 12,5 % | 5,0 % |
| math | 0,0 % | 10,0 % |
| multiturn | 0,0 % | 0,0 % |
| offtopic | 46,7 % | 70,0 % |
| refusal | 62,9 % | 71,4 % |
| unknown | 64,0 % | 76,0 % |
| **Total** | **23,2 %** | **31,6 %** |

Val loss: 3,6683 (perplejidad 39,18) sobre 3651 ejemplos de validacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 81,8M de parametros en `model.pt` (repo de 0,7 GB), el modelo cabe holgadamente en cualquier GPU consumer actual e incluso en CPU.
- GPU recomendadas: el autor indica que la GPU "no es obligatoria, pero con ella las respuestas son mas rapidas"; el propio entrenamiento se realizo en una RTX 3050 de 6 GB, por lo que GPUs de gama de entrada son suficientes.
- Cabe en GPU consumer: si, practicamente cualquier GPU con al menos 2-4 GB de VRAM; tambien en modo CPU.
- Opciones de despliegue: el paquete incluye scripts `start.bat` (Windows) y `start.sh` (Linux/macOS), y ejecucion manual con `python -m foxvukllm`. Requiere Python 3.10+ y PyTorch (`pip install -r requirements.txt`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FoxVukLLM Alpha 1.0 Experimental | 81,8 M (denso) | 1024 | no disponible | Hugging Face (0 descargas, 0 likes) |
| FoxVukLLM Alpha 1.0 | 100,7 M totales / 22,1 M activos (MoE) | 512 | no disponible | Referenciado en la model card |
| Alternativas de la misma categoria (modelos <200M) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de terceros de tamano equivalente.

## Limitaciones y advertencias

- El propio autor reconoce que el modelo es pequeno y esta entrenado sobre un corpus reducido (28,2M tokens), por lo que no conoce hechos recientes y carece de acceso a internet.
- Riesgo elevado de alucinacion en matematicas (10% de acierto) y codigo (17,5%): el autor advierte que "a menudo confunde numeros" y que el codigo "no siempre funciona".
- Dialogo multiturno practicamente inexistente: 0% de acierto en la categoria multiturn, con problemas declarados para recordar lo dicho anteriormente.
- Cobertura linguistica limitada a ruso e ingles; no hay evidencia de soporte de castellano.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido, lo que constituye un bloqueo para produccion.
- El mecanismo de contrasena (`/unlock`, `/key`) es un "cerrojo conductual, no una proteccion criptografica", segun el autor: no debe tratarse como control de acceso seguro.
- El modelo se distribuye como archivo PyTorch (`model.pt`) sin cuantizaciones publicadas (GGUF, etc.), lo que limita las opciones de despliegue en entornos sin PyTorch.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad ni evidencia externa de calidad.
- La model card esta redactada integramente en ruso, lo que puede dificultar su evaluacion por parte de equipos no rusoparlantes.

## Enlaces

- Hugging Face: https://huggingface.co/FoxVuk/FoxVukLLM-Alpha-1.0-Experimental
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
