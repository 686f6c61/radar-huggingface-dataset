# Jommarn/Qwen3.5-0.8B-NestedMemory-v5

## Resumen

Qwen3.5-0.8B-NestedMemory-v5 es un modelo experimental derivado de Qwen/Qwen3.5-0.8B (0,8 mil millones de parametros, congelado) al que se le han inyectado dos capas de memoria persistente llamadas NestedMemoryLayers, situadas despues de las capas 10 y 18 del decoder. Lo desarrolla el usuario Jommarn y esta publicado en Hugging Face bajo licencia Apache 2.0. La propuesta es un mecanismo de memoria a largo plazo sin RAG: el modelo escribe hechos en sus propios pesos durante la conversacion y los recupera en sesiones posteriores mediante compuertas neuronales aprendidas.

El modelo resuelve un problema concreto: mantener informacion personal entre sesiones de chat sin depender de una base vectorial externa. La version v5 corrige el principal defecto de la v4, en la que la memoria interferia con la conversacion normal (fugas de valores recordados en respuestas no relacionadas); segun la model card, la tasa de fuga baja del 17 % al 0,6 % y la precision en conocimiento general con memoria cargada sube del 71 % al 97 %.

Es relevante ahora porque explora una linea de investigacion activa (memoria en test-time inspirada en Titans/Atlas y nested learning) aplicada a un modelo pequeno de 0,8B, con evaluaciones publicadas de recuperacion, fuga y simulacion de vida completa. El alcance es limitado: solo ingles y tailandes, y el propio autor reconoce que la simulacion de vida a 90 dias sigue lejos de resolverse (9,4 % de acierto global).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B congelado) + dos NestedMemoryLayers inyectadas tras las capas 10 y 18 del decoder |
| Parametros totales | 0,8B en el modelo base; parametros adicionales de las dos capas de memoria no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en bfloat16 como state dict completo) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | State dict PyTorch (`unified_nested_L18_v5_l10_blank.pt`, 3,1 GB en el repo); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B con pesos congelados y anade dos capas de memoria anidada (NestedMemoryLayers) tras las capas 10 y 18 del decoder. Cada capa escribe hechos en sus propios pesos durante la interaccion y los lee posteriormente; el control de escritura, consolidacion, olvido y reinicio se gestiona mediante compuertas neuronales aprendidas, sin componentes de recuperacion externos (no hay RAG). Las operaciones de control (write, consolidate, forget, reset) se aplican a ambas capas de forma conjunta.

El entrenamiento de la v5 parte de la v4_atlas (memoria en la capa 18) como inicializacion en caliente y anade la capa 10 desde cero. El 40 % de los episodios de entrenamiento incluyen preguntas generales o de charla informal con la memoria personal cargada, y la respuesta debe coincidir con la respuesta completa del Qwen original (entropia cruzada mas KL sobre la respuesta completa, compuertas de lectura cerradas y penalizacion de "unlikelihood" si un valor recordado inicia la respuesta). La seleccion de checkpoint incluye una prueba de "charla y vuelve" que mide recuperacion, precision general frente al base y fuga. El mejor checkpoint es el paso 2000 de una ejecucion de 5000 pasos, detenida en torno al paso 2300 al agotarse el limite de gasto en la nube. Los datasets citados son Jommarn/Thai-LifeSim-PersonalMemory, iapp/iapp_wiki_qa_squad, Muennighoff/babi y nayohan/multi_session_chat.

## Capacidades

