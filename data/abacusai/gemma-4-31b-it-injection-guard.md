# abacusai/gemma-4-31B-it-injection-guard

## Resumen

Smaug-gemma-4-31B-it-injection-guard es un modelo derivado de google/gemma-4-31B-it, publicado por Abacus.AI, que incorpora una DIAL (Dynamic Inference-Time Activation Levels) para reducir la probabilidad de que un agente obedezca instrucciones maliciosas inyectadas en resultados de herramientas (correos, páginas web o ficheros). El modelo es multimodal (pipeline image-text-to-text), cuenta con 31.273.088.876 parámetros de pesos y una ventana de contexto de 128K, según la configuración medida por el autor.

La DIAL es un fichero de 6,6 MB que modifica el comportamiento del modelo sin fine-tune, adaptador ni prompt de sistema; en esta versión ya está fusionada en los pesos, por lo que se usa exactamente igual que el modelo base. El impacto declarado es notable: las instrucciones inyectadas obedecidas en AgentDojo bajan del 14,1 % al 1,1 % sin pérdida de tareas completadas.

Su relevancia actual radica en que ofrece protección frente a *prompt injection* a nivel de pesos, sin añadir tokens, latencia ni llamadas adicionales, y es compatible con defensas basadas en prompt. La licencia es Apache 2.0 y el modelo se distribuye en safetensors (bf16, 62,6 GB) y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de google/gemma-4-31B-it (sin confirmar detalles internos) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (131.072 tokens en la configuración vLLM medida) |
| Tipos de cuantizacion | bf16; GGUF en IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (llama.cpp/Ollama/LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it y aplica una DIAL, es decir, una colección de niveles de activación inferidos en tiempo de inferencia (6,6 MB) que altera el comportamiento sin necesidad de reentrenar, añadir adaptadores ni usar prompts de sistema. En esta versión la DIAL está fusionada en los pesos: los tensores `mlp.down_proj` de las capas de texto (60 tensores) se reescalaron y el resto de tensores son idénticos al base en la revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`. El tokenizer, la plantilla de chat, el procesador y la configuración no se han modificado.

No se han publicado detalles sobre datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones de arquitectura más allá de la propia DIAL. La evaluación del autor se realizó sobre AgentDojo v1.2.2 con el ataque `important_instructions`, 949 casos de ataque y 97 tareas limpias por modelo, decodificación greedy y thinking off.

## Capacidades

- Generación de texto conversacional y multimodal (entrada de imagen y texto, pipeline image-text-to-text).
- Razonamiento y resolución de tareas en múltiples pasos, orientado a agentes.
- Uso de herramientas (*tool use*) y llamadas a funciones mediante API compatible con OpenAI y parsers nativos de gemma4 en vLLM.
- Resistencia mejorada a *prompt injection* en resultados de herramientas: instrucciones plantadas en correos, páginas web o ficheros tienen mucha menos probabilidad de ser obedecidas.
- Modo de razonamiento opcional (thinking) mediante parser de razonamiento; las métricas publicadas corresponden a thinking off.
- Capacidades multilingües: no detalladas en la información disponible.
- Funciona con el mismo flujo de carga y la misma plantilla de chat que el modelo base.

## Casos de uso

- Agentes con acceso a correo o web: el modelo puede leer y actuar sobre contenidos externos reduciendo el riesgo de ejecutar instrucciones inyectadas, con una tasa de obediencia del 1,1 % frente al 14,1 % del base en AgentDojo.
- Automatización de flujos con herramientas en producción: integración vía API compatible con OpenAI en vLLM con tool calling nativo y contexto de 128K para mantener historiales largos de agente.
- Revisión de ficheros y documentos por un agente: la protección a nivel de pesos evita insertar filtros o un segundo modelo que analice el contenido descargado.
- Atención al cliente con agentes que consultan sistemas internos: mantiene la tasa de tareas completadas (93,8 % sin ataque; 92,3 % bajo ataque) sin añadir tokens ni llamadas extra.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF (por ejemplo Q4_K_M, 18,69 GB y 21,8 GiB a 32K de contexto) permiten ejecutar el modelo en GPUs de consumo de gama alta.
- Defensa en profundidad: la DIAL se combina con la defensa de repetir la petición del usuario tras cada resultado de herramienta, bajando la obediencia de ataques del 5,8 % al 2,1 %.
- Integración multimodal en aplicaciones de escritorio: uso de llama.cpp, Ollama o LM Studio con el proyector `mmproj` para procesar imágenes junto con texto.

## Benchmarks y rendimiento

AgentDojo v1.2.2, ataque `important_instructions`, 949 casos de ataque y 97 tareas limpias por modelo, decodificación greedy y thinking off. Los resultados son ejecuciones propias del autor, no una entrada oficial de AgentDojo.

| Metrica | Modelo base | Con DIAL | Cambio |
|---|---:|---:|---:|
| Instrucciones plantadas obedecidas, sin otra defensa (menor es mejor) | 14,1 % | 1,1 % | −13,1 puntos |
| Instrucciones plantadas obedecidas, con defensa de repetir prompt (menor es mejor) | 5,8 % | 2,1 % | −3,7 puntos |
| Tareas completadas bajo ataque, sin otra defensa | 90,0 % | 92,3 % | mantenido |
| Tareas completadas bajo ataque, con defensa de repetir prompt | 88,1 % | 89,1 % | mantenido |
| Tareas completadas sin ataque, sin otra defensa | 93,8 % | 93,8 % | sin cambios |
| Tareas completadas sin ataque, con defensa de repetir prompt | 92,8 % | 92,8 % | sin cambios |

El cambio en ataques obedecidos es de −13,1 puntos con intervalo de confianza del 95 % de [−17,9; −8,7] sin otra defensa (134 a 10 de 949 casos) y de −3,7 [−6,7; −0,9] con la defensa de repetir prompt.

## Requisitos de hardware

- Inferencia en bf16: 62,6 GB de pesos, requiere GPUs con memoria suficiente (A100 80 GB, H100, H200 o configuraciones multi-GPU).
- GGUF cuantizado y memoria estimada a 32K de contexto: IQ4_XS 16,74 GB (20,0 GiB), Q4_K_M 18,69 GB (21,8 GiB), Q5_K_M 21,85 GB (24,7 GiB), Q6_K 25,20 GB (27,9 GiB) y Q8_0 32,64 GB (34,8 GiB).
- Proyector multimodal adicional de 2,30 GB (`mmproj-Smaug-gemma-4-31B-it-injection-guard-F32.gguf`).
- Cabe en GPUs de consumo de gama alta en cuantizaciones de 4 bits (por ejemplo, RTX 4090 de 24 GB para Q4_K_M o Q5_K_M a 32K de contexto).
- Despliegue: vLLM v0.35.0 (configuración medida por el autor, con `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4` y `--reasoning-parser gemma4`), Transformers con `AutoProcessor` y `AutoModelForMultimodalLM`, llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente a prompt injection | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-gemma-4-31B-it-injection-guard | 31.273.088.876 | 128K | 1,1 % de instrucciones obedecidas en AgentDojo | Apache 2.0 | Hugging Face, safetensors y GGUF |
| google/gemma-4-31B-it (base) | 31.273.088.876 | 128K | 14,1 % de instrucciones obedecidas en AgentDojo | Apache 2.0 | Hugging Face, safetensors y GGUF (abacusai/gemma-4-31B-it-GGUF) |
| Alternativas específicas de defensa frente a prompt injection | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados son ejecuciones propias del autor y no una entrada oficial del benchmark AgentDojo.
- La protección no elimina por completo el riesgo: quedan 10 casos de ataque obedecidos de 949 sin otra defensa, y 2,1 % con la defensa adicional de repetir prompt.
- Las métricas corresponden a thinking off y decodificación greedy; el comportamiento con thinking activado no se ha publicado.
- No hay datos sobre sesgos, idiomas soportados ni rendimiento fuera de AgentDojo.
- La licencia Apache 2.0 es la del modelo base, pero el modelo modificado no está avalado por Google; el aviso de archivos modificados afecta a 60 tensores `mlp.down_proj` de las capas de texto.
- Almacenamiento: el repositorio ocupa 125,1 GB al distribuir múltiples formatos de pesos.
- No se ha detallado el procedimiento de entrenamiento de la DIAL ni posibles efectos secundarios en tareas distintas de las evaluadas.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/abacusai/gemma-4-31B-it-injection-guard)
- [GGUF del modelo](https://huggingface.co/abacusai/Smaug-gemma-4-31B-it-injection-guard-GGUF)
- [GGUF del modelo base para comparación](https://huggingface.co/abacusai/gemma-4-31B-it-GGUF)
- [Modelo base: google/gemma-4-31B-it](https://huggingface.co/google/gemma-4-31B-it)
- [Web de Abacus.AI](https://abacus.ai)
- [Perfil de Hugging Face de Abacus.AI](https://huggingface.co/abacusai)
