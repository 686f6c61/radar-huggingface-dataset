# bambocher/Qwen3.5-2B-oQ2.7-mtp

## Resumen

Qwen3.5-2B-oQ2.7-mtp es una version cuantizada del modelo Qwen3.5-2B, publicado por el usuario bambocher en Hugging Face. Se trata de una compresion de precision mixta realizada con la herramienta oQ (oMLX v0.7.3), pensada para ejecutarse en Apple Silicon mediante la libreria MLX. El checkpoint conserva el modelo de lenguaje, la torre de vision y una cabeza MTP (multi-token prediction), lo que indica que el modelo base es multimodal y admite prediccion especulativa de tokens.

El checkpoint ocupa 1.414 GiB en almacenamiento y contiene 2.274 millones de parametros logicos, con un promedio efectivo de 5.342 bits por peso. La mayor parte de los pesos (mas del 78% de los parametros logicos) se almacena en 3 bits con grupos de 128 y 64, mientras que una fraccion pequena (un 15%) permanece en BF16. El nombre del repositorio sugiere una cuantizacion de aproximadamente 2.7 bits, pero la distribucion real es de precision mixta y el promedio efectivo es superior.

Su relevancia es practica: permite desplegar un modelo multimodal de 2B en equipos con memoria unificada limitada, manteniendo la cabeza MTP para decodificacion especulativa. Al ser un derivado no oficial, no dispone de model card completa ni de garantias del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), multimodal con torre de vision y cabeza MTP |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 3-bit (grupo 128 y 64), 4-bit, 5-bit, 6-bit, 8-bit y BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Bits efectivos por peso | 5.342 |
| Tamano del repo | 3.1 GB (checkpoint 1.519 GB / 1.414 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5. El checkpoint cuantizado conserva tres componentes diferenciados: el modelo de lenguaje (1.882B parametros logicos, 0.809 GB), la torre de vision (0.331B, 0.663 GB) y la cabeza MTP (0.061B, 0.046 GB). La presencia de la torre de vision confirma capacidad de entrada de imagenes, y la cabeza MTP permite prediccion de varios tokens por paso, una tecnica de decodificacion especulativa que puede aumentar el throughput en inferencia.

La cuantizacion se realizo con oQ de oMLX v0.7.3, que asigna precision de forma no uniforme segun la sensibilidad de cada tensor. Los pesos en 3 bits dominan el checkpoint (1.789B parametros logicos, 78,7% del total), seguidos de BF16 (0.340B, 15,0%), 5-bit (0.075B), 4-bit (0.052B), 6-bit (0.017B) y una cantidad residual en 8-bit. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO. Tampoco se documenta la innovacion de atencion del modelo base.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje subyacente.
- Procesamiento de imagenes mediante la torre de vision incluida en el checkpoint.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Ejecucion nativa en Apple Silicon a traves de MLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Prototipado local en Mac: ejecutar un modelo multimodal de 2B en un MacBook con memoria unificada mediante MLX, sin necesidad de GPU dedicada, gracias al checkpoint de 1.414 GiB.
- Asistentes de escritorio con vision: procesar capturas de pantalla o imagenes locales y generar descripciones o respuestas, aprovechando la torre de vision incluida.
- Investigacion sobre cuantizacion: analizar el impacto de la precision mixta (3 a 6 bits) en la calidad de un modelo multimodal, comparando contra el checkpoint original en BF16.
- Evaluacion de decodificacion especulativa: medir la ganancia de throughput de la cabeza MTP en MLX frente a decodificacion autoregresiva estandar.
- Aplicaciones offline con requisitos de privacidad: desplegar el modelo en local sin enviar datos a la nube, adecuado para entornos con datos sensibles.
- Pruebas de integracion en pipelines MLX: validar flujos de inferencia multimodal en macOS antes de escalar a modelos mayores de la misma familia.
- Educacion y demos: mostrar en talleres como funciona la cuantizacion de precision mixta con un checkpoint pequeno y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 1.414 GiB en disco; en inferencia se necesita memoria adicional para el contexto y los estados intermedios, por lo que se recomienda al menos 4-6 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX. No esta pensado para CUDA.
- Cabe en consumer GPU: si, en equipos Apple con 8 GB o mas de memoria unificada; en GPUs NVIDIA no es directamente compatible por el formato MLX.
- Opciones de despliegue: MLX y oMLX (herramienta de cuantizacion e inferencia). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ2.7-mtp | 2.274B | no disponible | MLX safetensors (precision mixta) | no disponible | Hugging Face (38 descargas) |
| Qwen3.5-2B (original) | ~2B | no disponible | safetensors BF16 | no disponible | Hugging Face (modelo base) |
| Otros derivados MLX de Qwen | no disponible | no disponible | MLX | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, por lo que no se puede confirmar el uso comercial.
- Es un derivado no oficial: no hay garantias de calidad ni soporte por parte del autor original de Qwen3.5.
- La cuantizacion agresiva (mayoria en 3 bits) puede degradar la calidad en tareas de razonamiento, matematicas o codigo frente al modelo en BF16.
- La cabeza MTP y la torre de vision pueden verse afectadas de forma distinta por la cuantizacion; no se documenta una evaluacion de su degradacion.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en esta ficha.
- Idiomas soportados no documentados; no se puede garantizar un buen rendimiento en castellano.
- Dependencia exclusiva de MLX limita el despliegue a plataformas Apple.
- El repositorio tiene muy pocas descargas (38) y ningun like, lo que reduce la validacion comunitaria.
- La model card indica una recuantizacion el 2026-11-12 con oMLX v0.7.3; versiones anteriores pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ2.7-mtp
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
