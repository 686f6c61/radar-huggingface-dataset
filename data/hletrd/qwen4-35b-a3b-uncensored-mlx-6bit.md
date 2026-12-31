# hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen
hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion en 6 bits, en formato MLX y con las restricciones de alineamiento eliminadas ("uncensored" / "abliterated"), del modelo MoE Qwen4-35B-A3B desarrollado por Qwen (Alibaba). El identificador indica una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, aunque el recuento de parametros no esta verificado por Hugging Face y el repositorio ocupa 47,1 GB en pesos safetensors cuantizados a 6 bits.

El modelo resuelve la necesidad de ejecutar un MoE de gran tamano en hardware Apple Silicon mediante la libreria MLX, manteniendo un consumo de memoria reducido respecto a los pesos en precision completa o bf16. La variante elimina los mecanismos de rechazo del modelo base, lo que resulta relevante para investigadores que estudian el comportamiento de modelos sin fine-tuning de seguridad y para desarrolladores que necesitan generar contenido sin filtros predefinidos, siempre asumiendo la responsabilidad legal y etica del caso de uso.

El repositorio es de acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. Fue creado el 6 de diciembre de 2026 y actualizado el 30 de diciembre de 2026, con 1.598 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun tag qwen4_moe |
| Parametros totales | 35.000 millones (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3.000 millones (segun nombre del modelo; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX), tag "quantized" |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX) |
| Tamano del repositorio | 47,1 GB |
| Libreria | MLX |
| Acceso | Restringido (gated) en Hugging Face |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
La arquitectura corresponde al modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token segun la nomenclatura del identificador, lo que situa su coste de inferencia en el orden de un modelo denso de 3B. Los detalles concretos de la arquitectura interna (numero de capas, dimension de atencion, numero de expertos y estrategia de enrutamiento) no estan publicados en la informacion disponible.

Este repositorio especifico incorpora dos modificaciones sobre el modelo base: la cuantizacion a 6 bits en formato MLX para ejecucion en Apple Silicon, y la eliminacion del alineamiento mediante tecnicas de abliteration y fine-tuning "uncensored". No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos, la composicion de los datos, ni si el modelo base empleo RLHF, DPO o razonamiento reforzado. Tampoco se documenta el procedimiento exacto de abliteration aplicado por el autor.

## Capacidades
- Generacion de texto en modo conversacional y de completado, segun los tags del repositorio.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B; no se publican evaluaciones especificas.
- Eficiencia computacional propia de un MoE con ~3.000 millones de parametros activos, que reduce el coste por token frente a un modelo denso de 35.000 millones.
- Ejecucion nativa en Apple Silicon mediante la libreria MLX, con pesos cuantizados a 6 bits.
- Eliminacion de mecanismos de rechazo ("uncensored", "abliterated"): el modelo no aplica los filtros de seguridad estandar del modelo base.
- Soporte de tool calling, agents, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.

## Casos de uso
- Investigacion sobre alineamiento y seguridad: el modelo permite comparar el comportamiento del Qwen4-35B-A3B original frente a una version abliterated en las mismas condiciones de inferencia, midiendo tasas de rechazo, coherencia y degradacion de capacidades.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o narrativa con tematicas sensibles, escenario en el que los modelos alineados suelen rechazar peticiones legitimas.
- Evaluacion de red teaming: uso como modelo "objetivo" para probar guardarrailes y clasificadores de contenido en pipelines de moderacion, generando respuestas adversarias controladas.
- Prototipado local en Mac: desarrollo de asistentes conversacionales sobre Apple Silicon aprovechando la cuantizacion MLX a 6 bits, que reduce la huella de memoria respecto a bf16.
- Procesamiento de codigo y tareas de razonamiento en local: el modelo hereda la arquitectura MoE de Qwen4-35B-A3B y permite ejecutar tareas de generacion de codigo sin salida a la nube, sin coste por token.
- Experimentos academicos reproducibles: el formato safetensors y la licencia Apache 2.0 facilitan la inclusion del modelo en estudios comparativos y publicaciones, siempre que se acepte la condicion de acceso restringido.
- Inferencia de bajo coste por token: al activar solo ~3.000 millones de parametros por paso, el modelo sirve cargas de generacion de texto donde el presupuesto de computo es limitado pero se requiere calidad de un modelo de 35.000 millones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/ memoria unificada estimada: el repositorio pesa 47,1 GB en 6 bits; para cargar los pesos y ejecutar inferencia se recomienda al menos 64 GB de memoria unificada en Apple Silicon. No se dispone de mediciones oficiales del autor.
- GPU compatibles: la libreria MLX esta disenada para Apple Silicon (chips M1, M2, M3 y M4 en sus variantes Pro, Max y Ultra). No es ejecutable de forma nativa en GPU NVIDIA o AMD con este formato.
- Compatibilidad con GPU de consumo: si cabe en equipos Apple con 64 GB o mas de memoria unificada (por ejemplo, Mac Studio o MacBook Pro con M3/M4 Max o Ultra). En tarjetas graficas de consumo no aplica el formato MLX; en un equipo NVIDIA seria necesario convertir los pesos a otro formato (GGUF, safetensors HF), no incluido en el repositorio.
- Opciones de despliegue: MLX y mlx-lm en macOS. No se publican versiones GGUF, vLLM, TGI ni Ollama para este repositorio concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / despliegue | Acceso |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B / 3B (no verificado) | No disponible | Apache 2.0 | MLX safetensors 6 bits | Restringido (gated) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B (segun nomenclatura) | No disponible | Apache 2.0 | Safetensors, bf16/fp16 | Publico |
| Versiones GGUF de Qwen4-35B-A3B | 35B / 3B | No disponible | Apache 2.0 | GGUF (llama.cpp, Ollama) | No disponible |
| Versiones abliterated de Qwen4-35B-A3B en otros formatos | 35B / 3B | No disponible | Apache 2.0 | Safetensors HF o GGUF | No disponible |

La principal diferencia frente al modelo base es la cuantizacion a 6 bits en MLX y la eliminacion de filtros de seguridad. El modelo base conserva el alineamiento original y se distribuye en mayor precision, con mayor requisito de memoria.

## Limitaciones y advertencias
- La eliminacion de alineamiento mediante abliteration puede degradar la calidad general, la coherencia y la precision de razonamiento respecto al modelo base; no se publican evaluaciones que cuantifiquen esta perdida.
- Riesgo elevado de generacion de contenido danino, sesgado o ilegal: no existe rechazo de peticiones y la responsabilidad recae integramente en el usuario.
- Riesgo de alucinacion no cuantificado; el autor no publica tasas de error ni evaluaciones en tareas factuales.
- Longitud de contexto, idiomas y capacidades de tool calling no documentados en la ficha del repositorio.
- El recuento de parametros (35B totales, 3B activos) procede del nombre del modelo y no ha sido verificado por Hugging Face.
- Acceso restringido: es necesario aceptar condiciones en Hugging Face, por lo que la distribucion no es completamente abierta pese a la licencia Apache 2.0.
- Formato exclusivamente MLX: no es directamente utilizable en servidores con GPU NVIDIA, lo que limita su despliegue en produccion fuera de macOS.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar la procedencia del modelo base y las implicaciones del etiquetado "uncensored" en su jurisdiccion.
- No se documenta el procedimiento de cuantizacion (grupo de cuantizacion, calibracion) ni el impacto de la cuantizacion a 6 bits en el rendimiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria MLX: https://github.com/ml-explore/mlx
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
