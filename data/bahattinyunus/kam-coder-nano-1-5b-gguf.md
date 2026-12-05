# bahattinyunus/kam-coder-nano-1.5b-gguf

## Resumen

KAM-Coder-Nano 1.5B es un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) publicado por el desarrollador independiente Bahattin Yunus Çetin bajo el identificador `bahattinyunus/kam-coder-nano-1.5b-gguf`. Forma parte de la familia "KAM" (Sovereign Autonomous Cognitive Engine), un conjunto de ocho repositorios que el autor presenta como un motor cognitivo local orientado a generación de código C++20 y hooks de eBPF para Linux, con énfasis en ejecución air-gapped y en el marco teórico del principio de energía libre de Karl Friston.

El modelo se distribuye exclusivamente en formato GGUF (aproximadamente 986 MB) y está pensado para su uso con Ollama mediante el comando `ollama run hf.co/bahattinyunus/kam-coder-nano-1.5b-gguf`. La model card lo describe como el "Taktik Demirci" (herrero táctico) de la flota, especializado en síntesis de C++20 JIT en memoria y en la generación de hooks eBPF, y lo posiciona como la variante nano del modelo `kam:coder` de 7B.

La relevancia del modelo es limitada y debe interpretarse con cautela: la model card mezcla especificaciones técnicas verificables (tamaño, formato, licencia) con afirmaciones de marketing no contrastadas (radar de guerra electrónica de 17,4 GHz, misiles HJI 9G, enjambre PQC ML-KEM-768, escudo DARPA ANSR CBF) que no guardan relación con las capacidades reales de un transformer de 1,5B parámetros. El modelo no cuenta con descargas significativas (241) ni likes (0), y no se ha publicado información sobre el proceso de entrenamiento, los datos utilizados ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe la arquitectura del transformer; menciona conceptos como "liquid neural networks", "active inference" y "BitNet b1.58" en las etiquetas, sin detallar su implementación) |
| Parámetros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (el repo contiene un único archivo de aproximadamente 986 MB; no se detallan los niveles de cuantización disponibles) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (no se publican safetensors en este repositorio) |

## Arquitectura y entrenamiento

No se dispone de información verificable sobre la arquitectura interna del modelo. La model card no describe la estructura del transformer, el número de capas, la dimensión de los embeddings ni el mecanismo de atención. Las etiquetas del repositorio incluyen términos como `liquid-neural-networks`, `bitnet-b158`, `active-inference` y `free-energy-principle`, pero no se aporta ninguna especificación técnica que permita confirmar si estos conceptos se implementan realmente en el modelo o si son parte del marco conceptual del proyecto KAM. El recuento de parámetros (1.543.714.304) es el único dato estructural verificable y corresponde a un modelo denso de tamaño nano.

Tampoco se documenta el proceso de entrenamiento: no se indica el número de tokens utilizados, la composición del dataset, si hubo fases de ajuste supervisado (SFT), RLHF o DPO, ni si el modelo es un fine-tuning de una base conocida (por ejemplo, Qwen2.5-Coder-1.5B, dado que la familia KAM utiliza modelos Qwen en otras variantes). La model card menciona una "flota" de modelos basados en Qwen 2.5 7B, Qwen3 8B y DeepSeek-R1 7B, pero no aclara la base de esta variante nano. Cualquier afirmación sobre innovaciones técnicas (decodificación especulativa, atención lineal, JIT en memoria) debe considerarse no verificada.

## Capacidades

- Generación de texto conversacional en turco e inglés, según la etiqueta `conversational` y los idiomas declarados.
- Generación de código orientada, según la model card, a C++20 y a hooks de eBPF para Linux (afirmación no verificada mediante benchmarks).
- Soporte de tool calling y agentes: la model card describe un agente ReAct + CodeAct de 6 pasos con más de 40 herramientas, pero esta funcionalidad parece residir en el framework KAM (repositorio GitHub) y no necesariamente en el modelo en sí.
- Capacidades multilingües limitadas a turco e inglés.
- No se declaran capacidades de visión, audio, matemáticas avanzadas ni modo de razonamiento explícito (a diferencia de otras variantes de la familia como `kam:r1-nano`, que sí incorpora etiquetas think).
- No se documenta soporte nativo de function calling en el formato del tokenizador ni plantillas de chat específicas.

## Casos de uso

