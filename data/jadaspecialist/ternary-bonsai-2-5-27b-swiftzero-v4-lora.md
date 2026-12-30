# jadaspecialist/Ternary-Bonsai-2.5-27B-SwiftZero-v4-LoRA

## Resumen

Ternary-Bonsai-2.5-27B-SwiftZero-v4-LoRA es un adaptador LoRA publicado por el usuario jadaspecialist sobre el modelo ternario prism-ml/Ternary-Bonsai-2.5-27B-GGUF, un modelo de 27.000 millones de parametros con pesos ternarios de 1,76 bits y atencion hibrida, derivado de la familia Qwen3.8. El adaptador se distribuye en dos formatos equivalentes: un fichero GGUF LoRA de 205 MiB listo para usar con llama.cpp y un conjunto de pesos PEFT en safetensors para cargar sobre el modelo base en Hugging Face.

El objetivo del adaptador es corregir cuatro modos de fallo observados en el modelo base durante flujos agenticos reales: deriva en los parametros de llamadas a herramientas, violacion de rutas relativas en flujos de edicion de codigo, respuestas finales excesivamente verbose con cortes de razonamiento a 4.096 tokens y bucles de repeticion en muestreo greedy. Segun la model card del autor, el adaptador lleva el error de tool calling por debajo del 1 % en tres benchmarks, reduce la longitud de la respuesta final entre 3,4 y 3,6 veces y mejora la precision global de razonamiento en 8,67 puntos porcentuales.

Su relevancia practica radica en que permite mejorar un modelo ternario de menos de 8 GB sin recuantizar sus pesos, aplicando el LoRA de forma compatible con los tres formatos GGUF oficiales del modelo base (PTQ1_0, PQ2_0 y Q2_0, con o sin sufijo -mtp). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer de atencion hibrida con pesos ternarios (1,76 bits); modelo base derivado de Qwen3.8-27B |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; el modelo base se denomina 27B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible; la model card menciona un corte practico de razonamiento a 4.096 tokens en las evaluaciones del modelo base |
| Tipos de cuantizacion | Pesos ternarios de 1,76 bits en el modelo base (formatos GGUF PTQ1_0, PQ2_0 y Q2_0, con o sin -mtp); el adaptador es un LoRA GGUF de 205 MiB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA para llama.cpp) y safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo base es un transformer de atencion hibrida con pesos ternarios cuantizados a 1,76 bits, identificado en la model card como Qwen3.8-27B. Los tres formatos GGUF oficiales del modelo base son reempaquetados sin perdida de los mismos pesos ternarios, de modo que el adaptador funciona de forma identica byte a byte sobre cualquiera de ellos. El adaptador SwiftZero-v4 es un LoRA de 205 MiB que no modifica ni recuantiza los pesos ternarios del modelo base.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO. La model card indica que las evaluaciones se realizaron con effort de razonamiento medio y ajustes de muestreo concretos (temperatura 0,6, top_p 0,95, top_k 20 y penalizacion de presencia de 0,4 a 0,5) sin filtracion de datos de test.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (en las pruebas se usa effort "medium").
- Llamadas a herramientas (tool calling) con esquema estricto: parametros enteros, flotantes, booleanos y arrays, objetos JSON anidados y llamadas paralelas a varias herramientas.
- Capacidad de abstenerse cuando falta un parametro obligatorio o cuando ninguna herramienta aplica, en lugar de inventar campos o emitir una llamada innecesaria.
- Recuperacion de errores de validacion de esquema en conversaciones multi-turno.
- Razonamiento de codigo en Python y SQL, incluida la preservacion literal de cadenas multilinea.
- Compatibilidad con llama.cpp y con el ecosistema PEFT de Hugging Face.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de atencion al cliente con herramientas: el adaptador esta orientado a eliminar la deriva de parametros en llamadas a herramientas, por lo que resulta adecuado en flujos donde el modelo debe invocar funciones con argumentos tipados y abstenerse si faltan datos del usuario.
- Automatizacion de edicion de codigo en repositorios: en las pruebas del autor el adaptador pasa 39 de 40 flujos de read_file, edit_file y run_tests con un 0,83 % de error por operacion, frente al 27 de 40 del modelo base, lo que lo hace apto para pipelines de CI/CD que aplican parches automaticos.
- Generacion de codigo en produccion: con una puntuacion de 98,33 % en HumanEval (59 de 60) y una salida final 3,6 veces mas corta, reduce el coste de tokens y la latencia en tareas de autocompletado y generacion de funciones.
- Diagnostico de repositorios en conversaciones largas: el adaptador registra un 0,36 % de error (1 de 279) en llamadas a herramientas en una suite de depuracion de 19 turnos.
- Razonamiento cientifico y matematico asistido: en GPQA-Diamond sube del 61,67 % al 76,67 % y en AIME 2026 del 26,67 % al 33,33 %, con menos cortes por limite de tokens de razonamiento.
- Despliegue local en equipos con menos de 8 GB de VRAM: al aplicar un LoRA de 205 MiB sobre un modelo ternario de 1,76 bits, se mantiene la huella reducida del modelo base sin recuantizar.
- Evaluacion comparativa de agentes: las suites Torture-100 y Live Executable Tools descritas por el autor sirven como banco de pruebas reproducible para medir fiabilidad de tool calling antes de publicar un agente.

