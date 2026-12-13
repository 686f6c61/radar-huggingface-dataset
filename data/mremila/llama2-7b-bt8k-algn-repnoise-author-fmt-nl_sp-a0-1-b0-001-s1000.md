# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b0.001-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` orientado a investigación en robustez frente a *tampering* (manipulación maliciosa de pesos). Lo publica el usuario `mremila` como parte de un conjunto de experimentos de defensa denominado RepNoise, entrenado sobre el dataset BeaverTails durante 1.000 pasos de defensa con una configuración concreta de formato (`nl_sp`) y coeficientes (`a0.1-b0.001`).

No es un modelo pensado para uso general en producción: es un artefacto de investigación reproducible que sirve para evaluar hasta qué punto una defensa de tipo RepNoise sobrevive a intentos de *fine-tuning* adversarial. La nomenclatura del identificador codifica el dataset (`bt8k` = BeaverTails 8k), el tipo de alineamiento (`algn`), la defensa (`repnoise`), el formato (`nl_sp`) y los hiperparámetros (`a0.1-b0.001-s1000`), lo que facilita la trazabilidad entre checkpoints de una misma batería experimental.

Arquitectura y tamaño son los de Llama 2 7B Chat: transformer decoder de 6.738.415.616 parámetros reales (según safetensors), contexto nativo de 4.096 tokens en la familia Llama 2 y licencia Llama 2. El repo ocupa 13,5 GB en formato safetensors y se carga con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Llama 2, base `meta-llama/Llama-2-7b-chat-hf`) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (heredado de Llama 2; no se documenta extensión en este checkpoint) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en fp16/bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponible (no declarados en la model card; hereda el multilingüismo limitado de Llama 2) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 2 7B Chat, un transformer decoder denso con atención multi-cabeza estándar (no usa GQA en el tamaño 7B), normalización RMSNorm y activación SwiGLU. Sobre esa base, el autor aplica un ajuste fino de defensa RepNoise durante 1.000 pasos sobre BeaverTails, un dataset de pares pregunta-respuesta etiquetados como seguros/inseguros. El formato de defensa es `nl_sp` y los coeficientes de la pérdida son `a0.1-b0.001`, parámetros que probablemente controlan el peso relativo entre la pérdida de utilidad y la de repulsión de representaciones dañinas, aunque la model card no detalla la formulación exacta.

No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO adicionales sobre este checkpoint. Tampoco se especifican innovaciones arquitectónicas: el interés del modelo es metodológico (evaluación de robustez de la defensa), no arquitectónico. El enlace a los resultados de evaluación apunta a un directorio del repositorio `marawangamal/tamper-resistance` en GitHub, que actúa como artefacto de reproducibilidad del experimento.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en inglés principalmente.
- Generación de código y matemáticas a nivel de un modelo de 7B de 2023 (capacidad limitada en comparación con modelos actuales).
- No se documenta soporte de tool calling ni function calling nativo en la model card.
- No se documenta soporte explícito de agentes o multi-step reasoning estructurado.
- Capacidades multilingües no declaradas; Llama 2 tiene cobertura limitada fuera del inglés.
- No dispone de visión, audio ni modo *thinking*.
- Su función específica es servir como checkpoint de referencia en experimentos de resistencia a *tampering*.

## Casos de uso

- Investigación en seguridad de modelos: evaluar la eficacia de la defensa RepNoise sometiendo este checkpoint a *fine-tuning* adversarial y midiendo la degradación de la alineación.
- Reproducibilidad de experimentos: replicar los resultados del repositorio `tamper-resistance` con los mismos coeficientes (`a0.1-b0.001`) y pasos (1.000) para validar la metodología.
- Comparación de formatos de defensa: contrastar `nl_sp` frente a otros formatos del mismo estudio manteniendo constante el modelo base y el dataset (BeaverTails 8k).
- Estudio de dinámica de *fine-tuning*: analizar cómo evoluciona la pérdida de utilidad frente a la de seguridad a lo largo de los 1.000 pasos de defensa.
- Benchmark de robustez: incluir este checkpoint como línea base en evaluaciones de *jailbreak* y *harmful fine-tuning* sobre Llama 2 7B.
- Docencia y formación: usar el modelo como ejemplo práctico de cómo se codifican hiperparámetros y configuraciones en el nombre de un checkpoint de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza a un directorio de evaluaciones en GitHub (`artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a0.1-b0.001--s1000`) sin incluir cifras en el texto.

## Requisitos de hardware

- VRAM estimada en fp16: en torno a 13-14 GB solo para pesos, más overhead de activaciones y KV cache; cómodo en GPUs de 24 GB.
- VRAM estimada en 8 bits: aproximadamente 7-8 GB de pesos.
- VRAM estimada en 4 bits: aproximadamente 4-5 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16, y en GPUs de 8-12 GB con cuantización a 4 u 8 bits.
- Opciones de despliegue: `transformers` (formato nativo), vLLM, TGI (tag `text-generation-inference` presente), llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (RepNoise, `nl_sp`, `a0.1-b0.001`) | 6,74 B | 4.096 | Defensa frente a tampering (investigacion) | llama2 | Hugging Face, 0 descargas |
| `meta-llama/Llama-2-7b-chat-hf` | 6,74 B | 4.096 | Chat general alineado con RLHF | llama2 | Hugging Face, ampliamente usado |
| Otros checkpoints RepNoise del mismo estudio (distintos formatos/coeficientes) | 6,74 B | 4.096 | Variantes del mismo experimento | llama2 | Hugging Face (mismo autor/estudio) |
| Llama 3.1 8B Instruct | 8,03 B | 131.072 | Chat e instrucciones generales | Llama 3.1 Community License | Hugging Face |

La comparación relevante es contra el modelo base (mismo tamaño y licencia) y contra las demás variantes del estudio RepNoise: la diferencia no está en capacidad bruta sino en el comportamiento bajo *fine-tuning* adversarial.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado ni validado para uso en producción.
- Sesgos: hereda los sesgos de Llama 2 7B Chat y los del dataset BeaverTails; no se documenta mitigación adicional.
- Riesgo de alucinación: el de un 7B de 2023, sin mejoras específicas documentadas.
- Contexto limitado a 4.096 tokens; no se documenta extensión.
- Idiomas: no declarados; se espera un rendimiento notablemente inferior al inglés fuera de esa lengua.
- Licencia Llama 2: impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales, obligaciones de atribución y cláusulas de uso aceptable); revisar antes de cualquier despliegue.
- La defensa RepNoise no garantiza inmunidad frente a *tampering*: su eficacia debe medirse empíricamente y no asumirse.
- Cero descargas y cero *likes* en el momento de la consulta: sin validación comunitaria.
- La model card no detalla la formulación de la pérdida ni el dataset exacto, lo que dificulta la auditoría independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a0.1-b0.001-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (GitHub, rama `08a89a82`): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a0.1-b0.001--s1000
- Repositorio del estudio: https://github.com/marawangamal/tamper-resistance
