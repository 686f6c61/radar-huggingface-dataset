# mlboydaisuke/granite-4.2-3b-MLX-w4

## Resumen

`mlboydaisuke/granite-4.2-3b-MLX-w4` es una cuantizacion en 4 bits del modelo `ibm-granite/granite-4.2-3b` de IBM, convertida al formato MLX mediante `mlx-lm` 0.32.2 con cuantizacion afina y grupos de 32. El objetivo concreto de este artefacto no es ser un modelo nuevo, sino servir como referencia reproducible en el benchmark `edge-llm-bench`, que compara tiempos de ejecucion entre runtimes solo cuando el cuerpo, el embedding de tokens y la cabeza de salida del modelo comparten los mismos anchos de cuantizacion.

La relevancia para desarrolladores e investigadores que trabajan en Apple silicon es directa: permite ejecutar un modelo de 3B en 4 bits con pesos alineados a los de `granite-4.2-3b_int4_light_v0200.litertlm` del proyecto `litert-community/granite-4.2-3b`, lo que habilita comparaciones justas entre MLX y LiteRT. El repositorio ocupa 2,3 GB y se publica bajo licencia Apache 2.0.

Conviene marcar expectativas: el autor no publica evaluacion de calidad, idiomas ni datos de rendimiento numerico, y el propio repo indica que el recuento de parametros no esta verificado. La model card aporta una comprobacion funcional basica (cuatro preguntas cortas respondidas correctamente con `mlx-lm` 0.32.2 sobre CPU x86_64 Linux).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada |
| Parametros totales | no disponible (el repositorio base se denomina 3b; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina, group_size 32 en todas las capas lineales (cuerpo), token embedding y output head; tensores pequenos (81, como las normalizaciones) en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); requiere `mlx-lm` 0.32.2 o compatible |

## Arquitectura y entrenamiento

El artefacto es una conversion cuantizada, no un entrenamiento nuevo. El autor parte de `ibm-granite/granite-4.2-3b` en la revision `4e9c275e232f10211ec88644d106a1f6a1b60e06` y aplica `convert()` de `mlx-lm` 0.32.2 con `quantize=True`, `q_bits=4` y `q_group_size=32`. El predicado de cuantizacion (`quant_predicate`) retorna `{"bits": 4, "group_size": 32}` para todo modulo que exponga `to_quantized` y `False` para el resto, de modo que las normas y otros tensores pequenos permanecen en bfloat16.

No hay informacion sobre arquitectura interna del modelo base (tipo de transformer, atencion, RLHF/DPO, composicion del dataset o numero de tokens de entrenamiento) en los materiales disponibles. El unico punto tecnico especifico declarado es el diseno de la cuantizacion para que los anchos de bits coincidan con un artefacto LiteRT (`granite-4.2-3b_int4_light_v0200.litertlm` de `litert-community`), lo que permite comparar runtimes sin sesgo por precision de pesos.

## Capacidades

- Generacion de texto conversacional en ingles, segun el `pipeline_tag: text-generation` y la comprobacion funcional descrita por el autor (cuatro preguntas cortas correctas).
- Soporte de flujo de generacion con `mlx_lm.generate` sobre Apple silicon y, segun el autor, tambien sobre CPU x86_64 Linux.
- Compatibilidad con `mlx-lm` 0.32.2; no se documentan interfaces de chat ni plantillas de prompt en la informacion disponible.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento ampliado: no disponibles.
- Multilingue: no disponible; los idiomas no estan documentados en el repo.
- El artefacto esta orientado a benchmarking reproducible de runtimes, no a maxima calidad de salida.

## Casos de uso

