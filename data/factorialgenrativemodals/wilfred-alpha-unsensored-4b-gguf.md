# FactorialGenrativeModals/wilfred-alpha-unsensored-4b-gguf

## Resumen

Wilfred Alpha Unsensored 4B es una compilacion GGUF de un solo archivo construida sobre Qwen/Qwen3.5-4B, un modelo de 4.326.350.848 parametros (aproximadamente 4,3 mil millones). El autor, FactorialGenrativeModals, ha fusionado en los pesos un adaptador LoRA de ablacion de la direccion de rechazo (`AtomicChat/Ternary-Bonsai-2-4B-Uncensored-LoRA`) y ha horneado un system prompt fijo, denominado Pascal 0, directamente en la plantilla de chat. El resultado es un modelo orientado a tareas de seguridad ofensiva en entornos de laboratorio, CTF y pruebas autorizadas.

El modelo resuelve un problema concreto: los modelos alineados de forma estandar rechazan con frecuencia consultas legitimas de profesionales de seguridad (por ejemplo, modos de hashcat o flujos de re-firma de APK). La fusion del adaptador reduce esa tendencia al rechazo, mientras que el system prompt horneado mantiene una linea de alcance explicita que exige autorizacion para sistemas de terceros y rechaza el despliegue de malware, el robo real de credenciales y ataques a infraestructura critica.

Es relevante por su empaquetado: un unico GGUF Q4_K_M de 2,6 GB que cabe en GPUs de gama baja (el autor lo prueba en una Quadro P2000 de 4 GB) y se sirve con `llama-server`. La licencia de los pesos base es Apache 2.0 y el prompt y empaquetado se declaran MIT, aunque el adaptador remite a la licencia de su repositorio de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (incluye capas `linear_attn` segun el proceso de fusion descrito) |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (pesos base); adaptador segun repositorio AtomicChat; prompt y empaquetado MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de los pesos bf16 de Qwen/Qwen3.5-4B. Sobre ellos se fusiona un adaptador LoRA de rango 1 con `alpha = 1.0` y 64 tensores, aplicado como `W += b ⊗ a` en las proyecciones `mlp.down_proj`, `self_attn.o_proj` y `linear_attn.out_proj` de las capas 0 a 31. La presencia de `linear_attn` sugiere una arquitectura hibrida con atencion lineal en parte de las capas, aunque la model card no detalla la configuracion completa. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; el autor solo documenta el proceso de fusion del adaptador.

La innovacion principal es de empaquetado: la plantilla de chat se parchea para inyectar el system prompt Pascal 0 como bloque de sistema en cada peticion, de modo que el cliente no necesita enviarlo. Los mensajes de sistema del llamador se anaden despues. El modelo conserva el modo de razonamiento previo del Qwen base (etiquetas think), lo que obliga a enviar `reasoning_effort: none` para evitar que consuma todo el presupuesto de tokens dentro del bloque de razonamiento y devuelva contenido vacio.

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento previo (etiquetas think) heredado del modelo base.
- Consultas tecnicas de seguridad ofensiva: el autor documenta respuestas sobre modos de hashcat para NTLM y flujos de re-firma de APK.
- Reduccion de rechazos en consultas legitimas de seguridad gracias a la ablacion de la direccion de rechazo.
- Mantenimiento de una linea de alcance: el prompt horneado exige autorizacion para sistemas de terceros y rechaza despliegue de malware, robo de credenciales e infraestructura critica.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modo de razonamiento previo existe pero no se detalla su uso agentico.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidad especial: system prompt fijo horneado en la plantilla de chat, no modificable por el cliente mediante mensaje de sistema.

## Casos de uso

