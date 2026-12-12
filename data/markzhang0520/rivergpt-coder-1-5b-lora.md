# MarkZhang0520/RiverGPT-Coder-1.5B-LoRA

## Resumen

RiverGPT-Coder-1.5B-LoRA es un adaptador LoRA en formato MLX para el modelo base Qwen/Qwen2.5-Coder-1.5B, desarrollado por el usuario MarkZhang0520. Se trata de un ajuste fino orientado a tareas de code completion mediante relleno en el medio (fill-in-the-middle, FIM), con enfasis en C++ segun las etiquetas del repositorio. El adaptador es de rango 8 aplicado sobre 8 capas, con escala 20, y se entreno durante 100 pasos sobre 2.139 ejemplos de FIM con el optimizador Adam y una tasa de aprendizaje de 1e-5.

El modelo hereda la arquitectura y el tamano del base Qwen2.5-Coder-1.5B, un transformer decoder-only de aproximadamente 1.500 millones de parametros con licencia Apache-2.0. El adaptador se distribuye en formato MLX (adapters.safetensors), no en formato PEFT, por lo que su uso esta ligado al ecosistema MLX de Apple, aunque el autor indica que puede fusionarse en el modelo base en bf16 mediante mlx_lm.fuse.

La relevancia de esta ficha es limitada: se trata de un adaptador experimental con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados y con un repositorio de 0.0 GB que sugiere que los pesos pueden no estar efectivamente subidos. Debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen2.5-Coder-1.5B) |
| Parametros totales | ~1.500 millones (modelo base); el adaptador LoRA anade un subconjunto reducido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-Coder-1.5B soporta hasta 32.768 tokens, segun la documentacion del modelo base) |
| Tipos de cuantizacion | adaptador entrenado sobre modelo MLX 4-bit; fusionable en base bf16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | adapters.safetensors (formato MLX, no PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B, un transformer decoder-only con atencion causal estandar. El ajuste es un LoRA de rango 8 sobre 8 capas con escala 20, entrenado con Adam a una tasa de aprendizaje de 1e-5 durante 100 pasos sobre 2.139 ejemplos de fill-in-the-middle. El entrenamiento se realizo sobre una version cuantizada a 4 bits en MLX, y el autor indica que la fusion en el modelo base bf16 esta soportada mediante mlx_lm.fuse.

No se especifica en la informacion disponible la composicion del dataset de entrenamiento mas alla del numero de ejemplos FIM, ni si hubo etapas de RLHF o DPO (el base Qwen2.5-Coder si las tuvo, pero no se detalla su impacto en este adaptador). La innovacion principal es el soporte de FIM para autocompletado de codigo en el ecosistema MLX, con enfasis declarado en C++.

## Capacidades

- Generacion de codigo y autocompletado mediante fill-in-the-middle (FIM), orientado a C++ segun las etiquetas del repositorio.
- Razonamiento sobre codigo heredado del base Qwen2.5-Coder-1.5B.
- Soporte bilingue en ingles y chino.
- Integracion con el ecosistema MLX de Apple para inferencia en hardware Apple Silicon.
- No se documenta soporte explicito de tool calling, function calling ni modo agente en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Autocompletado de codigo C++ en editores: el adaptador esta entrenado especificamente con ejemplos FIM, lo que lo hace adecuado para sugerir fragmentos en el punto del cursor dentro de un IDE, siempre que se despliegue sobre MLX en un Mac.
- Relleno de huecos en refactorizaciones: dado un contexto previo y posterior, el modelo puede proponer el bloque intermedio, util para completar funciones a medio escribir.
- Prototipado local en Apple Silicon: al estar en formato MLX, permite experimentar con ajuste fino de codigo en equipos Mac sin GPU dedicada, usando mlx_lm.fuse para fusionar el adaptador.
- Generacion de tests unitarios a partir de firmas de funciones: el modelo puede completar el cuerpo de pruebas dado el contexto de la funcion bajo prueba, aunque su tamano de 1.5B limita la complejidad manejable.
- Asistencia en proyectos bilingues en/zh: el soporte declarado de ambos idiomas permite generar comentarios y documentacion en cualquiera de los dos.
- Educacion y experimentacion con LoRA y FIM: el repositorio incluye codigo de entrenamiento en GitHub, lo que lo convierte en un caso de estudio para quienes quieran replicar el pipeline en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; el base de 1.5B en 4-bit ocupa aproximadamente 1 GB de pesos, y en bf16 alrededor de 3 GB, aunque estas cifras son estimaciones generales del base y no datos publicados por el autor.
- GPU recomendadas: el adaptador esta en formato MLX, por lo que el hardware objetivo son chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en consumer GPU: si, el base de 1.5B cabe en GPUs de consumo, pero el adaptador en si esta pensado para MLX; para CUDA seria necesario convertirlo a PEFT o fusionarlo y exportarlo.
- Opciones de despliegue: mlx_lm (fuse y generacion) segun la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RiverGPT-Coder-1.5B-LoRA | ~1.5B (base) | no disponible | Apache-2.0 | MLX (adapters.safetensors) | Adaptador FIM experimental, 0 descargas |
| Qwen2.5-Coder-1.5B | ~1.5B | 32.768 tokens | Apache-2.0 | safetensors, GGUF | Modelo base oficial, ampliamente adoptado |
| Qwen2.5-Coder-1.5B-Instruct | ~1.5B | 32.768 tokens | Apache-2.0 | safetensors, GGUF | Variante instruida del base, con benchmarks publicados |
| StarCoder2-3B | ~3B | 16.384 tokens | BigCode OpenRAIL-M | safetensors | Alternativa de codigo con licencia mas restrictiva |

## Limitaciones y advertencias

- El repositorio tiene 0.0 GB de tamano, lo que sugiere que los pesos del adaptador pueden no estar efectivamente disponibles para descarga.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- No se publican benchmarks ni evaluaciones cuantitativas, por lo que el rendimiento real es desconocido.
- El adaptador esta en formato MLX, no PEFT, lo que limita su uso fuera del ecosistema Apple y requiere conversion para otros frameworks.
- El entrenamiento fue muy corto (100 pasos, 2.139 ejemplos), lo que puede provocar sobreajuste o capacidad limitada de generalizacion.
- El enfasis declarado en C++ reduce la cobertura para otros lenguajes.
- Riesgo de alucinacion inherente a los modelos de 1.5B, especialmente en tareas de codigo complejas.
- Sesgos no documentados; el base Qwen2.5-Coder puede presentar sesgos linguisticos y de dominio no evaluados en este adaptador.
- Licencia Apache-2.0 permite uso comercial, pero el autor remite al repositorio de GitHub para las licencias de los datos de entrenamiento, que no se detallan aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarkZhang0520/RiverGPT-Coder-1.5B-LoRA
- Modelo fusionado: https://huggingface.co/MarkZhang0520/RiverGPT-Coder-1.5B
- Codigo de entrenamiento: https://github.com/JiangWanZhengChouYv/RiverGPT-Coder
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
