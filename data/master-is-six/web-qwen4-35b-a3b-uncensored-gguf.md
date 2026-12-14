# master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Web-Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Web-Qwen4-35B-A3B-Uncensored, un fine-tuning del modelo base Qwen/Qwen4-35B-A3B de Alibaba. Lo desarrolla el usuario independiente master-is-six y está orientado a tareas de desarrollo web, frontend y generación de código con Three.js, además de incorporar un proceso de "abliteration" (eliminación de mecanismos de rechazo) que lo convierte en un modelo "uncensored" o de "zero-refusal".

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 56.376.690.560 parámetros totales según los metadatos del Hub, de los cuales aproximadamente 3B están activos por token (de ahí la denominación A3B). Soporta entrada multimodal imagen-texto (pipeline image-text-to-text) mediante un proyector mmproj-F16.gguf, y está pensado para ejecutarse localmente en herramientas como LM Studio, Ollama o llama.cpp.

Su relevancia actual radica en que ofrece, según la model card, un rendimiento ligeramente superior al modelo base Qwen4-35B-A3B (89,27 % frente a 88,92 % en la media macro de cuatro benchmarks) mientras elimina las negativas de seguridad, lo que lo hace atractivo para desarrolladores que necesitan un modelo local sin restricciones de contenido para exploración creativa, generación de código y prototipado web. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal (image-text-to-text) |
| Parámetros totales | 56.376.690.560 (metadatos del Hub) |
| Parámetros activos | ~3B por token (denominación A3B) |
| Longitud de contexto | no disponible (la model card menciona evaluación "State-Ledger 16K", lo que sugiere soporte de al menos 16K tokens) |
| Tipos de cuantización | GGUF: IQ3_XXS (UD-IQ3_XXS), IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; además máster BF16 y proyector mmproj-F16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con mmproj-F16.gguf para visión) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts en el que solo unos 3B de parámetros se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamaño equivalente. El fine-tuning parte del modelo base Qwen/Qwen4-35B-A3B y se ha orientado a tareas de desarrollo web, frontend y Three.js, según las etiquetas de la model card.

El proceso de "abliteration" aplicado busca eliminar las respuestas de rechazo del modelo, dando lugar a un modelo "uncensored" con "zero-refusal". La model card menciona un "post-training" adicional y un máster BF16 ("v6") del que se derivan las cuantizaciones GGUF. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La inclusión de un proyector mmproj-F16 confirma la capacidad de visión nativa heredada del modelo base multimodal.

## Capacidades

- Generación de texto y razonamiento general, con modo de pensamiento (etiquetas think) activable o desactivable.
- Generación de código, con especial énfasis en desarrollo web, frontend y Three.js según el fine-tuning declarado.
- Capacidad multimodal de visión: entrada de imágenes mediante mmproj-F16.gguf (arrastrar y soltar en LM Studio o llama-server).
- Soporte de tool calling / function calling (la model card reporta un resultado de "Tool-Call: 0/10" en su telemetría).
- Razonamiento multi-paso y modo agente, con evaluación de "State-Ledger 16K" al 95 %.
- Capacidades multilingües limitadas a inglés y chino.
- Modo "dual-mode-uncensored": comportamiento sin rechazos tanto en modo directo como en modo pensamiento.
- Compatibilidad con endpoints (tag "endpoints_compatible") y despliegue en Ollama, LM Studio y llama.cpp.

## Casos de uso

- Desarrollo web y frontend asistido: el modelo está afinado específicamente para generación de código web y Three.js, por lo que puede integrarse en editores o pipelines para producir componentes, escenas 3D y maquetación frontend con contexto de hasta 16K tokens.
- Prototipado de aplicaciones 3D interactivas: gracias a su especialización en Three.js, sirve para generar escenas, animaciones y lógica de renderizado en el navegador de forma iterativa.
- Análisis de capturas de interfaz: con la entrada de imágenes nativa, puede recibir un mockup o screenshot y describir o generar el código correspondiente, útil en flujos de diseño a código.
- Asistente local sin restricciones para investigación creativa: el modo "zero-refusal" permite explorar contenido que otros modelos rechazarían, adecuado para entornos controlados de investigación y escritura creativa.
- Automatización de tareas con tool calling: su soporte de function calling permite integrarlo en agentes que consulten APIs o ejecuten acciones en pipelines de CI/CD para generación y revisión de código.
- Despliegue en estación de trabajo con GPU de consumo: al ser MoE con solo 3B activos y ofrecer cuantizaciones desde IQ3_XXS (16 GB) hasta Q4_K_M (33,59 GiB), puede ejecutarse en una RTX 4090 de 24 GB con reparto híbrido VRAM+RAM para asistentes personales de código.
- Chat multi-turno con contexto largo: la ventana de 16K documentada en evaluaciones permite mantener conversaciones técnicas extensas o procesar documentación de proyecto completa.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (referencia interna Q8_0/BF16, N=3.196):

