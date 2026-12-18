# affine-sn120/Affine-I-9B

## Resumen

Affine-I-9B es un modelo de 9.409.813.744 parámetros (aproximadamente 9,4B) desarrollado de forma abierta por los mineros de Affine, la subred 120 de Bittensor, un mercado descentralizado donde cada actualización del modelo debe superar al modelo vigente en tareas retenidas antes de ser aceptada. El modelo parte de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y se especializa en programación agéntica, uso de terminal, razonamiento matemático de competición y contexto largo, con una ventana de 128K tokens.

Su relevancia actual radica en que combina un tamaño de 9B (desplegable en hardware de consumo con cuantización) con resultados que superan a Qwen3.5-9B en SWE-bench Verified (70,1 frente a 50,5), Terminal-Bench 2.1 (60,2 frente a 26,1) y RULER a 128K (96,4 frente a 77,5). Además, introduce un comportamiento de "parada temprana" del razonamiento: solo agota el presupuesto de thinking en el 2,4% de las respuestas de LiveCodeBench, frente al 25,5% de Qwen3.5-9B.

El pipeline declarado en el Hub es image-text-to-text, aunque la model card no documenta capacidades de visión ni detalles de la torre multimodal; la información disponible se centra en texto, código y agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5 / MiMo-V2.6-Distill-Qwen-9B); detalles internos no disponibles |
| Parámetros totales | 9.409.813.744 (9,4B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (evaluado con RULER hasta 128K) |
| Tipos de cuantización | No disponible en la model card; pesos en safetensors (tamaño del repo: 18,8 GB) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería: transformers) |

## Arquitectura y entrenamiento

La información disponible indica que Affine-I-9B es un fine-tune de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, un modelo de la familia Qwen3.5 de 9B parámetros. El entrenamiento se realizó de forma abierta en Bittensor Subnet 120 (Affine), con un mecanismo de selección donde cada actualización debe superar al modelo actual en tareas held-out antes de ser aceptada. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es el control del presupuesto de razonamiento: el modelo "deja de pensar cuando tiene la respuesta", con una tasa de agotamiento del presupuesto de thinking del 2,4% en LiveCodeBench y por debajo del 0,4% en RULER a todas las longitudes, frente a tasas del 14-28% en los modelos base. Esto se traduce en menos respuestas truncadas y mejor rendimiento efectivo en tareas de contexto largo. Los benchmarks se ejecutaron con thinking activado, plantilla de chat propia de cada modelo, vLLM 0.35 y muestreo T 0,6 / top_p 0,95 / top_k 20 salvo indicación contraria.

## Capacidades

- Generación de texto y razonamiento complejo, con modo thinking y parada temprana cuando el modelo considera que ha resuelto la tarea.
- Programación agéntica: generación de parches funcionales, resolución de issues en repositorios reales (SWE-bench Verified 70,1) y tareas de ingeniería de software de mayor alcance (SWE-bench Pro V2 84,9).
- Uso de terminal y agentes multi-paso: Terminal-Bench 2.1 con 60,2, JobBench 23,96, con soporte para sesiones largas (límites de 4 horas y 250 pasos en las evaluaciones).
- Tool calling / function calling: evaluado en τ²-bench (airline 86,5, retail 86,4, telecom 92,8) y BFCL-V4 no-search 46,8.
- Contexto largo de 128K tokens con degradación mínima: RULER 96,4 a 128K, LongBench v2 57,1, AA-LCR v1.1 74,3.
- Matemáticas de competición: AIME 2026 90,8, HMMT Nov 2025 83,8, HMMT Feb 2025 80,4, BeyondAIME 65,3, MATH-500 98,2 (con límite de salida de 64K).
- Escritura y conversación: Arena-Hard v2.0 creative writing 51,1, hard prompts 35,3, WritingBench 8,59.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión: el pipeline del Hub es image-text-to-text, pero la model card no documenta ni evalúa visión; no disponible.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir un issue y el código del repositorio, navegar el árbol de ficheros, ejecutar tests y generar un parche válido. Su SWE-bench Verified de 70,1 con mini-swe-agent y contexto de 128K lo hace adecuado para pipelines de mantenimiento de código.
- Agentes de terminal autónomos: con Terminal-Bench 2.1 de 60,2 y soporte de sesiones de hasta 4 horas, puede operar shells, instalar dependencias, depurar fallos y completar tareas de administración de sistemas en entornos aislados.
- Asistente de programación en IDE o CI/CD: integrado vía tool calling (τ²-bench 86-93) para consultar APIs, ejecutar comandos y aplicar cambios, con la ventaja de que rara vez agota el presupuesto de razonamiento (2,4% en LiveCodeBench), lo que reduce latencia y respuestas truncadas.
- Análisis de documentos largos: con RULER de 96,4 a 128K y LongBench v2 de 57,1, es adecuado para resumir contratos, revisar expedientes o extraer información de bases de código extensas sin perder el hilo.
- Razonamiento matemático y científico: AIME 2026 de 90,8 y GPQA Diamond de 81,4 permiten usarlo como tutor o verificador en problemas de competición y preguntas de nivel posgrado, con límite de salida de 64K para cadenas de razonamiento largas.
- Generación de contenido y copywriting técnico: Arena-Hard v2.0 creative writing de 51,1 (el doble que Qwen3.5-9B) y WritingBench de 8,59 lo hacen viable para redacción de documentación, blogs técnicos y respuestas de soporte.
- Evaluación de agentes en entornos simulados: JobBench de 23,96 y τ²-bench lo sitúan como candidato para prototipos de agentes de atención al cliente o back-office con herramientas, aunque con cautela en dominios donde Qwen3.5-9B obtiene mejores resultados (retail y telecom en τ²-bench).

