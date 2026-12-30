# Lemonbuds/Ternary-Bonsai-2.5-27B-CPU-LLMs

## Resumen

Ternary Bonsai 2.5 27B CPU-LLMs es una ficha de motor de inferencia (no de pesos) publicada por Lemonbuds, que permite ejecutar el modelo Ternary Bonsai 2.5 27B de PrismML en CPU convencionales sin tarjeta gráfica. El modelo subyacente es una cuantización ternaria (pesos de tres valores) de Qwen 3.8 27B de Alibaba Cloud, distribuida en un archivo GGUF de 7,9 GB. Esta página describe exclusivamente el motor CPU-LLMs que carga y ejecuta ese archivo, no contiene pesos propios y no está avalada por PrismML ni por Qwen.

El motor está escrito en C++ con dependencias mínimas (numpy y tokenizers) y emplea estrategias específicas para acelerar la inferencia en CPU: multiplicación ternaria por tablas precalculadas, solapamiento de cómputo con lectura de memoria y decodificación especulativa mediante la propia cabeza de predicción del modelo. En un Xeon con 4 núcleos virtuales y AMX alcanza 14-16 tokens/s en prosa, 20-26 tokens/s en código y 115-145 tokens/s en lectura de contexto, frente a 2,3-4 tokens/s de llama.cpp sobre el mismo archivo.

Es relevante porque demuestra que un modelo de 27B en pesos ternarios puede ser utilizable de forma interactiva en hardware de servidor sin GPU y con 8-12,4 GB de RAM, incluyendo contexto largo de más de 131.000 tokens con una técnica de reparación de caché tras ediciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen 3.8 27B, cuantizado en pesos ternarios por PrismML); el motor CPU-LLMs es un ejecutor C++ propio |
| Parametros totales | 27B (según el nombre del modelo base; no se detalla en la información disponible el recuento exacto tras la cuantización) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Al menos 131.658 tokens (probado en la model card); requisito de 12,4 GB de memoria para 128K de contexto |
| Tipos de cuantizacion | Ternaria (tres valores por peso); archivo GGUF de 7,9 GB; el motor descarga un archivo convertido de 5,9 GB |
| Idiomas soportados | Inglés (tag `en`) |
| Licencia | Apache 2.0 (motor, modelo base y derivado) |
| Formato de pesos | GGUF (archivo de PrismML; el motor lo convierte a su propio orden interno) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen 3.8 27B, un transformer denso de Alibaba Cloud, convertido por PrismML a pesos ternarios (tres valores posibles por parámetro) y distribuido como GGUF. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco detalla la técnica concreta de ternarización empleada por PrismML. Esta página no añade entrenamiento propio: solo ejecuta el archivo de PrismML sin modificar los pesos.

La innovación técnica está en el motor CPU-LLMs. Para superar el cuello de botella de ancho de banda de memoria en CPU, el motor: (1) solapa el cómputo con la lectura de memoria, ya que cada pasada debe leer los 5,9 GB; (2) multiplica tres pesos a la vez mediante tablas precalculadas, aprovechando la estructura ternaria; (3) aplica decodificación especulativa usando la propia cabeza de predicción del modelo para proponer tokens que el modelo verifica después. En contexto largo, la atención lee una muestra de tokens antiguos ponderada por peso en lugar de recorrer todos, con un aumento de pérdida medido de 0,0020 ± 0,0014 en prosa y 0,0010 ± 0,0009 en código. Además, incluye una técnica de reparación de caché tras ediciones en textos largos: una frase insertada a mitad de 126.000 tokens produce la primera respuesta en 3,9 segundos en lugar de 18 minutos, con un coste de hasta 0,8 MB de disco por token.

## Capacidades

- Generación de texto en inglés (prosa, código y respuestas conversacionales).
- Razonamiento con modo de pensamiento opcional (`--effort medium`), que amplía las respuestas a aproximadamente 2,5 veces la longitud sin pensar (1.037 tokens de media frente a 423 en HumanEval+).
- Generación de código con soporte de thinking; también modo `--code`.
- Razonamiento sobre documentos muy largos: probado con 131.658 tokens, con 26 de 26 preguntas respondidas correctamente.
- Decodificación especulativa integrada (no requiere modelo auxiliar externo, usa la cabeza de predicción del propio modelo).
- Reparación de caché tras edición de contexto largo (técnica opcional, con límites documentados).
- No se documenta soporte de tool calling, function calling, visión, audio, agentes ni multilingüismo fuera del inglés.

