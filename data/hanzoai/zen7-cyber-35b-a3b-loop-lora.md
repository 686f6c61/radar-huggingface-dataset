# hanzoai/zen7-cyber-35b-a3b-loop-lora

## Resumen

`hanzoai/zen7-cyber-35b-a3b-loop-lora` es un paquete de adaptadores (LoRA y recurrencia) publicado por Hanzo AI como edicion empresarial y agentica de la distribucion canonica `zenlm/zen7-cyber-35b-a3b-loop-lora`. No contiene pesos base: unicamente dos ficheros safetensors que deben aplicarse sobre el modelo fundacional Zen 7 35B-A3B en formato MLX de 3 bits.

El modelo subyacente es un transformer con arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos (A3B), orientado a ciberseguridad y seguridad de aplicaciones (appsec), con soporte de "looped transformer" mediante un adaptador de recurrencia. El paquete esta pensado para ejecutarse en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`, con inferencia en Apple Silicon via MLX.

Su relevancia radica en la combinacion de un MoE eficiente en activacion con adaptadores especializados en dominios de seguridad, lo que permite ajustar el comportamiento del modelo sin duplicar el coste de almacenamiento de los pesos base. La licencia declarada es Apache-2.0, aunque el adaptador de recurrencia se atribuye a un tercero bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de recurrencia (looped transformer); inferencia en MLX |
| Parametros totales | 35B (segun el nombre del modelo base Zen 7 35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (el modelo base citado es Zen 7 MLX 3-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador de recurrencia atribuido a tercero bajo MIT) |
| Formato de pesos | safetensors (adaptadores MLX); no incluye pesos base |

Tamano del paquete de adaptadores: 44.592.110 bytes en total (20.076.542 bytes para `adapters.safetensors` y 24.515.568 bytes para `loop_adapter_mlx.safetensors`).

## Arquitectura y entrenamiento

El modelo base Zen 7 35B-A3B emplea una arquitectura Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Sobre esa base, este repositorio anade dos adaptadores: un LoRA estandar (`adapters.safetensors`) y un adaptador de recurrencia (`loop_adapter_mlx.safetensors`) que habilita el comportamiento de "looped transformer", es decir, la reutilizacion iterativa de capas para aumentar la profundidad efectiva sin incrementar el numero de parametros.

La procedencia declarada apunta al modelo fundacional Zen 7 35B-A3B (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`) y al dataset de entrenamiento `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`), orientado a tareas agenticas. El adaptador de recurrencia se atribuye a `sliderforthewin/Looped-Zen 7 35B-A3B` bajo licencia MIT. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en dominios de ciberseguridad y appsec, segun los tags y la denominacion del modelo.
- Comportamiento agentico y de multiples pasos, derivado del dataset `zen-agentic-dataset` y de la etiqueta "agentic".
- Razonamiento iterativo mediante el adaptador de recurrencia (looped transformer).
- Ajuste especializado sobre el modelo base sin necesidad de redistribuir los pesos completos.
- Inferencia en Apple Silicon mediante la libreria MLX.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Analisis de codigo con fines de seguridad: el modelo puede revisar fragmentos de codigo y senalar patrones de vulnerabilidad, aprovechando su ajuste especifico en appsec y su naturaleza MoE de bajo coste de activacion.
- Asistentes agenticos de triaje de alertas: integrado en un pipeline que recibe eventos de seguridad y genera resumenes o recomendaciones de accion, apoyandose en el entrenamiento sobre datos agenticos.
- Generacion de reglas y configuraciones de seguridad: producir plantillas de politicas, reglas de WAF o configuraciones de analisis estatico adaptadas al contexto del proyecto.
- Automatizacion de revisiones en CI/CD: ejecutar comprobaciones asistidas por el modelo sobre pull requests para detectar riesgos antes del merge, con inferencia local en MLX sobre equipos Apple Silicon.
- Soporte a desarrolladores en tareas de remediacion: explicar hallazgos de seguridad y proponer parches, con razonamiento iterativo habilitado por el adaptador de recurrencia.
- Despliegue en Hanzo Cloud o `api.hanzo.ai`: servir el modelo como endpoint gestionado para aplicaciones empresariales que requieran un asistente especializado en seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el paquete no incluye benchmarks independientes para el modelo combinado y que la certificacion de formato emparejado no esta verificada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es un MoE de 35B en cuantizacion de 3 bits, lo que reduce sustancialmente el requisito frente a pesos en precision completa.
- GPU recomendadas: no disponible; el paquete esta orientado a MLX, lo que implica ejecucion en Apple Silicon (chips de la serie M).
- Compatibilidad con GPU de consumo: no disponible; no se especifican requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue: MLX (libreria declarada), Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base `zenlm/zen7-cyber-35b-a3b-loop-lora` es la alternativa directa, del que este repositorio es una edicion derivada para Hanzo AI. No se han encontrado comparativas con otros modelos de ciberseguridad o MoE de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no incluye los pesos base: es imprescindible descargar y resolver el modelo padre `zenlm/zen7-35b-a3b-mlx-3bit` en la revision exacta declarada (`0616102dbedf4746b6f5174344029de1a59f9a6e`) antes de aplicar los adaptadores. Una revision posterior del repositorio padre puede contener pesos diferentes.
- No existen benchmarks independientes que validen el rendimiento del modelo combinado; la model card lo senala de forma explicita.
- La certificacion de formato emparejado no esta verificada.
- Aunque la licencia declarada es Apache-2.0, el repositorio no incluye un fichero LICENSE independiente y el adaptador de recurrencia se atribuye a un tercero bajo MIT, lo que puede requerir revision legal antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados y limitaciones de contexto: no disponible.
- El paquete esta orientado a MLX y a la infraestructura de Hanzo AI; su portabilidad a otros runtimes no esta documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanzoai/zen7-cyber-35b-a3b-loop-lora
- Modelo base canonico: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora
- Modelo fundacional Zen 7 MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Dataset agentico: `hanzoai/zen-agentic-dataset`
- Fichero de sumas de verificacion: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora/raw/main/SHA256SUMS
- Aviso legal: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