## Benchmarks y rendimiento

| Dominio | Benchmark | Affine-I-9B | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B |
|---|---|---|---|---|
| Ingeniería de software | SWE-bench Verified | 70,1 | 50,5 | 40,7 |
| | SWE-bench Pro V2 | 84,9 | 40,0 | 74,9 |
| | DeepSWE 1.1 | 3,24 | 0,00 | 0,88 |
| | NL2Repo-Bench | 27,64 | 19,06 | 22,61 |
| Agéntico / terminal | Terminal-Bench 2.1 | 60,2 | 26,1 | 38,7 |
| | JobBench | 23,96 | 5,32 | 17,54 |
| Tool use | τ²-bench airline / retail / telecom | 86,5 / 86,4 / 92,8 | 81,5 / 89,3 / 98,7 | 88,0 / 86,6 / 95,4 |
| | BFCL-V4 (non-search) | 46,8 | 62,6 | 41,8 |
| Programación | LiveCodeBench v6 (25.02–25.05) | 54,0 | 52,3 | 27,9 |
| | LiveCodeBench v6 (full) | 69,1 | 66,9 | 39,7 |
| Matemáticas (64K salida) | AIME 2026 | 90,8 | 85,8 | 59,2 |
| | HMMT Feb 2025 | 80,4 | 78,8 | 52,9 |
| | HMMT Nov 2025 | 83,8 | 80,4 | 54,6 |
| | BeyondAIME | 65,3 | 62,4 | 36,4 |
| | MATH-500 | 98,2 | 97,6 | 95,4 |
| Conocimiento | MMLU-Redux | 90,2 | 90,5 | 85,5 |
| | MMLU-Pro | 81,0 | 81,0 | 69,2 |
| | GPQA Diamond | 81,4 | 81,5 | 50,9 |
| | SuperGPQA | 58,7 | 58,2 | 44,8 |
| | HLE (sin herramientas) | 16,48 | 10,52 | 3,28 |
| Contexto largo | RULER 4K / 8K / 16K | 97,5 / 97,4 / 97,5 | 88,4 / 85,8 / 85,1 | 91,4 / 90,8 / 87,6 |
| | RULER 32K / 64K / 128K | 97,2 / 97,0 / 96,4 | 83,1 / 80,9 / 77,5 | 83,7 / 83,0 / 82,4 |
| | LongBench v2 | 57,1 | 49,7 | 45,9 |
| | AA-LCR v1.1 | 74,3 | 66,0 | 46,8 |
| Chat y escritura | Arena-Hard v2.0 hard / creative | 35,3 / 51,1 | 26,9 / 24,4 | 14,6 / 14,6 |
| | WritingBench | 8,59 | 7,48 | 7,28 |
| | MultiChallenge | 36,8 | 49,4 | 23,6 |
| Instrucciones | IFEval prompt-strict / loose | 84,5 / 87,8 | 91,8 / 94,3 | 68,5 / 72,5 |
| | IFBench prompt-strict | 49,8 | 64,8 | 26,2 |

