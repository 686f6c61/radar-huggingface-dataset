# basecompute/Qwen4-35B-A3B-BaseQuant-V1

## Resumen

Qwen4-35B-A3B-BaseQuant-V1 es una distribucion cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario basecompute. Se ofrece en dos formatos: un archivo GGUF para llama.cpp y un paquete `.base` para el runtime baseRT. El modelo base es un MoE (Mixture of Experts) de 35B parametros totales con aproximadamente 3B activos por token, segun indica el nombre del modelo.

El repositorio incluye pesos cuantizados con un nivel de fidelidad superior al cuantizador de referencia Unsloth `UD-Q4_K_XL`, medido mediante divergencia KL frente al modelo BF16 en texto de validacion. Esta orientado a desarrolladores que necesitan ejecutar el modelo en hardware con VRAM limitada manteniendo una degradacion minima respecto al modelo original.

La relevancia actual radica en que permite desplegar un modelo de 35B parametros en GPU de consumo (24,48 GB en GPU para la variante Medium) con soporte de decodificacion especulativa mediante cabezales MTP actualizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun nombre del modelo y modelo base |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | ~3B (segun nombre del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | GGUF cuantizado (variante Medium) y `.base` para baseRT; nivel de cuantizacion exacto no especificado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF y `.base` (baseRT) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35B parametros totales y aproximadamente 3B activos, segun la nomenclatura del modelo. Los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, cifra que no coincide con la denominacion 35B del modelo base; no se dispone de informacion adicional que explique esta discrepancia.

BaseQuant-V1 es una cuantizacion post-entrenamiento, no un reentrenamiento. El autor reporta que los pesos cuantizados se comparan frente al modelo BF16 mediante divergencia KL de la distribucion del siguiente token sobre 29.154 tokens de texto de validacion repartidos en nueve categorias. No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO del modelo base en la informacion proporcionada. Los cabezales MTP (Multi-Token Prediction) para decodificacion especulativa fueron actualizados conforme a la revision `c93e56b` publicada por Qwen el 7 de diciembre.

## Capacidades

- Generacion de texto conversacional (tag `conversational` y `text-generation`).
- Razonamiento y matematicas, evidenciado por las categorias de evaluacion Math y Research.
- Generacion de codigo, con categoria Code evaluada en la tabla de precision.
- Soporte de contexto largo, con categoria Long context evaluada.
- Capacidades multilingues, con categoria Multilingual evaluada.
- Uso de herramientas (tool use), con categoria Tool use evaluada.
- Decodificacion especulativa mediante cabezales MTP para acelerar la inferencia.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se confirma soporte de vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en produccion: el modelo puede gestionar conversaciones multi-turno con una ventana configurada de 32.768 tokens (segun el ejemplo de uso con `-c 32768`), lo que permite mantener contexto extenso en atencion al cliente o asistentes tecnicos.
- Generacion de codigo asistida: la categoria Code muestra una divergencia KL de 0,01723 (formato `.base`) y 0,01916 (GGUF) frente al BF16, lo que indica fidelidad alta en este dominio; es adecuado para autocompletado y generacion de funciones en IDE.
- Razonamiento matematico: la categoria Math presenta una de las divergencias mas bajas (0,01210 en `.base`), lo que lo hace apto para resolucion de problemas y tutoria matematica.
- Agentes con uso de herramientas: la categoria Tool use muestra KL de 0,00917 en GGUF, la mas baja de la tabla, lo que respalda su uso en pipelines de function calling y agentes multi-paso.
- Traduccion y procesamiento multilingue: la categoria Multilingual (KL 0,01293 en GGUF) indica que la cuantizacion preserva el comportamiento multilingue del modelo base.
- Despliegue en GPU de consumo: con 24,48 GB en GPU para la variante Medium, puede ejecutarse en una RTX 4090 de 24 GB o similar mediante llama.cpp con `-ngl 99`, habilitando prototipado local de un modelo de 35B parametros.
- Aceleracion mediante decodificacion especulativa: los cabezales MTP incluidos permiten reducir latencia en entornos de inferencia con llama.cpp o baseRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica una tabla de divergencia KL frente al modelo BF16 sobre 29.154 tokens de texto de validacion (menor es mejor):

| Categoria | Tokens | BaseQuant `.gguf` | BaseQuant `.base` | Unsloth `UD-Q4_K_XL` |
|---|---:|---:|---:|---:|
| Chat | 2.819 | 0,03718 | 0,03856 | 0,04434 |
| Code | 2.877 | 0,01916 | 0,01723 | 0,02267 |
| Long context | 2.048 | 0,01990 | 0,02134 | 0,02033 |
| Math | 4.608 | 0,01285 | 0,01210 | 0,01240 |
| Multilingual | 4.260 | 0,01293 | 0,01333 | 0,01798 |
| Prose | 3.988 | 0,07123 | 0,06323 | 0,07647 |
| Research | 1.844 | 0,00967 | 0,00952 | 0,01125 |
| Science | 4.025 | 0,01408 | 0,01287 | 0,01751 |
| Tool use | 2.685 | 0,00917 | 0,01419 | 0,01115 |
| **All** | 29.154 | 0,02395 | 0,02312 | 0,02716 |

Segun el autor, en texto de validacion el GGUF y el `.base` estan un 12% y un 15% mas cerca del modelo de precision completa que el cuantizador Unsloth `UD-Q4_K_XL`.

## Requisitos de hardware

- VRAM estimada en GPU para la variante Medium: 24,48 GB (GGUF) y 24,41 GB de pesos mas 1,72 GB del cabezal MTP (`.base`).
- Tamano en disco: 48,98 GB (GGUF) y 50,20 GB (`.base`); el repositorio completo ocupa 246,9 GB.
- GPU recomendadas: no se especifican modelos concretos; por VRAM, una RTX 4090 (24 GB) queda en el limite para la variante Medium, y se recomiendan GPU con 32 GB o mas (A100 40/80 GB, H100) para margen y contexto extendido.
- Cabe en GPU de consumo: si, en RTX 4090 o GPU con al menos 24,5 GB de VRAM para la variante Medium.
- Opciones de despliegue: llama.cpp (b12969 o posterior, probado con b13023), baseRT (0.5.10 o posterior, probado con superfluid 0.2.8) y SuperFluid 0.2.7/0.2.8.
- Latencia y throughput: no disponibles. Se menciona soporte de decodificacion especulativa mediante cabezales MTP, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (KL all) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BaseQuant-V1 (`.base`) | 56,4B totales / ~3B activos | no disponible | 0,02312 | apache-2.0 | GGUF y `.base` |
| Qwen4-35B-A3B-BaseQuant-V1 (GGUF) | 56,4B totales / ~3B activos | no disponible | 0,02395 | apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (BF16) | 56,4B totales / ~3B activos | no disponible | referencia (0) | no disponible en la informacion | safetensors (modelo base) |
| Unsloth `UD-Q4_K_XL` | misma base | no disponible | 0,02716 | no disponible en la informacion | GGUF |

## Limitaciones y advertencias

- La cuantizacion introduce degradacion inevitable frente al BF16; la divergencia KL es mayor en prosa (0,06323-0,07123) que en otros dominios.
- No se dispone de informacion sobre sesgos conocidos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- La longitud de contexto no esta documentada; el ejemplo de uso sugiere 32.768 tokens, pero no se confirma el maximo soportado.
- Idiomas soportados no disponibles; existe evaluacion multilingue pero sin lista de idiomas.
- Licencia apache-2.0, permisiva para uso comercial, pero no se detallan restricciones adicionales del modelo base Qwen4-35B-A3B.
- La discrepancia entre el nombre 35B y los 56,4B parametros reportados en el Hub debe verificarse antes de planificar recursos.
- Requiere versiones concretas de runtime (llama.cpp b12969+ o baseRT 0.5.10+); versiones anteriores pueden no cargar los cabezales MTP actualizados.
- El repositorio ocupa 246,9 GB, lo que implica un coste de almacenamiento y descarga considerable si se descargan todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/basecompute/Qwen4-35B-A3B-BaseQuant-V1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision de cabezales MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Release de llama.cpp probada: https://github.com/ggml-org/llama.cpp/releases/tag/b13023
- Instalador de SuperFluid: https://superfluid.sh/install.sh
