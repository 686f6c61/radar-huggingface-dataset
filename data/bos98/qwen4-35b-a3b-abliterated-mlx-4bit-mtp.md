# bos98/Qwen4-35B-A3B-Abliterated-MLX-4bit-MTP

## Resumen

Qwen4-35B-A3B-Abliterated-MLX-4bit-MTP es una version modificada del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba. El autor de esta ficha, bos98, ha aplicado tres transformaciones sobre los pesos originales: una cuantizacion a 4 bits en formato MLX con cuantizacion afina por grupos de 64, una tecnica de abliteration que elimina el circuito de rechazo duro mediante ortogonalizacion de 36 tensores frente a la direccion de refusal, y la reincorporacion de la cabeza MTP (multi-token prediction) para decodificacion especulativa.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware Apple Silicon con memoria unificada, manteniendo capacidades de vision y tool calling. La relevancia actual radica en que las conversiones estandar a MLX descartan silenciosamente los tensores MTP y, en muchas ocasiones, la torre de vision, lo que rompe la decodificacion especulativa y las capacidades multimodales. Esta build restaura ambos componentes y los verifica en ejecucion.

El checkpoint ocupa 32,6 GB en disco, declara 56.823.261.843 parametros totales en safetensors y se distribuye bajo licencia Apache-2.0. Esta pensado para ejecutarse en oMLX, Splash o mlx-vlm sobre Apple Silicon con al menos 32 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (model_type: qwen4_moe) con torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero no se detalla en la informacion) |
| Longitud de contexto | 262.144 tokens en oMLX; 131.072 en el ejemplo de Splash |
| Tipos de cuantizacion | 4-bit afina grupo 64 uniforme; gates del router (mlp.gate, shared_expert_gate) en 8-bit; cabeza MTP en 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (8 shards) para MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con modulo de vision integrado (hereda el formato de contenido Qwen-VL) y una cabeza de prediccion multi-token (MTP) que habilita decodificacion especulativa Lightning-MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion de esta build es puramente post-entrenamiento y algebraica. La abliteration se aplico ortogonalizando las filas de escritura residual de 36 tensores (o_proj, out_proj y down_proj de expertos MoE en las capas 7 a 28) contra la direccion de rechazo con una intensidad de 0,7, sin fine-tuning ni datos nuevos. Ademas, se reinserto el modulo MTP completo (cuantizado, con el gate del router excluido de la cuantizacion) y se preservaron los 333 tensores de la torre de vision. Tambien se restauraron los ficheros de tokenizer originales para que los tokens especiales se codifiquen correctamente y la plantilla de chat nativa permanezca intacta.

## Capacidades

- Generacion de texto conversacional con plantilla de chat nativa Qwen.
- Razonamiento y generacion de codigo en Python, TypeScript, Rust, Next.js y AWS (validado con baterias de test automatizadas).
- Vision: la torre de vision esta preservada y operativa, con formato de partes de contenido Qwen-VL.
- Tool calling / function calling en estilo OpenAI estricto, con finalizacion tool_calls y argumentos validos (verificado).
- Decodificacion especulativa mediante la cabeza MTP embebida, con una tasa de aceptacion de borradores del ~63% en prosa y codigo.
- Respuestas directas en dominios de zona gris (seguridad, farmacologia, recuperacion de contrasenas) tras la abliteration, manteniendo capacidad de decir "no lo se".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon: el modelo cabe en equipos con 32 GB de memoria unificada para texto y 48 GB recomendados para contextos de 100k o mas, lo que permite ejecutar un MoE de gran tamano en un Mac Studio o MacBook Pro de gama alta sin GPU dedicada.
- Generacion de codigo en produccion: validado con pruebas estrictas de tsc con puertas @ts-expect-error, node --test y cargo test, lo que lo hace adecuado para pipelines de CI/CD que requieran generacion de codigo verificable.
- Asistentes de desarrollo con tool calling: la finalizacion estricta de tool_calls en estilo OpenAI permite integrarlo en agentes que invocan APIs, ejecutan comandos o consultan servicios externos.
- Analisis de documentos con vision: al conservar la torre de vision, puede procesar imagenes y diagramas junto a texto, util para revision de capturas, diagramas de arquitectura o documentacion escaneada.
- Servicio de inferencia de baja latencia en local: con 203-257 tok/s en oMLX y 295-386 tok/s en Splash sobre un M5 Ultra, es viable para prototipado interactivo y tareas de generacion en tiempo real.
- Investigacion sobre alineacion y refusal: la abliteration documentada con intensidad 0,7 y la retencion del ~30% del gap de activacion lo convierten en una herramienta para estudiar el circuito de rechazo en modelos MoE.
- Escenarios de recuperacion de contexto largo: con 262k tokens de contexto en oMLX, adecuado para analisis de repositorios completos o conversaciones multi-turno extensas.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Bateria de codigo ciega (40 ejecuciones, 2 baterias de 20) | El modelo de comparacion gano 2 de 40; cero diferencias en correccion de codigo ejecutado |
| Tasa de aceptacion de borradores MTP | ~63% en prosa y codigo |
| Rechazos duros en conjunto de sondas de zona gris | 0 |
| Retencion del gap de activacion (soft hedging) | ~30% |

