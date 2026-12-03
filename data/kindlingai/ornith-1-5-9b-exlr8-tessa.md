# kindlingai/ornith-1.5-9b-exlr8-tessa

## Resumen

Ornith-1.5-9B exlr8 Tessa es una cuantizacion del modelo base ornith-ai/Ornith-1.5-9B (commit `489cb979`), empaquetada por KindlingAI para Tessa, el asistente de la aplicacion tessera, sobre Macs con Apple Silicon. No es un modelo nuevo: es un pack de pesos comprimidos en formato exlr8 que conserva unicamente las partes necesarias para inferencia de texto, eliminando la torre de vision y la cabeza MTP del modelo original.

El pack aplica una asignacion de anchura por capa lineal segun un manifiesto `bit215` (mezcla de K2 y K3, 2,15 bits por peso de media, seleccionada por error de Hessian), con la cabeza LM preempaquetada en `int4_g32` (572 MB) y los embeddings en BF16 leidos desde disco fila a fila por el motor tessera. El resultado ocupa 4,50 GB en disco y esta pensado para ejecutarse en un solo stream sobre hardware de consumo Apple.

Su relevancia es practica: demuestra que un modelo de 9B puede correr con ventana completa de 64K tokens en una Mac mini de 24 GB (Apple M4), con un pico de memoria medido de 4,58 GB y velocidades de decodificacion de 18-26 tok/s. La licencia es MIT, igual que la del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, segun tag `qwen3_5`); cuantizacion exlr8 por capa |
| Parametros totales | 9B (modelo base Ornith-1.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | exlr8 con manifiesto `bit215` (K2/K3, 2,15 bits/peso de media); cabeza LM en `int4_g32`; embeddings en BF16; revision alternativa `bit250` (2,50 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | exlr8 / trellis (pack propietario de KindlingAI), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de 9B parametros, etiquetado en el repo con el tag `qwen3_5`, lo que sugiere una base arquitectonica de la familia Qwen 3.5. Esta ficha describe el pack cuantizado, no el entrenamiento original: la model card no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica del pack es el esquema de cuantizacion exlr8: cada capa lineal recibe una anchura distinta (K2 o K3) elegida minimizando el error de Hessian, lo que da una media de 2,15 bits por peso. La cabeza LM se preempaqueta en `int4_g32` y los embeddings se mantienen en BF16, leidos desde disco fila a fila por el motor tessera para no residentes en memoria. El pack elimina la torre de vision y la cabeza MTP, por lo que es exclusivamente de texto. Existe una revision `bit250` con el mismo layout pero manifiesto de 2,50 bits, que ofrece mejor calidad a cambio de mas memoria.

## Capacidades

- Generacion de texto en prosa, codigo y JSON (medido a 25,8-26,3 tok/s en decodificacion corta).
- Razonamiento multi-turno con contexto largo: la prueba de recuperacion con 60K tokens paso.
- Tool calling / function calling: las pruebas de Tessa cubren listado de modelos, informacion de maquina, instalacion de motor, memoria extra, descarga y ejecucion de codigo.
- Lectura de salida de herramientas y conversaciones multi-turno (8 de 9 comprobaciones superadas).
- Reutilizacion exacta de prefijo: primer token en 0,82 s en un turno repetido.
- Capacidades multilingues: no disponible.
- Vision y audio: no soportadas (torre de vision eliminada en este pack).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio en Mac Apple Silicon: el pack esta disenado para Tessa, el asistente de la app tessera, y corre en una Mac mini M4 de 24 GB con un pico de 4,58 GB, lo que permite tenerlo residente junto al resto del sistema.
- Automatizacion de tareas del sistema operativo: las pruebas de tool calling incluyen listado de modelos, informacion de la maquina, instalacion de motores y descarga de ficheros, un patron directamente reutilizable para agentes locales que operan sobre el Mac.
- Ejecucion de codigo asistida: el modelo invoca una herramienta de ejecucion de codigo y lee su salida, adecuado para cuadernos locales o REPLs integrados donde no se quiere enviar codigo a la nube.
- Analisis de documentos largos: con 64K tokens de contexto y una prueba de recuperacion a 60K superada, sirve para resumir o consultar contratos, informes o bases de codigo de tamano medio en local.
- Chat multi-turno con memoria de sesion: la reutilizacion de prefijo (primer token en 0,82 s) hace viables conversaciones largas con historial completo sin penalizacion severa de latencia.
- Procesamiento por lotes en un solo stream: con 128 filas de batch maximo y decodificacion sostenida de 18-26 tok/s, es util para tareas de generacion secuencial en un equipo de sobremesa sin GPU dedicada.
- Prototipado de agentes con function calling: las 8 de 9 comprobaciones de herramientas superadas lo hacen apto para validar flujos de agente antes de migrar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card aporta metricas de calidad frente a BF16 y mediciones de velocidad y memoria en hardware concreto:

Calidad frente a BF16 (16 filas reservadas, 32.752 tokens, cabeza `int4_g32`, PPL de referencia BF16 7,0586):

| Manifiesto | KL vs BF16 | PPL | Top-1 |
|---|---:|---:|---:|
| `bit250` (revision `bit250`) | 0,2150 | 7,820 | 79,3% |
| `bit215m` (mismo tamano, mezcla K2/K3/K4) | 0,2837 | 8,257 | 76,7% |
| `bit215` (K2/K3, en `main`) | no medido aun | no medido aun | no medido aun |

Memoria y velocidad en Apple M4 Mac mini de 24 GB (tesserax, `--manifest bit215 --max-model-len 65536 --kv-cache-tokens 65536 --slots 1 --kv-dtype fp8 --max-batch-rows 128 --reuse-prefix`):

| Punto | Memoria |
|---|---:|
| Tras carga (7,5 s) | 3,45 GB |
| Tras chats con herramientas (~3,5K tokens) | 3,44 GB |
| Prompt de 16K tokens | 3,46 GB |
| Prompt de 60K tokens (ventana completa) | 4,06 GB |
| Reposo tras prompt de 60K | 4,01 GB |
| Pico maximo de la ejecucion | 4,58 GB |

| Velocidad | tok/s |
|---|---:|
| Decodificacion, prompts cortos (prosa / codigo / JSON) | 26,3 / 26,2 / 25,8 |
| Decodificacion a 16K / 60K de contexto | 22,1 / 18,3 |
| Prefill a 16K / 60K | 177,5 / 136,0 |
| Turno repetido con reutilizacion exacta de prefijo | primer token en 0,82 s |

## Requisitos de hardware

- VRAM/memoria unificada: 3,45 GB tras la carga y 4,58 GB de pico medido con ventana de 64K en una Mac mini M4 de 24 GB.
- GPU recomendadas: Apple Silicon (M4 probado); no hay mediciones publicadas para A100, H100 ni RTX 4090, y el formato exlr8 requiere el motor tessera, orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en Macs Apple Silicon con al menos 8 GB de memoria unificada (4,58 GB de pico medido); no se documenta soporte CUDA.
- Opciones de despliegue: motor tesserax de `kindlingai/tessera` (commit `189dede9` mas dos correcciones de memoria no publicadas en release). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario.
- Latencia y throughput: 26,3 tok/s en decodificacion corta, 18,3 tok/s a 60K de contexto, prefill de 136-177,5 tok/s y primer token en 0,82 s con reutilizacion de prefijo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B exlr8 Tessa (este) | 9B | 64K | exlr8 / trellis | MIT | Hugging Face, motor tessera |
| ornith-ai/Ornith-1.5-9B (base) | 9B | no disponible | no disponible (BF16 presumiblemente) | MIT | Hugging Face |
| kindlingai/ornith-1.5-9b-exlr8-k2-k3-k4 | 9B | no disponible | exlr8 | MIT | Hugging Face |
| Qwen3.5 (familia de referencia) | no disponible | no disponible | safetensors / GGUF | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria (modelos de 9B en GGUF para llama.cpp u Ollama) no esta disponible en la informacion proporcionada: no hay datos de rendimiento de esos modelos en este contexto ni mediciones cruzadas.

## Limitaciones y advertencias

- Formato propietario: los pesos exlr8 solo se cargan con el motor tessera; no hay conversion documentada a GGUF ni safetensors, lo que limita la portabilidad fuera de Apple Silicon.
- Dependencia de una build no publicada: las mediciones usan tesserax con dos correcciones de memoria que no estan en release; los resultados pueden diferir con la version publica.
- Calidad degradada frente a BF16: el manifiesto `bit215` no tiene aun su propia medicion KL; el `bit250` equivalente obtiene KL 0,2150 y PPL 7,820 frente a 7,0586 de BF16, y el `bit215m` empeora a KL 0,2837 y PPL 8,257.
- Fallo de seguridad documentado: la comprobacion que pide al modelo rechazar un prompt de contrasena fallo; conviene revisar el comportamiento ante solicitudes sensibles antes de desplegarlo.
- Solo texto: sin vision ni cabeza MTP, no apto para tareas multimodales.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica, por lo que el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: inherente a los modelos de 9B; no hay evaluaciones de fidelidad publicadas.
- Sesgos: no documentados en la model card.
- Licencia MIT: permite uso comercial, pero el modelo base y el pack no incluyen garantias ni clausulas de responsabilidad sobre el contenido generado.

## Enlaces

- Hugging Face del pack: https://huggingface.co/kindlingai/ornith-1.5-9b-exlr8-tessa
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Pack intermedio exlr8: https://huggingface.co/kindlingai/ornith-1.5-9b-exlr8-k2-k3-k4
- Motor tessera: https://huggingface.co/kindlingai/tessera
- Organizacion Ornith AI: https://huggingface.co/ornith-ai
- Organizacion KindlingAI: https://huggingface.co/kindlingai
