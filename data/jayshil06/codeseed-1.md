# jayshil06/CodeSeed-1

## Resumen

CodeSeed 1 es un modelo de generacion de codigo de pequeno tamano desarrollado por el usuario de Hugging Face jayshil06, disenado como motor para el asistente de terminal CodeSeed. Su objetivo es escribir y corregir fragmentos cortos de codigo en 11 lenguajes de programacion (Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y shell) y ejecutarse en una CPU convencional, lo que lo hace adecuado para entornos con recursos muy limitados.

El modelo es un transformer decoder-only de aproximadamente 111 millones de parametros, con 12 capas, 12 cabezas de atencion y una anchura de 768. Tiene una ventana de contexto de 1.024 tokens y utiliza un tokenizador BPE a nivel de byte con 32.768 tokens. Fue entrenado desde cero en una TPU v5e-8 de Kaggle.

Es relevante ahora porque representa un ejemplo de modelo de codigo extremadamente ligero y de licencia permisiva (MIT), orientado a despliegue local y sin dependencias de la libreria `transformers` (los pesos son PyTorch personalizados). No obstante, la model card advierte de que el modelo esta en entrenamiento y que, hasta que se suban los archivos definitivos, la pagina sirve una version anterior de 6,37 millones de parametros que solo maneja Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | ~111 millones (version en entrenamiento); 6,37 millones (version anterior servida actualmente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (peticiones); lenguajes de programacion: Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y shell |
| Licencia | MIT |
| Formato de pesos | PyTorch personalizado (`transformer.pt`, `bpe.json`); no compatible con `transformers` |

## Arquitectura y entrenamiento

CodeSeed 1 es un transformer decoder-only con 12 capas, 12 cabezas de atencion y una dimension de modelo de 768, lo que arroja unos 111 millones de parametros. El tokenizador es un BPE a nivel de byte con un vocabulario de 32.768 tokens. El modelo se entreno desde cero en una Kaggle TPU v5e-8.

Los datos de entrenamiento provienen exclusivamente de codigo con licencia permisiva (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, ISC, CC0-1.0 o Unlicense). Las fuentes son `codeparrot/github-code-clean` para preentrenamiento sobre codigo publico de GitHub, `bigcode/commitpackft` para cambios reales de codigo y sus mensajes de commit, `bigcode/self-oss-instruct-sc2-exec-filter-50k` para tareas de Python con respuestas probadas, y ejercicios propios de CodeSeed para las tareas del CLI y rechazos de peticiones daninas. Se eliminaron archivos con claves, tokens o claves privadas, y las direcciones de correo se sustituyeron por `user@example.com`. Python representa aproximadamente el 30% de los datos de entrenamiento.

El repositorio incluye, ademas del modelo principal, un pequeno modelo de reconocimiento del tipo de peticion (`language.bin`, `language.json`), un decoder auxiliar (`weights.bin`, `config.json`) y un archivo `references.jsonl` con ejemplos de codigo enlazados a sus fuentes.

## Capacidades

- Generacion de codigo en 11 lenguajes: Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, PHP y shell.
- Correccion de fragmentos de codigo cortos.
- Comprension de peticiones redactadas en ingles.
- Clasificacion del tipo de peticion mediante el modelo auxiliar incluido en el repositorio.
- Ejecucion en CPU convencional.
- Funcionamiento offline tras la primera descarga de archivos.
- Rechazo de peticiones daninas (entrenado con ejemplos de rechazo).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de terminal para programadores: CodeSeed 1 se integra en el CLI de CodeSeed para escribir y corregir fragmentos de codigo directamente desde la terminal, funcionando en CPU y sin conexion tras la descarga inicial.
- Autocompletado de fragmentos cortos en editores ligeros: su contexto de 1.024 tokens y su tamano reducido lo hacen adecuado para sugerir lineas o funciones breves en entornos con recursos escasos.
- Generacion de scripts de shell y automatizacion: el modelo cubre shell, Python y otros lenguajes, por lo que puede redactar scripts sencillos de automatizacion de tareas.
- Educacion y aprendizaje de programacion: puede generar ejemplos breves en varios lenguajes para ilustrar conceptos, con la advertencia de revisar siempre la salida.
- Prototipado rapido en entornos sin GPU: al ejecutarse en CPU, permite probar ideas de generacion de codigo en portatiles o contenedores sin acelerador.
- Filtrado de peticiones en aplicaciones de codigo: el pequeno modelo clasificador incluido (`language.bin`) puede usarse para reconocer el tipo de peticion antes de enrutarla al modelo principal.
- Correccion de commits y mensajes: entrenado con `commitpackft`, puede apoyar la generacion de mensajes de commit o sugerencias de cambio en revisiones de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de las pruebas se anadiran tras finalizar el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~111 millones de parametros en precision completa (fp32) el modelo ocupa aproximadamente 0,44 GB de pesos, y menos en fp16 o cuantizado.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecutarse en CPU.
- Cabe en GPU de consumo: si, con amplio margen, dado su tamano reducido.
- Opciones de despliegue: pesos PyTorch personalizados cargados por el CLI de CodeSeed; no compatible con `transformers`, por lo que no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de generacion de codigo.

## Limitaciones y advertencias

- El modelo esta en entrenamiento; hasta que se suban los archivos definitivos, la pagina sirve una version anterior de 6,37 millones de parametros que solo maneja Python.
- Puede producir codigo incorrecto o inseguro; se recomienda revisar cada respuesta antes de usarla.
- Funciona mejor con peticiones cortas y enfocadas.
- Los lenguajes con menos datos de entrenamiento, como Rust y Go, son mas debiles que Python.
- El contexto esta limitado a 1.024 tokens.
- Las peticiones deben escribirse en ingles.
- Los pesos no son compatibles con la libreria `transformers`.
- La licencia del modelo es MIT, pero los datos de entrenamiento conservan sus propias licencias; `references.jsonl` contiene extractos de otros proyectos open source listados en `NOTICE.txt`.
- No se han publicado resultados de benchmarks, por lo que el rendimiento real no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/jayshil06/CodeSeed-1
- Repositorio CodeSeed: https://github.com/Jayshil06/CodeSeed
- Dataset codeparrot/github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset bigcode/commitpackft: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