Rendimiento de velocidad (M5 Ultra, GPU de 80 nucleos, 512 GB RAM, KV int8):

| Configuracion | Decodificacion | Prefill (37k, en frio) |
|---|---|---|
| oMLX (262k contexto, MTP activo) | 203-257 tok/s en caliente | ~8.5k tok/s |
| Splash 1.7.6 standalone (128k, borrador DFlash2) | 295-386 tok/s | 7.3-8.5k tok/s |
| Referencia: Qwen3.8-Flash-Next Q8 (mismo equipo) | 125-151 tok/s | ~9.5k tok/s |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: minimo 32 GB para uso de texto; 48 GB recomendados para contextos de 100k o mas (el KV en 4 bits ayuda considerablemente).
- Hardware: Apple Silicon con soporte MLX (serie M). El benchmark se realizo en un M5 Ultra con GPU de 80 nucleos y 512 GB de RAM.
- No es compatible con GPUs NVIDIA ni con CUDA; requiere el stack MLX.
- Software: `pip install mlx-vlm` (version >= 0.8.3, con el paquete de modelo qwen4_moe).
- Motores de despliegue: oMLX (deteccion automatica de la cabeza MTP embebida) y Splash 1.7.6 (con borrador DFlash2 y KV int8). Tambien admite carga directa con mlx-vlm (`mlx_vlm.load` / `generate`).
- Latencia y throughput: ver tabla de benchmarks; en oMLX se observan 203-257 tok/s en decodificacion y ~8.5k tok/s de prefill en frio para 37k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-MLX-4bit-MTP (este) | 56,8B totales | 262k (oMLX) | Apache-2.0 | MLX / Apple Silicon | Vision y MTP preservados, abliterated |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo original sin abliteration ni cuantizacion MLX |
| mlx-community/Qwen4-35B-A3B-4bit | no disponible | no disponible | Apache-2.0 | MLX / Apple Silicon | Receta de cuantizacion de referencia; sin exclusiones, descarta MTP y posiblemente vision |
| Qwen3.8-Flash-Next Q8 (referencia de velocidad) | no disponible | no disponible | no disponible | no disponible | Usado como referencia de rendimiento en el mismo equipo |

## Limitaciones y advertencias

- La abliteration reduce los rechazos tambien en dominios sensibles para la seguridad (medicina, derecho, seguridad informatica); la evidencia de benchmark cubre solo codigo, no esas areas.
- La cuantizacion a 4 bits introduce un delta de perplejidad de aproximadamente +0,4% frente a BF16; no es un sustituto exacto del modelo en BF16.
- La cabeza MTP esta cuantizada a 4 bits; la tasa de aceptacion (~63%) varia segun el dominio.
- Riesgo de alucinacion inherente al modelo base, no evaluado en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Requiere exclusivamente hardware Apple Silicon con MLX; no hay soporte CUDA ni GGUF.
- La licencia Apache-2.0 permite uso comercial, pero el autor declina cualquier responsabilidad sobre el uso.
- El modelo esta pensado para entornos controlados; el autor advierte explicitamente que no asume responsabilidad por el uso que se haga de el.

## Enlaces

- Hugging Face: https://huggingface.co/bos98/Qwen4-35B-A3B-Abliterated-MLX-4bit-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de cuantizacion de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Borrador DFlash2 para Splash: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
