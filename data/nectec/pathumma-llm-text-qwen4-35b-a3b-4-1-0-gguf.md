# nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0-GGUF

## Resumen

Pathumma-llm-text-qwen4-35b-a3b-4.1.0-GGUF es la distribucion en formato GGUF para llama.cpp del modelo tailandes Pathumma 4.1.0, desarrollado por NECTEC (Centro Nacional de Electronica y Tecnologia Informatica de Tailandia). El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35B parametros totales y 3B activos, y le incorpora dos modificaciones fusionadas directamente en los pesos: una reparacion del head de salida (`lm_head`) mediante edicion de espacio de pesos con Wisp para eliminar la fuga de caracteres chinos en respuestas en tailandes, y un fine-tune LoRA ligero orientado a mejorar el tool calling.

La relevancia de esta version concreta es practica: permite ejecutar un modelo MoE de 56,4B parametros de pesos completos en hardware consumer o servidores modestos gracias a la cuantizacion Q4_K_M (36,1 GB), manteniendo capacidades de razonamiento con modo thinking, tool calling y generacion en tailandes e ingles. El repositorio ofrece tres niveles de cuantizacion (Q4_K_M, Q5_K_M y Q8_0) y esta pensado para llama.cpp, con una alternativa FP8 para vLLM publicada en otro repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp` en llama.cpp) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (5,12 bits/peso), Q5_K_M (5,82 bits/peso), Q8_0 (8,51 bits/peso) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde BF16, revision `7152ee4443b4848432fb536c858964d1fc1ac2ad`, con llama.cpp v1.2.0, sin importance matrix) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 56,4B parametros totales y 3B activos por token. Sobre ese base, NECTEC aplica dos cambios fusionados sin adaptador: primero, una edicion del head de salida (`lm_head.weight`) con Wisp, tomando el head tailandes de 9meo/Qwen4-35B-A3B-TH-FP8 y manteniendo las filas de letras ASCII individuales en sus valores originales; segundo, un fine-tune LoRA de rango 16, alpha 32, learning rate 5e-5, 1 epoca sobre 33.054 conversaciones (tras filtro de longitud), fusionado con fuerza 0,5. En total cambian `lm_head.weight` y otros 594 tensores; los pesos de expertos, vision, n-gram embeddings y MTP permanecen como en el modelo base.

La innovacion tecnica principal es el uso de weight-space programming (Wisp) para corregir el sesgo de idioma en la capa de salida, lo que eleva la metrica de salida tailandesa limpia del 57,2% al 98,2% en modo thinking off, y del 7,8% al 94,4% en thinking on. El fine-tune LoRA se centra en tool calling (BFCL v3 sube de 75,3 a 79,9 en thinking off) sin degradar de forma apreciable el conocimiento del examen tailandes.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Modo thinking activado por defecto, desactivable por peticion con `chat_template_kwargs` (`enable_thinking: false`, `reasoning_effort: off`).
- Razonamiento matematico (MATH-500: 93,0% en ingles y 81,8% en tailandes en thinking off).
- Tool calling / function calling (BFCL v3: 79,9% en thinking off, 80,6% en thinking on).
- Seguimiento de instrucciones (IFEval: 71,2% en tailandes y 80,7% en ingles en thinking off).
- Salida limpia en tailandes sin caracteres de otros alfabetos (98,8% en thinking off).
- Capacidades multilingues limitadas a tailandes e ingles.
- Soporte de plantilla de chat Jinja (`--jinja` en llama-server).

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno con contexto amplio (el ejemplo de despliegue usa 32.768 tokens) y respuestas limpias sin fuga de caracteres chinos, gracias a la reparacion del head de salida.
- Asistentes con tool calling en produccion: el fine-tune LoRA mejora BFCL v3 hasta 79,9-80,6%, por lo que es adecuado para agentes que invocan APIs o funciones en entornos empresariales tailandeses.
- Despliegue en servidores sin GPU de gama alta: la cuantizacion Q4_K_M (36,1 GB) permite ejecutar el modelo en llama.cpp con 28-37 tokens/s en CPU de 24 hilos, util para prototipos y entornos con presupuesto limitado.
- Razonamiento matematico y resolucion de problemas en tailandes: con MATH-500 en tailandes al 81,8% (thinking off) y 76,0% (thinking on), es viable para tutoria o asistencia educativa en ese idioma.
- Evaluacion academica y examen tailandes: ThaiExam alcanza 77,7% en thinking on, lo que lo hace util para simuladores de examenes y sistemas de apoyo al estudio.
- Generacion de codigo y tareas tecnicas en ingles: el modelo base Qwen4 mantiene capacidades de codigo y el fine-tune no las degrada de forma medible, aunque no hay benchmarks de codigo publicados en la informacion disponible.
- Sistemas de agentes multi-paso: el modo thinking y el soporte de tool calling permiten cadenas de razonamiento con invocacion de herramientas, con la posibilidad de desactivar el thinking por peticion para reducir latencia.

## Benchmarks y rendimiento

Los datos siguientes fueron medidos por los autores de Pathumma sobre el modelo BF16 con Transformers; no se han re-ejecutado sobre los ficheros GGUF y la cuantizacion puede reducir los valores. Todos los valores son porcentajes; en negrita el mejor de cada fila.

### Thinking off (greedy)

| Benchmark | Items | Base | Base + head | OpenThai 2.2 | Pathumma 4.1.0 |
|---|---:|---:|---:|---:|---:|
| Thai-ness (held-out) | 635 | 84,7 | 84,6 | **87,9** | 85,4 |
| ThaiExam | 565 | 69,0 | 67,8 | **71,3** | 67,4 |
| OpenThaiEval | 1.150 | 76,6 | 76,6 | 78,2 | **78,5** |
| IFEval, Thai | 215 | 70,2 | 70,7 | 67,4 | **71,2** |
| IFEval, English | 541 | **81,6** | 79,0 | 75,9 | 80,7 |
| MATH-500, Thai | 500 | 82,0 | 80,6 | **83,0** | 81,8 |
| MATH-500, English | 500 | 91,2 | 92,2 | 92,2 | **93,0** |
| Clean Thai output | 500 | 57,2 | 98,2 | 98,0 | **98,8** |
| BFCL v3 (tool calling) | 3.641 | 75,3 | 75,3 | 76,5 | **79,9** |
| **Media** | | 76,4 | 80,6 | 81,2 | **81,9** |

### Thinking on (temperature 1.0, top_p 0.95, top_k 20)

| Benchmark | Items | Base | Base + head | OpenThai 2.2 | Pathumma 4.1.0 |
|---|---:|---:|---:|---:|---:|
| Thai-ness (held-out) | 635 | 85,0 | **88,3** | 87,9 | 87,1 |
| ThaiExam | 565 | 73,6 | 76,5 | 73,5 | **77,7** |
| OpenThaiEval | 1.150 | **85,9** | 85,2 | **85,9** | 85,2 |
| IFEval, Thai | 215 | 66,5 | 69,3 | 66,5 | **70,7** |
| IFEval, English | 541 | 77,4 | 76,6 | 74,4 | **79,9** |
| MATH-500, Thai | 500 | 76,4 | 76,2 | **78,8** | 76,0 |
| MATH-500, English | 500 | 92,4 | 93,2 | 93,0 | **93,6** |
| Clean Thai output | 500 | 7,8 | 94,4 | 96,4 | **97,6** |
| BFCL v3 (tool calling) | 3.641 | 78,6 | 78,8 | 78,8 | **80,6** |
| **Media** | | 71,5 | 82,1 | 81,7 | **83,2** |

Notas de los autores: la mayor parte de la mejora en salida tailandesa limpia proviene de la reparacion del head; el fine-tune apenas cambia el conocimiento del examen tailandes respecto a base + head; cada resultado es una sola ejecucion, por lo que diferencias de uno o dos puntos pueden ser ruido; la fuerza del LoRA se eligio tras observar estos mismos benchmarks, por lo que las puntuaciones pueden ser ligeramente optimistas; Thai-ness es un conjunto interno (el modelo se entreno con 1.099 otras preguntas del mismo) y BFCL cubre solo categorias de un turno, por lo que no son comparables con leaderboards publicos.

Pruebas de humo sobre los GGUF (4 prompts en tailandes, CPU con 24 hilos): los tres primeros se respondieron correctamente en todos los ficheros, la explicacion larga se corto en el limite de 600 tokens, y ninguna respuesta contuvo caracteres de alfabetos extranjeros. Velocidad en CPU: Q4_K_M 28-37 tokens/s; Q5_K_M 25-32 tokens/s; Q8_0 25-32 tokens/s. Los autores lo califican explicitamente como smoke test, no benchmark.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~36,1 GB, Q5_K_M ~41,0 GB, Q8_0 ~60,0 GB, mas margen para el contexto (el ejemplo usa 32.768 tokens).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, Q4_K_M requiere al menos ~40 GB de memoria combinada, lo que encaja en A100 80GB, H100 80GB o configuraciones multi-GPU consumer.
- GPU consumer: Q4_K_M no cabe en una RTX 4090 (24 GB) de forma completa; seria necesario repartir capas con `-ngl` o usar CPU+GPU mixto, o bien reducir contexto.
- Despliegue: llama.cpp / llama-server (probado con v1.2.0; requiere soporte de la arquitectura `qwen4exp`), con `--jinja` para plantilla de chat y `-ngl 99` para GPU. Para vLLM se ofrece una build FP8 separada.
- Latencia y throughput: 28-37 tokens/s en CPU con 24 hilos para Q4_K_M, 25-32 tokens/s para Q5_K_M y Q8_0. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media thinking off / on) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pathumma 4.1.0 (GGUF) | 56,4B totales / 3B activos | No disponible | 81,9 / 83,2 | Apache 2.0 | GGUF y FP8 |
| Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | No disponible | 76,4 / 71,5 | Apache 2.0 | Original |
| OpenThai 2.2 (iapp) | No disponible | No disponible | 81,2 / 81,7 | No disponible | No disponible |
| Base + head (sin LoRA) | 56,4B totales / 3B activos | No disponible | 80,6 / 82,1 | Apache 2.0 | No disponible |

La comparativa se limita a las variantes evaluadas por los autores; no se dispone de datos de otros modelos MoE tailandeses o de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks se midieron sobre BF16; la cuantizacion GGUF puede reducir las puntuaciones, especialmente en Q4_K_M.
- Cada resultado de benchmark es una sola ejecucion; diferencias de uno o dos puntos pueden ser ruido estadistico.
- La fuerza del LoRA (0,5) se eligio tras observar los benchmarks, por lo que las puntuaciones pueden ser ligeramente optimistas.
- Thai-ness es un conjunto interno no comparable con leaderboards publicos; BFCL cubre solo categorias de un turno.
- El modelo solo soporta tailandes e ingles de forma declarada.
- Requiere una version de llama.cpp con soporte de la arquitectura `qwen4exp` (probado con v1.2.0); versiones anteriores no cargaran el modelo.
- El modo thinking esta activado por defecto y aumenta el consumo de tokens y la latencia; debe desactivarse explicitamente por peticion si no se necesita.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 y el head tailandes de terceros (9meo) deben cumplir sus propias condiciones; no se detallan en la informacion disponible.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; como todo LLM, puede generar contenido incorrecto en dominios especializados.
- El repositorio GGUF ocupa 137,1 GB en total, lo que exige espacio en disco considerable aunque solo se descargue un fichero.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0-GGUF
- Modelo base BF16: https://huggingface.co/nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0
- Build FP8 para vLLM: https://huggingface.co/nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0-FP8
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Head tailandes de referencia: https://huggingface.co/9meo/Qwen4-35B-A3B-TH-FP8
- Modelo comparable OpenThai 2.2: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
