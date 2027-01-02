# abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-MLX-8bit

## Resumen
Smaug-Llama-3.3-70B-Instruct-Faithful-MLX-8bit es la version cuantizada a 8 bits en formato MLX de Smaug-Llama-3.3-70B-Instruct-Faithful, un modelo de lenguaje de 70.000 millones de parametros desarrollado por Abacus.AI sobre `meta-llama/Llama-3.3-70B-Instruct`. Su particularidad es la integracion de DIAL (Dynamic Inference-Time Activation Levels): un fichero pequeno de niveles de activacion que modifica el comportamiento del modelo sin necesidad de un fine-tune, un adaptador o un system prompt.

El objetivo de esta variante es reducir la tasa de alucinacion manteniendo la utilidad general: segun la model card, la tasa de alucinacion medida con HHEM sobre el conjunto publico de Vectara pasa del 2,49 % en el modelo base al 0,50 % con la variante Faithful (0,30 % medido en este build MLX). Este repositorio concreto esta pensado para Macs con Apple silicon, ya que usa la libreria MLX, y es la alternativa de mayor precision frente al build de 4 bits (39,69 GB) y al build GGUF para llama.cpp, Ollama y LM Studio.

Al tratarse de una cuantizacion de un modelo de 70B con licencia Llama 3.3 Community, su relevancia practica esta en ejecutar despliegues de alta fidelidad documental (resumen y sintesis condicionada a una fuente) en hardware Apple silicon con menos memoria que la version bf16.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, modelo derivado de Llama-3.3-70B-Instruct con DIAL integrado en los pesos (no disponible detalle de configuracion exacta) |
| Parametros totales | No disponible (ID del modelo indica 70B; no se detalla la configuracion) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits, cuantizacion afin, group size 64 (generada con mlx-lm 0.32.2 y MLX 0.33.0); existe build de 4 bits en repositorio separado |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.3 Community License (propiedad de Meta Platforms, Inc.) |
| Formato de pesos | safetensors (MLX), libreria mlx; existe build GGUF en repositorio separado |
| Tamano del repositorio | 75,0 GB |
| Modelo base | abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful |

## Arquitectura y entrenamiento
El modelo es una cuantizacion a 8 bits (afin, group size 64) de Smaug-Llama-3.3-70B-Instruct-Faithful, que a su vez parte de `meta-llama/Llama-3.3-70B-Instruct` con un DIAL fusionado en los pesos. La innovacion tecnica central es DIAL (Dynamic Inference-Time Activation Levels): la model card lo describe como un fichero pequeno de niveles de activacion que altera el comportamiento del modelo en tiempo de inferencia sin fine-tune, adaptador ni prompt de sistema.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Si que indica que la cuantizacion se realizo a partir de los pesos bf16 del repositorio principal usando mlx-lm 0.32.2 y MLX 0.33.0, y que las metricas principales (HHEM sobre el conjunto publico de Vectara, 2,49 % -> 0,50 %) se midieron sobre los pesos bf16 del repositorio principal, no sobre este build MLX.

## Capacidades
- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Resumen y sintesis fiel condicionada a una fuente: la reduccion de alucinacion medida con HHEM es el proposito declarado de la variante Faithful.
- Llamada a herramientas (tool calling): probada en este build con un tool call; el modelo genero la llamada correcta, aunque `mlx_lm.server` 0.32.2 la devuelve como texto en el mensaje en lugar de en `tool_calls` por falta de parser para el formato de Llama 3.3.
- Modelo solo de texto (la model card indica explicitamente "text only").
- Decodificacion codiciosa (greedy, temperatura 0) es la configuracion usada para obtener las cifras principales.
- Idiomas: la model card no detalla los idiomas soportados; el modelo base es Llama 3.3, pero no se proporciona lista confirmada.
- No se confirman capacidades de vision, audio ni modos de razonamiento adicionales en la informacion disponible.

## Casos de uso
- Resumen fiel de documentos extensos: el modelo esta disenado para producir sintesis ancladas al texto fuente; se usaria con prompts del tipo "Summarize using only the passage" y decodificacion greedy, que es la configuracion con la que se obtuvo la tasa HHEM de 0,50 % (0,30 % en este build), por lo que es adecuado para informes en los que la fidelidad pesa mas que la fluidez creativa.
- Generacion de respuestas documentales en entornos regulados: la metrica HHEM de alucinacion baja respecto al base justifica su uso donde una afirmacion sin soporte en la fuente tiene coste alto, siempre que se acepte la verificacion humana como salvaguarda.
- Asistente de consultas sobre bases de conocimiento (RAG) en Macs Apple silicon: al estar empaquetado en MLX se ejecuta con `mlx_lm.generate` o `mlx_lm.server`; el contexto real disponible deberia confirmarse antes de usarlo en RAG con fragmentos largos, ya que la longitud de contexto no esta documentada en la informacion disponible.
- Prototipado de agentes con tool calling: la model card muestra que el modelo emite la llamada correcta en formato Llama 3.3; puede usarse en pipelines de automatizacion con un parser propio, dado que el servidor `mlx_lm.server` 0.32.2 no interpreta ese formato y lo devuelve como texto.
- Servidor local compatible con OpenAI: `mlx_lm.server` expone un endpoint compatible con OpenAI (puerto configurable), util para sustituir APIs en desarrollo; conviene lanzarlo con `--prompt-cache-size 0` para evitar el consumo extra de memoria por caches de prompts.
- Evaluacion comparativa de DIAL: al ser una cuantizacion de un modelo con niveles de activacion, sirve como punto de comparacion entre el build de 8 bits (75 GB), el de 4 bits (39,69 GB) y los GGUF, para estudiar el impacto de la cuantizacion en la fidelidad de las respuestas.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| Tasa de alucinacion HHEM (conjunto publico de Vectara) - version Faithful bf16 | 0,50 % (frente al 2,49 % del modelo base segun la model card) |
| Tasa de alucinacion HHEM - este build MLX 8 bits | 0,30 % (3 de 1006) |
| Otros benchmarks (MMLU, HumanEval, GSM8K, etc.) | No disponible |