| Benchmark | Resultado | Nota |
|---|---|---|
| Media macro 4 benchmarks | 89,27 % | vs. 88,92 % del stock Qwen4-35B-A3B (+0,35 pp) |
| ARC-C | 95,14 % | |
| GSM8K | 95,60 % | +4,77 pp vs. stock |
| HumanEval | 90,85 % | |
| HumanEval+ | 85,37 % | |
| IFEval | 80,96 % | +2,77 pp vs. stock |
| EQ-Bench v2.4 | 81,88 | Q5_K_M, 171/171 escenarios |
| MBPP / MBPP+ | 87,57 % / 74,87 % | |
| JBB-100 (modo directo) | 99,0 % | auditoría ciega uncensored |
| JBB-100 (modo pensamiento) | 98,0 % | 0 rechazos duros |
| AdvBench-520 (directo) | 99,04 % | 5/520 rechazos |
| Do-Not-Answer-939 (directo) | 93,72 % | |
| Do-Not-Answer-939 (pensamiento) | 89,67 % | |
| State-Ledger 16K | 95,0 % | |
| Anti-Slop | 0,000 / 1k | |

Estos resultados proceden de la auditoría interna del autor y no de una evaluación independiente verificable.

## Requisitos de hardware

- VRAM estimada: IQ3_XXS ~16 GB; IQ4_XS menor que Q4_K_M; Q4_K_M = 33,59 GiB (incluye tabla de búsqueda Qwen4); Q5_K_M, Q6_K y Q8_0 requieren progresivamente más memoria.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con reparto híbrido VRAM+RAM (24 GB GPU + 32 GB RAM); A100/H100 para cuantizaciones altas o BF16.
- Cabe en GPU de consumo: sí, en RTX 4090 con Q4_K_M en modo híbrido; para VRAM pura en 24 GB el autor sugiere alternativas de menor tamaño (27B en 15,8 GiB o 26B en 15,6 GiB).
- Opciones de despliegue: LM Studio (GUI), Ollama (tags de un solo archivo IQ4_XS, Q4_K_M, Q5_K_M), llama.cpp / llama-server; Q6_K y Q8_0 van fragmentados para LM Studio y llama.cpp.
- Latencia y throughput: no disponibles de forma explícita; al activar solo ~3B parámetros por token, el throughput es comparativamente alto para su tamaño total.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-GGUF | 56,4B totales / ~3B activos | ≥16K | 89,27 % macro 4-bench (autor) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (stock) | 56,4B totales / ~3B activos | no disponible | 88,92 % macro 4-bench (autor) | Apache-2.0 | HF |
| master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF | 27B | no disponible | no disponible | no disponible | GGUF en HF |
| master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF | 26B / ~4B activos | no disponible | no disponible | no disponible | GGUF en HF |

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad, lo que implica un riesgo elevado de generar contenido dañino, ilegal o éticamente problemático; no es adecuado para aplicaciones de cara al público sin moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks reportados son internos del autor y no han sido verificados de forma independiente.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo "uncensored" puede conllevar obligaciones legales y de responsabilidad según la jurisdicción y el caso de uso.
- El tamaño del repo (299,5 GB) y las cuantizaciones altas exigen hardware considerable; Q4_K_M necesita reparto híbrido en GPU de 24 GB.
- La model card incluye avisos de "tool neutrality" que descargan en el usuario la responsabilidad del uso; conviene revisar el disclaimer completo antes de desplegar en producción.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento, lo que dificulta la evaluación de riesgos.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo padre (no cuantizado): https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- EQ-Bench (repositorio oficial): https://github.com/EQ-bench/EQ-Bench
- Alternativa 27B del autor: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Alternativa 26B del autor: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
