# cipherxsnier/ocean-blue-blue5-gguf

## Resumen

Ocean Blue Blue-5 GGUF (Q4_K_M) es la version cuantizada a 4 bits del modelo cipherxsnier/ocean-blue-blue5, un modelo de la estirpe Qwen2.5-7B-Instruct desarrollado por el autor cipherxsnier. Se distribuye en formato GGUF para su uso con llama.cpp y ejecucion en CPU, con un total de 7.615.616.512 parametros y un tamano de repositorio de 4,7 GB. El modelo esta orientado a generacion de codigo y tareas de razonamiento, segun declara el autor en la model card.

La relevancia principal de esta publicacion radica en que ofrece una version cuantizada lista para desplegar en entornos sin GPU dedicada, manteniendo la licencia Apache-2.0 heredada de su modelo base. El autor reporta que Blue-5 fue el "campeon" de la linea de 7B desde el 23 de noviembre de 2026 y publica puntuaciones de referencia en su propio harness (HumanEval 81,1% y un benchmark de razonamiento del 54,7%), aunque advierte que la cifra de HumanEval corrige un valor anterior de 68,9% que provenia de un error del evaluador.

La model card incluye ademas un esquema de verificacion criptografica denominado AgentProof, con un hash SHA-256 de la propia tarjeta firmado en un registro publico, y promociona un agente de terminal llamado Ocean Code que utiliza este modelo. Estos elementos son de naturaleza comercial y no afectan a las capacidades tecnicas del modelo en si.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (linea Qwen2.5-7B-Instruct, segun la model card) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF Q4_K_M de cipherxsnier/ocean-blue-blue5, que a su vez pertenece a la linea Qwen2.5-7B-Instruct, segun indica la model card. La arquitectura subyacente es, por tanto, un transformer denso de aproximadamente 7,6 mil millones de parametros, sin mezcla de expertos. La cuantizacion Q4_K_M reduce los pesos a 4 bits con metodos mixtos de cuantizacion, lo que explica que el repositorio ocupe 4,7 GB frente a los aproximadamente 15 GB que ocuparia el modelo en precision completa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas especificas del modelo base. La model card menciona una linea de evolucion (Blue-3, Blue-4, Blue-5) y remite a una pagina de linaje de pesos, pero no detalla los cambios entre versiones.

## Capacidades

- Generacion de texto en ingles.
- Generacion de codigo: la model card incluye un ejemplo de uso para escribir una funcion de Python que devuelve el numero de Fibonacci enesimo, y reporta una puntuacion de HumanEval del 81,1% en precision completa.
- Razonamiento: el autor reporta un 54,7% en un benchmark de razonamiento propio (sin especificar que benchmark).
- Conversacion: la etiqueta "conversational" del Hub indica soporte de dialogo multi-turno, aunque no se detalla el formato de prompt.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante la infraestructura de Inference Endpoints del Hub.
- Uso con llama.cpp: el formato GGUF y la instruccion de arranque con llama-cli confirman soporte para inferencia local en CPU.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistencia en generacion de codigo en local: el modelo puede ejecutarse con llama.cpp en equipos sin GPU gracias a la cuantizacion Q4_K_M, y su orientacion a codigo (HumanEval 81,1% en precision completa) lo hace adecuado para autocompletado y generacion de funciones en entornos de desarrollo sin conexion.
- Prototipado de agentes de terminal: la model card indica que el modelo impulsa Ocean Code, un agente de terminal gratuito, por lo que es un candidato natural para tareas de edicion de codigo asistida por linea de comandos.
- Evaluacion de modelos en CPU: con 4,7 GB de pesos, es util para pruebas de concepto y evaluaciones en maquinas sin acelerador, donde un modelo de 7B en precision completa no cabria en memoria.
- Educacion y experimentacion: al ser Apache-2.0 y estar en GGUF, permite a estudiantes e investigadores inspeccionar y ejecutar un modelo de 7B en portatiles con RAM suficiente.
- Despliegue en entornos con restricciones de hardware: adecuado para servidores sin GPU o con GPU de gama baja donde se prioriza la latencia sobre la calidad maxima.
- Generacion de texto en ingles de proposito general: aunque el foco declarado es codigo, la linea Qwen2.5-7B-Instruct soporta conversacion y redaccion, por lo que puede usarse para tareas textuales basicas en ingles.
- Verificacion de integridad de artefactos: el esquema AgentProof permite comprobar el hash SHA-256 de la model card contra un registro firmado, util en pipelines que requieren trazabilidad de artefactos.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card y corresponden al modelo base en precision completa, no al archivo GGUF Q4_K_M:

| Benchmark | Resultado (precision completa) | Notas |
|---|---|---|
| HumanEval | 81,1% | El autor indica que corrige un 68,9% anterior debido a un error del evaluador |
| Benchmark de razonamiento (sin especificar) | 54,7% | Harness propio del autor |

El autor advierte que el archivo cuantizado a 4 bits "puede puntuar algo mas bajo" que la precision completa. No se han publicado resultados de benchmarks del archivo GGUF en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 4,7 GB, por lo que la inferencia con Q4_K_M requiere aproximadamente 5-6 GB de memoria (pesos mas overhead de contexto y KV cache).
- GPU recomendadas: no disponibles en la informacion proporcionada; al ser GGUF para llama.cpp, el modelo esta pensado para CPU, aunque puede descargarse parcial o totalmente en GPU si hay VRAM suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) si se descarga completamente; tambien funciona en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por la etiqueta "endpoints_compatible", potencialmente Inference Endpoints del Hub. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ocean Blue Blue-5 GGUF (Q4_K_M) | 7,6B | No disponible | Apache-2.0 | GGUF | Cuantizado 4 bits, enfocado a codigo |
| Qwen2.5-7B-Instruct (linea base) | ~7,6B | No disponible en esta ficha | Apache-2.0 | Safetensors, GGUF | Modelo base del que deriva Blue-5 segun la model card |
| Ocean Blue Blue-5 (precision completa) | 7,6B | No disponible | Apache-2.0 | No disponible | Version sin cuantizar; HumanEval 81,1% |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Alucinacion: como todo modelo de 7B, existe riesgo de generar codigo o afirmaciones incorrectas; las cifras de HumanEval del 81,1% provienen de un harness propio del autor y no han sido verificadas de forma independiente.
- Cuantizacion: el archivo Q4_K_M introduce perdida de precision respecto al modelo base; el autor reconoce que las puntuaciones pueden ser inferiores.
- Datos de entrenamiento no documentados: no hay informacion sobre dataset, tokens, RLHF/DPO ni sesgos conocidos.
- Licencia: Apache-2.0 permite uso comercial, pero el autor ofrece servicios de pago (Ocean Code Pro, pilotos de AgentProof) que no forman parte de la licencia del modelo.
- Contexto desconocido: no se especifica la longitud de contexto, lo que dificulta planificar casos de uso con ventanas largas.
- Verificacion: el esquema AgentProof es una iniciativa del propio autor; su valor como garantia de calidad del modelo (frente a integridad del archivo) es limitado.
- Fecha de creacion inusual: la model card y los metadatos indican fechas de 2026, lo que conviene contrastar antes de usar el modelo en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/cipherxsnier/ocean-blue-blue5-gguf
- Modelo base: https://huggingface.co/cipherxsnier/ocean-blue-blue5
- Ocean Code (agente de terminal): https://huggingface.co/cipherxsnier/ocean-code
- Linaje de pesos: https://aioceanblue.com/weights/
- AgentProof (verificacion): https://aioceanblue.com/agentproof/
- Entrada firmada de este modelo: https://aioceanblue.com/agentproof/log/lnpouffn5hujc
- Prueba gratuita de AgentProof: https://aioceanblue.com/agentproof/prove/
- Piloto de pago AgentProof: https://buy.stripe.com/fZu6oG7UH9Nr0cPdosa7E3j