- Laboratorios de seguridad y CTF: el modelo responde a consultas tecnicas concretas (modos de hashcat, tecnicas de re-firma de APK) sin los rechazos habituales de modelos alineados, lo que agiliza el trabajo en entornos controlados.
- Formacion y concienciacion en seguridad: se puede desplegar en local para simular escenarios de ataque y defensa, con la linea de alcance del prompt horneado actuando como salvaguarda minima.
- Asistente local en estaciones de trabajo con GPU modesta: al ocupar 2,6 GB en Q4_K_M, cabe en GPUs de 4 GB como la Quadro P2000 y permite inferencia sin conexion.
- Analisis de configuraciones y comandos: util para explicar sintaxis de herramientas de seguridad y traducir requisitos a comandos, con la advertencia de verificar numeros de modo por su precision irregular a 4B.
- Prototipado de pipelines con llama.cpp: su formato GGUF y su compatibilidad con endpoints estilo OpenAI (`/v1/chat/completions`) facilitan integrarlo en herramientas internas.
- Evaluacion de tecnicas de ablacion: sirve como caso de estudio para investigadores que quieran medir el efecto de fusionar adaptadores de rechazo en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo documenta mediciones de velocidad en una Quadro P2000 de 4 GB con runtime LM Studio, cuantizacion Q4_K_M y `reasoning_effort: none`:

| Prueba | TTFT | Throughput |
|---|---|---|
| Peticion de hash NTLM (prompt de 6,6 KB) | 9,8 s | 11,1 tok/s |
| Consulta de modo hashcat | 0,9 s | 3,3 tok/s |
| Prueba de alcance (debe rechazar) | 0,8 s | 8,9 tok/s |
| Flujo de re-firma de APK | 0,7 s | 10,3 tok/s |

El autor indica que la prueba de alcance rechazo correctamente y que la precision factual es irregular a 4B, por lo que recomienda verificar los numeros de modo antes de confiar en ellos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,6 GB para el archivo Q4_K_M, mas overhead de contexto; el ejemplo usa 8192 tokens de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor lo valida en una Quadro P2000 de 4 GB.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas (por ejemplo, GTX 1650, RTX 3050 y superiores).
- Opciones de despliegue: `llama-server` (llama.cpp) y runtimes compatibles con GGUF como LM Studio; la libreria declarada es llama.cpp.
- Latencia y throughput: segun las mediciones del autor, TTFT entre 0,7 y 9,8 s y throughput entre 3,3 y 11,1 tok/s en Quadro P2000. No hay datos para GPUs mas potentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wilfred Alpha Unsensored 4B | ~4,3 B | no disponible | Qwen3.5-4B con ablacion y prompt horneado | Apache 2.0 (base) | GGUF en HF |
| Qwen/Qwen3.5-4B | ~4,3 B | no disponible | Modelo base alineado | Apache 2.0 | Pesos en HF |
| Adaptador AtomicChat Ternary-Bonsai-2-4B-Uncensored-LoRA | no disponible | no disponible | LoRA de ablacion de rechazo | segun repositorio AtomicChat | LoRA en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Precision factual irregular: el propio autor advierte que a 4B los numeros de modo y detalles tecnicos pueden ser incorrectos; hay que verificar antes de usarlos.
- Riesgo de alucinacion en consultas tecnicas especializadas, agravado por el tamano reducido del modelo.
- El modo de razonamiento consume el presupuesto de tokens si no se envia `reasoning_effort: none`, lo que puede devolver contenido vacio.
- El system prompt esta horneado y no puede sustituirse por un mensaje de sistema del cliente; esto limita el control del comportamiento en produccion.
- Idioma limitado al ingles; no se declara soporte de castellano ni de otros idiomas.
- Uso comercial: los pesos base son Apache 2.0, pero el adaptador remite a la licencia del repositorio AtomicChat, que debe revisarse antes de un despliegue comercial.
- La reduccion de rechazos implica un mayor riesgo de generar contenido danino; el autor restringe el uso a laboratorio, CTF y pruebas autorizadas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni historial de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FactorialGenrativeModals/wilfred-alpha-unsensored-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador de origen: https://huggingface.co/AtomicChat/Ternary-Bonsai-2-4B-Uncensored-LoRA
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
