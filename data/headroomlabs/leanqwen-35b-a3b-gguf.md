# headroomlabs/LeanQwen-35B-A3B-GGUF

## Resumen

LeanQwen-35B-A3B es un ajuste fino de Qwen4-35B-A3B desarrollado por Headroom (headroomlabs) y orientado especificamente a tareas de agente de programacion (coding-agent). El objetivo declarado es resolver tareas de agente con menos turnos y menos razonamiento, reduciendo el coste y la latencia sin degradar la tasa de exito. Este repositorio contiene unicamente las cuantizaciones GGUF para llama.cpp y runtimes compatibles.

El ajuste se realizo mediante un LoRA de rango 16 aplicado sobre las proyecciones de atencion, atencion lineal y expertos compartidos, entrenado con ejecuciones de agente ya resueltas (runs de Qwen4 y de DeepSeek V4 como profesores). El LoRA se fusiono en los pesos base en fp32 antes de cuantizar. Los expertos enrutados, el router, los embeddings y el LM head permanecen sin cambios respecto al modelo base.

Es relevante porque demuestra una via practica de reducir el coste por tarea en pipelines de agentes de codigo (un 35% segun el autor) manteniendo la tasa de resolucion dentro del ruido estadistico. Las cuantizaciones GGUF permiten desplegar el modelo en llama.cpp, Ollama y LM Studio, aunque las cifras publicadas provienen del modelo bf16 servido con vLLM, no de estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y mezcla de expertos (MoE), segun modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (~56,4B, segun safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 32.768 tokens (valor usado en los ejemplos de llama.cpp y Ollama de la model card) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M en un fichero; Q8_0 dividido en 2 partes con llama-gguf-split) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos que incorpora atencion lineal ademas de atencion estandar. El ajuste fino se aplico como un LoRA de rango 16 sobre las proyecciones de atencion, atencion lineal y expertos compartidos; los expertos enrutados, el router, los embeddings y el LM head no se modificaron. El LoRA se fusiono en fp32 en los pesos base antes de generar las cuantizaciones GGUF.

Los datos de entrenamiento son ejecuciones de agente ya resueltas, generadas por Qwen4 y por DeepSeek V4 actuando como profesores. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion principal no es arquitectonica sino de eficiencia de comportamiento: el modelo aprende a llegar a la solucion con menos llamadas al modelo, menos tokens de razonamiento y menos tokens de entrada, lo que se traduce en menor coste y latencia en tareas de agente.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de agente de programacion.
- Resolucion de tareas de bug-fix y edicion de codigo dentro de flujos de agente (evaluado con el agente OpenCode).
- Razonamiento multi-paso con modo de razonamiento (la model card usa `--reasoning-format deepseek` en llama.cpp, equivalente a etiquetas think).
- Soporte de plantilla de chat Jinja (`--jinja`) y endpoint compatible con OpenAI en llama.cpp.
- Uso como modelo de agente en pipelines de multiples turnos con contexto de 32K tokens.
- Capacidades multilingues: no disponibles.
- Vision: no incluida. Las cuantizaciones son solo texto; el vision tower del modelo base no esta presente.

## Casos de uso

- Correccion automatica de bugs en repositorios: el modelo esta entrenado sobre ejecuciones de bug-fix resueltas, por lo que puede recibir un fallo, inspeccionar el codigo y proponer un parche con menos turnos que el modelo base.
- Agente de codigo en CI/CD: integrado via endpoint compatible con OpenAI de llama-server, puede ejecutarse como paso de un pipeline que detecta tests fallidos y propone correcciones antes de la revision humana.
- Reduccion de coste en plataformas de agentes: al generar un 41% menos de tokens totales y un 33% menos de coste por tarea (segun el autor), es adecuado para entornos donde el coste por ejecucion es critico.
- Asistente de desarrollo en local: con Q4_K_M (36,1 GB) puede desplegarse en llama.cpp, Ollama o LM Studio para tareas de edicion de codigo sin enviar datos a la nube.
- Automatizacion de tareas de refactorizacion acotadas: el modelo puede gestionar conversaciones multi-turno con 32K de contexto para aplicar cambios sucesivos sobre un mismo fichero o modulo.
- Servicio de agente con requisitos de latencia: la reduccion de tiempo medio por tarea (de 10,7 a 7,9 minutos) y del p90 (de 25,7 a 15,7 minutos) lo hace apto para flujos donde el tiempo de respuesta importa.
- Evaluacion comparativa de estrategias de agente: util como referencia para medir el impacto de reducir tokens de razonamiento en la tasa de exito.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 80 tareas de bug-fix retenidas con el agente OpenCode, un intento por tarea. Las cifras provienen del modelo bf16 con el LoRA sin fusionar servido con vLLM, no de los ficheros GGUF.

