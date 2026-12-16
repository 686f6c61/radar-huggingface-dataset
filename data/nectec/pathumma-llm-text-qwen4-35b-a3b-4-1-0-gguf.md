# nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0-GGUF

## Resumen

Pathumma-llm-text-qwen4-35b-a3b-4.1.0-GGUF es la distribucion en formato GGUF del modelo Pathumma 4.1.0, desarrollado por NECTEC (National Electronics and Computer Technology Center de Tailandia) sobre la base de Qwen4-35B-A3B. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) orientado a texto, con especial enfasis en el idioma tailandes y soporte para ingles, disenado para ejecutarse en llama.cpp.

El modelo incorpora dos modificaciones integradas directamente en los pesos (sin adaptadores): una reparacion del cabezal de salida (`lm_head`) mediante Wisp (weight-space programming) que elimina la fuga de caracteres chinos y de otros sistemas de escritura en respuestas en tailandes, y un fine-tune ligero con LoRA orientado principalmente a mejorar el tool calling. El checkpoint GGUF publicado corresponde a una cuantizacion Q4_K_M de 36,1 GB, con 5,12 bits por peso de media, generada con llama.cpp v1.2.0 a partir del checkpoint BF16.

Su relevancia radica en que ofrece una alternativa abierta (licencia Apache 2.0) para despliegue local de un modelo MoE de gran tamano con capacidades de razonamiento y tool calling en tailandes, un idioma con escasa cobertura en modelos abiertos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen4, con arquitectura `qwen4exp` en llama.cpp |
| Parametros totales | 56.376.690.560 (aproximadamente 56,4 B) |
| Parametros activos | 35B-A3B (aproximadamente 3 B activos, segun la nomenclatura del modelo base) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en llama-server con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (5,12 bits por peso de media); existe tambien build FP8 para vLLM |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien BF16 y FP8 en los repositorios originales) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de arquitectura Mixture-of-Experts con aproximadamente 56,4 B de parametros totales y unos 3 B activos por token. Sobre esa base se aplicaron dos cambios fusionados en los pesos: primero, una edicion del cabezal de salida (`lm_head`) mediante Wisp, tomada de 9meo/Qwen4-35B-A3B-TH-FP8, manteniendo las filas de letras ASCII individuales en sus valores originales; segundo, un fine-tune LoRA de rango 16, alpha 32, learning rate 5e-5, 1 epoca, sobre 33.054 conversaciones, fusionado con fuerza 0,5. En total se modificaron `lm_head.weight` y otros 594 tensores; los pesos de expertos, vision, n-gram embeddings y MTP permanecen como en el modelo base.

Los datos de entrenamiento tras el filtrado por longitud (limite de 4.096 tokens) suman 33.054 conversaciones. Entre las fuentes figuran 15.828 conversaciones de chat, comprension lectora, razonamiento e instrucciones en tailandes y mixto (generadas por el modelo base con el cabezal Wisp y filtradas por programa), 5.982 de tool calling en tailandes (ToolACE traducido y reparado) y datos de tool calling con razonamiento procedentes de Nemotron. La cuantizacion GGUF se realizo con llama.cpp v1.2.0 sin importance matrix.

## Capacidades

- Generacion de texto en tailandes e ingles con salida limpia en tailandes (sin caracteres de escrituras extranjeras).
- Razonamiento con modo de pensamiento (thinking) activado por defecto, desactivable por peticion mediante `enable_thinking: false` y `reasoning_effort: off`.
- Tool calling y function calling, con puntuaciones destacadas en BFCL v3 (single-turn).
- Razonamiento matematico (MATH-500) y seguimiento de instrucciones (IFEval) en ambos idiomas.
- Capacidades multilingues limitadas a tailandes e ingles.
- Soporte de conversaciones multi-turno mediante plantilla de chat compatible con `--jinja` en llama.cpp.

## Casos de uso