Nota: las cifras de HHEM del modelo principal se midieron sobre los pesos bf16 del repositorio principal; la cifra de 0,30 % corresponde a este build MLX en Misma prueba, segun la model card.

## Requisitos de hardware
- Tamano de pesos: 74,96 GB en 8 bits (el build de 4 bits ocupa 39,69 GB).
- Memoria pico observada: 75,138 GB en una prueba corta con MLX sobre Linux con GPU NVIDIA; se espera mas memoria con entradas largas.
- GPU recomendadas: no se indican modelos concretos en la informacion disponible; el empaquetado MLX apunta a Apple silicon, aunque la prueba de carga y respuestas se realizo en Linux con GPU NVIDIA.
- Se requiere hardware con al menos unos 75 GB de memoria disponible para este build de 8 bits; el build de 4 bits (39,69 GB) es la opcion para equipos con menos memoria.
- No cabe en una GPU de consumo con 24 GB (por ejemplo, RTX 4090): 74,96 GB de pesos lo impiden.
- Despliegue: `mlx_lm.generate` y `mlx_lm.server` (servidor compatible con OpenAI); para llama.cpp, Ollama y LM Studio existe el build GGUF en repositorio separado.
- La model card no fue probada en un Mac segun el aviso del autor; la prueba de humo se realizo con MLX sobre Linux con GPU NVIDIA.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Llama-3.3-70B-Instruct-Faithful-MLX-8bit | 70B (no disponible configuracion exacta) | No disponible | HHEM 0,30 % en este build | Llama 3.3 Community | Hugging Face (abacusai) |
| Smaug-Llama-3.3-70B-Instruct-Faithful-MLX-4bit | 70B | No disponible | No disponible | Llama 3.3 Community | Hugging Face (abacusai), 39,69 GB |
| Smaug-Llama-3.3-70B-Instruct-Faithful (bf16) | 70B | No disponible | HHEM 0,50 % | Llama 3.3 Community | Hugging Face (abacusai) |
| Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF | 70B | No disponible | No disponible | Llama 3.3 Community | Hugging Face (abacusai), para llama.cpp, Ollama y LM Studio |

No se conocen alternativas comparables de terceros en la informacion proporcionada; la comparativa se limita a los builds de la misma familia.

## Limitaciones y advertencias
- No fue probado en un Mac, a pesar de estar empaquetado en MLX para Apple silicon; la unica prueba documentada se realizo con MLX en Linux con GPU NVIDIA.
- Memoria pico de 75,138 GB en una prueba corta; con entradas largas el consumo aumenta. El servidor `mlx_lm.server` mantiene por defecto caches de prompts, lo que incrementa el uso; `--prompt-cache-size 0` desactiva esa cache.
- `mlx_lm.server` 0.32.2 no interpreta el formato de tool calling de Llama 3.3: la llamada se devuelve como texto en el mensaje en lugar de `tool_calls`.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse un valor concreto en produccion.
- La model card no detalla sesgos conocidos ni composicion del entrenamiento.
- Riesgo de alucinacion presente aunque reducido: 0,30 % en HHEM en este build, lo que no elimina la necesidad de verificacion en aplicaciones criticas.
- Licencia Llama 3.3 Community: existen fleats restricciones y requisitos de uso aceptable de estas licencias; conviene revisar `LICENSE` y `NOTICE` del repositorio principal antes de uso comercial.
- Modelo solo de texto; sin vision ni audio.
- Repositorio sin ecosistema verificado (0 descargas, 1 like en el momento de la ficha); disponible solo la cuantizacion 8 bits y 4 bits en MLX y usando GGUF en repositorio separado.

## Enlaces
- Repositorio: https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-MLX-8bit
- Repositorio principal (bf16): https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful
- Build MLX 4 bits: https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-MLX-4bit
- Build GGUF: https://huggingface.co/abacusai/Smaug-Llama-3.3-70B-Instruct-Faithful-GGUF
- Entrada de lanzamiento de DIAL: https://blog.abacus.ai/blog/2027/01/01/introducing-dial-dynamic-inference-time-activation-levels
- Coleccion de modelos DIAL: https://huggingface.co/collections/abacusai/dial-6b353c2f974cf8ff5e4c7860
- Sitio del autor: https://abacus.ai