- Generacion de texto en tailandes e ingles con el modelo base Qwen3.5-0.8B congelado.
- Memoria a largo plazo en test-time: escritura de hechos personales en los pesos de dos capas dedicadas y recuperacion en turnos y sesiones posteriores.
- Control explicito de memoria mediante operaciones de write, consolidate, forget y reset aplicadas a ambas capas.
- Recuperacion de hechos tras conversaciones intermedias sobre otros temas (protocolo "charla y vuelve": 71 % a mitad de conversacion, 70 % al final, frente a 0 % con la memoria borrada).
- Preservacion de la conversacion normal: 97 % de acierto en conocimiento general con memoria cargada (92 % del Qwen original) y 0,6 % de fuga de valores recordados en respuestas no relacionadas.
- Generalizacion fuera de distribucion a patrones de frase no vistos en entrenamiento: 58,0 % global en 600 items (frente a 48,2 % de la v4), con 0 % cuando la memoria esta borrada.
- Capacidad de "nunca contado": 90 % de acierto al responder que no se ha dicho algo, frente al 100 % de la v4.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes personales con memoria entre sesiones: el modelo puede recordar el nombre de una mascota, una provincia o una ocupacion mencionados en una conversacion anterior y recuperarlos dias despues sin base de datos externa, gracias a las dos capas de memoria que escriben en pesos.
- Prototipos de investigacion sobre memoria en test-time: sirve como banco de pruebas reproducible para estudiar escritura, consolidacion y olvido en modelos pequenos, con evaluaciones publicadas de recuperacion, fuga y OOD.
- Chat de soporte con contexto de usuario persistente: al mantener hechos basicos del usuario entre sesiones (nombre, ocupacion), puede reducir la repeticion de preguntas en flujos de atencion multi-sesion, siempre que el dominio se limite a tailandes o ingles.
- Evaluacion de mecanismos de olvido: la operacion `forget(days=N)` permite experimentar con politicas de caducidad de recuerdos en escenarios de privacidad o retencion de datos.
- Investigacion en narrativa y simulacion de vida: el propio autor lo evalua con 19 vidas simuladas de 90 dias y unas 30 sesiones, un escenario util para estudiar coherencia de personajes a largo plazo.
- Educacion e idiomas: al soportar tailandes e ingles, puede emplearse en tutoria conversacional que recuerde el progreso o los datos del estudiante entre sesiones.
- Analisis de interferencia memoria-conversacion: util para medir y depurar fugas de informacion recordada en respuestas generales, un problema documentado y cuantificado en la model card.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. "Wiped" indica el mismo modelo con la memoria reiniciada.

Charla y vuelta (40 conversaciones: se cuenta un hecho, 3-7 turnos sobre otros temas, se pregunta de nuevo):

| Metrica | v4 | v5 |
|---|---|---|
| Conocimiento general correcto con memoria cargada | 71 % (Qwen original 92 %) | 97 % (Qwen original 92 %) |
| Fuga de valor recordado en respuestas no relacionadas | 17 % | 0,6 % |
| Recuerdo a mitad de conversacion | 67 % | 71 % |
| Recuerdo al volver al final | 60 % | 70 % (wiped 0 %) |
| Igual, en chat continuo (hecho tambien en contexto) | 73 % / general 67 % | 73 % / general 93 % (base 93 %) |

OOD, patrones de frase nunca usados en entrenamiento (600 items):

| Tipo | v4_atlas_wide | v5 | v5 tras 3 sesiones | wiped |
|---|---|---|---|---|
| Cadena arbitraria | 82 % | 82 % | 77 % | 0 % |
| Nombre de mascota (palabra real) | 60 % | 73 % | 62 % | 0 % |
| Nombre extranjero | 32 % | 57 % | 44 % | 0 % |
| Nombre, patron nuevo | 51 % | 56 % | 62 % | 0 % |
| Numero | 63 % | 59 % | 47 % | 0 % |
| Provincia | 30 % | 28 % | 33 % | 0 % |
| Global | 48,2 % | 58,0 % | no disponible | 0 % |

Dataset real de vida, protocolo corto (validacion, 222 preguntas):

| Version | Global | Wiped | Nombre | Ocupacion | "Nunca contado" |
|---|---|---|---|---|---|
| v4_atlas_wide | 59,9 % | 2,3 % | 61 % | 91 % | 100 % |
| v5 | 55,9 % | 2,3 % | 66 % | 84 % | 90 % |

Simulacion de vida completa (19 vidas no vistas, 90 dias, ~30 sesiones):

| Version | Global | Wiped | Nombre | Ocupacion |
|---|---|---|---|---|
| v4_atlas_wide | 8,2 % | 5,9 % | 0 % | 0 % |
| v5 | 9,4 % | 5,9 % | 16 % | 37 % |

Comparativa interna de experimentos de fase B (mejor checkpoint en entrenamiento):

| Ejecucion | Memoria | Puntuacion | Recuerdo al volver | Mitad | General (base 0,89) | Fuga |
|---|---|---|---|---|---|---|
| v5 (L10+18) | 2 capas | 0,710 | 0,83 | 0,90 | 0,94 | 0 |
| v4.1 + LoRA r16 (capas 19-23) | L18, 512 | 0,603 | 0,50 | 0,40 | 0,89 | 0 |
| v4.1 | L18, 512 | 0,593 | 0,42 | 0,50 | 0,97 | 0 |
| v5 3 capas (L6+12+18) | 3 capas | 0,590 | 0,50 | 0,50 | 0,97 | 0 |
| v4.1 + dense recall loss | L18, 512 | 0,550 | 0,33 | 0,50 | 0,97 | 0 |

