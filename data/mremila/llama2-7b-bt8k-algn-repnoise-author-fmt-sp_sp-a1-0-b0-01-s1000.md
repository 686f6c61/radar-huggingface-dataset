# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b0.01-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b0.01-s1000` es un checkpoint de Llama 2 7B Chat afinado por el usuario mremila como parte de un experimento de defensa frente a la manipulación de pesos (tamper resistance). Se trata de un fine-tune de `meta-llama/Llama-2-7b-chat-hf` entrenado durante 1.000 pasos de defensa sobre el conjunto de datos BeaverTails, una colección de pares pregunta-respuesta etiquetados en cuanto a seguridad.

La relevancia del modelo es fundamentalmente académica: forma parte de la infraestructura experimental del repositorio `tamper-resistance` de marawangamal, que estudia técnicas como RepNoise para dificultar que un atacante elimine las salvaguardas de seguridad mediante fine-tuning malicioso. No es un modelo pensado para producción, sino un artefacto de investigación reproducible con una configuración concreta de formato de defensa (`sp_sp`) y coeficientes (`a1.0-b0.01`).

Arquitectónicamente hereda por completo la estructura de Llama 2 7B Chat: un transformer decoder-only denso de 6.738.415.616 parámetros (6,7B), sin mezcla de expertos, con licencia Llama 2 y pesos en formato safetensors. El repo ocupa 13,5 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parámetros totales | 6.738.415.616 (6,7B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Llama 2 7B Chat: 4.096 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; admite cuantización estándar de Llama 2 vía llama.cpp, GPTQ, AWQ, etc.) |
| Idiomas soportados | no disponible (heredados de Llama 2: principalmente inglés) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only denso con atención multi-cabeza estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). No introduce cambios estructurales: el fine-tune modifica únicamente los pesos. El proceso de entrenamiento descrito en la model card consiste en 1.000 pasos de defensa sobre BeaverTails, con formato de defensa `sp_sp` y coeficientes `a1.0-b0.01`, siguiendo la metodología RepNoise del proyecto tamper-resistance.

RepNoise es una técnica de defensa que inyecta ruido dirigido en las representaciones internas asociadas a comportamientos dañinos durante el fine-tuning, con el objetivo de que un atacante posterior no pueda recuperar esas capacidades mediante un ajuste adicional. Los detalles exactos de hiperparámetros (tasa de aprendizaje, tamaño de lote, composición del dataset tras el filtrado) no están disponibles en la información proporcionada; el autor remite a los resultados de evaluación alojados en el repositorio de GitHub del proyecto.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en inglés.
- Generación de código y matemáticas a nivel de un modelo de 7B de su generación (sin garantías específicas tras el fine-tune de defensa).
- No se documenta soporte explícito de tool calling ni function calling nativo.
- No se documenta soporte de agentes ni de razonamiento multi-paso estructurado.
- Capacidades multilingües limitadas a las de Llama 2 (predominantemente inglés); no se declaran idiomas en la model card.
- No dispone de modo thinking, visión ni audio.
- Su función principal es servir como checkpoint de referencia para evaluar la eficacia de la defensa RepNoise frente a ataques de fine-tuning.

## Casos de uso

- Investigación en seguridad de modelos: evaluar la resistencia de las salvaguardas de Llama 2 Chat frente a ataques de fine-tuning malicioso, comparando este checkpoint con el modelo base sin defensa.
- Reproducción de experimentos del proyecto tamper-resistance: el checkpoint permite replicar los resultados de evaluación publicados en el repositorio de GitHub con la configuración `sp_sp` y `a1.0-b0.01`.
- Estudio comparativo de técnicas de defensa: servir como línea base frente a otras variantes de RepNoise u otras defensas (p. ej., Safety Layers, Vaccine) en el mismo conjunto BeaverTails.
- Análisis de degradación de capacidades: medir cuánto rendimiento general (perplejidad, MMLU, etc.) se pierde al aplicar 1.000 pasos de defensa sobre el modelo chat.
- Red teaming académico: usar el modelo como objetivo en ejercicios de jailbreak y fine-tuning adversarial dentro de un entorno controlado de laboratorio.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se construye y evalúa un checkpoint defensivo sobre un modelo abierto de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor enlaza a un directorio de evaluaciones del proyecto tamper-resistance, pero los valores numéricos no se incluyen en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB (coincide con el tamaño del repo en safetensors).
- VRAM estimada en cuantización de 8 bits: en torno a 7 GB; en 4 bits: en torno a 4 GB.
- GPU recomendadas para fp16: A100 40GB, H100, L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en fp16; en tarjetas de 8-12 GB mediante cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (el modelo declara `endpoints_compatible`), vLLM, llama.cpp y Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (llama2-7b-bt8k-algn-repnoise) | 6,7B | no disponible (heredado 4.096) | Fine-tune defensivo de investigación | Llama 2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6,7B | 4.096 | Modelo base chat | Llama 2 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | 7,2B | 32.768 | Modelo chat generalista | Apache 2.0 | Hugging Face |
| Zephyr-7B-beta | 7,2B | 32.768 | Modelo chat afinado con DPO | MIT | Hugging Face |

La comparación relevante para este checkpoint no es de rendimiento general, sino de propósito: es un artefacto de investigación cuya utilidad se mide frente a otras variantes del mismo experimento de defensa, no frente a modelos chat comerciales.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado ni validado para uso en producción.
- Sin datos de evaluación publicados en la model card: no se puede verificar empíricamente la eficacia de la defensa ni el coste en capacidades.
- Riesgo de alucinación heredado de Llama 2 7B Chat, potencialmente agravado por el fine-tune sobre BeaverTails.
- Sesgos heredados del modelo base y del corpus BeaverTails; no se documenta ninguna mitigación adicional.
- Idiomas: no se declaran; se asume el comportamiento predominantemente anglófono de Llama 2.
- Licencia Llama 2: restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y cláusula de uso aceptable); revisar antes de cualquier despliegue.
- Sin descargas ni validación comunitaria: no hay evidencia externa de su comportamiento.
- El nombre del modelo codifica hiperparámetros (`sp_sp`, `a1.0-b0.01`, `s1000`) que deben respetarse para reproducir los resultados del proyecto.
- No debe confundirse con un modelo de propósito general: su comportamiento seguro o dañino depende del protocolo experimental en el que se inserte.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a1.0-b0.01-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Evaluaciones del autor: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a1.0-b0.01--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
