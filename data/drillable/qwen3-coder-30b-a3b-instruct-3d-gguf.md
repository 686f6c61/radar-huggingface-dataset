# drillable/Qwen3-Coder-30B-A3B-Instruct-3D-GGUF

## Resumen

Qwen3-Coder-30B-A3B-Instruct-3D es una compresión del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba, publicada por el usuario Drillable. Se trata de un modelo MoE (mezcla de expertos) de la familia Qwen3 orientado a generación de código, que ha sido reducido mediante una técnica propietaria de compresión tridimensional que combina poda de expertos (64 de 128), reducción de profundidad (44 de 48 capas) y cuantización de precisión mixta. El resultado es un GGUF de 6,54 GiB que cabe en un portátil de 16 GB de RAM o en una GPU consumer de 8-12 GB, ejecutable con llama.cpp, Ollama y LM Studio sin kernels personalizados.

El modelo base Qwen3-Coder-30B-A3B-Instruct es un MoE con 30.000 millones de parámetros totales y aproximadamente 3.300 millones activos por token, con una ventana de contexto nativa de 256K tokens y soporte de tool calling. La versión 3D de Drillable preserva esas capacidades (contexto largo y llamada a herramientas) a una fracción del coste de memoria, a cambio de una pérdida medible de precisión en tareas de código de un solo intento.

La relevancia de esta ficha reside en que ofrece una alternativa práctica para desarrolladores que quieren un asistente de código local con contexto largo y agentes multi-turno en hardware modesto, sacrificando algo de precisión puntual frente a modelos densos más grandes pero mucho más lentos en el mismo equipo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), podado a 64/128 expertos y 44/48 capas |
| Parámetros totales | 14.746.317.824 (según safetensors del repo; el modelo base declara 30B-A3B) |
| Parámetros activos | Aproximadamente 3.300 millones por token |
| Longitud de contexto | 256K tokens (heredada del modelo base; el ejemplo de la model card usa 16.384) |
| Tipos de cuantización | Q3_K_S (Q3KS) e IQ3_M (IQ3M), con precisión mixta e imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe variante MLX separada |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 128 expertos por capa y activación dispersa, diseñado por Alibaba para tareas de código. La versión 3D aplica una compresión conjunta en tres ejes: poda de expertos (de 128 a 64), reducción de profundidad (de 48 a 44 capas) y cuantización de precisión mixta guiada por imatrix. Esta combinación permite reducir el peso en disco hasta 6,54 GiB, por debajo incluso de una cuantización de 1 bit del mismo modelo padre (UD-TQ1_0, 7,46 GiB).

No se dispone de información sobre el proceso de entrenamiento posterior del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La model card indica que la compresión 3D se realizó sin kernels personalizados y que el resultado es compatible con llama.cpp estándar, Ollama y LM Studio. La técnica de poda se etiqueta como REAP en los tags, aunque la descripción detalla una compresión multidimensional propia de Drillable.

## Capacidades

- Generación de código en Python y otros lenguajes, con énfasis en funciones ejecutables y tareas de reparación de bugs en repositorios.
- Razonamiento multi-turno y flujos agénticos en entornos de desarrollo integrado (IDE).
- Soporte de tool calling y function calling, heredado del modelo base Qwen3-Coder.
- Ventana de contexto larga (256K tokens en el modelo base) adecuada para conversaciones extensas y contexto de repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think) heredado de la familia Qwen3, aunque no se detalla su comportamiento tras la compresión.
- Ejecución local en hardware consumer (16 GB de RAM o GPU de 8-12 GB) con latencia interactiva.

## Casos de uso

- Asistente de código en IDE local: el modelo puede mantener conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite cargar archivos completos o fragmentos de repositorio y recibir sugerencias contextualizadas sin salir del equipo del desarrollador.
- Generación de funciones y tests unitarios: con un 82,3% en HumanEval y un 73,0% en MBPP, es adecuado para producir funciones Python ejecutables y tests asociados en un flujo de trabajo iterativo, aceptando que en casos límite puede requerir un segundo intento.
- Reparación de bugs en repositorios: la evaluación incluye 25 tareas de tipo Repo-Bug con un 66% de éxito, lo que lo hace útil para tareas de depuración asistida donde el contexto del repositorio es relevante.
- Agente de CI/CD con tool calling: al soportar function calling y ejecutarse tras un endpoint compatible con OpenAI (llama-server), puede integrarse en pipelines para revisar diffs, ejecutar comandos y proponer parches en un bucle agéntico.
- Prototipado rápido en portátiles de 16 GB: con 27-29 tok/s a 4K de contexto en un M4, permite iterar en tiempo real sobre código sin depender de la nube ni de GPU dedicada.
- Despliegue en GPU consumer de 8-12 GB: al ocupar 6,54 GiB en disco, deja margen para el contexto y el sistema en tarjetas como la RTX 3060 de 12 GB o la RTX 4060 Ti de 16 GB, habilitando un endpoint de código local para un equipo pequeño.
- Evaluación y experimentación con técnicas de compresión: útil para investigadores que quieran comparar poda de expertos, reducción de profundidad y cuantización mixta sobre un mismo modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 414 tareas de código Python evaluadas con ejecución real de tests unitarios (HumanEval 164, MBPP 200, Repo-Bug 25, Edge-Stress 25) en un Apple M4 de 16 GB:

| Modelo | Runtime | Tamaño | HumanEval | MBPP | Repo + Edge | Total 414 |
|---|---|---|---|---|---|---|
| Drillable-3D Q3KS (este repo) | llama.cpp | 6,54 GiB | 82,3% | 73,0% | 66% | 75,9% (314/414) |
| Drillable-3D MLX | mlx-lm | 6,61 GiB | 83,5% | 73,0% | 58% | 75,4% (312/414) |
| 1D REAP-62% (base mismo tamaño) | mlx-lm | 6,51 GiB | 75,6% | 67,5% | 42% | 67,6% (280/414) |
| 1D REAP-50 (+1,9 GiB) | mlx-lm | 8,41 GiB | 86,0% | 75,0% | 62% | 77,8% (322/414) |

Comparación de compromiso frente a un denso de 14B y cuantizaciones de 1 bit (122 funciones Python independientes, primer intento pass@1, M4 de 16 GB):

| Modelo | Tamaño | Parámetros activos | Velocidad a 4K | Pass@1 primer intento (n=122) |
|---|---|---|---|---|
| Drillable-3D Q3KS (GGUF) | 6,54 GiB | 3,3B | 27,1 tok/s (3,0×) | 80,3% (98/122) |
| Drillable-3D MLX | 6,61 GiB | 3,3B | 40,1 tok/s (4,4×) | 79,5% (97/122) |
| Qwen2.5-Coder-14B-Instruct-IQ3_M | 6,44 GiB | 14,7B | 9,1 tok/s (1,0×) | 90,2% (110/122) |
| unsloth/Qwen3-Coder-30B-A3B (UD-TQ1_0) | 7,46 GiB | 3,3B | — | no cabe en ≤ 6,6 GiB |

Rendimiento en Apple M4 16 GB (B=1):

| Cuantización | Decodificación corta | Decodificación a 4K | Prefill a 4K |
|---|---|---|---|
| Q3KS (6,54 GiB) | 39,1 tok/s | 27,1 tok/s | 356 tok/s |
| IQ3M (6,59 GiB) | 46,1 tok/s | 28,9 tok/s | 387 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 6,5-7 GiB para los pesos; la model card reporta un pico de 10,1 GiB de RAM para el baseline REAP-50 de 8,41 GiB, por lo que se recomienda al menos 8 GB libres para el modelo 3D y 12-16 GB para trabajar con contexto largo.
- GPU recomendadas: NVIDIA RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4090, A100 y H100 (estas dos últimas sobradas); en Apple Silicon, cualquier Mac con 16 GB unificados.
- Cabe en GPU consumer: sí, en tarjetas de 8-12 GB, y en portátiles de 16 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio y mlx-lm (para la variante MLX).
- Latencia y throughput estimados: 27-29 tok/s a 4K de contexto y 39-46 tok/s en decodificación corta en un M4 de 16 GB; prefill de 356-387 tok/s a 4K. En GPU dedicada no se han publicado cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drillable-3D Q3KS (este repo) | 30B totales / 3,3B activos (podado) | 256K (base) | 75,9% en 414 tareas | Apache 2.0 | GGUF en HF |
| Qwen3-Coder-30B-A3B-Instruct (base) | 30B totales / 3,3B activos | 256K | No disponible en esta ficha | Apache 2.0 | HF |
| Qwen2.5-Coder-14B-Instruct-IQ3_M | 14,7B densos | No disponible | 90,2% pass@1 en 122 tareas | Apache 2.0 | GGUF en HF |
| 1D REAP-50 (baseline de compresión) | 30B podado | No disponible | 77,8% en 414 tareas | Apache 2.0 | MLX en HF |

## Limitaciones y advertencias

- La compresión 3D introduce una pérdida de precisión medible: 80,3% de pass@1 en el primer intento frente al 90,2% de un denso de 14B en el mismo tamaño, con necesidad de un segundo intento en aproximadamente 1 de cada 10 casos límite.
- El modelo está podado a 64 de 128 expertos y 44 de 48 capas, por lo que no es equivalente al Qwen3-Coder-30B-A3B-Instruct original; los resultados del modelo base no se trasladan directamente.
- Riesgo de alucinación inherente a los modelos de código, especialmente en APIs poco comunes o lógica de negocio específica; la evaluación se limita a Python y a tareas de tipo HumanEval/MBPP.
- Idiomas soportados no disponibles en la información proporcionada; el énfasis de la evaluación es código Python en inglés.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-Coder y citar adecuadamente a Alibaba y a Drillable.
- El rendimiento publicado se ha medido en Apple M4 de 16 GB con llama.cpp y mlx-lm; el throughput en GPU NVIDIA no está documentado en la información disponible.
- La model card no detalla el proceso de entrenamiento ni la composición del dataset del modelo base, lo que limita la evaluación de sesgos.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/drillable/Qwen3-Coder-30B-A3B-Instruct-3D-GGUF
- Variante MLX: https://huggingface.co/drillable/Qwen3-Coder-30B-A3B-Instruct-3D-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Drillable: https://drillable.com
