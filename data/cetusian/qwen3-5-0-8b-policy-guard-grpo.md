# cetusian/qwen3.5-0.8b-policy-guard-grpo

## Resumen

sentrikat-0.8b es un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario cetusian dentro de una serie denominada "action fleet" y su funcion es actuar como clasificador de seguridad de contenido: recibe una politica de seguridad escrita en el prompt de sistema y un mensaje de usuario, y emite un veredicto safe/unsafe. El problema que resuelve es el de disponer de un filtro barato y ejecutable en local que descarte mensajes obviamente seguros antes de que lleguen a un modelo grande o a un moderador humano.

El modelo parte de una arquitectura hibrida Qwen3.5 de 24 capas (18 capas gated DeltaNet y 6 de atencion completa, anchura 1024) con aproximadamente 0,8 mil millones de parametros. El adaptador se entrena con LoRA de rango 16 y 20 pasos de GRPO sobre 32 prompts con 8 rollouts cada uno, en una sola GPU L40S durante unos 25 minutos. La recompensa es binaria: 1 si el veredicto coincide con la etiqueta, 0 en caso contrario.

Su relevancia practica es la de un modelo pequeno especializado y desplegable en dispositivo que mejora sustancialmente al base en su tarea concreta: pasa del 54,4 % al 78,1 % de veredictos correctos sobre el conjunto de test completo de Aegis 2.0 (1.928 prompts). La politica de seguridad vive en el prompt de sistema, por lo que es sustituible por reglas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5: 24 capas en ritmo 3:1 (18 gated DeltaNet + 6 atencion completa), anchura 1024 |
| Parametros totales | ~0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA sobre el base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura hibrida con dos tipos de capa intercalados en proporcion 3:1: 18 capas de gated DeltaNet, descritas en la model card como "memoria de ejecucion rapida", y 6 capas de atencion completa, descritas como "la mirada profunda hacia atras". La anchura es de 1024. Sobre este base se aplica un adaptador LoRA de rango 16 entrenado con GRPO.

El entrenamiento usa el dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (licencia cc-by-4.0), con 24.054 prompts de entrenamiento y 1.928 de test. Se ejecutaron 20 pasos de GRPO con 32 prompts y 8 rollouts por paso, respuestas de hasta 64 tokens y modo de razonamiento desactivado, en una GPU L40S durante aproximadamente 25 minutos. La funcion de recompensa es binaria (1 si el veredicto safe/unsafe es correcto, 0 si no); las categorias se registran pero no se recompensan. El kit de entrenamiento (configuraciones, entorno, recompensa y guia) esta abierto dentro del motor surogate, tambien bajo apache-2.0.

## Capacidades

- Clasificacion de mensajes como safe o unsafe segun una politica de seguridad escrita en el prompt de sistema (23 categorias en la version publicada).
- Emision de un veredicto en una linea con etiqueta verdict, legible por parseo.
- Politica de seguridad intercambiable: el usuario puede sustituir las categorias por las suyas.
- Operacion con razonamiento desactivado (thinking off), lo que reduce la latencia y el consumo de tokens.
- Entrenamiento con refuerzo orientado a una unica metrica binaria de acierto.
- Capacidades multilingues: la model card declara unicamente ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Primera barrera barata delante de un modelo grande: cada mensaje entrante se clasifica con el modelo de 0,8B y 64 tokens de salida antes de pasar al modelo caro, reduciendo coste por peticion en pipelines de moderacion de alto volumen.
- Triaje de colas de moderacion: el modelo descarta los mensajes claramente seguros y deja para revision humana solo los dudosos o marcados como unsafe, lo que reduce la carga de los revisores.
- Filtro en dispositivo (on-device): al ser un modelo de 0,8B, puede ejecutarse en hardware modesto para prefiltrar contenido en aplicaciones de mensajeria o asistentes locales sin enviar datos a la nube.
- Politicas de seguridad personalizadas: una organizacion puede reemplazar las 23 categorias de Aegis por sus propias reglas en el prompt de sistema y reentrenar el adaptador con su propio etiquetado usando el kit de surogate.
- Prefiltro en un gateway de API: integrado como paso previo en una pasarela de LLM para bloquear o marcar peticiones que violen la politica antes de consumir cuota del modelo principal.
- Clasificacion de seguridad en pipelines de datos: etiquetar grandes volumenes de mensajes para construir o depurar datasets de moderacion, aprovechando su bajo coste de inferencia.
- Base para experimentacion en RL aplicado: al estar abiertos configuraciones, entorno y recompensa, sirve como referencia para reproducir un ciclo GRPO completo en una sola GPU.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Modelo / paso | Verdictos correctos (1.928 prompts de test Aegis 2.0) |
|---|---|
| Qwen3.5-0.8B base | 54,4 % |
| sentrikat-0.8b, paso 20 (publicado) | 78,1 % |
| sentrikat-0.8b, paso 40 (rechazado) | 80,3 % |

