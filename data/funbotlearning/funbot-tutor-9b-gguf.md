# funbotlearning/funbot-tutor-9b-gguf

## Resumen

Funbot Tutor 9B es un ajuste fino del modelo Qwen/Qwen3.5-9B desarrollado por Funbot Learning, orientado especificamente a la funcion de entrenador de deberes (homework coach) para estudiantes de primaria y secundaria (K-12) dentro de la aplicacion de escritorio Funbot. El modelo no esta disenado para resolver los ejercicios, sino para guiar al alumno mediante preguntas y pistas, evitando entregar respuestas finales, frases hechas o redacciones completas. Este repositorio distribuye exclusivamente la exportacion cuantizada en GGUF Q4_K_M del ajuste fino, pensada para ejecutarse en local con llama.cpp.

Tecnicamente se trata de un fine-tune QLoRA (rango 16, alpha 16, 3 epocas, longitud maxima de secuencia 4096) sobre los pesos de Qwen3.5-9B, con los adaptadores fusionados en los pesos base y posteriormente convertidos a GGUF. El modelo cuenta con 9.197.093.888 parametros totales y el archivo cuantizado ocupa 5.780.090.560 bytes (5,383 GiB). La licencia es Apache-2.0, la misma que el modelo base.

Su relevancia radica en el enfoque de privacidad: al ejecutarse en el ordenador de la familia mediante llama.cpp, no requiere enviar conversaciones de menores a servicios en la nube. Ademas, el autor publica mediciones de rendimiento reales en hardware de consumo (RTX 3080), lo que facilita evaluar su viabilidad practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B); no se detalla en la model card |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso secuencias de hasta 4096 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `funbot-tutor-9b-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer de 9.197.093.888 parametros, y se ajusta mediante QLoRA con rango 16, alpha 16, 3 epocas y longitud maxima de secuencia de 4096 tokens, sobre una mezcla de conversaciones de tutoria propia de Funbot ("Funbot teaching mix"). Los adaptadores LoRA se fusionan posteriormente en los pesos base y el resultado se exporta a GGUF con cuantizacion Q4_K_M. La model card no especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

No se documentan innovaciones arquitectonicas propias de este fine-tune: las capacidades estructurales (atencion, contexto, decodificacion) son las del modelo base Qwen3.5-9B, cuya model card remite el autor para cualquier detalle adicional. La innovacion principal del proyecto es de producto: un comportamiento de tutoria socratica aprendido por ajuste fino, disenado para funcionar junto al system prompt y las comprobaciones de seguridad de la aplicacion Funbot.

## Capacidades

- Generacion de texto conversacional orientada a tutoria educativa de estudiantes K-12.
- Coaching socratico: formula preguntas guia y ofrece pistas en lugar de respuestas finales.
- Restriccion deliberada de comportamiento: entrenado para no escribir deberes, frases o redacciones completas por el alumno.
- Ejecucion local y privada en el ordenador de la familia mediante llama.cpp.
- Compatible con cualquier herramienta basada en llama.cpp para evaluacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Tutoria de matematicas de primaria y secundaria: el modelo plantea preguntas del tipo "que operacion crees que hace falta aqui" para que el alumno llegue solo al resultado, en lugar de resolver la ecuacion por el.
- Apoyo en comprension lectora: ante un texto y preguntas de comprension, ofrece pistas sobre donde releer y que buscar, sin redactar la respuesta final.
- Acompanamiento en redaccion: guia la estructura de un parrafo o ensayo con preguntas sobre tesis, argumentos y ejemplos, evitando escribir el texto completo por el estudiante.
- Refuerzo de ciencias: descompone un problema de fisica o quimica en pasos y pide al alumno que identifique datos y magnitudes antes de calcular.
- Practica de idiomas y vocabulario: propone ejercicios guiados y corrige con pistas sobre la regla gramatical implicada.
- Despliegue domestico con privacidad: al ejecutarse en local con llama.cpp sobre una GPU de consumo, las conversaciones de menores no salen del ordenador familiar.
- Evaluacion e integracion por desarrolladores: cualquier herramienta compatible con llama.cpp puede cargar el GGUF para probar el comportamiento de tutoria, teniendo en cuenta que fuera del prompt de la app Funbot los resultados pueden diferir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de velocidad en una maquina de prueba (RTX 3080 10 GB, Ryzen 9 5900X con 12 hilos, llama.cpp b12343 Vulkan, `llama-bench` pp256/tg64, 2 repeticiones):

| Configuracion | Generacion (tokens/s) | Procesamiento de prompt (tokens/s) |
|---|---|---|
| GPU con offload completo (ngl 99) | 89,0 | 3135,2 |
| Solo CPU (ngl 0) | 4,7 | no disponible |

Estos datos provienen de una unica maquina y no constituyen un requisito de hardware.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 5,383 GiB, por lo que la inferencia con offload completo encaja en GPUs de 8-10 GB de VRAM o superiores.
- GPU recomendadas: RTX 3080 10 GB como referencia medida por el autor; GPUs con 10 GB o mas de VRAM pueden alojar el modelo completo. En GPUs con menos VRAM puede recurrirse a offload parcial de capas.
- Cabe en GPU de consumo: si, segun la medicion del autor en una RTX 3080 10 GB con 89,0 tokens/s de generacion.
- Opciones de despliegue: llama.cpp (runtime previsto, `llama-cli -m funbot-tutor-9b-Q4_K_M.gguf`), la aplicacion de escritorio Funbot y cualquier herramienta compatible con llama.cpp. vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: 89,0 tokens/s de generacion y 3135,2 tokens/s de procesamiento de prompt con offload completo en GPU; 4,7 tokens/s de generacion en modo solo CPU (Ryzen 9 5900X, 12 hilos).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparaciones con otros modelos de tutoria o del mismo tamano, por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M reduce la calidad respecto a los pesos fusionados en precision completa.
- Como cualquier modelo de lenguaje, puede ser inexacto, saltarse pasos o desviarse; no es un profesor ni un evaluador, y se recomienda supervision de un adulto o docente.
- Esta entrenado como tutor, no como asistente de proposito general; su comportamiento fuera de ese rol puede ser deficiente.
- El comportamiento de seguridad y tutoria depende en parte del system prompt y las comprobaciones de la aplicacion Funbot; usar el GGUF en crudo puede producir resultados distintos.
- Solo declara soporte de ingles; no hay datos sobre calidad en castellano u otros idiomas.
- Sesgos conocidos: no se documentan en la model card.
- Riesgo de alucinacion: presente, como en todo modelo de lenguaje; la model card advierte explicitamente de posibles errores y pasos omitidos.
- Licencia Apache-2.0: permite uso comercial y redistribucion, pero conviene revisar tambien la model card y licencia del modelo base Qwen/Qwen3.5-9B al redistribuir los pesos.
- El modelo esta pensado para menores: cualquier despliegue en produccion deberia mantener las comprobaciones de seguridad de la app original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/funbotlearning/funbot-tutor-9b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del autor: https://huggingface.co/funbotlearning
- Colaborador: https://huggingface.co/zernon916