- Benchmark de runtimes en Apple silicon: el modelo es la pieza de referencia directa para medir tokens por segundo de MLX frente a LiteRT con anchos de bits identicos (4 bits en cuerpo, embedding y cabeza), lo que elimina la variable de precision en la comparacion.
- Validacion de pipelines `mlx-lm`: permite verificar rapidamente una instalacion (por ejemplo, `mlx-lm==0.32.2`) comprobando que el flujo `mlx_lm.generate` carga los pesos y produce texto coherente.
- Pruebas de humo en CI multiplataforma: el autor documenta una verificacion funcional en CPU x86_64 Linux, lo que lo hace util como caso de prueba de integracion continua para entornos que no disponen de GPU ni de Apple silicon en todos los runners.
- Evaluacion de cuantizacion en modelos pequenos: al fijar embedding y output head tambien en 4 bits, sirve para estudiar la degradacion de calidad y el ahorro de memoria frente al modelo base sin cuantizar.
- Inferencia local en portatiles Apple silicon: con 2,3 GB de repositorio, es candidato para pruebas y prototipos de generacion de texto en equipos con memoria unificada limitada.
- Investigacion sobre formatos portables: para proyectos que comparan MLX, safetensors y `litertlm`, el repositorio actua como denominador comun con cuantizacion equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La mesa de bits por grupo es el unico dato tecnico cuantitativo aportado por el autor.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio pesa 2,3 GB, por lo que la inferencia en 4 bits cabe previsiblemente en torno a 3-4 GB contando pesos, buffers de atencion y contexto; no hay mediciones publicadas por el autor.
- GPUs recomendadas: el runtime es MLX, orientado a Apple silicon (chips serie M). No se documentan pruebas en GPU NVIDIA o AMD.
- Cabida en GPU de consumo: viable en Mac con memoria unificada de 8 GB o superior por el tamano del artefacto, aunque la estimacion exacta no esta publicada.
- Opciones de despliegue: `mlx-lm` 0.32.2 es la unica herramienta documentada (`mlx_lm.generate`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mlboydaisuke/granite-4.2-3b-MLX-w4` | ~3B (no verificado) | no disponible | 4 bits MLX, group 32 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `ibm-granite/granite-4.2-3b` | 3B (segun nombre) | no disponible | no cuantizado | Apache 2.0 | Repositorio original de IBM |
| `granite-4.2-3b_int4_light_v0200.litertlm` (`litert-community/granite-4.2-3b`) | 3B (segun nombre) | no disponible | 4 bits, anchos equivalentes | no disponible en la informacion proporcionada | Hugging Face |

La diferencia practica entre estos tres artefactos es el runtime y el formato de pesos: MLX frente a LiteRT frente a pesos sin cuantizar; los anchos de bits del modelo evaluado se disenaron para igualar a los del artefacto LiteRT.

## Limitaciones y advertencias

- El autor advierte que el recuento de parametros del repositorio no esta verificado; no conviene dimensionar infraestructura asumiendo el tamano del nombre.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K ni similares), y la unica validacion descrita es de cuatro preguntas cortas.
- Los idiomas soportados no estan documentados, por lo que el uso en castellano no esta respaldado por ninguna prueba en la informacion disponible.
- La cuantizacion de 4 bits afecta tambien al token embedding y a la output head, un ajuste mas agresivo que dejar esas capas en mayor precision; puede degradar la calidad frente al modelo base.
- La model card senala que el repositorio original no tiene fichero de licencia y que el README de IBM declara Apache 2.0; el texto Apache 2.0 se incluye en este repositorio. Para uso comercial conviene reverificar la licencia en el modelo base.
- El artefacto depende de una version concreta de `mlx-lm` (0.32.2); versiones distintas pueden no cargarlo correctamente.
- Repositorio sin traccion (0 descargas, 0 likes) y sin evaluacion externa: el soporte y el mantenimiento no estan garantizados.
- Existe riesgo de alucinacion propio de los modelos de lenguaje de este tamano; no se documentan mitigaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/granite-4.2-3b-MLX-w4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Benchmark de runtimes `edge-llm-bench`: https://github.com/john-rocky/edge-llm-bench
- Repositorio LiteRT con anchos de cuantizacion equivalentes: https://huggingface.co/litert-community/granite-4.2-3b