- Atencion al cliente en tailandes: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto y evita la fuga de caracteres chinos que afecta al modelo base, lo que resulta critico para respuestas visibles al usuario final.
- Asistentes con tool calling en produccion: integrable en pipelines que requieran invocar funciones o APIs, gracias a su fine-tune especifico en BFCL v3 (80,6 en modo thinking).
- Despliegue local en servidores sin GPU de gama alta: la cuantizacion Q4_K_M de 36,1 GB permite ejecucion en CPU con 24 hilos a 28-37 tokens/s, adecuada para entornos con requisitos de privacidad.
- Generacion de codigo y razonamiento tecnico en ingles: con MATH-500 en ingles de 93,0-93,6, es util para tareas de calculo y resolucion de problemas.
- Educacion y tutoria en tailandes: responde preguntas factuales y matematicas con modo thinking, apropiado para plataformas educativas locales.
- Procesamiento de documentos y comprension lectora en tailandes: el entrenamiento incluye comprension lectora y seguimiento de instrucciones, util para resumen y extraccion de informacion.
- Evaluacion y benchmarking de modelos tailandeses: sirve como referencia abierta para comparar con OpenThai 2.2 y otras alternativas en el ecosistema tailandes.

## Benchmarks y rendimiento

Los resultados fueron medidos por los autores de Pathumma sobre el modelo BF16 con Transformers, no sobre este GGUF; la cuantizacion Q4_K_M puede reducirlos. Todos los valores son porcentajes (mayor es mejor).

Thinking off (greedy):

| Benchmark | Items | Base | Base + head | OpenThai 2.2 | Pathumma 4.1.0 |
|---|---:|---:|---:|---:|---:|
| Thai-ness (held-out) | 635 | 84,7 | 84,6 | 87,9 | 85,4 |
| ThaiExam | 565 | 69,0 | 67,8 | 71,3 | 67,4 |
| OpenThaiEval | 1.150 | 76,6 | 76,6 | 78,2 | 78,5 |
| IFEval, Thai | 215 | 70,2 | 70,7 | 67,4 | 71,2 |
| IFEval, English | 541 | 81,6 | 79,0 | 75,9 | 80,7 |
| MATH-500, Thai | 500 | 82,0 | 80,6 | 83,0 | 81,8 |
| MATH-500, English | 500 | 91,2 | 92,2 | 92,2 | 93,0 |
| Clean Thai output | 500 | 57,2 | 98,2 | 98,0 | 98,8 |
| BFCL v3 (tool calling) | 3.641 | 75,3 | 75,3 | 76,5 | 79,9 |
| Media | | 76,4 | 80,6 | 81,2 | 81,9 |

Thinking on (temperature 1,0, top_p 0,95, top_k 20):

| Benchmark | Items | Base | Base + head | OpenThai 2.2 | Pathumma 4.1.0 |
|---|---:|---:|---:|---:|---:|
| Thai-ness (held-out) | 635 | 85,0 | 88,3 | 87,9 | 87,1 |
| ThaiExam | 565 | 73,6 | 76,5 | 73,5 | 77,7 |
| OpenThaiEval | 1.150 | 85,9 | 85,2 | 85,9 | 85,2 |
| IFEval, Thai | 215 | 66,5 | 69,3 | 66,5 | 70,7 |
| IFEval, English | 541 | 77,4 | 76,6 | 74,4 | 79,9 |
| MATH-500, Thai | 500 | 76,4 | 76,2 | 78,8 | 76,0 |
| MATH-500, English | 500 | 92,4 | 93,2 | 93,0 | 93,6 |
| Clean Thai output | 500 | 7,8 | 94,4 | 96,4 | 97,6 |
| BFCL v3 (tool calling) | 3.641 | 78,6 | 78,8 | 78,8 | 80,6 |
| Media | | 71,5 | 82,1 | 81,7 | 83,2 |

