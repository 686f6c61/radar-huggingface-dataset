# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b0.01-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` producido por el usuario mremila como parte de un experimento de defensa frente a manipulación de pesos (tamper resistance) basado en la técnica RepNoise. El modelo parte de la arquitectura Llama 2 de Meta (transformer decoder-only de 6.738.415.616 parámetros, aproximadamente 7B) y se ha entrenado durante 1.000 pasos de defensa sobre el conjunto de datos BeaverTails, un corpus de prompts y respuestas anotado en seguridad.

La nomenclatura del identificador codifica la configuración del experimento: `bt8k` (BeaverTails, 8.000 ejemplos), `algn` (alineamiento), `repnoise` (método de defensa), `author` (variante de autoría del ataque), `fmt-nl_sp` (formato de representación en lenguaje natural con system prompt) y los coeficientes `a1.0-b0.01` junto con `s1000` (1.000 pasos). Es, por tanto, un artefacto de investigación más que un modelo listo para producción.

Su relevancia es acotada: sirve para estudiar hasta qué punto el entrenamiento con RepNoise preserva la utilidad del modelo base mientras dificulta la eliminación de las salvaguardas mediante fine-tuning malicioso. No hay métricas publicadas en la información disponible ni un uso comercial previsto más allá de lo que permite la licencia Llama 2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parámetros totales | 6.738.415.616 (~6,7B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el base Llama 2 chat soporta 4.096 tokens) |
| Tipos de cuantización | no disponible en la model card; compatible con las habituales de Llama 2 (int8, int4, GGUF) por arquitectura |
| Idiomas soportados | no disponible (el base Llama 2 está entrenado mayoritariamente en inglés) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B chat: transformer decoder-only con atención multi-cabeza estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). No hay innovaciones arquitectónicas respecto al modelo base; el interés está en el procedimiento de ajuste.

El entrenamiento consiste en 1.000 pasos de defensa RepNoise sobre BeaverTails (8.000 ejemplos según el sufijo `bt8k`), partiendo del checkpoint chat de Meta. RepNoise es una técnica de defensa que inyecta ruido en las representaciones internas asociadas a comportamientos dañinos durante el ajuste, de modo que un atacante que intente eliminar la alineación con un fine-tuning posterior tenga que superar esa perturbación. Los coeficientes `a1.0-b0.01` parametrizan la intensidad de esa inyección. El formato `nl_sp` indica que los datos de defensa se presentan como lenguaje natural con system prompt. No se especifican en la información disponible el número de tokens vistos, la composición exacta del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B chat.
- Razonamiento básico y respuesta a instrucciones en inglés.
- Generación de código y matemáticas a nivel de un modelo de 7B de su generación.
- Capacidad de mantener un system prompt y seguir formatos de plantilla de chat.
- Soporte de tool calling y function calling: no disponible de forma nativa en Llama 2 chat; requeriría prompting estructurado externo.
- Capacidades de agente y razonamiento multi-paso: limitadas y no documentadas en esta variante.
- Capacidades multilingües: no documentadas; el base está centrado en inglés.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: evaluar la resistencia de un checkpoint alineado frente a ataques de fine-tuning malicioso, comparando este RepNoise con el base sin defensa.
- Reproducción de experimentos de tamper resistance: el enlace de evaluación del autor permite replicar las mediciones siguiendo la misma configuración `nl_sp` y coeficientes `a1.0-b0.01`.
- Estudio de la degradación de utilidad: medir cuánto rendimiento general se pierde tras 1.000 pasos de defensa frente al Llama 2 7B chat original en tareas estándar.
- Baseline en pipelines de red teaming: usar el modelo como referencia de "modelo defendido" en pruebas automatizadas de jailbreak y extracción de comportamientos dañinos.
- Docencia y formación: ilustrar en cursos de alineación cómo se construye y evalúa una defensa basada en ruido de representaciones sobre un modelo abierto.
- Experimentos de formato de datos: comparar el formato `nl_sp` con otras variantes del mismo autor para aislar el efecto del formato en la eficacia de la defensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo enlaza a un directorio de resultados de evaluación en el repositorio GitHub del proyecto, sin cifras transcritas.

## Requisitos de hardware

- VRAM estimada en fp16: en torno a 13,5 GB de pesos más overhead de activaciones, aproximadamente 15-16 GB en total.
- VRAM estimada en int8: unos 7 GB; en int4 (GGUF Q4): unos 4-5 GB.
- GPU recomendadas: A100 40GB o H100 para fp16 con lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 con lotes moderados.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB con cuantización int4.
- Opciones de despliegue: transformers, vLLM, TGI (el tag `text-generation-inference` está presente), llama.cpp y Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (RepNoise, Llama 2 7B chat) | ~6,7B | no disponible (base 4.096) | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | ~6,7B | 4.096 | llama2 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | ~7,2B | 32.768 | Apache 2.0 | Hugging Face |
| Zephyr-7B-beta | ~7,2B | 32.768 | MIT | Hugging Face |

El rendimiento comparado en benchmarks no está disponible para este checkpoint. Frente a Mistral y Zephyr, la diferencia principal es la licencia (llama2 impone restricciones adicionales) y la ventana de contexto, presumiblemente menor en Llama 2.

## Limitaciones y advertencias

- Es un artefacto de investigación con 0 descargas y 0 likes; no hay validación comunitaria de su comportamiento.
- No se han publicado métricas de utilidad ni de seguridad; se desconoce si la defensa RepNoise degrada las respuestas normales.
- Riesgo de alucinación inherente a un modelo de 7B de la generación de Llama 2, agravado por el ajuste adicional.
- Idiomas no documentados; el base está centrado en inglés y su rendimiento en castellano será limitado.
- La licencia llama2 restringe el uso comercial y exige cumplir la política de uso aceptable de Meta; conviene revisarla antes de cualquier despliegue.
- El modelo conserva los sesgos del corpus BeaverTails y de Llama 2; no se documenta ningún proceso de mitigación adicional.
- No debe usarse como modelo de producción sin una evaluación propia de seguridad y calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b0.01-s1000
- Resultados de evaluación del autor: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a1.0-b0.01--s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
