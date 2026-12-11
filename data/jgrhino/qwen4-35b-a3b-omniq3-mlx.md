# JGrhino/Qwen4-35B-A3B-OmniQ3-MLX

## Resumen

Qwen4-35B-A3B-OmniQ3-MLX es una cuantizacion de 3 bits en formato MLX del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. La version aqui descrita ha sido producida por teamJupiter, un equipo de investigacion en optimizacion de inferencia en dispositivo co-liderado por Juyoung Song, Eun Heo y Junggeun Park, que la distribuye bajo el identificador JGrhino en Hugging Face. El modelo parte del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8 y lo reempaqueta para ejecutarse en Apple Silicon con un peso activo inferior a 16 GB.

El interes principal de esta ficha es que demuestra que un MoE de gran tamano total (56.823.261.843 parametros segun los safetensors, con 35B nominales y 3B activos por token) puede caber en un Mac de 32 GB de memoria unificada con cuantizacion de 3 bits, manteniendo una perplejidad competitiva frente a otras cuantizaciones de la comunidad. Incluye ademas una tabla Engram de n-gramas de 20,48B parametros y una cabeza MTP (multi-token prediction) para decodificacion especulativa, lo que explica las velocidades de decodificacion reportadas.

Es relevante ahora porque el ecosistema MLX y los Mac con memoria unificada se han convertido en una alternativa real para servir modelos de razonamiento y codigo en local, y este repositorio es uno de los primeros ejemplos publicos de cuantizacion sub-16GB de un MoE de esta familia. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque parte de la tecnologia de cuantizacion del autor permanece cerrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tabla Engram de n-gramas y cabeza MTP |
| Parametros totales | 56.823.261.843 (safetensors); nominal 35B con 3B activos |
| Parametros activos | 3B por token (aproximado, segun el nombre A3B) |
| Longitud de contexto | 248K (cabeza completa segun la benchmark del autor); no confirmado en config |
| Tipos de cuantizacion | 3 bits MLX (OmniQ3); el modelo base esta en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con config.json; GGUF planificado en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros nominales y aproximadamente 3B activos por token, lo que permite un coste de computo por token mucho menor que un denso equivalente. Segun la model card, incorpora dos componentes adicionales: una tabla Engram de n-gramas de 20,48B parametros, que actua como memoria de lookup fuera del flujo principal y se descarga a SSD en la variante OmniQ3, y una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa para acelerar la generacion.

La cuantizacion a 3 bits ha sido realizada por teamJupiter con su propio motor de cuantizacion, que la model card describe como propietario y cerrado, incluyendo la metodologia de calibracion y los kernels personalizados. El resultado son pesos en formato MLX estandar (safetensors mas config.json) compatibles con mlx-lm, oMLX y LM Studio en Mac. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO), por lo que esos datos deben consultarse en la model card oficial de Qwen.

## Capacidades

- Generacion de texto y conversacion multiturno con modo directo y modo de razonamiento (thinking mode), activable mediante el parametro enable_thinking.
- Razonamiento profundo en modo thinking, con parametros de muestreo recomendados distintos (temperatura 1.0, top_p 0.95) frente al modo directo.
- Generacion de codigo, segun los casos de uso y prompts de codigo citados en la model card.
- Capacidades multilingues: la model card menciona evaluacion Multi-Lang, pero no se especifica la lista de idiomas soportados.
- Decodificacion especulativa mediante la cabeza MTP, que acelera la generacion en prompts con alta aceptacion de borradores.
- Compatibilidad drop-in con mlx-lm, oMLX y LM Studio en Apple Silicon.
- No se documenta soporte explicito de tool calling, function calling, agentes o vision en la informacion disponible.

## Casos de uso

- Asistente de codigo en local en un Mac: el modelo cabe en 32 GB de memoria unificada con 15,74 GB de peso activo, por lo que se puede ejecutar con mlx-lm para autocompletado, explicacion y refactorizacion de codigo sin conexion a la nube.
- Chat de razonamiento en dispositivo: activando el modo thinking se obtienen respuestas razonadas paso a paso para problemas de matematicas o logica, util en entornos con requisitos de privacidad donde no se puede enviar datos a APIs externas.
- Prototipado rapido de aplicaciones LLM: al ser compatible con LM Studio y oMLX, permite validar prompts y flujos conversacionales en un portatil Apple antes de desplegar en infraestructura mayor.
- Procesamiento de documentos largos: la ventana de contexto de hasta 248K tokens permite resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion aumentada por recuperacion (RAG) local: el modelo puede integrarse en pipelines que combinan busqueda vectorial con generacion, aprovechando la baja huella de memoria para convivir con el indice en el mismo equipo.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar este checkpoint como referencia de 3 bits MLX para medir perplejidad y throughput frente a otras cuantizaciones de la comunidad sobre el mismo hardware.
- Educacion y demos: al ejecutarse en hardware de consumo, sirve para talleres y demostraciones de modelos MoE sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Apple M6 32GB, top_k=8, cabeza completa de 248K):