Notas: la mayor parte de la mejora en salida limpia en tailandes proviene de la reparacion del cabezal; el fine-tune mejora principalmente el tool calling. Cada resultado es una ejecucion unica, por lo que diferencias de uno o dos puntos pueden ser ruido. La fuerza del LoRA se eligio tras observar estos mismos benchmarks, por lo que las puntuaciones pueden ser ligeramente optimistas. Thai-ness es un conjunto interno; BFCL cubre solo categorias single-turn. Las puntuaciones no son comparables con leaderboards publicos.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M pesa 36,1 GB; se recomienda al menos 40 GB de VRAM para cargar todos los pesos en GPU, o ejecucion hibrida con `-ngl` parcial.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU en consumer (por ejemplo, 2x RTX 4090 de 24 GB).
- En una unica GPU consumer de 24 GB no cabe completo en Q4_K_M; es necesario offload parcial a CPU.
- Ejecucion en CPU: el autor reporto 28-37 tokens/s con 24 hilos en CPU.
- Opciones de despliegue: llama.cpp (llama-server con `-c 32768 --jinja` y `-ngl 99` para GPU); para vLLM se recomienda usar el build FP8 del repositorio original.
- Requiere una version de llama.cpp que soporte la arquitectura `qwen4exp` (probado con v1.2.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pathumma 4.1.0 (este GGUF) | 56,4 B totales / ~3 B activos (MoE) | 32.768 | Apache 2.0 | GGUF, BF16, FP8 |
| Qwen/Qwen4-35B-A3B (base) | 56,4 B totales / ~3 B activos (MoE) | no disponible | no disponible | BF16 |
| OpenThai 2.2 (iapp/OpenThai2.2-Qwen4-35b-a3b) | misma base Qwen4-35B-A3B | no disponible | no disponible | no disponible |
| 9meo/Qwen4-35B-A3B-TH-FP8 | misma base Qwen4-35B-A3B | no disponible | no disponible | FP8 |

En los benchmarks de la model card, Pathumma 4.1.0 supera a OpenThai 2.2 en media (81,9 vs 81,2 con thinking off; 83,2 vs 81,7 con thinking on) y a la base Qwen4 en tool calling y salida limpia en tailandes, aunque OpenThai 2.2 obtiene mejores resultados en Thai-ness y ThaiExam con thinking off.

## Limitaciones y advertencias

- Las puntuaciones de benchmarks se midieron sobre el modelo BF16, no sobre este GGUF; la cuantizacion Q4_K_M puede degradarlas.
- El LoRA se selecciono observando los mismos benchmarks, por lo que las puntuaciones pueden ser ligeramente optimistas.
- Cada resultado de benchmark es una ejecucion unica; diferencias de 1-2 puntos pueden ser ruido estadistico.
- Thai-ness es un conjunto interno con posible solapamiento con datos de entrenamiento (1.099 preguntas relacionadas), y BFCL solo cubre categorias single-turn.
- Las puntuaciones no son comparables con leaderboards publicos ni con otras model cards.
- El modelo esta orientado a tailandes e ingles; su rendimiento en otros idiomas no esta documentado.
- Requiere una version reciente de llama.cpp compatible con la arquitectura `qwen4exp`, lo que puede limitar la portabilidad a herramientas que aun no la soporten.
- La cuantizacion GGUF se genero sin importance matrix, lo que puede reducir la calidad frente a cuantizaciones con matriz de importancia.
- El modo thinking esta activado por defecto y consume tokens adicionales; debe desactivarse explicitamente si no se desea.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de lenguaje, puede generar contenido incorrecto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, cuya licencia no se detalla en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0-GGUF
- Modelo base BF16: https://huggingface.co/nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0
- Build FP8 para vLLM: https://huggingface.co/nectec/Pathumma-llm-text-qwen4-35b-a3b-4.1.0-FP8
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cabezal Wisp tailandes: https://huggingface.co/9meo/Qwen4-35B-A3B-TH-FP8
- Modelo comparado OpenThai 2.2: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
