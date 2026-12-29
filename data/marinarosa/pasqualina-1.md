# marinarosa/pasqualina-1

## Resumen

Pasqualina-1 es un modelo de correccion gramatical y edicion minima de texto en ingles, desarrollado por el usuario de Hugging Face marinarosa y publicado bajo licencia Apache-2.0. Con 1.080.632.832 parametros, parte del modelo base openbmb/MiniCPM5-1B-Base y esta especializado en la tarea de correccion gramatical (GEC) con edicion minima: corrige errores reales de gramatica e idiomaticos, en particular calcos y falsos amigos procedentes del portugues de Brasil, sin reescribir texto que ya es ingles americano natural.

El modelo resuelve un problema concreto: los LLM de proposito general tienden a reescribir frases con un registro excesivamente formal y a introducir cambios innecesarios. Pasqualina-1 esta ajustado para realizar el menor numero de cambios posible y devolver el texto verbatim cuando no hay nada que corregir. Se distribuye en formato safetensors para uso con transformers y cuenta con una exportacion GGUF (Q4_K_M, 688 MB) para inferencia local en CPU. El repositorio ocupa 2,2 GB y el modelo registra 82 descargas en el Hub.

Es relevante ahora por su enfoque de edicion minima, su licencia comercialmente permisiva (sin corpus GEC solo de investigacion) y su tamano reducido, que permite ejecutarlo en portatiles o servidores sin GPU. Existe una version posterior, pasqualina-1.2, y una variante GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (segundo los tags del Hub), heredada de MiniCPM5-1B-Base |
| Parametros totales | 1.080.632.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; las recomendaciones de uso indican edicion a nivel de frase, hasta unas 65 palabras por llamada, y la exportacion GGUF se usa con n_ctx=512 |
| Tipos de cuantizacion | GGUF Q4_K_M (688 MB, 94,3 % de paridad con FP16); FP16 y FP32 en transformers |
| Idiomas soportados | Ingles (tag language: en); el ajuste esta orientado a corregir habitos del portugues de Brasil hacia el ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repo pasqualina-1-GGUF |

## Arquitectura y entrenamiento

Pasqualina-1 es un ajuste fino (finetune) sobre openbmb/MiniCPM5-1B-Base, un modelo de 1.080 millones de parametros de arquitectura transformer tipo Llama. No es un modelo MoE ni hibrido: todos los parametros estan activos en cada paso de inferencia.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. Si indica que los datos de entrenamiento y los pesos base son comercialmente permisivos y que no se usaron corpus GEC restringidos a investigacion. El ajuste esta orientado a la correccion gramatical con edicion minima, con enfasis en calcos del portugues de Brasil y falsos amigos, preservando terminos tecnicos, sustantivos compuestos y texto en mayusculas. El formato de prompt esperado son dos lineas (`system:` y `user:`) con decodificacion greedy, temperatura 0 y `repetition_penalty=1.0`; la autora advierte de que motores de inferencia con penalizacion por defecto de 1,1 empujan al modelo a reescribir texto limpio.

## Capacidades

- Correccion gramatical y estilistica de texto en ingles con edicion minima (minimal-edit GEC).
- Correccion de calcos y falsos amigos del portugues de Brasil hacia el ingles americano natural (por ejemplo, "make a question" a "ask a question", "all my parents" a "all my relatives").
- Preservacion de texto ya natural: devuelve el texto verbatim si no requiere cambios, incluido texto en mayusculas y sustantivos compuestos o terminos tecnicos.
- Formato de prompt de dos lineas (`system:` + `user:`) con salida directa del texto corregido.
- No se ha documentado soporte de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles como idioma de salida; el portugues de Brasil se menciona solo como origen habitual de los errores corregidos.

## Casos de uso

- Correccion de textos tecnicos en ingles de desarrolladores lusohablantes: el modelo identifica calcos ("depends of" a "depends on", "thinking in doing" a "thinking of doing") manteniendo intactos terminos como "deploy" sin inflarlos a "deployment".
- Revision previa a la publicacion de documentacion y README de proyectos open source: al editar frase a frase (hasta unas 65 palabras por llamada) con decodificacion greedy, se obtienen correcciones puntuales sin reescribir el estilo del autor.
- Integracion en pipelines de CI/CD de documentacion: mediante la exportacion GGUF Q4_K_M de 688 MB se puede ejecutar en CPU dentro de un runner, aplicando el modelo solo a fragmentos de texto y revisando el diff antes de aceptarlo.
- Asistencia a la escritura en editores y extensiones locales: el modelo cabe en portatiles y Mac sin GPU, lo que permite ofrecer correccion bajo demanda sin enviar texto a servicios externos.
- Localizacion de contenido de marketing y soporte generado por equipos de Brasil: corrige "actually" a "currently" en posicion inicial de frase o "parents" a "relatives" segun contexto, respetando el uso natural de "actually" a mitad de frase.
- Filtro de calidad en plataformas de contenido generado por usuarios: con el envoltorio de guardas (mascarado de URL, correos, fragmentos de codigo, numeros y texto en mayusculas) se pueden corregir publicaciones antes de almacenarlas, en un modelo de 1.080 millones de parametros y coste de inferencia reducido.

