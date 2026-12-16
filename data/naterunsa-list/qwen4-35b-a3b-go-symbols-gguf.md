# NateRunsA-LIST/Qwen4-35B-A3B-Go-Symbols-GGUF

## Resumen

Qwen4-35B-A3B-Go-Symbols-GGUF es una variante experimental del modelo Qwen4-35B-A3B en la que el autor, NateRunsA-LIST, ha modificado los pesos para incorporar un "circuito" de búsqueda de símbolos orientado a la autocompletación de campos de struct en código Go. El modelo parte del checkpoint cuantizado Q8_0 publicado por ggml-org y añade 22 bloques estándar de Qwen4 que implementan una búsqueda acotada de símbolos en el estado oculto, sin entrenamiento adicional ni código de inferencia personalizado.

El interés de esta ficha radica en que demuestra una técnica de intervención directa sobre pesos (weight editing) para inyectar una capacidad muy concreta en un modelo grande sin reentrenar. En una prueba sintética de 71 prompts de autocompletación de campos Go, el modelo base acertó 27 de 71 (38 %) y la variante modificada acertó 71 de 71 (100 %). Se trata, por tanto, de un experimento de investigación sobre manipulación de pesos más que de un modelo de propósito general listo para producción.

El archivo GGUF ocupa 63.952.516.864 bytes (unos 64 GB), un 7,66 % más que el Q8_0 base, y mezcla cuantizaciones Q8_0, Q4_0, Q1_0, BF16, FP16 y FP32. La arquitectura declarada es `qwen4exp`, ejecutable con llama.cpp upstream sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen4 (arquitectura `qwen4exp` en llama.cpp), con bloques adicionales de búsqueda de símbolos |
| Parametros totales | 74.587.341.440 ranuras de parámetro almacenadas según llama.cpp (74,59 B); el nombre del modelo indica 35B-A3B |
| Parametros activos | No disponible de forma explícita; el sufijo A3B sugiere ~3B activos (MoE), pero no se detalla en la información proporcionada |
| Longitud de contexto | 2.048 tokens en la configuración medida (no se indica el máximo soportado) |
| Tipos de cuantizacion | Mezcla de Q8_0, Q4_0, Q1_0, BF16, FP16 y FP32 dentro del mismo GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo conserva los 40 bloques de texto preentrenados de Qwen4 y añade 22 bloques estándar de Qwen4 que implementan una búsqueda acotada de símbolos. La señal de campo se representa como una preferencia finita en el estado oculto del modelo, y la arquitectura `qwen4exp` de llama.cpp la ejecuta sin código de inferencia adicional, sidecar ni entrenamiento extra. No hay parámetros ajustados en el circuito añadido: la intervención consiste en modificaciones sobre pesos existentes, incluidos los mezcladores de embedding y residual.

El alcance del circuito es deliberadamente estrecho: cubre declaraciones Go del mismo fichero, nombres ASCII de hasta 32 caracteres, hasta ocho ámbitos anidados y hasta cuatro enlaces de campo intermedios. Puede resolver un campo tras un punto, atravesar punteros y distinguir una variable sombreada de la que se restaura al cerrar una llave. El autor documenta una intervención de un solo bit: invertir el signo de `blk.9.attn_q.weight[241,0]` (coeficiente IEEE binary16, offset de byte 61.615.847.425) hace que el modelo prefiera el binding superficial (`Code`) en lugar del profundo (`Zip`), lo que evidencia que la preferencia depende de un número muy pequeño de pesos.

No se proporcionan datos sobre el dataset de entrenamiento original de Qwen4, número de tokens, ni si hubo RLHF o DPO, porque el modelo es una modificación de pesos sobre un checkpoint ya entrenado.

## Capacidades

- Generación de texto y completación de código en formato raw completion (no conversacional por defecto en la configuración medida).
- Autocompletación de campos de struct en Go tras un punto, incluyendo resolución de punteros.
- Distinción de ámbitos anidados y variables sombreadas (hasta ocho niveles según el autor).
- Preferencia por el primer campo coincidente más largo en caso de ambigüedad.
- Ejecución con llama.cpp upstream (build b12973) sin código personalizado.
- Compatibilidad con `llama-completion` y `llama-server` (endpoints compatibles según tags del Hub).
- No implementa gopls, no cubre semántica completa de Go ni expone un endpoint de language server.
- Capacidades multilingües: no disponibles / no documentadas.
- No se documentan tool calling, function calling, modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre edición de pesos: el modelo sirve como caso de estudio reproducible para evaluar cómo una intervención de pocos bits en un transformer grande puede inducir un comportamiento específico y medible.
- Autocompletación de campos Go en editores experimentales: integrado vía `llama-server`, puede ofrecer sugerencias de campo tras un punto en código Go del mismo fichero, con la limitación de que solo cubre el dominio sintético descrito.
- Validación de técnicas de circuitos en modelos MoE: permite comparar el comportamiento del modelo base frente al modificado en el mismo binario y con los mismos presupuestos de tokens.
- Reproducción de benchmarks de intervención: los scripts y salidas publicados (`evidence/summary.json`, `base-all.json`, `release-all.json`) permiten replicar la comparativa 27/71 frente a 71/71.
- Estudio de sensibilidad a batching y checkpointing: el autor documenta que el control invertido es sensible al batching de prompts y a `--ctx-checkpoints`, lo que lo convierte en un caso útil para analizar determinismo en servidores de inferencia.
- Pruebas de despliegue en hardware Apple Silicon: el modelo está medido en un Apple M4 Pro con Metal, con ~38,78 GiB de buffers de GPU, útil para planificar despliegues en memoria unificada.
- Docencia sobre límites de la edición de pesos: ilustra que modificar un modelo puede alterar predicciones ordinarias fuera del dominio objetivo, como advierte el propio autor.

