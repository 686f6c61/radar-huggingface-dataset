# dicksondickson/Uni-Merge-Qwen3.5-0.8B-General-10in1-oQ8e-mtp

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1-oQ8e-mtp es una cuantizacion en 8 bits del modelo inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1, derivado de la familia Qwen 3.5 y publicado por el usuario dicksondickson. El checkpoint esta orientado a la libreria MLX de Apple, con un formato oQe generado por oMLX 0.8.9 con imatrix habilitado, y deja los tensores importantes en bf16 para chips Apple M3 o posteriores.

El modelo base es un merger de 10 checkpoints (segun el sufijo "10in1" del nombre) de la familia Qwen3.5 de 0,8B de parametros del ecosistema inclusionAI. Resuelve el problema de disponer de un modelo compacto de proposito general con una cuantizacion de 8 bits optimizada para silicio Apple, manteniendo los modulos criticos en bf16 para preservar precision.

Es relevante ahora porque combina la distribucion Qwen3.5 en un tamano de 0,8B, ideal para ejecucion local en Apple Silicon via MLX/oMLX, con una licencia MIT que permite uso comercial sin restricciones conocidas. El repositorio ocupa 1,0 GB y no registra descargas al momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (familia Qwen), modelo base merger de 10 checkpoints |
| Parametros totales | 0,8B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8e) con imatrix; tensores importantes mantenidos en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, libreria mlx), bf16 en tensores criticos |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1. La arquitectura subyacente pertenece a la familia Qwen3.5, de tipo transformer decoder-only, con aproximadamente 0,8B de parametros segun la nomenclatura del modelo. El sufijo "10in1" y la etiqueta "General" indican que el modelo base probablemente es un merger de diez variantes de Qwen3.5-0.8B, aunque la model card no detalla la composicion del dataset ni el procedimiento de merge.

La cuantizacion se realizo con oMLX 0.8.9 utilizando imatrix (matriz de importancia por capa), un esquema de cuantizacion en 8 bits denominado oQ8e. Los tensores de mayor impacto se dejan en bf16, lo que reduce la perdida de precision en capas criticas. Sufijo "mtp" en el nombre sugiere soporte de decodificacion especulativa multi-token prediction heredada del modelo base, aunque la model card no lo detalla explicitamente. No hay informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones tecnicas adicionales en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general (heredadas del modelo base Qwen3.5 General).
- Codigo y matematicas: capacidad probable por la familia Qwen3.5, sin datos verificados en la ficha.
- Multilingue: la model card no detalla idiomas, aunque la familia Qwen suele cubrir varios idiomas; dato no confirmado.
- Etiquetas think segun la nomenclatura habitual de Qwen3.5, no confirmadas en la model card.
- Ejecucion nativa en Apple Silicon mediante MLX/oMLX, con soporte para bf16 en tensores criticos.
- Tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente personal local en Mac: gracias al formato MLX y al esquema oQ8e, el modelo se ejecuta directamente en Apple Silicon con requisitos de memoria moderados, lo que permite asistentes offline y respuestas en milisegundos sin salida a la nube.
- Prototipado rapido de pipelines LLM en desarrollo: al ser un modelo de 0,8B en 8 bits, los tiempos de carga y generacion son bajos, lo que facilita iterar sobre prompts y flujos en entornos de desarrollo locales.
- Enrutado o clasificacion de consultas en aplicaciones mayores: un modelo general de 0,8B puede usarse como clasificador ligero o router de peticiones antes de llamar a modelos mayores, reduciendo costes de API.
- Generacion de texto auxiliar en entornos de baja latencia: resumenes cortos, reescritura y completado de frases dentro de editores o herramientas de productividad ejecutadas localmente.
- Formacion y experimentacion academica: la licencia MIT y el pequeño tamano lo hacen adecuado como base para experimentos sobre cuantizacion, mergers y decodificacion especulativa en entornos academicos.
- Despliegue embebido en notebooks Apple M3 o superiores: el mantenimiento de tensores criticos en bf16 aprovecha la aceleracion de memoria unificada y los aceleradores neuronales de estas generaciones.
- Comparativa de tecnicas de merge y cuantizacion: util como referencia para validar el esquema oQ8e frente a GGUF Q4_K_M o Q8_0 en tareas generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: en torno a 1-2 GB considerando el tamano del repo (1,0 GB) y el overhead de ejecucion MLX; dato no oficial.
- GPU recomendadas: chips Apple M3 o posteriores (requisito explicito de la model card por el mantenimiento en bf16). No disponible para CUDA por tratarse de un formato MLX.
- Cabe en consumer GPU: si, en Apple Silicon M3/M4 con al menos 8 GB de memoria unificada; no se ha validado en GPUs NVIDIA por el formato MLX.
- Opciones de despliegue: oMLX (herramienta oficial recomendada), libreria MLX de Apple. No compatible directamente con llama.cpp, vLLM, TGI ni Ollama sin reconversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato principal | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1-oQ8e-mtp | 0,8B | no disponible | MIT | MLX safetensors (oQ8e, bf16) | Hugging Face, autor dicksondickson |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1 | 0,8B | no disponible | MIT (heredada) | safetensors | Hugging Face, modelo base |
| Qwen3.5-0.8B (familia Qwen) | 0,8B | no disponible | no disponible | safetensors | Hugging Face, Alibaba/Qwen |
| Qwen2.5-0.5B-Instruct | 0,5B | 32k | Apache 2.0 | safetensors, GGUF | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al derivar de Qwen3.5, es previsible el sesgo habitual de la familia, sin verificacion.
- Riesgo de alucinacion: propio de modelos de 0,8B, con capacidad limitada de razonamiento profundo; el merge de diez checkpoints puede introducir degradaciones no documentadas.
- Limitaciones de contexto o idioma: el contexto y los idiomas soportados no estan documentados en la ficha; hay que validarlos antes de usar en produccion multilingue.
- Restricciones de licencia: MIT, uso comercial permitido; el modelo base debe verificarse para confirmar que su licencia tambien es MIT y compatible.
- Formato propietario: la salida es MLX/oQ8e, orientada a Apple Silicon; no es directo usarlo en CUDA o en entornos Linux sin GPU Apple, y las herramientas tipo GGUF requieren reconversion.
- Requisito de hardware especifico: los tensores en bf16 requieren Apple M3 o posteriores; en chips anteriores puede no ejecutarse o hacerlo con degradacion.
- Trazabilidad limitada: el autor no documenta el proceso de merge "10in1" ni el dataset, lo que dificulta auditar calidad y sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/dicksondickson/Uni-Merge-Qwen3.5-0.8B-General-10in1-oQ8e-mtp
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Repositorio oMLX: https://github.com/jundot/omlx
- Libreria MLX: https://github.com/ml-explore/mlx