## Casos de uso

- Asistente local de desarrollo en estaciones de trabajo sin GPU: el motor alcanza 20-26 tokens/s escribiendo código en un Xeon con AMX usando 4 núcleos virtuales, lo que permite completar código y explicar funciones en editor de forma interactiva.
- Análisis de repositorios o documentos largos: con 131.658 tokens de contexto probados y 115-145 tokens/s en lectura, se puede cargar un documento extenso y hacer preguntas sobre él (26 de 26 aciertos en la prueba documentada).
- Edición iterativa de textos largos: la reparación de caché evita reprocesar 126.000 tokens tras insertar una frase (3,9 s en lugar de 18 minutos), adecuada para pipelines de revisión de documentación técnica.
- Despliegue en servidores sin acelerador: un Xeon con AVX-512 sin AMX alcanza 14-20 tokens/s en prosa y código, y con AVX2 (x86 desde 2013) 6,6-8,5 tokens/s antes de la optimización del 24 de diciembre (que multiplicó por 1,4-1,7).
- Ejecución en portátiles Apple: un M1 Max con 8 hilos escribe prosa a 19,8 tokens/s y código a 22,6 tokens/s con 7,9 GB de memoria, suficiente para uso interactivo local.
- Evaluación de modelos ternarios en investigación: permite medir calidad (HumanEval+, MBPP+, LiveCodeBench v6) y rendimiento de la cuantización ternaria en hardware commodity sin preparar infraestructura GPU.
- Sistemas de bajo consumo energético: al consumir 6,6 GB de disco y 8 GB de RAM (12,4 GB con 128K de contexto), encaja en entornos de memoria limitada donde no hay presupuesto para VRAM.

## Benchmarks y rendimiento

| Test | Este motor | Publicado (referencia) |
|---|---:|---:|
| HumanEval+ (164 problemas, con thinking) | 92,7% (rango 88-96) | 93,9 (versión anterior, con thinking) |
| HumanEval+ (sin thinking) | 87,2% (rango 81-92) | no encontrado |
| MBPP+ (378 problemas, sin thinking) | 76,2% (rango 72-80) | 81,2 (versión anterior, con thinking) |
| LiveCodeBench v6 (40 problemas, con thinking, M1 Max) | 70,0% (rango 55-82) | PrismML: 83,0 (todos los problemas); original 16-bit: 87,6 |
| GPQA Diamond | no ejecutado | 87,7 (ternario PrismML, con thinking); 90,5 (16-bit) |
| AIME 2026 | no ejecutado | 94,2 (ternario PrismML, con thinking); 94,6 (16-bit) |
| IFBench | no ejecutado | 71,0 (ternario PrismML, con thinking); 71,0 (16-bit) |

Rendimiento medido en inferencia (tokens/s, un usuario):

| Escenario | Este motor | llama.cpp (misma máquina) |
|---|---:|---:|
| Historia (Xeon AMX, 4 vCPU) | 14-16 | 2,3 |
| Código (Xeon AMX, 4 vCPU) | 20-26 | 2,3 |
| Lectura (Xeon AMX, 4 vCPU) | 115-145 | 4 |
| Historia tras 131.658 tokens | 13,4 (rango 9-11 en historia, 13-23 en código) | no medido |
| AVX-512 sin AMX (antes de optimización) | 14,3 / 20,2 / 36-42 | no medido |
| AVX2 (antes de optimización) | 6,6 / 8,5 / 15 | no medido |
| M1 Max (8 hilos) | 19,8 historia / 22,6 código / 63 lectura | no medido |

Divergencia KL del motor frente a cómputo en 32 bits: 0,0003. Tras 131.072 tokens en M1 Max: 9,0 y 9,4 tokens/s en escritura, 11,4 GB de memoria y 81 minutos de lectura.

## Requisitos de hardware

