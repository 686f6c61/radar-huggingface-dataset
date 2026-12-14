# cookieshake/ZETIC-Qwen4-35B-A3B-Korean-mlx-4bit

## Resumen

ZETIC-Qwen4-35B-A3B-Korean-mlx-4bit es una conversion a 4 bits en formato MLX del modelo ZETIC-ai/Qwen4-35B-A3B-Korean, publicada por el usuario cookieshake. El modelo base, desarrollado por ZETIC-ai, parte de la familia Qwen4 en su variante MoE (mezcla de expertos) y ha sido ajustado especificamente para coreano. Esta version cuantizada esta pensada para ejecutarse en hardware Apple Silicon mediante el framework MLX, reduciendo el peso del repositorio a 31,3 GB.

La relevancia de esta ficha es doble: por un lado documenta una variante de inferencia local para Mac, un nicho con pocas opciones dentro de la familia Qwen4; por otro, advierte de que el modelo aun no esta integrado de forma nativa en la version estable de mlx-lm, lo que obliga a usar la rama main y a remapear el tipo de modelo. La cuantizacion se realizo con `mlx_lm.convert` a 4 bits con group size 64, resultando en 4,505 bits por peso en modo affine.

La informacion publicada por el autor es escasa: no se detallan resultados de benchmarks, no se confirma la calidad mas alla de una unica prueba de generacion en coreano y no se especifican los idiomas soportados por el modelo base. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo qwen4_moe / qwen4_exp; detalles internos no disponibles |
| Parametros totales | 35B segun el nombre del modelo (recuento sin verificar) |
| Parametros activos | 3B segun el nombre del modelo (A3B); sin verificar |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64, modo affine (4,505 bits por peso) |
| Idiomas soportados | no disponibles (modelo base orientado a coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), mas tiktoken.model para el tokenizador |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE), identificado en los tags como qwen4_moe y remapeado internamente a qwen4_exp en mlx-lm. El nombre indica 35B parametros totales con 3B activos por token, aunque el autor de la ficha de Hugging Face no verifica ese recuento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El modelo base es una release etiquetada como "Model Soup 35%", lo que sugiere una fusion de pesos de varios checkpoints, pero no se detalla el procedimiento.

La conversion a MLX 4 bits se realizo con `mlx_lm.convert --q-bits 4 --q-group-size 64`, sin cambios en los pesos mas alla de la cuantizacion. El autor verifico la carga en un Mac Studio con 64 GB de memoria unificada usando mlx-lm main y comprobo una generacion en coreano con un unico prompt. No se aportan datos sobre decodificacion especulativa, atencion linear ni otras innovaciones tecnicas.

## Capacidades

- Generacion de texto en coreano: el autor verifico una respuesta fluida a un prompt sobre la capital de Corea del Sur.
- Generacion de texto multilingue: no confirmada; los idiomas soportados no estan disponibles.
- Razonamiento y codigo: no documentados en la informacion proporcionada.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (vision, audio): no documentadas.
- Modo thinking: no documentado.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX 4 bits permite cargar el modelo en un Mac con memoria unificada suficiente (el autor lo probo en un Mac Studio de 64 GB), util para desarrollo y pruebas sin GPU dedicada.
- Prototipado de asistentes en coreano: el modelo base esta ajustado para coreano, por lo que sirve para validar flujos conversacionales en ese idioma antes de pasar a produccion.
- Experimentacion con arquitecturas MoE: al ser una variante cuantizada de un MoE de 35B con 3B activos, es adecuado para estudiar el comportamiento de modelos dispersos en hardware de consumo.
- Evaluacion comparativa de cuantizaciones: permite medir la perdida de calidad de la cuantizacion 4 bits frente al modelo base en tareas controladas.
- Docencia e investigacion en NLP coreano: util como punto de partida para experimentos con modelos de gran tamano en un entorno local.
- Despliegue de bajo coste en macOS: para equipos que ya trabajan en el ecosistema Apple y quieren evitar infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha verificado resultados de benchmarks ni la calidad de salida mas alla de una unica prueba de generacion en coreano.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 31,3 GB en formato MLX 4 bits, por lo que se necesita memoria unificada o VRAM suficiente para cargar esos pesos mas el overhead de inferencia.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor lo probo en un Mac Studio de 64 GB.
- Compatibilidad con GPU de consumo: no confirmada para tarjetas NVIDIA; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm main (no la version estable), con remapeo de `qwen4_moe` a `qwen4_exp`; requiere `tiktoken` y `xgrammar`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZETIC-Qwen4-35B-A3B-Korean-mlx-4bit | 35B (3B activos, sin verificar) | no disponible | Apache-2.0 | MLX safetensors 4 bits | Conversion local para Apple Silicon |
| ZETIC-ai/Qwen4-35B-A3B-Korean (base) | 35B (3B activos, sin verificar) | no disponible | Apache-2.0 | safetensors | Pesos originales sin cuantizar |
| Otras variantes Qwen4 MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados |

## Limitaciones y advertencias

- La calidad del modelo solo se ha verificado con un unico prompt en coreano; no hay evaluacion sistematica.
- No se han publicado benchmarks, por lo que el rendimiento real frente al modelo base es desconocido.
- El tipo de modelo `qwen4_moe` no esta registrado en la version estable de mlx-lm; es necesario usar la rama main y aplicar un remapeo manual.
- El tokenizador requiere dependencias adicionales (`tiktoken`, `xgrammar`) y `trust_remote_code=True`.
- Los idiomas soportados no estan documentados; el ajuste del modelo base es para coreano.
- El recuento de parametros del nombre (35B totales, 3B activos) no esta verificado por el autor de la conversion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base.
- El autor no garantiza la calidad de salida mas alla de la prueba inicial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cookieshake/ZETIC-Qwen4-35B-A3B-Korean-mlx-4bit
- Modelo base: https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean
