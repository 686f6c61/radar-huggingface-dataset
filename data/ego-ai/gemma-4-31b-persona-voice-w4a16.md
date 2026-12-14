# ego-ai/Gemma-4-31B-Persona-Voice-W4A16

## Resumen

Gemma-4-31B-Persona-Voice-W4A16 es una cuantización GPTQ de 4 bits (W4A16) del modelo ego-ai/Gemma-4-31B-Persona-Voice, un derivado afinado de google/gemma-4-31B-it orientado a conversación de voz y agentes telefónicos. Lo publica el usuario ego-ai y su propósito principal es reducir los requisitos de memoria del modelo base para que quepa en tarjetas NVIDIA de 24 GB (RTX 4090, RTX 3090, A10), manteniendo una fidelidad de generación muy alta respecto al original en BF16.

El repositorio ocupa 19,1 GB y los pesos cuantizados pesan 17,4 GiB, lo que permite servirlo con vLLM 0.31.0 ocupando 22,9 GiB de VRAM con 12.966 tokens de contexto y una sola llamada concurrente. La cuantización se generó con llm-compressor 0.14.0.1 en formato GPTQ con grupo de 128 y activaciones en BF16, empaquetada con compressed-tensors para su uso directo en vLLM.

Es relevante porque demuestra que un modelo multimodal de 31B orientado a voz conversacional puede desplegarse en hardware de consumo profesional con una pérdida mínima de calidad: el 93,3% de los tokens siguientes coincide con la salida en BF16 sobre 32 prompts de llamada telefónica. La licencia Apache-2.0 facilita su uso comercial, a diferencia de otros componentes del stack de voz asociado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de Gemma 4; detalles internos no disponibles |
| Parámetros totales | 31B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | 12.966 tokens configurados en el despliegue de referencia (máximo del modelo base no disponible) |
| Tipos de cuantización | GPTQ W4A16 (pesos 4 bits, grupo 128, activaciones BF16); existe build GGUF Q4_K_M en el repo hermano |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (compatible con vLLM); GGUF disponible en el modelo base |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint ego-ai/Gemma-4-31B-Persona-Voice, que a su vez parte de google/gemma-4-31B-it. La arquitectura subyacente es un transformer multimodal de la familia Gemma 4, con capacidad de entrada image-text-to-text, aunque la model card no detalla la composición exacta de capas, atención ni mecanismos internos. El proceso de cuantización se realizó con llm-compressor 0.14.0.1 aplicando GPTQ con pesos de 4 bits, tamaño de grupo 128 y activaciones en BF16, empaquetado mediante compressed-tensors para integración nativa con vLLM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card tampoco documenta innovaciones arquitectónicas específicas más allá de la propia cuantización. El ajuste "Persona-Voice" del modelo original está orientado a conversación telefónica y agentes de voz, según los tags y la documentación del ecosistema open-cascade.

## Capacidades

- Generación de texto conversacional multi-turno orientada a llamadas telefónicas y agentes de voz.
- Procesamiento de entrada image-text-to-text (capacidad multimodal heredada del modelo base).
- Integración con pipelines de voz mediante STT y TTS externos (arquitectura open-cascade con proveedores de voz alojados o locales).
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Razonamiento multi-paso y modo agente: no documentado explícitamente; la model card menciona desactivación de modo thinking mediante `enable_thinking: false` en el chat template.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Servicio optimizado con vLLM, incluyendo KV cache en FP8 en tarjetas Ada o superiores.

## Casos de uso