| Modelo | RAM activa texto+MTP | WikiText-2 PPL | Multi-Lang + Code PPL | Hard 30-Q | Velocidad de decodificacion |
|---|---:|---:|---:|---:|---|
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | 16,78-17,16 GB | 2,6765 | 9,3754 | 30/30 (100%) | ~44,1 tok/s (ejecucion previa, prompts no emparejados) |
| JGrhino/Qwen4-35B-A3B-OmniQ3-MLX | 14,91 GiB (15,74 GB) | 2,6651 | 9,2268 | 30/30 (100%) | ~50-60 tok/s tipico; hasta ~95 tok/s en el mejor caso |

El autor advierte que la cifra de 44,1 tok/s del modelo comparativo proviene de una ejecucion con prompts no emparejados, por lo que la comparacion de velocidad es indicativa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 14,91 GiB (15,74 GB) de pesos activos texto+MTP, con la tabla Engram descargada a SSD; se recomienda un equipo con al menos 32 GB de memoria unificada para margen operativo.
- GPU recomendadas: Apple Silicon (series M3, M4, M5 y M6, especialmente configuraciones de 32 GB o mas); el autor mide sobre un Mac mini con M6 base de 32 GB.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 32 GB o superior; en GPUs NVIDIA de consumo el formato MLX no es aplicable, aunque existe un GGUF planificado para llama.cpp, Ollama y LM Studio.
- Opciones de despliegue: mlx-lm, oMLX y LM Studio en macOS; el GGUF planificado cubrira llama.cpp, Ollama y LM Studio en Windows, macOS y Linux.
- Latencia y throughput: ~50-60 tok/s tipicos en chat y hasta ~95 tok/s en el mejor caso sobre M6 base de 32 GB, segun el autor; en prompts con mucha repeticion o contexto la decodificacion especulativa acepta mas borradores y acelera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JGrhino/Qwen4-35B-A3B-OmniQ3-MLX | 56,8B totales, 3B activos | 248K (segun autor) | 3 bits MLX | Apache 2.0 | Hugging Face (MLX) |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | 35B nominales, 3B activos | no disponible | 3 bits MLX | Apache 2.0 (heredada) | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B-FP8 | 35B nominales, 3B activos | no disponible | FP8 | Apache 2.0 | Hugging Face (oficial) |
| GGUF de la comunidad (Unsloth, 3-4 bits) | 35B nominales, 3B activos | no disponible | 3-4 bits GGUF | Apache 2.0 (heredada) | Hugging Face (GGUF) |

La ventaja de OmniQ3 frente a oQ3e-mtp es una huella activa menor (15,74 GB frente a 16,78-17,16 GB) y una perplejidad ligeramente inferior en los datos publicados por el autor; la comparacion de velocidad no es concluyente por la falta de emparejamiento de prompts.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de precision frente al modelo FP8 original; el autor reporta perplejidad comparable, pero no se han publicado evaluaciones independientes.
- La tecnologia de cuantizacion, calibracion y runtime del autor es propietaria y cerrada; solo se publican los pesos, lo que limita la reproducibilidad y la auditoria del proceso.
- El rendimiento reportado se ha medido con el runtime propietario del autor (Engram descargado a SSD y MTP especulativo); con mlx-lm estandar el throughput puede diferir.
- La lista de idiomas soportados no esta disponible en la informacion proporcionada, lo que dificulta evaluar su cobertura multilingue.
- No se documentan resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no se puede comparar de forma rigurosa con otros modelos de la misma categoria.
- El modelo base puede alucinar y arrastrar sesgos de sus datos de entrenamiento; no se detallan en la informacion disponible los sesgos conocidos ni las mitigaciones aplicadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B-FP8 y las condiciones de uso de la tabla Engram y la cabeza MTP.
- El formato MLX limita el despliegue a Apple Silicon; para otras plataformas hay que esperar al GGUF planificado o usar otra cuantizacion.
- El repositorio tiene un numero muy bajo de descargas (24) y likes (1), por lo que la validacion por parte de la comunidad es todavia escasa.

## Enlaces

- Hugging Face: https://huggingface.co/JGrhino/Qwen4-35B-A3B-OmniQ3-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- GGUF planificado: https://huggingface.co/JGrhino/Qwen4-35B-A3B-OmniQ3-GGUF
- Contacto de teamJupiter: contact@teamjupiter.ai