## Benchmarks y rendimiento

| Benchmark | Modelo base (Q8_0) | Modelo modificado | Notas |
|---|---|---|---|
| Autocompletación de campos Go (71 prompts sintéticos, con trim de espacios) | 27/71 (38 %) | 71/71 (100 %) | Ganancia de 62 puntos porcentuales, 163 % relativo |
| Autocompletación de campos Go (sin trim) | 1/71 | 71/71 | Puntuación exacta sin recortar espacios |
| Latencia de un token tras prefijo Go (mediana, 9 peticiones HTTP locales) | 28,5 ms | 43,9 ms | Medido en Apple M4 Pro con Metal |

El benchmark es de desarrollo y de alcance estrecho: incluye 32 pares de prefijos que difieren en si una variable anidada sigue en ámbito, más siete prompts dirigidos, con 13 controles adicionales excluidos de la precisión. El propio autor advierte que no mide la capacidad general de programación en Go. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los buffers de GPU del modelo ocupan aproximadamente 38,78 GiB, a los que hay que sumar mapeos de CPU y buffers de cómputo. El autor recomienda reservar amplia memoria unificada.
- GPU recomendadas: no se especifican modelos concretos; la medición se realizó en un Apple M4 Pro con Metal. Por tamaño (~38,78 GiB de buffers), encaja en GPUs con 48 GB o más (A6000, L40S, A100 80GB, H100) y en equipos Apple con memoria unificada amplia.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en la configuración medida; requeriría cuantizaciones más agresivas no documentadas.
- Opciones de despliegue: llama.cpp upstream build b12973 (`llama-completion`, `llama-server`), con `-ngl 99` para offload completo o `-ngl 0 -dev none --no-op-offload --no-repack` para ejecución en CPU. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: 43,9 ms de mediana para añadir un token tras prefijo en M4 Pro con Metal (frente a 28,5 ms del base); no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Go-Symbols-GGUF (este) | 74,59 B almacenados (nombre: 35B-A3B) | 2.048 en la medición | 71/71 en benchmark sintético Go | Apache 2.0 | Hugging Face, GGUF |
| ggml-org/Qwen4-35B-A3B-GGUF (Q8_0) | Mismo base | No disponible | 27/71 en el mismo benchmark | Apache 2.0 (según base) | Hugging Face, GGUF |
| Qwen4-35B-A3B (modelo original) | 35B-A3B según nombre | No disponible | No disponible | No disponible en la información | No disponible |

No se dispone de datos suficientes para comparar con otros modelos de autocompletación de código Go (por ejemplo, variantes de CodeQwen o modelos especializados) porque la información proporcionada no incluye sus métricas en este benchmark.

## Limitaciones y advertencias

- El benchmark es sintético y de alcance muy estrecho: no mide capacidad general de programación en Go ni de generación de código.
- El circuito solo cubre declaraciones Go del mismo fichero, nombres ASCII de hasta 32 caracteres, hasta ocho ámbitos anidados y hasta cuatro enlaces de campo intermedios.
- No ejecuta gopls, no implementa semántica completa de Go y no expone un endpoint de language server.
- Los mezcladores de embedding y residual originales están modificados, por lo que las predicciones ordinarias fuera del dominio objetivo pueden cambiar.
- El control con el bit invertido es sensible al batching de prompts y al checkpointing del servidor (`--ctx-checkpoints`); el comportamiento puede variar entre configuraciones.
- El rendimiento está medido únicamente en Apple Metal; otros backends, precisiones, tamaños de contexto y plantillas de chat pueden alterar el comportamiento.
- La latencia aumenta respecto al base (43,9 ms frente a 28,5 ms en la medición), lo que puede ser relevante en producción interactiva.
- Requiere reservar amplia memoria unificada (~38,78 GiB solo en buffers de GPU), lo que limita el despliegue en hardware de consumo.
- Licencia Apache 2.0: se permite uso comercial, pero debe conservarse la atribución y los términos del modelo upstream en cualquier redistribución.
- Riesgo de alucinación en dominios fuera del circuito: el modelo puede generar campos o símbolos inexistentes en contextos Go no cubiertos por el benchmark.
- No se documentan sesgos conocidos ni cobertura multilingüe; los idiomas soportados figuran como no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NateRunsA-LIST/Qwen4-35B-A3B-Go-Symbols-GGUF
- Modelo base en Hugging Face: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Checkpoint de partida (Q8_0): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- llama.cpp upstream (build b12973): https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Evidencias del benchmark (referenciadas en la model card): `./evidence/summary.json`, `./evidence/base-all.json`, `./evidence/release-all.json`, `./evidence/bare-proof.txt`, `./evidence/weight-bit.json`
