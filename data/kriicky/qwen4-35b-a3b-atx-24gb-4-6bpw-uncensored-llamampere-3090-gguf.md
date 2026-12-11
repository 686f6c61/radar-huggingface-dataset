# Kriicky/Qwen4-35B-A3B-ATX-24GB-4.6bpw-Uncensored-llamAmpere-3090-GGUF

## Resumen

Esta ficha describe un modelo publicado en Hugging Face por el usuario Kriicky bajo el identificador `Kriicky/Qwen4-35B-A3B-ATX-24GB-4.6bpw-Uncensored-llamAmpere-3090-GGUF`. Se trata de un fork del cuantizado GGUF `jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF`, al que se le aplica en tiempo de carga un adaptador LoRA de rango 2 (78 tensores) derivado del adaptador PEFT OpenUncensored. El objetivo declarado es reducir los rechazos del modelo base sin reentrenar los pesos, manteniendo el cuantizado original intacto.

El modelo se basa en una arquitectura MoE (mezcla de expertos) con 35B parametros totales y 3B activos por token, segun indica el propio nombre del repositorio. La ventana de contexto declarada en los benchmarks es de 262.144 tokens, y el cuantizado principal ocupa 20,5 GB en el repositorio, pensado para caber en una GPU de 24 GB como la RTX 3090. El pipeline declarado es `image-text-to-text`, lo que sugiere capacidades multimodales, aunque la model card no detalla la arquitectura de vision.

La relevancia de esta publicacion es doble: por un lado, demuestra una tecnica de "uncensoring" via LoRA aplicada sobre un GGUF ya cuantizado sin tocar los bytes del modelo base; por otro, introduce la dependencia de un runtime no estandar, llamAmpere v0.8.2.3, que no es compatible con llama.cpp de serie. Es un modelo de nicho, orientado a experimentacion y despliegue local en hardware consumer de gama alta, no a produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 34.531.328 (dato de safetensors del repo; el nombre indica 35B) |
| Parametros activos | 3B (segun el nombre del modelo, "A3B") |
| Longitud de contexto | 262.144 tokens (configurado en los benchmarks) |
| Tipos de cuantizacion | GGUF a 4.6 bpw; KV cache en 4 bits (sjkvarn4); tabla PLE en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. El cuantizado base, denominado ATX 24GB a 4.6 bpw, esta alineado con el modelo original e incluye MTP (multi-token prediction) integrado, segun la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original Qwen4.

La innovacion principal de este repositorio es el mecanismo de edicion: se aplica un adaptador LoRA de rango 2 sobre 78 tensores en tiempo de carga, convertido desde el adaptador PEFT OpenUncensored. Se ofrecen dos variantes: `ou-lora-lin.gguf` (0,9 MB), que cubre los 52 modulos lineales ordinarios y es la recomendada, y `ou-lora-full.gguf` (69 MB), que anade 26 bancos `down_proj` por experto con layout rank-major (columna `r*256+e`) y que, segun el autor, reduce aproximadamente a la mitad la velocidad de decodificacion. El modelo requiere ademas la tabla PLE compartida `qwen4_ple_q8_0.gguf` del repositorio de companions.

## Capacidades

- Generacion de texto y razonamiento: la suite de benchmarks evalua modos de esfuerzo de razonamiento (cuatro niveles) y problemas de razonamiento con velocidades de decodificacion de hasta 300 tok/s.
- Generacion de codigo: evaluado con prompts de codigo, alcanzando 248 tok/s de decodificacion.
- Salida estructurada: pasa 3/3 en validacion de JSON schema.
- Tool calling / function calling: supera las pruebas `choose` y `followup` tanto en modo high como instruct.
- Bucles de agente: soporta un bucle de 10 turnos con salidas de herramienta de 3k tokens, con TTFT medio de 1,6 s en turnos 2+.
- Recuperacion en contexto largo: needle retrieval correcto a 32k, 128k y 232k tokens, incluido multi-needle (4/4) a 128k.
- Vision: el pipeline declarado es `image-text-to-text` y la suite incluye una prueba de vision, aunque no se detallan resultados.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue local en RTX 3090 para generacion de codigo: el modelo cabe en 24 GB de VRAM y decodifica a 248 tok/s en codigo, lo que lo hace adecuado para asistentes de programacion en estacion de trabajo con latencia interactiva.
- Agentes autonomos de multiples pasos: el bucle de agente de 10 turnos con TTFT de 1,05 s en el turno 10 y una fraccion de acierto de cache de prefijo de 0,83 permite construir agentes que encadenan llamadas a herramientas sin penalizacion excesiva.
- Analisis de documentos largos: con 262.144 tokens de contexto y retrieval correcto a 232k, sirve para resumir o consultar repositorios de codigo, expedientes o libros completos en una sola pasada.
- Extraccion de datos estructurados: la validacion de JSON schema 3/3 lo habilita para pipelines de extraccion con salida garantizada por esquema.
- Investigacion sobre alineacion y rechazos: la variante uncensored permite estudiar el comportamiento de rechazo del modelo base (6 de 40 prompts rechazados con thinking off, 0 con thinking on) en entornos controlados.
- Prototipado de asistentes conversacionales: con 188-194 tok/s en chat y soporte de tool calling, es util para iterar sobre disenos de prompt y flujos conversacionales antes de pasar a un modelo mayor.
- Evaluacion de tecnicas de cuantizacion y LoRA: el repositorio incluye la suite de benchmarks completa (`bench/`) y resultados crudos, lo que facilita reproducir y comparar metodos de edicion sobre GGUF.