## Benchmarks y rendimiento

La model card menciona una evaluacion en conjuntos de prueba estrictamente reservados y comercialmente permisivos, con cero solapamiento con los datos de entrenamiento y decodificacion greedy. La metrica citada es `F0.5` para edicion general de ingles (`General English Editing`), que mide la calidad de la edicion. Sin embargo, la informacion proporcionada esta truncada antes de incluir las cifras concretas, por lo que no se pueden presentar resultados numericos.

No se han publicado resultados de benchmarks numericamente completos en la informacion disponible. El unico dato cuantitativo indicado es que la cuantizacion Q4_K_M conserva un 94,3 % de paridad respecto a FP16.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 2,2 GB para los 1.080 millones de parametros mas el overhead de activaciones, con el repo completo ocupando 2,2 GB.
- En cuantizacion Q4_K_M (GGUF): 688 MB de pesos, ejecutable en CPU o Mac sin GPU.
- GPU recomendadas: cualquier GPU con 3 GB o mas de VRAM para FP16; por el tamano del modelo, no requiere A100 ni H100 y funciona en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o inferiores.
- Cabe en GPU de consumo y tambien en CPU; la propia model card ofrece una via de inferencia local para portatiles, equipos de escritorio y servidores CPU.
- Opciones de despliegue: transformers (GPU o CPU) con `trust_remote_code=True`; llama-cpp-python con la exportacion GGUF; tambien es compatible con motores que carguen GGUF, siempre que se fijen `temperature=0.0` y `repetition_penalty=1.0`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se recomienda `max_new_tokens=128` y edicion por frase (hasta unas 65 palabras) para contener el coste.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Pasqualina-1 ni de alternativas comparables en la informacion proporcionada. La tabla recoge solo datos verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pasqualina-1 | 1.080.632.832 | No disponible (uso por frase, hasta ~65 palabras; GGUF con n_ctx=512) | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Pasqualina-1.2 | No disponible | No disponible | No disponible | Hugging Face, incluye GGUF |
| openbmb/MiniCPM5-1B-Base | 1B (aproximado) | No disponible | No disponible | Hugging Face |

No disponible para el resto de campos (rendimiento, comparativa con modelos GEC de proposito general).

## Limitaciones y advertencias

- El modelo esta tuneado para edicion a nivel de frase o parrafo corto (hasta unas 65 palabras por llamada); entradas mas largas pueden degradar la calidad.
- Requiere decodificacion greedy (`temperature=0.0`) y `repetition_penalty=1.0`; muchos motores usan 1,1 por defecto, lo que provoca reescrituras innecesarias de texto correcto.
- Deben mascararse URL, correos, fragmentos de codigo, numeros y texto en mayusculas antes de enviar el texto, y restaurarlos despues; la model card remite al envoltorio `examples/p1_guards.py` del repositorio fuente.
- No aplicar de forma automatica a textos legales, medicos o financieros sin revision humana previa.
- El idioma de trabajo es el ingles; no se documenta soporte para otros idiomas de salida.
- Riesgo de alucinacion y sesgos: no se han documentado cifras ni analisis en la informacion disponible; al ser un modelo de edicion, el riesgo principal es introducir cambios no solicitados si no se siguen las recomendaciones de decodificacion.
- Existe una version posterior (pasqualina-1.2) que anade RL pedagogico, SFT con compuerta de sorpresa y off-policy weight grafting; conviene evaluar si es preferible a la version 1.
- Licencia Apache-2.0 permite uso comercial; los datos de entrenamiento se declaran comercialmente permisivos.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/marinarosa/pasqualina-1
- Hugging Face (GGUF): https://huggingface.co/marinarosa/pasqualina-1-GGUF
- Version posterior pasqualina-1.2: https://huggingface.co/marinarosa/pasqualina-1.2
- GGUF de pasqualina-1.2: https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Repositorio fuente con envoltorio de guardas (`examples/p1_guards.py`): no disponible como URL en la informacion proporcionada
