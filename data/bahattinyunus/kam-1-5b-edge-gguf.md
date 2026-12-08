# bahattinyunus/kam-1.5b-edge-gguf

## Resumen

KAM-1.5B Edge (denominado "Uç Gözcü" por su autor, Bahattin Yunus Çetin) es un modelo de generación de texto de 1.543.714.304 parámetros distribuido en formato GGUF y pensado para ejecutarse en entornos de muy bajos recursos, con un objetivo declarado de operar en una envolvente de 1 GB de RAM y 5 W de TDP. Forma parte del ecosistema "KAM Sovereign OS v4.0", una arquitectura de agente local que el autor presenta como un motor cognitivo autónomo con integración de eBPF, JIT en C++20 y planificación ReAct/CodeAct, aunque el repositorio de Hugging Face únicamente publica los pesos del modelo base en GGUF.

El modelo se posiciona como una pieza de dos usos: por un lado, un generador de texto ligero para despliegue en el borde (edge AI) y, por otro, un generador de borradores especulativos para el modelo mayor `kam:7b`, con una aceleración declarada de 3,53x. Soporta turco e inglés y se distribuye bajo licencia Apache 2.0.

La relevancia actual reside en su propuesta de inferencia 100 % local y air-gapped sobre hardware restringido, un nicho donde los modelos de 1,5B en GGUF cuantizado son habituales, pero donde las afirmaciones del autor sobre integración con el núcleo Linux y agentes autónomos van más allá de lo que el propio artefacto GGUF puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor menciona inferencia activa, redes neuronales líquidas y BitNet b1.58 en las etiquetas, sin detallar la del checkpoint) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No disponible (no se declara como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repo ocupa 1,0 GB; no se detallan los niveles Q4/Q5/Q8) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con Ollama y endpoints_compatible) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del checkpoint de forma técnica. Las etiquetas del repositorio mencionan "active-inference", "free-energy-principle", "liquid-neural-networks" y "bitnet-b158", y el texto del README vincula el sistema a la matemática de inferencia activa de Karl Friston (minimización de energía libre) y a un "Refleks Çekirdek" separado (`kam-edge-moe-b158`, de 848 parámetros) que sí se declara como tri-híbrido RK4 + BitNet b1.58. No se especifica si el modelo de 1,5B hereda alguna de estas técnicas ni cómo se combinan con un transformer convencional.

No se aportan datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de decodificación verificables en el propio artefacto. La afirmación de "3,53x de aceleración especulativa" para `kam:7b` es una métrica del sistema completo descrito en el README, no un resultado reproducible a partir del GGUF publicado.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Modo de razonamiento de cadena de pensamiento (el ecosistema incluye variantes con etiquetas think, aunque no se confirma para este checkpoint).
- Soporte declarado de tool calling y function calling a través del runtime KAM (40+ herramientas Win32/PowerShell/Python/Web/Archivos).
- Planificación de agentes multi-paso mediante un bucle ReAct + CodeAct de 6 pasos con auto-reparación.
- Análisis visual multimodal (declarado en el sistema, no verificable en el GGUF).
- Perfiles de persona dinámicos (`sovereign`, `engineer`, `secops`, `minimal`).
- Memoria episódica de largo plazo y motor de recuperación BM25/TF-IDF (a nivel de sistema, no del modelo).
- Ejecución local air-gapped sin envío de datos a la nube.

## Casos de uso

- Asistente conversacional en el borde: el tamaño de 1,5B en GGUF permite ejecutarlo en dispositivos con 1 GB de RAM, útil para interfaces de voz o chat en microcontroladores de gama alta y SBCs.
- Borrador especulativo para `kam:7b`: el autor lo presenta como generador de drafts para decodificación especulativa, lo que reduciría la latencia del modelo mayor en pipelines de inferencia local.
- Automatización de escritorio con agentes: integrado en el runtime KAM, podría orquestar scripts de PowerShell, Python y operaciones de ficheros en máquinas Windows sin conexión.
- Procesamiento de texto en turco para entornos con requisitos de soberanía de datos: útil en administraciones o empresas turcas que no pueden enviar contenido a APIs externas.
- Filtrado y clasificación de texto en gateways de borde: su reducido consumo permite desplegarlo como primera capa de moderación o enrutamiento antes de modelos mayores.
- Telemetría y respuesta a incidentes: el ecosistema declara integración con eBPF para monitorización del kernel Linux con latencias inferiores a 12 μs, aplicable a agentes de defensa locales.
- Prototipado educativo de agentes autónomos: sirve como banco de pruebas de bajo coste para arquitecturas ReAct/CodeAct en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README únicamente cita métricas internas del sistema (3,53x de aceleración especulativa, 87/87 tests pasando, latencias de eBPF de menos de 12 μs y JIT de 41,2 ms), que no son comparables con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: el autor declara una envolvente de 1 GB de RAM; el repositorio ocupa 1,0 GB, por lo que la inferencia en Q4 debería caber en 1-2 GB de memoria unificada.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con 4 GB o más (GTX 1650, RTX 3050, RTX 4060) es suficiente; también es viable en CPU.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales e incluso en iGPU y SBCs con 2 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/bahattinyunus/kam-1.5b-edge-gguf`), llama.cpp y cualquier runtime compatible con GGUF y endpoints compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles. El autor menciona 5 W de TDP como objetivo de diseño, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KAM-1.5B Edge | 1,54B | No disponible | Apache 2.0 | GGUF en HF, Ollama |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Safetensors, GGUF, Ollama |
| Llama 3.2 1B Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community | Safetensors, GGUF, Ollama |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | Safetensors, GGUF, Ollama |

Los tres modelos de referencia cuentan con benchmarks públicos y contextos documentados; KAM-1.5B Edge no publica ni contexto ni evaluaciones, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- No se documenta la longitud de contexto, lo que impide planificar aplicaciones multi-turno o de contexto largo con garantías.
- No hay benchmarks públicos: el rendimiento real frente a modelos de tamaño similar es desconocido.
- El README mezcla las capacidades del modelo con las del runtime KAM (eBPF, JIT, agentes, visión); buena parte de esas funciones no residen en el GGUF y no pueden reproducirse solo con el checkpoint.
- Riesgo de alucinación no evaluado; en modelos de 1,5B es habitualmente elevado en tareas de razonamiento y matemáticas.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en castellano no está declarado.
- Sesgos no documentados: no se describe la composición del dataset ni procesos de alineación.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento y la cadena de dependencias del runtime KAM.
- El repositorio tiene 279 descargas y 0 likes, con lo que la validación comunitaria es prácticamente nula.
- Las afirmaciones de defensa autónoma, guerra electrónica y criptografía post-cuántica del README no deben interpretarse como capacidades verificadas del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/bahattinyunus/kam-1.5b-edge-gguf
- Repositorio GitHub del proyecto: https://github.com/bahattinyunus/kam
- Modelo principal del ecosistema: https://huggingface.co/bahattinyunus/kam-apex-8b-gguf
- Modelo `kam:7b`: https://huggingface.co/bahattinyunus/kam-7b-gguf
- Modelo `kam:r1`: https://huggingface.co/bahattinyunus/kam-r1-gguf
- Modelo `kam:coder`: https://huggingface.co/bahattinyunus/kam-coder-7b-gguf
- Modelo `kam:r1-nano`: https://huggingface.co/bahattinyunus/kam-r1-nano-1.5b-gguf
- Modelo `kam:coder-nano`: https://huggingface.co/bahattinyunus/kam-coder-nano-1.5b-gguf
- Modelo `KAM-Edge-MoE`: https://huggingface.co/bahattinyunus/kam-edge-moe-b158