Notas de evaluación: todos los modelos con thinking activado, plantilla de chat propia, vLLM 0.35, T 0,6 / top_p 0,95 / top_k 20 salvo indicación. SWE-bench Verified con mini-swe-agent 2.4.6, 128K de contexto, 250 pasos, harness oficial 4.1.0, cada tarea puntuada dos veces y contada como resuelta solo si ambas ejecuciones pasan (489 tareas). SWE-bench Pro V2 con 642 tareas y wrapper de Claude Code; el autor advierte que las instrucciones V2 especifican interfaces y que gran parte de la diferencia con Qwen3.5-9B se hereda del modelo base (40,0 → 74,9 → 84,9). Los benchmarks agénticos usaron Claude Code 2.1.126 con 128K de contexto y 32K de salida por turno. Las matemáticas emplean un límite de salida de 65.536 tokens y T 1,0.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 19 GB de pesos, más overhead de activaciones y KV cache; se recomienda GPU de 24 GB o superior para contexto corto y de 40-80 GB para contexto de 128K.
- Cuantización a 8 bits: aproximadamente 10 GB de pesos; cuantización a 4 bits: aproximadamente 5-6 GB, lo que permite ejecución en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto reducido.
- GPU recomendadas para producción con contexto largo: A100 80 GB, H100 80 GB o H200; para desarrollo y pruebas, RTX 4090 o RTX 6000 Ada.
- Opciones de despliegue: el modelo está en formato transformers/safetensors y se evaluó con vLLM 0.35; no se documenta disponibilidad de GGUF ni de integración con llama.cpp u Ollama en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | RULER 128K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Affine-I-9B | 9,4B | 128K | 70,1 | 96,4 | MIT | Hugging Face (affine-sn120/Affine-I-9B) |
| Qwen3.5-9B | 9B (aprox.) | No disponible | 50,5 | 77,5 | No disponible | No disponible en la información |
| MiMo-V2.6-Distill-Qwen-9B | 9B (aprox.) | No disponible | 40,7 | 82,4 | No disponible | Hugging Face (XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B) |

Affine-I-9B supera a ambos comparables en SWE-bench Verified, Terminal-Bench 2.1, LiveCodeBench v6, matemáticas de competición y contexto largo. Qwen3.5-9B mantiene ventaja en τ²-bench retail y telecom, BFCL-V4, MultiChallenge, IFEval e IFBench, lo que sugiere que Affine-I-9B prioriza tareas agénticas y de razonamiento sobre el seguimiento estricto de instrucciones y el diálogo multi-turno. No se dispone de datos de contexto ni licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un fine-tune de un modelo base de 9B, hereda los sesgos de este, pero no se documentan.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad; HLE sin herramientas de 16,48 y MMLU-Redux de 90,2 indican un conocimiento sólido pero no eliminan el riesgo en dominios especializados.
- Seguimiento de instrucciones y conversación multi-turno: rendimiento inferior a Qwen3.5-9B en IFEval (84,5 frente a 91,8), IFBench (49,8 frente a 64,8) y MultiChallenge (36,8 frente a 49,4), lo que puede afectar a asistentes conversacionales con instrucciones estrictas.
- Tool calling: BFCL-V4 no-search de 46,8, por debajo de Qwen3.5-9B (62,6), y τ²-bench retail y telecom también inferiores; conviene validar el comportamiento de llamadas a herramientas antes de producción.
- Idiomas: no se documenta el soporte multilingüe; no asumir cobertura fuera del inglés sin evaluación propia.
- Contexto: aunque RULER se mantiene en 96,4 a 128K, el modelo puede seguir degradándose en tareas distintas de las evaluadas; el límite de salida de 64K en matemáticas es una restricción práctica a considerar.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo base MiMo-V2.6-Distill-Qwen-9B podría tener condiciones propias no reflejadas en la model card; conviene revisar la licencia del modelo base.
- Caveat de evaluación: el autor advierte que SWE-bench Pro V2 da puntuaciones altas para todos los modelos porque las instrucciones especifican interfaces, y que parte de la mejora frente a Qwen3.5-9B se hereda del modelo base. Las puntuaciones de benchmarks agénticos dependen del agente empleado (Claude Code 2.1.126) y de los límites de contexto y pasos.
- Repositorio recién creado (0 descargas, 0 likes): no hay evidencia de comunidad ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/affine-sn120/Affine-I-9B
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Affine (Bittensor Subnet 120): https://affine.io/
- Servicio de benchmarks de Affine: https://affine.io/public/benchmark