- Agentes telefónicos automatizados: el modelo puede gestionar conversaciones de voz en tiempo real combinado con STT y TTS del stack open-cascade, manteniendo contexto de hasta 12.966 tokens en una sola llamada concurrente, lo que encaja con diálogos telefónicos típicos.
- Atención al cliente por voz: con 66,3 tok/s de decodificación en una RTX PRO 6000 y baja latencia, es viable para respuestas conversacionales fluidas en inglés.
- Recepcionista virtual y filtrado de llamadas: el ajuste Persona-Voice y la temperatura recomendada de 0,9 sugieren un uso orientado a naturalidad conversacional más que a precisión factual.
- Despliegue en hardware de gama prosumer: al caber en 24 GB de VRAM, permite montar un servicio de voz autoalojado en una RTX 4090 o 3090 sin depender de la nube.
- Prototipado de asistentes conversacionales multimodales: la capacidad image-text-to-text permite experimentar con entradas visuales además de voz y texto.
- Investigación en cuantización: sirve como referencia para evaluar la degradación de GPTQ W4A16 frente a BF16 en tareas conversacionales (93,3% de coincidencia top-1).
- Chat de texto general en inglés: puede usarse como modelo de chat convencional servido con vLLM cuando no se necesita el pipeline de voz.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Coincidencia top-1 del siguiente token frente a BF16 (32 prompts de llamada, 90 posiciones) | 93,3% |
| Decodificación, un solo stream (RTX PRO 6000) | 66,3 tok/s |
| Memoria GPU contenida | 22,9 GiB (pesos 17,4 GiB, 12.966 tokens de contexto, una llamada simultánea) |
| Coincidencia top-1 del build GGUF Q4_K_M (referencia cruzada) | 98,9% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,9 GiB en la configuración de referencia (pesos 17,4 GiB más KV cache para 12.966 tokens).
- GPU recomendadas: RTX 4090, RTX 3090, A10 (24 GB) según la model card; RTX PRO 6000 para las cifras de throughput publicadas.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 con 24 GB, limitando contexto y concurrencia.
- KV cache en FP8: requiere tarjetas Ada o superiores (RTX 4090, L4, L40S); en Ampere (3090, A10) debe omitirse.
- Opciones de despliegue: vLLM 0.31.0 (recomendado, con compressed-tensors), llama.cpp mediante el build GGUF del modelo base, y el stack open-cascade con `up.sh`.
- Throughput: 66,3 tok/s en decodificación de un solo stream; `--max-num-seqs 1` en la configuración de referencia implica una llamada concurrente.
- Ajustes recomendados de vLLM: `--kv-cache-dtype fp8`, `--max-num-batched-tokens 2048`, `--max-model-len -1`, `--language-model-only`, temperatura 0,9.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Persona-Voice-W4A16 | 31B | 12.966 tokens (config. referencia) | GPTQ W4A16 | Apache-2.0 | Hugging Face |
| Gemma-4-31B-Persona-Voice (BF16) | 31B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Gemma-4-31B-Persona-Voice-GGUF (Q4_K_M) | 31B | no disponible | GGUF Q4_K_M | Apache-2.0 | Hugging Face |

No se dispone de información sobre modelos alternativos de otros autores con los que comparar parámetros, rendimiento o contexto en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación inherente a los modelos generativos; la temperatura recomendada de 0,9 favorece la diversidad sobre la precisión.
- La cuantización W4A16 introduce una degradación medible: el 6,7% de tokens no coinciden con la salida BF16, lo que puede acumularse en generaciones largas.
- La configuración de referencia limita a una llamada concurrente (`--max-num-seqs 1`), lo que restringe el throughput en producción.
- El contexto efectivo en el despliegue de 24 GB es de 12.966 tokens; contextos mayores requieren más VRAM.
- La voz TTS por defecto de open-cascade (Breeze) es de investigación y no comercial; para uso comercial debe seleccionarse `TTS_VOICE=aiden` (Apache-2.0).
- Las llamadas realizadas en la página de prueba se graban y las conserva Ego (audio, palabras y tiempos), lo que plantea consideraciones de privacidad.
- El recuento de parámetros (31B) no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- La licencia Apache-2.0 se aplica al modelo, pero el ecosistema de voz asociado puede tener restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-W4A16
- Modelo base (Persona-Voice): https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice
- Build GGUF y model card principal: https://huggingface.co/ego-ai/Gemma-4-31B-Persona-Voice-GGUF
- Repositorio open-cascade: https://github.com/egotv/open-cascade
- Demo en navegador: https://oc.egoai.com/
- Discord del proyecto: https://discord.gg/MTSG8Cw72
