# ggml-org/Qwen4-35B-A3B-GGUF-wip

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. Esta ficha concreta corresponde a la conversion a GGUF publicada por ggml-org, pensada para su ejecucion en llama.cpp y en el ecosistema de herramientas locales. El modelo combina comprension de imagen y texto (pipeline image-text-to-text) con generacion conversacional, lo que lo situa en la categoria de modelos multimodales de gran tamano para despliegue en hardware propio.

La arquitectura es un transformer MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con 256 expertos enrutados mas 1 compartido por capa y una capa MTP (multi-token prediction) adicional. El repositorio declara 55.518.065.792 parametros en los pesos safetensors del modelo base, cifra que incluye el codificador de vision y las tablas auxiliares, por encima de los 35B nominales del nombre comercial.

La publicacion es relevante porque permite ejecutar un modelo multimodal MoE de esta escala en local mediante cuantizaciones Q8_0 y Q4_K, con decodificacion especulativa mediante sidecars MTP y carga diferida de la tabla PLE n-gram de 20B. La licencia Apache 2.0 facilita el uso comercial. El sufijo "wip" (work in progress) del repositorio indica que se trata de una conversion preliminar, no de una version estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados + 1 compartido por capa, capa MTP adicional, vision encoder y tabla PLE n-gram |
| Parametros totales | 35B nominales (55.518.065.792 en safetensors del modelo base, incluyendo vision y tablas auxiliares) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K (sin imatrix); tabla PLE n-gram en IQ4_NL; tensores no experto en Q8_0; hyper-connections en BF16; mmproj en Q8_0; sidecars MTP en BF16, Q8_0 y Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 89,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados y un experto compartido por capa, mas una capa de prediccion multi-token (MTP) que habilita decodificacion especulativa. Incorpora ademas un codificador de vision (empaquetado en el mmproj) para la entrada image-text-to-text, y una tabla PLE (probablemente positional/lookup embedding) n-gram de 20B parametros que se carga de forma diferida desde disco con `--lazy-mode auto`, de modo que no reside en RAM por defecto.

La conversion a GGUF la realiza la herramienta ggml-org/convert. Las cuantizaciones Q8_0 y Q4_K se generaron sin imatrix; los tensores pequenos no pertenecientes a expertos (embeddings, atencion, expertos compartidos, PLE) se mantienen en Q8_0 y las hyper-connections en BF16 para preservar precision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (image-text-to-text) mediante el vision encoder incluido en el mmproj.
- Razonamiento y generacion de codigo, por la naturaleza del modelo base Qwen4.
- Decodificacion especulativa mediante sidecars MTP (BF16, Q8_0, Q4_0), que acelera la generacion.
- Carga diferida de la tabla PLE n-gram para reducir el uso de RAM.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno en hardware propio gracias a su naturaleza MoE de solo ~3B parametros activos, que reduce el coste computacional por token frente a un denso de 35B.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, permite extraer y razonar sobre contenido de capturas, diagramas o formularios combinados con texto.
- Generacion de codigo en entornos sin conexion: la cuantizacion Q4_K permite desplegarlo en estaciones de trabajo con GPU consumer para autocompletado y asistencia de programacion.
- Prototipado de agentes multimodales: los sidecars MTP habilitan decodificacion especulativa, util en bucles de agente donde la latencia por token es critica.
- Investigacion en eficiencia de MoE: la separacion entre expertos cuantizados y tensores no experto en Q8_0 permite estudiar el impacto de la cuantizacion selectiva en calidad.
- Despliegue en servidores con poca RAM: la carga diferida de la tabla PLE n-gram de 20B evita mantenerla residente, lo que facilita servir el modelo en maquinas con memoria limitada.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q8_0 y Q4_K para medir la degradacion de calidad en tareas de vision y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo completo ocupa 89,4 GB; la cuantizacion Q4_K ronda los 20-25 GB y Q8_0 cerca de 40 GB (estimacion por tamano de pesos, no confirmada en la model card).
- La tabla PLE n-gram de 20B en IQ4_NL no reside en RAM por defecto gracias a `--lazy-mode auto`, pero requiere espacio en disco y acceso rapido.
- GPU recomendadas: no disponible en la informacion proporcionada. Por escala, un modelo MoE de 35B con ~3B activos encaja en GPUs de 24 GB (RTX 4090) en Q4_K y en A100/H100 para Q8_0.
- Cabe en GPU consumer: probablemente en RTX 4090 con Q4_K, sujeto a validacion.
- Opciones de despliegue: llama.cpp (requiere build con soporte `qwen4_moe`, PR 33626), Llama app (`llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF-wip`). vLLM, TGI u Ollama: no confirmado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | 35B (55,5B en safetensors) | ~3B | no disponible | Apache 2.0 | GGUF |
| Modelo base Qwen/Qwen4-35B-A3B | 35B | ~3B | no disponible | Apache 2.0 | safetensors |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio marcado como "wip" (work in progress): la conversion es preliminar y puede contener errores o cambiar sin aviso.
- Requiere una build especifica de llama.cpp con soporte `qwen4_moe` (PR 33626); no funciona en versiones estandar sin ese parche.
- Las cuantizaciones Q8_0 y Q4_K se generaron sin imatrix, lo que puede degradar la calidad frente a cuantizaciones con calibracion.
- La tabla PLE n-gram de 20B, aunque se carga de forma diferida, anade complejidad operativa y dependencia de acceso a disco.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si anaden restricciones adicionales.
- Los datos de parametros del nombre comercial (35B) no coinciden con los safetensors (55,5B), lo que puede afectar a las estimaciones de memoria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-wip
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Llama app: https://llama.app
- Herramienta de conversion: https://github.com/ggml-org/convert
- PR de llama.cpp con soporte qwen4_moe: https://github.com/ggml-org/llama.cpp/pull/33626
