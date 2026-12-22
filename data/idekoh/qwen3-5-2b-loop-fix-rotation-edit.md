# idekoh/Qwen3.5-2B-loop-fix-rotation-edit

## Resumen

`idekoh/Qwen3.5-2B-loop-fix-rotation-edit` es una version editada por pesos de Qwen3.5-2B, el modelo de lenguaje de 2.390.384.448 parametros desarrollado por Qwen (Alibaba). La edicion la publica el usuario idekoh y aplica sobre el checkpoint original una correccion de bucle ("loop fix") aprendida en el modelo hermano Qwen3.5-0.8B, transferida al 2B mediante una rotacion ortogonal mas un escalado ajustados sobre texto compartido, y escrita en las matrices MLP por minimos cuadrados, sin ningun paso de gradiente.

El interes de esta ficha no es el modelo base en si, sino la tecnica de edicion: demuestra que una edicion de pesos realizada en un LLM pequeno puede trasladarse a modelos hasta 64 veces mayores manteniendo el efecto funcional. En el caso concreto, la edicion eleva la puntuacion en MATH-500 del 67,7 % al 86,9 % (con presence penalty 1,5) y del 45,4 % al 85,1 % (sin presence penalty),ERo a costa de degradar HumanEval+ (57,6 % a 49,2 %) y MBPP+ (52,3 % a 43,3 %).