## Benchmarks y rendimiento

Resultados declarados por el autor del adaptador, evaluados frente al modelo base con los mismos pesos ternarios:

| Benchmark | Base Bonsai 2.5 27B | SwiftZero-v4 | Delta |
|---|---:|---:|---:|
| Torture-100 (llamadas a herramientas) | 90/100 (10,0 % error) | 100/100 (0,00 % error) | -10,0 pp |
| Live Executable Tools (40 flujos / 120 operaciones) | 27/40 (10,83 % error por operacion) | 39/40 (0,83 % error por operacion) | -10,0 pp |
| Suite-46 multi-turno (279 llamadas) | no disponible | 0,36 % (1 error / 279) | no disponible |
| HumanEval (60 problemas) | 95,00 % (57/60) | 98,33 % (59/60) | +3,33 pp |
| GPQA-Diamond (60 problemas) | 61,67 % (37/60) | 76,67 % (46/60) | +15,00 pp |
| AIME 2026 (30 problemas, limite 4K) | 26,67 % (8/30, 22 cortes) | 33,33 % (10/30, 19 cortes) | +6,67 pp |
| Razonamiento global (150 problemas) | 68,00 % (102/150) | 76,67 % (115/150) | +8,67 pp |

Desglose de Torture-100 por categoria: single_strict 20/20, parallel_multi 20/20, code_multiline 15/15 (frente a 7/15 del base), nested_schema 15/15, error_recovery 10/10, abstain_missing 10/10 (frente a 9/10) y abstain_no_tool 10/10. La suite de estres real pre-publicacion reporta 12/12 tareas superadas, 0 bucles de repeticion y una velocidad media de 62,4 tokens por segundo. No se han publicado en la informacion disponible comparativas con modelos externos al modelo base.

## Requisitos de hardware

- VRAM estimada: el adaptador GGUF ocupa 205 MiB. El paquete completo descrito en la model card incluye el modelo base Q2_0-mtp de 7,36 GiB, por lo que la inferencia completa del modelo ternario cabe en torno a 8 GB de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base (menos de 8 GB), es teoricamente viable en GPU de consumo con 8 GB o mas de VRAM, pero el autor no publica perfiles de GPU verificados.
- Despliegue: llama.cpp (formato nativo del adaptador) y PEFT/safetensors sobre Transformers o vLLM para el adaptador en formato PEFT. No se mencionan Ollama ni TGI.
- Rendimiento: la model card reporta 62,4 tokens por segundo de media en la suite de estres y una aceleracion de 1,7 veces en la prueba de tool calling (18,0 s frente a 30,6 s del base); no se especifica el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B (base) | 27B (denominacion) | no disponible | no disponible | Hugging Face (GGUF) | Modelo ternario de 1,76 bits; referencia frente a la que se evalua el adaptador |
| SwiftZero-v4-LoRA (este) | Adaptador de 205 MiB sobre el base | no disponible | Apache 2.0 | Hugging Face (GGUF LoRA y PEFT) | 0 descargas, 0 likes; mejora tool calling y razonamiento segun el autor |
| Alternativas de otros autores | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas con modelos externos |

## Limitaciones y advertencias

- Todos los resultados de benchmarks y las cifras de mejora proceden de la model card del autor y no de una evaluacion independiente; el repositorio tiene 0 descargas y 0 likes.
- Los datos de idiomas soportados no estan disponibles, por lo que no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del ingles de las pruebas.
- El gemelo completo del modelo ternario de 1,76 bits puede entrar en bucles de repeticion con temperatura 0 o con muestreo sin penalizacion; el adaptador se evaluo con penalizacion de presencia de 0,4 a 0,5 y temperatura 0,6, de modo que esos ajustes no estan verificados.
- El adaptador depende de los formatos GGUF oficiales del modelo base (PTQ1_0, PQ2_0, Q2_0); sobre modelos base distintos o sobre pesos recuantizados por terceros no hay garantia de comportamiento equivalente.
- La longitud de contexto no se especifica y las evaluaciones del base muestran cortes a 4.096 tokens en tareas de razonamiento, lo que limita su uso en ventanas muy largas sin verificar.
- La informacion sobre el recuento de parametros del repositorio no esta verificada; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan condiciones adicionales de atribucion ni los terminos de la licencia del modelo base, que no figuran en la informacion disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/jadaspecialist/Ternary-Bonsai-2.5-27B-SwiftZero-v4-LoRA
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Repositorio con paquete completo (LoRA + base Q2_0-mtp de 7,36 GiB): https://huggingface.co/jadaspecialist/Ternary-Bonsai-2.5-27B-SwiftZero-v4-LoRA-GGUF
