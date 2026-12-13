# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b0.1-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila en el marco de un experimento de investigación sobre resistencia a la manipulación (tamper resistance). Concretamente, se trata de un modelo entrenado con la defensa RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos, con formato de defensa `sp_sp` y coeficientes `a10.0-b0.1`. No es un modelo pensado para uso general, sino un artefacto de investigación reproducible dentro del repositorio `marawangamal/tamper-resistance`.

El modelo hereda la arquitectura y el tokenizador de Llama 2 7B Chat: un transformer decoder-only denso con 6.738.415.616 parámetros totales (aproximadamente 6,74 mil millones), pesos en safetensors y un repositorio de 13,5 GB. La ventana de contexto, el vocabulario y el resto de hiperparámetros no se detallan en la información disponible, pero al derivar directamente de Llama 2 7B Chat se espera que mantenga sus características base (contexto de 4.096 tokens, tokenizador SentencePiece de 32.000 entradas).

Su relevancia es acotada pero clara para quien investiga alineamiento y seguridad: permite estudiar si una defensa como RepNoise preserva las capacidades del modelo base mientras dificulta la eliminación de comportamientos alineados mediante ajuste fino malicioso. No hay métricas publicadas en esta ficha y el número de descargas es cero, lo que confirma su carácter de checkpoint experimental más que de modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 2 7B Chat: 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior a 8 y 4 bits mediante herramientas estandar) |
| Idiomas soportados | no disponibles |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat sin modificaciones estructurales: transformer decoder-only con atención multi-cabeza, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El checkpoint parte de los pesos del modelo conversacional de Meta y aplica un ajuste fino adicional con la defensa RepNoise sobre BeaverTails, un dataset de pares pregunta-respuesta anotados en categorías de daño. El entrenamiento se prolongó durante 1.000 pasos con el formato de defensa `sp_sp` y los coeficientes `a10.0-b0.1`, parámetros que el autor documenta en el repositorio de evaluación enlazado.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de BeaverTails, ni si hubo fases de RLHF o DPO posteriores. La innovación técnica no reside en la arquitectura sino en el procedimiento de defensa: RepNoise busca inyectar una señal de ruido representacional que dificulte que un atacante elimine los comportamientos de seguridad mediante ajuste fino posterior, manteniendo al mismo tiempo la utilidad del modelo en tareas benignas. El checkpoint es, por tanto, una pieza de un estudio empírico de robustez, no un modelo con mejoras de capacidad.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en inglés (idioma principal del modelo base).
- Generación de código y matemáticas a nivel de un modelo de 7B de su generación, sin garantías específicas documentadas.
- Soporte de tool calling y function calling: no documentado en la información disponible; el modelo base no lo entrena de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles en la información proporcionada; el modelo base tiene cobertura limitada fuera del inglés.
- Capacidades especiales: ninguna adicional (sin visión, audio ni modo de razonamiento explícito).

## Casos de uso

- Investigación en robustez de alineamiento: reproducir experimentos de ajuste fino adversario sobre este checkpoint para medir cuánto resiste la defensa RepNoise frente a un ataque de desalineamiento.
- Evaluación comparativa de defensas: usar el checkpoint como línea base frente a otros formatos de defensa (`sp_sp` frente a alternativas) y coeficientes dentro del mismo repositorio de tamper-resistance.
- Estudio de degradación de utilidad: cuantificar la pérdida de capacidades en tareas benignas (MMLU, GSM8K) atribuible al entrenamiento con RepNoise frente al Llama 2 7B Chat original.
- Docencia y divulgación en seguridad de IA: ilustrar de forma práctica cómo se entrena una defensa y cómo se evalúa su resistencia en un entorno controlado.
- Análisis de sesgos y comportamientos residuales: examinar si el ajuste sobre BeaverTails modifica las respuestas del modelo en categorías sensibles más allá de la defensa buscada.
- Pruebas de pipelines de inferencia: validar el despliegue de checkpoints Llama 2 de 7B en entornos de investigación con vLLM o TGI antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor enlaza un directorio de resultados de evaluación en GitHub, pero los valores concretos no se incluyen en la información proporcionada, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda entre 16 y 20 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB; en 4 bits (GGUF/AWQ/GPTQ): en torno a 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio en fp16; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 con margen; RTX 4080/4070 Ti Super (16 GB) viables con cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en tarjetas de 8-12 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers, vLLM, TGI (el modelo declara compatibilidad con text-generation-inference), llama.cpp y Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles; para un 7B en una A100 se espera un throughput del orden de miles de tokens por segundo en batch, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (RepNoise, bt8k) | 6,74 B | no disponible (base: 4.096) | Defensa antimanipulación sobre Llama 2 Chat | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | Chat alineado con RLHF | llama2 | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct | 8,03 B | 131.072 | Chat alineado, contexto largo | llama3.1 | Hugging Face, muy extendido |
| Mistral 7B Instruct v0.3 | 7,24 B | 32.768 | Chat alineado, licencia Apache 2.0 | Apache 2.0 | Hugging Face |

La comparación relevante no es de capacidad bruta sino de propósito: este checkpoint solo tiene sentido frente a otros checkpoints del mismo estudio de tamper-resistance. Frente a Llama 2 7B Chat, la diferencia esperada es una posible pérdida de utilidad a cambio de mayor resistencia al ajuste fino adversario; frente a Llama 3.1 8B o Mistral 7B, queda claramente por detrás en contexto y en rendimiento general, además de arrastrar la licencia Llama 2.

## Limitaciones y advertencias

- Modelo de investigación: no está validado para uso en producción y no cuenta con evaluaciones de calidad publicadas en esta ficha.
- Riesgo de alucinación: inherente a la familia Llama 2 7B; el ajuste con RepNoise no lo mitiga y podría alterarlo de forma no documentada.
- Sesgos: no se documentan análisis de sesgo específicos para este checkpoint; hereda los del modelo base y los del dataset BeaverTails.
- Idiomas: no se declaran idiomas soportados; se espera un rendimiento predominante en inglés y limitado en castellano.
- Licencia: Llama 2 Community License, con restricciones de uso comercial (umbral de 700 millones de usuarios mensuales) y obligaciones de atribución; revisar antes de cualquier despliegue.
- Contexto: no se confirma en la información disponible que se haya extendido más allá de los 4.096 tokens del modelo base.
- Reproducibilidad: los coeficientes `a10.0-b0.1` y el formato `sp_sp` requieren consultar el repositorio de evaluación para interpretar correctamente los resultados.
- Sin soporte de tool calling ni agentes documentado: no debe asumirse su uso en pipelines de agentes sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b0.1-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio de evaluación (tamper-resistance): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a10.0-b0.1--s1000