El checkpoint se distribuye en safetensors, con licencia Apache-2.0 heredada del modelo base y la edicion bajo CC BY 4.0. La arquitectura concreta, los idiomas y la longitud de contexto no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B; tipo `qwen3_5_text`) |
| Parametros totales | 2.390.384.448 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base); edicion bajo CC BY 4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,8 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| `tie_word_embeddings` | false (matriz de salida almacenada por separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer de 2.390.384.448 parametros. Sobre ese checkpoint no se ha realizado ningun entrenamiento adicional: la modificacion es una edicion de pesos pura, sin pasos de gradiente. El procedimiento descrito por el autor consiste en tomar el cambio que produce el loop fix en los estados ocultos de Qwen3.5-0.8B, rotarlo mediante una transformacion ortogonal acompanada de un unico factor de escala ajustados sobre texto compartido entre ambos modelos, y escribirlo en las matrices MLP del 2B resolviendo por minimos cuadrados. El sesgo de tokens introducido por la edicion se escribe despues en la matriz de salida como un cambio de rango 1, de modo que los embeddings de entrada quedan intactos y la matriz de salida se almacena por separado (`tie_word_embeddings` en false).

La edicion original es el loop fix de Qwen3.5-0.8B atribuido a GPT-6 Astra, publicado en el repositorio `RikiyaT/lm_understand-logs` bajo CC BY 4.0, dentro del trabajo "Sparks of Weight-Space Programming". El checkpoint resultante carga como un checkpoint estandar de transformers sin cambios en el codigo de inferencia. El autor indica que la escritura rotada por si sola conserva mejor las puntuaciones de codigo (56,4 % en HumanEval+ y 46,7 % en MBPP+), y que la degradacion final proviene principalmente del sesgo de tokens anadido en la matriz de salida.

## Capacidades

- Generacion de texto autoregresiva en el modelo base Qwen3.5-2B.
- Razonamiento matematico reforzado por la edicion: el loop fix incrementa de forma marcada la puntuacion en MATH-500 (ver seccion de benchmarks).
- Generacion de codigo: el modelo base la soporta, pero esta edicion concreta la degrada respecto al original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico con penalizacion de presencia: el modelo esta optimizado para tareas donde se aplica presence penalty 1,5 y varias muestras (4 en la evaluacion), alcanzando 86,9 % en MATH-500. Adecuado para pipelines de resolucion de problemas matematicos con muestreo multiple y agregacion.
- Razonamiento matematico sin penalizacion de presencia: la mejora es aun mayor respecto al base (85,1 % frente a 45,4 %), lo que lo hace util en entornos donde no se controla la configuracion de decodificacion.
- Investigacion sobre edicion de pesos: el checkpoint sirve como caso reproducible para estudiar la transferencia de ediciones entre modelos de distinto tamano y validar tecnicas de weight editing sin reentrenamiento.
- Evaluacion comparativa de tecnicas de edicion: junto con `idekoh/Qwen3.5-2B-loop-fix-next-token-diff`, permite comparar dos metodos de transferencia del mismo loop fix (rotacion frente a diff de siguiente token) sobre las mismas metricas.
- Despliegue ligero en GPU de consumo: con 2.390.384.448 parametros en bfloat16 (unos 4,8 GB de pesos) el checkpoint cabe en GPUs de consumo con 8-12 GB de VRAM, aunque no hay datos de latencia publicados.
- Base para experimentos de edicion adicional: al cargar como checkpoint estandar de transformers, puede usarse como punto de partida para aplicar nuevas ediciones de pesos y medir su efecto aislado.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-2B | Este modelo |
|---|---|---|
| MATH-500 (temperature 0,6, presence penalty 1,5, 4 muestras, 32.768 tokens) | 67,7 % | 86,9 % |
| MATH-500, sin presence penalty | 45,4 % | 85,1 % |
| HumanEval+ | 57,6 % | 49,2 % |
| MBPP+ | 52,3 % | 43,3 % |

Notas del autor: MATH-500 es la media de dos semillas de muestreo (87,05 % y 86,65 %). La escritura rotada sin el sesgo de tokens da 56,4 % en HumanEval+ y 46,7 % en MBPP+. El mismo loop fix aprendido a partir de su diff de siguiente token mantiene y mejora las puntuaciones de codigo en `idekoh/Qwen3.5-2B-loop-fix-next-token-diff`.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 4,8 GB para los pesos en bfloat16 (tamano del repositorio), mas memoria para el contexto y las activaciones; no se publican cifras de VRAM total.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el checkpoint en bfloat16 cabe en GPUs de consumo con 8-12 GB de VRAM, pero el autor no lo documenta.
- Opciones de despliegue: carga estandar con `transformers` (`AutoModelForCausalLM.from_pretrained` con `torch_dtype="bfloat16"` y `device_map="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | MATH-500 (penalty 1,5) | MATH-500 (sin penalty) | HumanEval+ | MBPP+ | Licencia |
|---|---|---|---|---|---|---|
| Qwen3.5-2B (base) | 2.390.384.448 | 67,7 % | 45,4 % | 57,6 % | 52,3 % | Apache-2.0 |
| Este modelo (rotation edit) | 2.390.384.448 | 86,9 % | 85,1 % | 49,2 % | 43,3 % | Apache-2.0 + CC BY 4.0 |
| `idekoh/Qwen3.5-2B-loop-fix-next-token-diff` | 2.390.384.448 | no disponible | no disponible | mantiene y mejora (segun el autor) | mantiene y mejora (segun el autor) | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Degradacion en generacion de codigo: HumanEval+ baja de 57,6 % a 49,2 % y MBPP+ de 52,3 % a 43,3 %; el autor atribuye la mayor parte de la perdida al sesgo de tokens escrito en la matriz de salida.
- Configuracion de decodificacion sensible: la mejora en MATH-500 depende de la presence penalty; con y sin ella el resultado cambia (86,9 % frente a 85,1 %), pero la comparacion con el base muestra que el base es mucho mas sensible a este parametro.
- Transferencia de edicion: la tecnica asume la existencia de texto compartido entre el modelo donante (0.8B) y el receptor (2B) para ajustar la rotacion y el escalado; no se documenta su comportamiento fuera de ese supuesto.
- Atribucion obligatoria: la edicion original es CC BY 4.0 y requiere atribucion (GPT-6 Astra, `RikiyaT/lm_understand-logs`), ademas de la licencia Apache-2.0 del modelo base.
- Longitud de contexto, idiomas y arquitectura interna: no documentados en la informacion disponible, por lo que no se puede garantizar su comportamiento en contextos largos ni multilingues.
- Modelo de investigacion con 26 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idekoh/Qwen3.5-2B-loop-fix-rotation-edit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante con next-token diff: https://huggingface.co/idekoh/Qwen3.5-2B-loop-fix-next-token-diff
- Blog post del metodo: https://kohsukeide.github.io/blog/posts/weight-edit-files/
- Repositorio de codigo y evaluacion: https://github.com/KohsukeIde/next-token-diffs
- Repositorio del loop fix original: https://github.com/RikiyaT/lm_understand-logs
- Blog "Sparks of Weight-Space Programming": https://rikiyat.github.io/blog/weight-space-programming/