- Generación de fragmentos de código C++20 en entornos de desarrollo locales: el modelo puede utilizarse como asistente de autocompletado o generación de funciones en un IDE, siempre que se valide la salida, dado su tamaño reducido y la ausencia de benchmarks públicos.
- Prototipado de hooks eBPF en laboratorio: la model card lo orienta a la síntesis de código eBPF, por lo que podría emplearse para generar esqueletos de programas de trazado o filtrado, con revisión manual obligatoria antes de cargarlos en un kernel de producción.
- Asistencia conversacional en turco para documentación técnica: al declarar soporte de turco e inglés, puede emplearse para redactar o traducir documentación de proyectos, aunque la calidad no está medida.
- Despliegue en dispositivos de borde (edge AI): con aproximadamente 986 MB en GGUF, cabe en equipos con poca VRAM o incluso en CPU, lo que permite ejecutarlo en Raspberry Pi, mini-PC o portátiles sin GPU dedicada para tareas de generación de texto offline.
- Entorno air-gapped: al distribuirse como GGUF y ejecutarse con Ollama de forma local, encaja en escenarios con requisitos de confidencialidad donde no se permite enviar datos a la nube.
- Modelo de borrador para decodificación especulativa: la familia KAM incluye un modelo `kam:1.5b` descrito como "spekülatif taslak" (borrador especulativo); esta variante podría usarse de forma análoga para acelerar la inferencia de modelos mayores, aunque no se documenta dicha integración para este repositorio concreto.
- Base para fine-tuning ligero: al ser Apache 2.0 y de tamaño nano, puede servir como punto de partida para ajustes específicos de dominio en hardware consumer, siempre que se verifique primero su calidad base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, y tampoco se aportan comparaciones cuantitativas con modelos de tamaño similar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en cuantización de 4-5 bits (el archivo GGUF del repo pesa 986 MB); en FP16 serían necesarios unos 3 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: Ollama (método documentado por el autor: `ollama run hf.co/bahattinyunus/kam-coder-nano-1.5b-gguf`), llama.cpp y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Benchmarks públicos |
|---|---|---|---|---|---|---|
| KAM-Coder-Nano 1.5B | 1,54B | No disponible | tr, en | Apache 2.0 | GGUF | No |
| Qwen2.5-Coder-1.5B | 1,54B | 32.768 tokens (versión base) | Multilingüe (incluye tr y en) | Apache 2.0 | safetensors, GGUF | Sí (HumanEval, MBPP, etc.) |
| DeepSeek-Coder-1.3B | 1,3B | 16.384 tokens | Multilingüe | DeepSeek License (uso comercial con restricciones) | safetensors, GGUF | Sí |
| StarCoder2-3B | 3B | 16.384 tokens | Multilingüe | BigCode OpenRAIL-M | safetensors, GGUF | Sí |

La comparación se ofrece a título orientativo: los tres modelos alternativos cuentan con model cards detalladas, benchmarks publicados y comunidades amplias, mientras que KAM-Coder-Nano 1.5B no aporta ninguna de estas garantías. No se dispone de datos para comparar rendimiento real.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia pública de que el modelo funcione correctamente en generación de código, eBPF o conversación; la calidad es desconocida.
- Model card con afirmaciones no verificables: mezcla especificaciones plausibles (tamaño, licencia, formato) con capacidades de defensa militar (radar EW de 17,4 GHz, misiles HJI 9G, enjambre PQC) que no pueden atribuirse a un transformer de 1,5B y que deben descartarse como reclamo de marketing.
- Riesgo elevado de alucinación: al tratarse de un modelo nano sin datos de entrenamiento publicados, es probable que genere código C++20 o eBPF sintácticamente plausible pero incorrecto o inseguro; nunca debe cargarse código generado en un kernel de producción sin revisión y sandboxing.
- Idiomas limitados: solo turco e inglés; el rendimiento en castellano no está garantizado ni documentado.
- Contexto desconocido: no se especifica la longitud de ventana, lo que impide planificar su uso en tareas que requieran contexto largo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; la responsabilidad legal del uso recae en el integrador.
- Ecosistema inmaduro: 241 descargas y 0 likes en el momento de la consulta; no hay informes de terceros, issues ni evaluaciones independientes.
- Posible dependencia del framework KAM: muchas capacidades descritas (agente ReAct, memoria episódica, radar, escudo CBF) pertenecen al repositorio GitHub del proyecto y no al modelo; usar el GGUF de forma aislada probablemente no reproduzca dichas funciones.
- Fecha de creación futura en los metadatos (2026-11-07): conviene verificar la procedencia y la integridad de los archivos antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bahattinyunus/kam-coder-nano-1.5b-gguf
- Repositorio GitHub del proyecto KAM: https://github.com/bahattinyunus/kam
- Perfil del autor en GitHub: https://github.com/bahattinyunus
- Modelo hermano de 7B: https://huggingface.co/bahattinyunus/kam-coder-7b-gguf
- Modelo de razonamiento nano: https://huggingface.co/bahattinyunus/kam-r1-nano-1.5b-gguf
- Modelo edge de 1.5B: https://huggingface.co/bahattinyunus/kam-1.5b-edge-gguf
- Modelo MoE BitNet: https://huggingface.co/bahattinyunus/kam-edge-moe-b158