- Memoria: 8 GB de RAM libre para uso normal; 12,4 GB para 128K de contexto; 11,4 GB medidos en M1 Max tras 131.072 tokens.
- Disco: 6,6 GB (descarga de 5,9 GB y archivo convertido).
- CPU: x86 con AVX2 (prácticamente cualquier x86 desde 2013) o AVX-512; mejor rendimiento con AMX (Xeon Sapphire Rapids y posteriores). También ARM Apple (probado en M1 Max).
- Sistema operativo: Linux o macOS con procesador Apple. El primer comando tras la descarga solo se probó íntegramente en Linux.
- Compilador C++ y Python 3.9 o superior con numpy y tokenizers.
- No requiere GPU; no hay datos de VRAM porque el motor es exclusivamente CPU.
- Despliegue: motor propio CPU-LLMs (repositorio GitHub de Lemonbuds); llama.cpp se usa como referencia comparativa y ejecuta el GGUF original de PrismML (7,9 GB).
- Throughput: 14-16 tokens/s en prosa y 20-26 en código en Xeon con AMX; 6,6-8,5 en AVX2 antes de la optimización de diciembre; 1,4-1,7 veces más rápido tras ella. En horas de carga del servidor compartido el rendimiento baja aproximadamente un tercio.

## Comparativa con modelos similares

| Modelo / motor | Parámetros | Contexto | Rendimiento observado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B + CPU-LLMs (este) | 27B, ternario | ≥131K | 14-26 tokens/s (Xeon AMX); HumanEval+ 92,7 con thinking | Apache 2.0 | Repositorio GitHub de Lemonbuds + GGUF de PrismML |
| Ternary Bonsai 2.5 27B GGUF + llama.cpp | 27B, ternario | ≥131K | 2,3-4 tokens/s en la misma máquina | Apache 2.0 | Hugging Face (PrismML) |
| Qwen 3.8 27B original 16-bit | 27B, 16-bit | no disponible | LiveCodeBench 87,6; GPQA 90,5 | Apache 2.0 | Hugging Face (Qwen) |
| T-Qwen4 35B-A3B + CPU-LLMs | 35B MoE | no disponible | 38-70 tokens/s; "más rápido y más débil en código" según la model card | no disponible en la información | Hugging Face (Lemonbuds) |

## Limitaciones y advertencias

- Esta página no contiene pesos: es solo el motor. Cualquier uso requiere descargar el GGUF de PrismML.
- Ni PrismML ni Qwen han fabricado ni aprobado el motor; no hay aval oficial.
- Idioma: únicamente inglés. No se documentan capacidades multilingües.
- Sin soporte documentado de tool calling, function calling, visión, audio ni agentes.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual ni de calibración; GPQA Diamond, AIME 2026 e IFBench no se ejecutaron en este motor.
- Calidad inferior a la referencia 16-bit en los benchmarks disponibles: LiveCodeBench v6 70,0% frente a 87,6% del original en 16 bits; MBPP+ 76,2% frente a 81,2% de la versión anterior con thinking.
- Contexto largo aproximado: la atención muestrea tokens antiguos, con aumento de pérdida medido; la reparación de caché es una aproximación con límites documentados y consume hasta 0,8 MB de disco por token.
- La decodificación especulativa interrumpe pensamientos a 28.000 tokens (ocurrió 9 veces en LiveCodeBench; 2 de esos problemas se resolvieron y 26 de los 31 restantes).
- Solo se probó el flujo completo en Linux; en macOS y en otras configuraciones hay resultados parciales.
- El rendimiento en servidores compartidos puede caer un tercio en horas de carga.
- Licencia Apache 2.0 en motor y modelo: permite uso comercial con las obligaciones estándar de atribución y aviso de cambios; no se documentan restricciones adicionales.
- El motor es un proyecto de autor individual (Lemonbuds) con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte no verificables.

## Enlaces

- Página de Hugging Face: https://huggingface.co/Lemonbuds/Ternary-Bonsai-2.5-27B-CPU-LLMs
- Modelo GGUF de PrismML: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo base Qwen 3.8 27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del motor CPU-LLMs: https://github.com/Lemonbuds/CPU-llms
- Motor ternario (método y comprobaciones): https://github.com/Lemonbuds/CPU-llms/tree/main/engines/ternary
- Reparación de caché: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/cache-repair
- Resultados completos: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/results.md
- Benchmarks comparativos: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- T-Qwen4 35B-A3B CPU-LLMs (modelo alternativo del mismo autor): https://huggingface.co/Lemonbuds/T-Qwen4-35B-A3B-CPU-LLMs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
