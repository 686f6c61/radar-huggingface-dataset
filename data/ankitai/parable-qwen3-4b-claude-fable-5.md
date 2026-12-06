# AnkitAI/Parable-Qwen3-4B-Claude-Fable-5

## Resumen

Parable-Qwen3-4B-Claude-Fable-5 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B, desarrollado por AnkitAI (Ankit Aglawe), orientado a tareas de codigo y flujos agenticos en local. El modelo parte de la arquitectura transformer densa de Qwen3-4B (4.022.468.096 parametros) y se entrena mediante QLoRA sobre trazas reales de sesiones de agente, no sobre pares sinteticos de pregunta-respuesta. Su proposito es corregir un problema concreto del modelo base: Qwen3-4B consume buena parte de su presupuesto de generacion dentro de las etiquetas think en una fraccion elevada de prompts y devuelve respuestas vacias; este ajuste responde de forma consistente sin necesidad de gestionar un modo de razonamiento explicito.

La version v2.1 (agosto de 2026) recalibra la mezcla de pesos y mejora 1,8 puntos en HumanEval-164 respecto a la build anterior. El modelo se distribuye en precision completa (safetensors) y tambien como build GGUF de aproximadamente 2,5 GB en Q4_K_M, lo que permite ejecutarlo en portatiles y GPU de gama media. La licencia declarada es Apache-2.0, aunque el autor advierte de que los datos de entrenamiento provienen de trazas de asistentes de terceros y que sus terminos podrian aplicar a usos derivados.