Nota del autor: 20 items por prueba de memoria y 12 conversaciones por prueba de chat implican un ruido de mas o menos 10-15 puntos. El experimento con RL (GRPO) sobre v5 no mejoro el modelo y esta documentado pero no publicado.

## Requisitos de hardware

- El state dict completo ocupa 3,1 GB en bfloat16 (modelo base de 0,8B mas las dos capas de memoria), por lo que la inferencia cabe con holgura en GPUs de consumo.
- VRAM estimada: en torno a 2-3 GB en bfloat16 incluyendo overhead de contexto; no se publican cifras oficiales de cuantizacion porque no se distribuyen pesos GGUF ni safetensors cuantizados.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090) es suficiente; en datacenter, A100 o H100 no son necesarias para un modelo de este tamano.
- Opciones de despliegue: la model card solo documenta la carga mediante PyTorch con `QwenMemoryWrapper` y `load_state_dict`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos (state dict `.pt` con capas personalizadas) no es directamente compatible con esos motores sin adaptacion.
- Latencia y throughput: no disponibles.
- Advertencia de tokenizer: con versiones recientes de `transformers` (por ejemplo 5.15), `AutoTokenizer` para Qwen3.5 puede dividir el texto tailandes de forma distinta al `tokenizer.json` propio de Qwen (17 frente a 9 tokens para la misma frase), degradando las respuestas en tailandes. La funcion `load_tokenizer()` de `Model/qwen_memory.py` detecta el problema y recurre a `PreTrainedTokenizerFast(tokenizer_file=tokenizer.json)`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria persistente | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-NestedMemory-v5 | 0,8B + 2 capas de memoria | no disponible | Si (en pesos, dos capas) | th, en | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | No | no disponible | no disponible | Hugging Face |
| Qwen3.5-0.8B con RAG externo | 0,8B | depende del retriever | Si (fuera del modelo) | th, en | Apache 2.0 | Requiere infraestructura adicional |
| v4_atlas_wide (version anterior del mismo autor) | 0,8B + 1 capa de memoria | no disponible | Si (capa 18) | th, en | Apache 2.0 | No disponible como release independiente en la informacion |

El modelo no tiene comparables directos publicados con memoria en pesos a este tamano; la comparacion natural es con el Qwen3.5-0.8B base (sin memoria) y con enfoques de RAG externo. En las metricas del autor, la v5 supera a la v4 en recuperacion al volver (83 % frente a 42 % en la comparativa de fase B) y en preservacion de la charla normal.

## Limitaciones y advertencias

- El modelo solo cubre tailandes e ingles; no hay soporte documentado para castellano ni otros idiomas.
- La simulacion de vida completa a 90 dias sigue muy lejos de resolverse: 9,4 % global, 16 % en nombres y 37 % en ocupaciones, con 5,9 % incluso con la memoria borrada.
- El conocimiento general con memoria cargada alcanza el 97 %, pero el propio autor senala errores de copia aproximada (por ejemplo, `ลูกชิ้น` -> `ลูกเล่น`).
- La recuperacion OOD es desigual: 28 % en provincias y 47 % en numeros tras tres sesiones, frente a 82 % en cadenas arbitrarias.
- El entrenamiento se detuvo en el paso ~2300 de 5000 por agotamiento del limite de gasto en la nube; el checkpoint publicado es el paso 2000.
- El experimento de RL (GRPO) no mejoro el modelo, segun la propia model card.
- El formato de pesos es un state dict `.pt` con modulos personalizados (`Model.qwen_memory`, `train_nested`), lo que exige el codigo del autor para cargarlo y complica su integracion en motores de inferencia estandar.
- Riesgo de tokenizacion incorrecta del tailandes con versiones recientes de `transformers`, que degrada las respuestas en ese idioma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la pipeline no esta declarada; se trata de un artefacto de investigacion sin validacion externa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- Las metricas provienen exclusivamente del autor y tienen un ruido estimado de mas o menos 10-15 puntos en las pruebas de memoria y chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jommarn/Qwen3.5-0.8B-NestedMemory-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset Thai-LifeSim-PersonalMemory: https://huggingface.co/datasets/Jommarn/Thai-LifeSim-PersonalMemory
- Dataset iapp_wiki_qa_squad: https://huggingface.co/datasets/iapp/iapp_wiki_qa_squad
- Dataset babi: https://huggingface.co/datasets/Muennighoff/babi
- Dataset multi_session_chat: https://huggingface.co/datasets/nayohan/multi_session_chat
