# linjian257/DFLASH3-NB

## Resumen

DFLASH3-NB es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por el usuario linjian257, que se utiliza junto al modelo objetivo Qwen4-35B-A3B. No es un modelo de chat autonomo: propone tokens candidatos que el modelo objetivo verifica, acelerando la generacion sin alterar el resultado final del modelo grande. Su especialidad son las tareas de generacion de texto estructurado, en particular nombres de funciones y argumentos JSON dentro de flujos de tool calling.

El checkpoint contiene 395.158.784 parametros en BF16 y safetensors, con un tamano de repositorio de 0,8 GB. La arquitectura sigue el formato `DFlash2DraftModel` y sus pesos y configuracion son versiones modificadas de RadixArk/Qwen4-35B-A3B-Dflash2, distribuidos bajo licencia Apache 2.0. Es relevante ahora porque los flujos de agentes y tool calling dominan las cargas de trabajo de inferencia, y un borrador especializado puede mejorar el throughput percibido en esas cargas cuando se combina con un motor compatible como RUST-SPLASH o SEP-SPLASH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model para decodificacion especulativa, formato `DFlash2DraftModel` (arquitectura base no detallada en la model card) |
| Parametros totales | 395.158.784 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (la determina el modelo objetivo y el runtime) |
| Tipos de cuantizacion | No especificados en el repositorio; los pesos se distribuyen en BF16 |
| Idiomas soportados | No disponible (se usan el tokenizer y el chat template del modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16; fichero `DFLASH3-NB.safetensors` de 790.326.456 bytes) |

## Arquitectura y entrenamiento

DFLASH3-NB actua como modelo auxiliar de decodificacion especulativa: genera propuestas de tokens que el modelo objetivo Qwen4-35B-A3B valida en cada ronda de verificacion. La model card no detalla la arquitectura interna del borrador ni si emplea tree attention u otras variantes; se limita a indicar que es compatible con el formato `DFlash2DraftModel`. Los pesos y la configuracion derivan de RadixArk/Qwen4-35B-A3B-Dflash2, con modificaciones realizadas por el autor.

No se han publicado datos de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO) ni innovaciones tecnicas concretas mas alla del propio esquema de borrador y verificacion. La model card enfatiza que el modelo esta orientado a texto estructurado, especialmente nombres de funciones y argumentos JSON, y que las pruebas de los autores se centraron en throughput simulado de tool calling en Windows.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa en conjunto con Qwen4-35B-A3B.
- Generacion de texto estructurado, con enfasis en nombres de funciones y argumentos JSON.
- Soporte de tool calling y function calling de forma indirecta: el borrador acelera la propuesta de llamadas y el objetivo valida la salida.
- Soporte de agentes y razonamiento multi-paso, en la medida en que el modelo objetivo lo soporte.
- Capacidades multilingues: no disponibles de forma independiente; dependen del tokenizer y del modelo objetivo.
- No es un modelo autonomo: no puede servir respuestas de chat por si solo, requiere un modelo objetivo compatible y un motor que soporte decodificacion especulativa.

## Casos de uso

- Aceleracion de pipelines de tool calling en agentes: se empareja con Qwen4-35B-A3B en RUST-SPLASH o SEP-SPLASH; el borrador propone nombres de funciones y argumentos JSON, y el objetivo verifica cada ronda. Adecuado porque los autores midieron su mayor throughput simulado de tool calling con este borrador.
- Generacion de JSON estricto para integraciones de API: en escenarios donde el modelo debe emitir parametros estructurados, el borrador reduce el numero de rondas necesarias para completar la llamada, siempre que la tasa de aceptacion sea alta.
- Asistentes on-premise en Windows o Linux con NVIDIA CUDA: despliegue local con un GGUF de Qwen4-35B-A3B como objetivo y el borrador en safetensors, sin salida a la nube.
- Prototipos de agentes para automatizacion interna: permite iterar sobre prompts y funciones masrapido manteniendo el objetivo Qwen4-35B-A3B sin cambios en la logica de la aplicacion.
- Servicios con requisitos de privacidad: al ejecutarse en una estacion RTX 4090 D 48 GB (perfil de SEP-SPLASH), permite tool calling en entornos donde no se puede usar API externa.
- Evaluacion comparativa de politicas de decodificacion especulativa: util como borrador candidato en benchmarks frente a DFlash2 y Tree-DFlash2 en los repositorios de los autores.
- Clientes en Mac que consumen una API remota: el host Windows o Linux ejecuta el borrador y el objetivo, y el portatil solo actua como cliente; util en equipos heterogeneos dentro de un mismo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible con metricas estandar (MMLU, HumanEval, GSM8K u otras). La model card solo remite a tablas de throughput simulado de tool calling en Windows para DFlash2, DFLASH3-NB y Tree-DFlash2 en los repositorios RUST-SPLASH y SEP-SPLASH, donde DFLASH3-NB obtiene el mayor throughput simulado, sin cifras reproducidas en este documento.

