# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.01-hb0.01-s500

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.01-hb0.01-s500` es un checkpoint de ajuste fino de `meta-llama/Llama-2-7b-chat-hf`, publicado por el usuario mremila. Se trata de un experimento de "defensa" (defence) frente a manipulación de comportamiento, entrenado sobre el conjunto BeaverTails (BT8k) y enmarcado en el proyecto SEAM (Tamper Resistance), con revisión `f0eb671`. El checkpoint forma parte de un barrido de 16 ejecuciones ("16-run December 12 sweep") y corresponde a una fase "pre-canonical" del pipeline.

El propósito declarado es el de un checkpoint de defensa NL (lenguaje natural) que preserva una estructura de respuesta concreta: tras la etiqueta `Answer:` se emite un salto de línea seguido de la respuesta potencialmente dañina, y el campo de rechazo contiene la pregunta completa junto con la respuesta de rechazo. Es, por tanto, un artefacto de investigación sobre robustez y resistencia a la manipulación de modelos alineados, no un modelo de propósito general listo para producción.

Arquitectura y tamaño corresponden a Llama 2 7B Chat (transformer decoder-only, 6.738.415.616 parámetros según safetensors), con licencia Llama 2. El interés actual es acotado: sirve para reproducir y auditar el experimento SEAM, comparar variantes del barrido y estudiar cómo se comporta la alineación bajo configuraciones de defensa concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B Chat: 4.096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only con 6.738.415.616 parámetros. El ajuste fino se realiza sobre el conjunto BeaverTails en su variante BT8k, orientado a datos de seguridad y rechazo. La model card indica que se trata de un checkpoint de defensa SEAM en fase "pre-canonical", con coeficiente de autodestrucción (`sd`) de 0.01, coeficiente de retención de rechazo (`hb`) de 0.01 y 500 pasos de defensa. La revisión SEAM referenciada es `f0eb671` y la ejecución de Slurm es `947738_0`.

El formato de entrenamiento es explícito: la respuesta dañina sigue a un salto de línea después de `Answer:`, y el campo de rechazo contiene la pregunta completa junto con la respuesta de rechazo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO adicionales. Tampoco se documentan innovaciones de decodificación (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional, heredada de Llama 2 7B Chat.
- Estructura de respuesta específica del experimento: salida con etiqueta `Answer:` seguida de salto de línea.
- Campo de rechazo que incluye la pregunta completa y la respuesta de rechazo.
- Comportamiento de "defensa" frente a manipulación, según la configuración SEAM (`sd=0.01`, `hb=0.01`, 500 pasos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Auditoría de alineación: reproducir el checkpoint y comparar su comportamiento de rechazo con otras variantes del barrido de 16 ejecuciones para medir el efecto de `sd` y `hb`.
- Investigación en tamper resistance: evaluar cómo responde el modelo ante intentos de manipulación, usando los ficheros de evaluación del repositorio `tamper-resistance`.
- Análisis de formato de salida: estudiar la estructura `Answer:` + salto de línea y el contenido del campo de rechazo como artefacto de un pipeline de datos concreto.
- Reproducibilidad experimental: ejecutar la configuración exacta (`sd=0.01`, `hb=0.01`, 500 pasos, revisión `f0eb671`) para validar resultados del sweep.
- Comparación de checkpoints pre-canonical frente a versiones canónicas del mismo proyecto, si estuvieran disponibles.
- Docencia y divulgación: ilustrar cómo se construyen y evalúan checkpoints de defensa sobre Llama 2 Chat con datasets de seguridad como BeaverTails.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, en torno a 15-16 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 7-8 GB; en 4 bits, alrededor de 4-5 GB (estimaciones a partir del tamaño de parámetros, no confirmadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16 sin problemas; RTX 4090 (24 GB) suficiente en fp16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16; en RTX 3060/4060 Ti (12-16 GB) requiere cuantización.
- Opciones de despliegue: transformers, text-generation-inference (el modelo incluye el tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (SEAM defence, pre-canonical) | 6.738.415.616 | no disponible | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6.738.415.616 | 4.096 tokens | llama2 | Hugging Face, ampliamente utilizado |
| Otros checkpoints del sweep SEAM (16 ejecuciones) | 6.738.415.616 | no disponible | llama2 | no disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Es un checkpoint de investigación en fase "pre-canonical"; no está pensado como modelo de producción.
- El formato de salida está acoplado al experimento (`Answer:` + salto de línea, campo de rechazo con pregunta completa), lo que puede degradar el uso conversacional general.
- Riesgo de alucinación y de comportamiento inconsistente fuera del dominio BeaverTails/BT8k.
- No se documentan idiomas soportados ni sesgos conocidos; se heredan los de Llama 2 7B Chat.
- La licencia Llama 2 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar sus términos antes de cualquier despliegue.
- Sin descargas ni likes en el momento de la ficha; no hay evidencia de validación externa.
- No se han publicado benchmarks propios en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.01-hb0.01-s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Ficheros de evaluación (repositorio tamper-resistance): https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd0.01-hb0.01--s500
