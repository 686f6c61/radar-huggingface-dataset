# bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine

## Resumen

Qwen4-35B-A3B-INT4-DenseINT4-QEngine es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario bpx03 para su propio motor de inferencia, QEngine. El modelo base es un transformer de arquitectura MoE (mezcla de expertos) de Qwen, con 35B parametros totales y 3B parametros activos por token, lo que permite un rendimiento por token propio de un modelo mucho mas pequeno. Este checkpoint concreto aplica cuantizacion INT4 con GPTQ tanto a los expertos como a las capas densas (atencion y proyecciones Gated DeltaNet), con grupo de 128, lo que reduce el peso del repositorio a 45,5 GB y permite ejecutarlo en una sola GPU de 24 GB.

La relevancia de esta publicacion es doble. Por un lado, es la variante mas rapida de la familia de checkpoints QEngine para Qwen4-35B-A3B, con hasta 659 tok/s en decodificacion de codigo en configuracion de dos RTX 3090. Por otro lado, es tambien la de mayor error de cuantizacion: su divergencia KL frente al modelo BF16 es de 0,131, frente a 0,072 de la variante recomendada A-KF. El autor la posiciona explicitamente como la opcion de maxima velocidad y menor fidelidad, no como la opcion por defecto.

Una caracteristica destacable es que este checkpoint solo funciona en QEngine, cuyo formato de pesos es propietario y no carga en llama.cpp, vLLM ni otros motores. La revision de diciembre de 2026 incorpora un ajuste de pesos dirigido a reducir los bucles de razonamiento del modelo base, con resultados medidos que reducen los bucles de 33 de 48 respuestas a 0 de 24 en prompts de agente con contextos de 111K a 207K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y proyecciones Gated DeltaNet; cabeza MTP incluida |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo base; no verificado) |
| Longitud de contexto | no disponible (los tests del autor usan contextos de hasta 207K tokens) |
| Tipos de cuantizacion | INT4 grupo 128 con GPTQ en expertos, experto compartido, embeddings por capa y capas densas |
| Idiomas soportados | no disponible (el dataset de calibracion incluye prosa en varios idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors con formato propietario de QEngine (no compatible con llama.cpp ni vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, que combina capas de atencion con proyecciones Gated DeltaNet y una cabeza MTP (multi-token prediction) para decodificacion especulativa. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; esos datos corresponden a la model card de Qwen/Qwen4-35B-A3B, no incluida en la informacion proporcionada.

El proceso de cuantizacion si esta documentado. Los expertos, el experto compartido y los embeddings por capa se cuantizan a INT4 con grupo de 128 y redondeo GPTQ con feedback de error calculado sobre las activaciones del propio modelo en texto publico (codigo, prosa en varios idiomas, llamadas a herramientas, datos estructurados y respuestas matematicas). Las capas densas (atencion y proyecciones Gated DeltaNet) tambien se cuantizan a INT4 con GPTQ, lo que reduce los bytes por paso de decodificacion a costa de una ligera perdida de calidad. La revision de diciembre de 2026 anade un ajuste de pesos especifico para mitigar los bucles de razonamiento, con un coste medido de 0,005 en la divergencia KL (de 0,1311 a 0,1359).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (el autor menciona un "reasoning effort" de nivel xhigh en sus pruebas).
- Generacion de codigo, con rendimiento medido de 510 tok/s en una RTX 3090 y 659 tok/s en dos.
- Soporte de tool calling y function calling, presente en el dataset de calibracion de la cuantizacion.
- Razonamiento multi-paso orientado a agentes, con contextos de hasta 207K tokens en los tests del autor.
- Capacidades de vision a traves de la torre de vision incluida, activable con el flag `--vision 1` del motor.
- Capacidades multilingues: el dataset de calibracion incluye prosa en varios idiomas, aunque no se detallan los idiomas soportados.
- Decodificacion especulativa mediante la cabeza MTP del modelo original y, opcionalmente, el drafter DFlash2 de RadixArk (hasta +29 % en decodificacion de codigo).
- Compatibilidad con prompt lookup y archivos de borrador propios del motor QEngine.

## Casos de uso

- Asistente de codigo en local para desarrolladores con una sola GPU de 24 GB: el checkpoint cabe en una RTX 3090 o similar y ofrece 510 tok/s en decodificacion de codigo, suficiente para autocompletado interactivo y generacion de funciones completas sin enviar codigo a la nube.
- Agentes autonomos con contexto largo: los tests del autor usan prompts de agente de 111K a 207K tokens con razonamiento xhigh, un escenario tipico de agentes que acumulan historial de herramientas y documentos; el ajuste de pesos de esta revision reduce los bucles de razonamiento en ese regimen.
- Servicio de chat multi-conversacion en produccion interna: con dos tarjetas alcanza 918 tok/s con 4 conversaciones y 1.230 tok/s con 8, adecuado para un equipo pequeno con requisitos de privacidad.
- Procesamiento de documentos largos con vision: la torre de vision permite extraer y razonar sobre contenido de imagenes y PDF escaneados en un pipeline local, activando `--vision 1`.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y la velocidad de decodificacion permiten integrarlo en tareas de revision automatica, generacion de tests o migracion de codigo por lotes.
- Prototipado e investigacion de tecnicas de cuantizacion: al ser la variante con mayor error de cuantizacion de la familia (KL 0,131 frente a 0,072 de A-KF), sirve como referencia para estudiar el impacto de cuantizar capas densas a INT4.
- Despliegue en estaciones de trabajo con VRAM limitada: el modo de VRAM reducida del motor permite ejecutarlo en una tarjeta de 8 a 16 GB, util para demos y entornos de desarrollo.

## Benchmarks y rendimiento

Datos medidos por el autor sobre este checkpoint y su familia, en RTX 3090 con la configuracion por defecto del servidor QEngine:

| Metrica | Valor |
|---|---|
| KL de siguiente token frente a BF16 | 0,131 (0,1359 tras el ajuste anti-bucles) |
| Acuerdo top-1 con BF16 | 85,4 % |
| NLL en el test del autor | 1,8556 (BF16: 1,8224) |
| Bucles de razonamiento, 6 prompts de agente con 111K-207K tokens, revision anterior | 33 de 48 respuestas |
| Bucles de razonamiento, misma prueba, esta revision | 0 de 24 respuestas |
| Respuestas que agotan el limite de pensamiento (22K tokens), revision anterior | 24 de 48 |
| Respuestas que agotan el limite de pensamiento, esta revision | 0 de 24 |
| Repeticion de un solo token (4+ veces en 64 tokens), temperatura 0,6, revision anterior | 18 de 100 muestras |
| Repeticion de un solo token, temperatura 0,6, esta revision | 3 de 100 muestras |
| Repeticion de un solo token, temperatura 1,0, revision anterior | 9 de 100 muestras |
| Repeticion de un solo token, temperatura 1,0, esta revision | 4 de 100 muestras |

Rendimiento en RTX 3090 (una o dos tarjetas):

| Metrica | 1 tarjeta | 2 tarjetas |
|---|---|---|
| Decodificacion de un flujo, narrativa / codigo (tok/s, con drafter DFlash2) | 339 / 510 | 442 / 659 |
| 4 / 8 conversaciones (tok/s) | 681 / 857 | 918 / 1.230 |
| Prefill de prompt de 10K / 90K tokens, tiempo hasta el primer token | 0,96 s / 9,60 s | 0,70 s / 6,07 s (sin D3) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 45,5 GB en disco; el autor indica que cabe en una tarjeta de 24 GB y que funciona en una tarjeta de 8 a 16 GB en modo de VRAM reducida.
- GPU recomendadas: RTX 3090 (mediciones oficiales), y por compatibilidad declarada, GeForce RTX de las series 3000, 4000 y 5000. No se mencionan A100 ni H100 en la informacion disponible.
- Configuracion multi-GPU: funciona con dos tarjetas sin necesidad de P2P entre GPUs; en dos tarjetas, los prompts largos se prefillan con ambas a la vez (D3) y la decodificacion usa paralelismo tensorial.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB y en tarjetas de 8 a 16 GB con el modo de VRAM reducida.
- Opciones de despliegue: exclusivamente QEngine 1.7.0 o superior (la correccion de bucles requiere QEngine 2.1.0 o superior; la guarda de repeticion en pensamiento llega con 2.2.0). No carga en llama.cpp, vLLM, TGI ni Ollama.
- Sistemas operativos: Linux mediante Docker y Windows con instalador de un clic.
- Latencia y throughput: prefill de 0,96 s para 10K tokens y 9,60 s para 90K en una tarjeta; 659 tok/s de decodificacion de codigo en dos tarjetas con un solo flujo.

## Comparativa con modelos similares

Comparativa dentro de la familia de checkpoints QEngine para Qwen4-35B-A3B, segun datos del autor:

| Checkpoint | Expertos | KL vs BF16 | Velocidad | Tarjetas | QEngine |
|---|---|---|---|---|---|
| A-KF (recomendado) | 4 bits, rejilla kf | 0,072 | similar a A | 1 o 2 | 1.7.3+ |
| A-INT6 | 6 bits | 0,041 | 2 tarjetas: -8 a -10 % (una conversacion), -25 % (4 a la vez) | 2 | 1.7.3+ |
| A (INT4, densas INT8) | INT4 | 0,088 | referencia | 1 o 2 | 1.7.0+ |
| B (este checkpoint) | INT4, densas INT4 | 0,131 | mas rapido que A | 1 o 2 | 1.7.0+ |

No se dispone de datos para comparar con modelos de otros desarrolladores de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Es la variante con mayor error de cuantizacion de la familia: KL de 0,131 frente a 0,072 de A-KF y 0,041 de A-INT6; el autor recomienda A-KF como opcion por defecto.
- Bucles de razonamiento: el modelo base puede repetir lineas de razonamiento hasta agotar el limite de pensamiento o quedarse repitiendo un unico token. El ajuste de esta revision los reduce pero no los elimina; QEngine 2.2.0 anade una guarda de repeticion activada por defecto.
- Formato propietario: los pesos solo cargan en QEngine, lo que limita la portabilidad y ata el despliegue a un unico motor mantenido por un solo desarrollador.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Idiomas soportados no disponibles: no se detalla la cobertura linguistica, aunque el dataset de calibracion incluye varios idiomas.
- Longitud de contexto oficial no disponible: los tests usan hasta 207K tokens, pero no se confirma el maximo soportado.
- Riesgo de alucinacion inherente al modelo base y potencialmente agravado por la cuantizacion INT4 en capas densas.
- La correccion de bucles tiene un coste medido de 0,005 en KL; las cifras de velocidad de la model card se midieron en la revision anterior.
- El rendimiento declarado (hasta 659 tok/s) corresponde a RTX 3090; en tarjetas de gama inferior o en modo de VRAM reducida sera considerablemente menor.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor QEngine: https://github.com/bpx03/QEngine
- Instalador de Windows de QEngine: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Pagina del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/qwen4-35b-a3b.md
- Issues de QEngine (para reportar bucles): https://github.com/bpx03/QEngine/issues
- Checkpoint recomendado A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Checkpoint A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Checkpoint A (INT4, densas INT8): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Revision anterior del checkpoint: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine/tree/3827dfb9eee064560d50d3877fe7229cf80faf1c