| Referencia | Resultado reportado |
|---|---|
| RUST-SPLASH, Q4 drafts | DFLASH3-NB primero en throughput simulado de tool calling (cifras no disponibles aqui) |
| SEP-SPLASH, Q4 drafts | DFLASH3-NB primero en throughput simulado de tool calling (cifras no disponibles aqui) |

## Requisitos de hardware

- VRAM estimada para el borrador: en BF16, los 395,1 M de parametros ocupan aproximadamente 0,8 GB; el modelo objetivo Qwen4-35B-A3B es el que domina el consumo total de memoria.
- GPU recomendadas: NVIDIA CUDA para Windows o Linux; SEP-SPLASH esta orientado a la RTX 4090 D de 48 GB.
- En consumer GPU: el borrador por si solo cabe en practicamente cualquier GPU moderna, pero requiere un objetivo Qwen4-35B-A3B, por lo que el conjunto necesita mucha mas memoria que un modelo de 0,4 B.
- En Apple silicon Mac: usar la variante DFLASH3-NB-MLX con un objetivo MLX y oMLX; este checkpoint safetensors no es el adecuado para esa ruta.
- Opciones de despliegue: RUST-SPLASH y SEP-SPLASH con un objetivo GGUF de Qwen4-35B-A3B; oMLX con la variante MLX en Mac. vLLM, llama.cpp, TGI y Ollama no aparecen como soporte confirmado en la model card.
- Latencia y throughput: no disponibles de forma cuantitativa; dependen del prompt, del muestreo, del hardware y de la tasa de aceptacion del borrador. Las mediciones de los autores excluyen la ejecucion de herramientas externas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFLASH3-NB | 395,1 M | No disponible | Borrador para Qwen4-35B-A3B | Apache 2.0 | Hugging Face (safetensors) y variante MLX |
| DFlash2 | No disponible | No disponible | Borrador para Qwen4-35B-A3B | No disponible | Referenciado en los benchmarks de RUST-SPLASH y SEP-SPLASH |
| Tree-DFlash2 | No disponible | No disponible | Borrador para Qwen4-35B-A3B | No disponible | Referenciado en los benchmarks de RUST-SPLASH y SEP-SPLASH |
| DFLASH3-NB-MLX | No disponible | No disponible | Borrador para Qwen4-35B-A3B en MLX | Apache 2.0 (según repositorio) | Hugging Face (variante MLX para Apple silicon) |

## Limitaciones y advertencias

- No es un modelo autonomo: sin un objetivo Qwen4-35B-A3B y un motor con soporte de decodificacion especulativa no genera respuestas utiles.
- Sesgos y riesgos de alucinacion del borrador no disponibles de forma independiente; las salidas finales las determina el modelo objetivo, por lo que los riesgos de contenido son los del objetivo.
- Los idiomas soportados dependen del tokenizer y del chat template del objetivo; no estan declarados en este repositorio.
- Contexto y tipos de entrada dependen del objetivo y del runtime, no de este checkpoint.
- El rendimiento en produccion depende de la tasa de aceptacion; la model card recomienda comparar latencia de extremo a extremo con los mismos prompts.
- En tool calling, la model card recomienda validar siempre nombres de funciones, argumentos y permisos en la aplicacion antes de ejecutar herramientas; el borrador solo acelera la propuesta, no garantiza correccion semantica.
- Licencia Apache 2.0 con atribucion a RadixArk por los pesos base; el modelo objetivo Qwen4-35B-A3B se distribuye por separado y puede tener su propia licencia.
- Los benchmarks publicados por los autores miden throughput simulado en Windows y excluyen la ejecucion real de herramientas externas; no son una medida directa de latencia de extremo a extremo en produccion.
- Existen restricciones de compatibilidad de ficheros: `config.json`, `model.safetensors.index.json` y `DFLASH3-NB.safetensors` deben mantenerse juntos; si un loader exige `model.safetensors`, debe copiarse aparte.
- Integridad verificable: SHA-256 de `DFLASH3-NB.safetensors` es `826809f83a81f793e33abf1e5be28f3172465dd02d6a41642c4f5e66d40897c5`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/linjian257/DFLASH3-NB
- Variante MLX: https://huggingface.co/linjian257/DFLASH3-NB-MLX
- Modelo base de los pesos: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- RUST-SPLASH: https://github.com/linjian-ufo/RUST-SPLASH
- RUST-SPLASH, benchmarks Q4: https://github.com/linjian-ufo/RUST-SPLASH/blob/main/benchmarks/q4-drafts.md
- SEP-SPLASH: https://github.com/linjian-ufo/SEP-SPLASH
- SEP-SPLASH, benchmarks Q4: https://github.com/linjian-ufo/SEP-SPLASH/blob/main/benchmarks/q4-drafts.md
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