| Metrica (media por tarea) | Qwen4-35B-A3B | LeanQwen-35B-A3B | Cambio |
|---|---|---|---|
| Tareas resueltas | 73,6% | 76,3% | dentro del ruido (IC 95% ratio 0,96–1,13x) |
| Llamadas al modelo | 41,5 | 33,0 | −21% |
| Tokens de razonamiento | 25,0K | 12,9K | −48% |
| Tokens de salida visibles | 8,8K | 7,0K | −20% |
| Tokens totales generados | 33,8K | 19,9K | −41% |
| Tokens de entrada | 3,0M | 1,7M | −43% |
| Coste por tarea | 0,0266 $ | 0,0179 $ | −33% |
| Coste por tarea resuelta | 0,0361 $ | 0,0235 $ | −35% (IC 95% −25% a −43%) |
| Tiempo medio por tarea | 10,7 min | 7,9 min | −26% |
| Tiempo p90 por tarea | 25,7 min | 15,7 min | −39% |

La latencia se midio en 50 de las tareas, en los mismos servidores y con el ajuste fino bajo una carga aproximadamente 2x mayor.

## Requisitos de hardware

- Q4_K_M: fichero de 36,1 GB. Requiere al menos ~40 GB de VRAM o memoria unificada para cargar en GPU; en CPU/GPU mixto depende del offload configurado en llama.cpp.
- Q8_0: 60,0 GB repartidos en dos partes; necesita ~64 GB de VRAM para carga completa en GPU.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 en GPU completa; A100 40 GB, L40S 48 GB o RTX 6000 Ada 48 GB para Q4_K_M en GPU completa. En consumer, RTX 4090 (24 GB) no permite carga completa de ninguno de los dos cuantizados; es viable con offload parcial a RAM.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, LM Studio. El autor no menciona vLLM para estos GGUF.
- Latencia y throughput: no disponibles para los GGUF. Los tiempos de la model card corresponden al modelo bf16 servido con vLLM, no a estos ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeanQwen-35B-A3B | ~56,4B totales (activos no disponible) | 32K (configuracion de ejemplo) | Ajuste fino para agente de codigo con menos turnos y razonamiento | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | ~56,4B totales | no disponible | Modelo generalista con vision | Apache-2.0 | Pesos base en Hugging Face |
| DeepSeek V4 | no disponible | no disponible | Profesor usado en el entrenamiento; modelo generalista | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada. La unica comparacion disponible es contra su modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Los resultados se midieron sobre un unico codebase, con un intento por tarea; la diferencia en tasa de resolucion esta dentro del ruido estadistico.
- Las cuantizaciones GGUF no se reevaluaron en el benchmark; solo se hizo una prueba basica (smoke test) de Q4_K_M con llama.cpp.
- Los ficheros son solo texto: no admiten entrada de imagen ni video.
- El ajuste fino esta orientado a codigo agentico; el comportamiento en otras tareas no se ha medido.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion fuera del dominio evaluado.
- El Q8_0 esta dividido en dos partes; es necesario descargar la carpeta completa y apuntar llama.cpp a la primera parte.
- Algunas versiones de Ollama pueden no aplicar la plantilla de chat del GGUF; en ese caso hay que anadir la plantilla TEMPLATE de Qwen4 manualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/headroomlabs/LeanQwen-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio de codigo o demos: no disponibles en la informacion proporcionada.