Es relevante ahora porque ocupa un nicho muy concreto: modelos pequenos (4B) con comportamiento agentico estructurado, ejecutables offline y con el codigo permaneciendo en la maquina del usuario. No compite en precision bruta de function calling con el base, sino en fiabilidad de respuesta y estilo de razonamiento orientado a planes y terminal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con Q4_K_M confirmado (build de ~2,5 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B, con 4.022 millones de parametros. El ajuste se realizo con QLoRA en precision nf4, rango 16, alpha 32, aplicado a todas las capas lineales, con enmascaramiento de perdida solo en la completacion (completion-only loss masking) y una mezcla de replay del 30% de instrucciones generales. Los pesos se promediaron sobre varias semillas y se fusionaron con escala 0,6, recalibrada en la version v2.1.

Los datos de entrenamiento son trazas reales de sesiones de agente (Glint-Research/Fable-5-traces, licencia AGPL-3.0) y transcripciones de terminal (Roman1111111/gpt5.5-terminal, licencia MIT), deduplicadas y descontaminadas contra los benchmarks reportados. El objetivo del entrenamiento no es maximizar precision en function calling, sino desplazar la distribucion del modelo hacia sesiones agenticas multi-paso: planificacion, seleccion de herramientas y razonamiento de terminal estructurado. El autor publica un informe de metodo en Zenodo (doi:10.5281/zenodo.21676407).

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de codigo.
- Razonamiento agentico multi-paso: planes estructurados, seleccion de herramientas y flujos de terminal.
- Respuesta fiable sin modo de razonamiento explicito: 34/34 prompts respondidos en la suite de 34 del autor, frente a 27/34 del base.
- Reduccion drastica del texto de razonamiento (el autor reporta 140 veces menos) sin necesidad de gestionar un flag de thinking.
- Soporte de function calling (evaluado con BFCL simple_python y multiple).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Asistente de codigo en local: el modelo se ejecuta en un portatil con la build GGUF de 2,5 GB, de modo que el codigo del usuario no sale de la maquina; adecuado para entornos con requisitos de privacidad o sin conectividad.
- Automatizacion de tareas de terminal: al haberse entrenado con transcripciones de terminal, produce secuencias de comandos y pasos estructurados en lugar de respuestas improvisadas, lo que encaja en scripts de operaciones y mantenimiento.
- Agentes de desarrollo en pipelines de CI/CD: su soporte de function calling permite integrarlo como paso de generacion de parches o de interpretacion de salidas de build dentro de un flujo automatizado.
- Prototipado de agentes multi-paso: sirve para validar disenos de orquestacion (planificacion, llamada a herramientas, observacion) en hardware modesto antes de escalar a modelos mayores.
- Generacion de codigo asistida en IDE: con 4B parametros y cuantizacion Q4_K_M, la latencia es compatible con autocompletado y generacion de fragmentos en un equipo de gama media.
- Educacion y experimentacion: permite estudiar el efecto del ajuste por trazas de agente frente al modelo base con un coste de computo bajo y pesos abiertos.
- Despliegue en entornos air-gapped: al distribuirse en safetensors y GGUF, puede servirse con llama.cpp u Ollama sin dependencias de red.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con arneses identicos, decodificacion greedy, builds Q4_K_M y modo thinking desactivado en todas las filas.

| Metrica | Qwen3-4B base | Parable v2.1 |
|---|---|---|
| Prompts respondidos (suite de 34) | 27/34 | 34/34 |
| HumanEval-164 | 79,3 | 74,4 |
| Perdida en trazas de agente reservadas | 2,846 | 1,876 |
| BFCL simple_python | 95,3 | 92,3 |
| BFCL multiple | 94,5 | 90,0 |

El modelo mejora en fiabilidad de respuesta y en ajuste a la distribucion de sesiones agenticas, pero pierde entre 3 y 5 puntos en HumanEval y BFCL respecto al base. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB con la build GGUF Q4_K_M; en precision completa (safetensors, 4B parametros) se requiere del orden de 8-9 GB en fp16, aunque el autor no publica cifras exactas.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para la build cuantizada (por ejemplo, RTX 3050, RTX 4060, RTX 4090); en precision completa, GPU de 8 GB o superiores (RTX 3060 Ti en adelante, A100 o H100 para servicio de alta concurrencia).
- Cabe en GPU consumer: si, con la build GGUF Q4_K_M en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (repo principal), llama.cpp y Ollama o LM Studio mediante la build GGUF; el tag del repo incluye text-generation-inference y compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval-164 | BFCL simple_python | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Parable-Qwen3-4B-Claude-Fable-5 v2.1 | 4,02B | no disponible | 74,4 | 92,3 | apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3-4B (base) | 4,02B | no disponible | 79,3 | 95,3 | apache-2.0 | Hugging Face |
| Alternativas de 3-4B para codigo local | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa solo puede establecerse con el modelo base, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria. La eleccion entre ambos es explicita en la model card: el ajuste para trabajo agentico y de codigo local con respuestas estructuradas y fiables; el base para maxima precision en function calling.

## Limitaciones y advertencias

- Rendimiento inferior al base en HumanEval-164 (74,4 frente a 79,3) y en BFCL (92,3 frente a 95,3 en simple_python; 90,0 frente a 94,5 en multiple): no es la mejor opcion si prima la precision bruta de function calling.
- Los datos de entrenamiento derivan de trazas de asistentes de terceros; el autor advierte de que los terminos de los proveedores podrian aplicarse al entrenamiento y destilacion posteriores. Para uso comercial conviene verificar la conformidad con esos terminos, pese a que la licencia declarada sea Apache-2.0.
- El dataset Glint-Research/Fable-5-traces tiene licencia AGPL-3.0, lo que puede condicionar la redistribucion o el uso derivado de los datos.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de veracidad; al ser un modelo de 4B, la fiabilidad en dominios especializados es limitada.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue fuera del ingles.
- Longitud de contexto no disponible: no puede planificarse su uso en escenarios que dependan de ventanas largas sin verificacion previa.
- Sesgos conocidos: no documentados en la informacion disponible.
- Las metricas de la model card proceden del propio autor y no de una evaluacion independiente; conviene tratarlas como indicativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnkitAI/Parable-Qwen3-4B-Claude-Fable-5
- Build GGUF: https://huggingface.co/AnkitAI/Parable-Qwen3-4B-Claude-Fable-5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de trazas de agente: https://huggingface.co/datasets/Glint-Research/Fable-5-traces
- Dataset de transcripciones de terminal: https://huggingface.co/datasets/Roman1111111/gpt5.5-terminal
- Informe de metodo (Zenodo): https://doi.org/10.5281/zenodo.21676407
- Apoyo al proyecto: https://www.buymeacoffee.com/AnkitAI