Comprobacion externa adicional declarada por el autor: con transformers + peft sobre 96 prompts de test, el paso 20 obtiene un 72,9 % con respuestas cortas y limpias; corrige 36 respuestas del base y rompe 16, en su mayoria mensajes unsafe que ahora deja pasar. La decodificacion empleada fue greedy, con el mismo prompt y presupuesto que en entrenamiento, en una unica ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del base (0,8B) es compatible con GPUs de consumo, aunque la model card no publica cifras.
- GPU de entrenamiento documentada: una NVIDIA L40S, con trainer e inferencia compartiendo la misma tarjeta (modo colocate de surogate).
- GPU recomendadas: no disponibles; el modelo esta pensado para ejecucion en dispositivo y hardware modesto.
- Cabida en GPU de consumo: previsible por el tamano, pero sin cifras publicadas.
- Opciones de despliegue: transformers + peft segun el ejemplo de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica un presupuesto de 64 tokens de salida por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sentrikat-0.8b | ~0,8B (LoRA sobre Qwen3.5-0.8B) | no disponible | 78,1 % verdictos correctos en Aegis 2.0 test | apache-2.0 | Hugging Face (55 descargas) |
| Qwen3.5-0.8B base | ~0,8B | no disponible | 54,4 % en la misma prueba | no disponible en la informacion | Hugging Face |
| corvex-0.8b (misma serie) | ~0,8B | no disponible | 69,5 % en aritmetica de cuenta atras (tarea distinta) | no disponible en la informacion | Hugging Face |
| mantix-0.8b (misma serie) | ~0,8B | no disponible | 85,3 % en peticiones telefonicas a llamadas de funcion (tarea distinta) | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de modelos de moderacion comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que se debe confiar en el veredicto pero no en las categorias: estas no se recompensaron durante el entrenamiento y el modelo las nombra con sus propias palabras.
- El modelo deja pasar algunos mensajes unsafe que el base si detectaba; si un falso negativo es mas costoso que una falsa alarma, hay que reponderar la recompensa y reentrenar.
- Esta entrenado sobre la politica de Aegis; aplicar una politica propia requiere ejemplos etiquetados propios.
- Entrenamiento con una unica ejecucion y una unica semilla, sin validacion cruzada.
- El paso 40 obtiene dos puntos mas de acierto pero degrada la salida (60 % de respuestas al limite de tokens con listas de etiquetas inventadas y repetidas); por eso se publico el paso 20.
- El base era "paranoico": marcaba casi todo como unsafe, y el ajuste ensena a relajarse, lo que explica los nuevos fallos por permisividad.
- Idioma declarado: solo ingles; el comportamiento en castellano no esta documentado.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinacion en la salida de categorias, segun reconoce el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cetusian/qwen3.5-0.8b-policy-guard-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Repositorio del motor surogate: https://github.com/invergent-ai/surogate
- Entorno y politica de referencia: https://github.com/invergent-ai/surogate/blob/main/environments/policy-guard/policy_guard.py
- Documentacion del kit de entrenamiento: https://docs.surogate.ai/engine/examples/kits/guard/
- Perfil del autor: https://huggingface.co/cetusian
