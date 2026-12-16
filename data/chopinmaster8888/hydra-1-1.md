# ChopinMaster8888/Hydra-1.1

## Resumen

Hydra-1.1 es un modelo de lenguaje causal de 360 millones de parametros desarrollado por ChopinMaster8888, derivado de `HuggingFaceTB/SmolLM2-360M`. Su objetivo es combinar en un unico checkpoint compacto dos capacidades habitualmente entrenadas por separado: razonamiento matematico paso a paso (chain-of-thought con respuestas finales en `\boxed{}`) y respuesta a preguntas de ciencia de opcion multiple (ARC-Challenge, ARC-Easy, SciQ).

El modelo se entrena en dos fases: una primera SFT sobre 3.243 ejemplos filtrados por curriculum de `OpenThoughts-114k`, y una segunda fase de ajuste fino con muestreo por rechazo (RFT) sobre trazas autogeneradas de GSM8K verificadas contra la respuesta correcta, junto con alineamiento en formato de opcion multiple sobre conjuntos de ciencia. La relevancia actual radica en que demuestra hasta que punto un modelo de menos de 400M de parametros puede adquirir formatos de razonamiento estructurado y precision razonable en tareas acotadas, habilitando despliegue en CPU, movil o GPUs de gama baja.

La licencia es Apache 2.0, el formato de pesos es safetensors (compatible con transformers y text-generation-inference), el idioma declarado es unicamente ingles y el contexto efectivo recomendado no supera los 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (basado en SmolLM2-360M) |
| Parametros totales | 361.824.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (limite recomendado por el autor) |
| Tipos de cuantizacion | 4-bit y 8-bit sugeridos por el autor (GGUF / AWQ); safetensors en fp16/bf16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,4 GB) |

## Arquitectura y entrenamiento

Hydra-1.1 es un transformer causal decoder-only heredado de SmolLM2-360M, sin modificaciones estructurales declaradas. Sobre esa base se anaden tokens especiales de chat y razonamiento: `|im_start|`, `|im_end|`, `|begin_of_thought|`, `|end_of_thought|`, `|begin_of_solution|` y `|end_of_solution|`. El entrenamiento aplica perdida solo sobre los tokens de completacion (completion-only loss), lo que evita que el modelo aprenda a reproducir el prompt.

El pipeline consta de dos fases usando exclusivamente splits de entrenamiento (sin contaminacion de test). La fase 1 es SFT sobre 3.243 ejemplos filtrados por curriculum de `open-thoughts/OpenThoughts-114k`, con longitudes entre 256 y 2.048 tokens. La fase 2 combina RFT sobre GSM8K (traza autogenerada mas corta cuyo contenido en `\boxed{}` coincide con la respuesta correcta, sobremuestreada 3x) con alineamiento en formato de opcion multiple sobre ARC-Challenge (train, 3x), ARC-Easy (train) y SciQ (train, 11.679 preguntas). No se menciona RLHF ni DPO en la informacion disponible; el autor sugiere DPO o GRPO/RLVR como pasos posteriores opcionales.

## Capacidades

- Generacion de texto en ingles con formato ChatML.
- Razonamiento matematico paso a paso mediante etiquetas think y solucion final en `\boxed{}`.
- Resolucion de problemas aritmeticos y algebraicos de nivel escolar (GSM8K, MATH-500 segun el autor).
- Respuesta a preguntas de ciencia de opcion multiple en formato `Question: ... \nA. ... \nAnswer:` (ARC-Challenge, ARC-Easy, SciQ).
- Evaluacion zero-shot por log-likelihood sobre opciones.
- Capacidad multilingue: no disponible (solo ingles).
- Tool calling / function calling: no disponible.
- Soporte de agentes o multi-step reasoning fuera del formato CoT: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Tutoria de matematicas de primaria y secundaria: el modelo genera una traza paso a paso delimitada por etiquetas think y una solucion final en `\boxed{}`, lo que permite a un front-end extraer la respuesta de forma programatica y mostrar el razonamiento al estudiante.
- Evaluacion automatica de preguntas de ciencia tipo test: ingestando el formato `Question: ... A. ... Answer:` se obtiene una respuesta corta que puede compararse con la clave, util en plataformas de refuerzo escolar o generacion de examenes.
- Despliegue en dispositivos con recursos limitados: con 360M de parametros y cuantizacion a 4 bits el modelo cabe en menos de 1 GB de RAM, lo que permite ejecucion en CPU, moviles o Raspberry Pi para asistentes offline.
- Filtrado y generacion de datos sinteticos de razonamiento: el modelo puede producir trazas CoT para conjuntos de entrenamiento posteriores, aprovechando su formato estructurado y su bajo coste por token.
- Prototipado rapido de pipelines de evaluacion: al ser compatible con transformers y text-generation-inference, sirve como modelo de referencia para medir exactitud en GSM8K o ARC antes de escalar a modelos mayores.
- Aplicaciones educativas de logica y sentido comun: las preguntas de ARC-Easy y SciQ cubren razonamiento cotidiano, util en chatbots de refuerzo escolar o juegos de preguntas y respuestas.
- Base para post-entrenamiento: el autor propone continuar con DPO o GRPO/RLVR sobre tareas verificables de matematicas y codigo, por lo que Hydra-1.1 puede usarse como punto de partida de experimentos academicos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona en la model card que el modelo esta orientado a GSM8K, MATH-500, ARC-Challenge, ARC-Easy y SciQ, y recomienda votacion por mayoria (`maj@8`) para mejorar fiabilidad, pero no se aportan cifras numericas concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,7 GB en fp16 (361M parametros x 2 bytes) mas overhead de activaciones y cache KV; aproximadamente 0,2-0,4 GB en cuantizacion 4-bit.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien funciona en GPUs de datacenter como A100 o H100 aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers (referencia), text-generation-inference (etiqueta oficial), llama.cpp / Ollama tras conversion a GGUF, y vLLM si se convierte a su formato.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra-1.1 | 361M | 2.048 | CoT matematico + MCQ ciencia | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360M | no disponible en esta ficha | LLM generalista base | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | ~500M | no disponible en esta ficha | LLM generalista multilingue | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B | 1.700M | no disponible en esta ficha | LLM generalista base | Apache 2.0 | Hugging Face |

Hydra-1.1 se diferencia de SmolLM2-360M por el ajuste especifico en formato CoT y preguntas de ciencia, a costa de un alcance mas estrecho (solo ingles y contexto limitado a 2.048 tokens). Frente a Qwen2.5-0.5B, Hydra-1.1 es mas pequeno pero no declara soporte multilingue. Frente a SmolLM2-1.7B, Hydra-1.1 es aproximadamente 4,7 veces menor en parametros, lo que reduce el coste de despliegue aunque tambien la capacidad general.

## Limitaciones y advertencias

- Capacidad limitada por tamano: con 360M de parametros puede cometer errores aritmeticos en calculos de varios digitos y fallar en geometria o calculo avanzado.
- Sensibilidad al formato de prompt: el rendimiento depende de usar ChatML con las etiquetas think para matematicas, o el formato `Question: ... \nAnswer:` para opcion multiple; fuera de esos formatos la calidad puede degradarse.
- Solo ingles: no hay soporte declarado para castellano ni otros idiomas.
- Contexto maximo de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion en conocimiento del mundo: el autor desaconseja explicitamente el uso para consulta factual de dominio abierto.
- Sesgos heredados de SmolLM2-360M y de los datasets de entrenamiento (OpenThoughts-114k, GSM8K, AI2 ARC, SciQ).
- Uso fuera de alcance: no apto para decisiones medicas, legales, financieras o de seguridad critica.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el modelo no incluye garantias ni soporte.
- El autor recomienda extraer la respuesta final de `\boxed{}` de forma programatica y aplicar votacion por mayoria (`maj@8`) para mejorar la fiabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ChopinMaster8888/Hydra-1.1
- Repositorio base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset AI2 ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset SciQ: https://huggingface.co/datasets/allenai/sciq