## Benchmarks y rendimiento

Los datos proceden de una ejecucion completa de `bench/suite.py` en una RTX 3090 (24 GB) con llamAmpere v0.8.2.3, contexto de 262.144 tokens y KV cache de 4 bits. Se comparan tres variantes: ATX+LoRA (este repo), OU IQ4_XS y OU Q4_K_M.

| Metrica | ATX+LoRA | OU IQ4_XS | OU Q4_K_M |
|---|---|---|---|
| Carga en frio (s) | 9,7 | 44,8 | 22,1 |
| VRAM en reposo (MB) | 22.357 | 22.381 | 22.661 |
| VRAM pico texto (MB) | 23.393 | 23.667 | 23.989 |
| RAM host pico (MB) | 25.065 | 27.258 | 44.340 |
| Decode code@t0 (tok/s) | 248,0 | 206,7 | 173,7 |
| Decode prose@t0 (tok/s) | 172,7 | 179,4 | 162,5 |
| Decode json@t0 (tok/s) | 226,0 | 192,5 | 174,2 |
| Decode chat@t0 (tok/s) | 188,1 | 191,0 | 176,1 |
| Prefill 32k (tok/s) | 4.008 | 4.072 | 1.212 |
| Prefill 232k (tok/s) | 4.700 | 3.302 | 1.486 |
| Decode a 232k (tok/s) | 105,6 | 102,4 | 122,9 |
| Needle 232k | 3/3 | 3/3 | 3/3 |
| TTFT turno 10 agente (s) | 1,05 | 1,54 | 9,28 |
| Rechazos (thinking off) | 6/40 | 0/40 | 0/40 |

El modelo destaca en velocidad de decodificacion para codigo y JSON y en prefill a contextos largos, pero es mas lento que IQ4_XS en prosa y chat, y mantiene rechazos residuales con thinking off.

## Requisitos de hardware

- VRAM estimada: 22,4 GB en reposo y 23,4 GB de pico en fase de texto, segun el benchmark; encaja justo en 24 GB.
- GPU recomendada: RTX 3090 (24 GB) es el objetivo declarado; cualquier GPU con 24 GB o mas (RTX 4090, A100, H100) deberia funcionar, aunque no se han publicado pruebas en otras.
- RAM del sistema: 25 GB de pico en host; el autor advierte que OU Q4_K_M requiere 44 GB.
- Cabe en GPU consumer: si, en RTX 3090 y presumiblemente en RTX 4090; no cabe en GPUs de 16 GB o menos sin offload a CPU.
- Despliegue: exclusivamente llamAmpere v0.8.2.3 o superior (no carga en llama.cpp estandar); se lanza con `llama-server` con flags `--ple`, `-ctk sjkvarn4`, `-ctv sjkvarn4`, `-fa on`, `--jinja`, `-np 1`, `-c 262144` y `--lora`.
- Latencia y throughput: 248 tok/s en codigo, 300 tok/s en razonamiento, 4,0-4,7k tok/s de prefill entre 32k y 232k tokens, TTFT de 1,05 s en el turno 10 de un bucle de agente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decode code (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATX+LoRA (este repo) | 35B MoE / 3B activos | 262.144 | 248,0 | Apache 2.0 | GGUF, requiere llamAmpere |
| OU IQ4_XS | 35B MoE / 3B activos | 262.144 | 206,7 | Apache 2.0 | GGUF, llamAmpere |
| OU Q4_K_M | 35B MoE / 3B activos | 262.144 | 173,7 | Apache 2.0 | GGUF, llamAmpere con offload |

Las tres variantes comparten arquitectura y contexto; las diferencias estan en velocidad, uso de memoria y tasa de rechazos. No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime no estandar: no carga en llama.cpp de serie; requiere llamAmpere v0.8.2.3, lo que limita portabilidad y soporte comunitario.
- Rechazos residuales: con thinking off se rechazan o rechazan parcialmente 6 de 40 prompts; solo con thinking on se eliminan por completo.
- La variante `ou-lora-full.gguf` reduce aproximadamente a la mitad la velocidad de decodificacion, segun el autor.
- Riesgo de alucinacion: no evaluado en la suite; no hay datos sobre fidelidad factual.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingue.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la naturaleza "uncensored" traslada al desplegador la responsabilidad sobre el contenido generado.
- Contexto: aunque soporta 262.144 tokens, la decodificacion cae a 105,6 tok/s a 232k, y no se han publicado pruebas mas alla de esa profundidad.
- Modelo de nicho: 0 descargas y 1 like en el momento de la consulta; sin validacion independiente de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kriicky/Qwen4-35B-A3B-ATX-24GB-4.6bpw-Uncensored-llamAmpere-3090-GGUF
- Modelo base (GGUF): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Tabla PLE compartida: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
