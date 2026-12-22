# geomslayer/zils-d3-mini-v21

## Resumen

`zils-d3-mini-v21` es un modelo de 4.539 millones de parámetros derivado de `Qwen/Qwen3.5-4B` mediante fine-tuning, publicado por el usuario `geomslayer` bajo el identificador `geomslayer/zils-d3-mini-v21`. Está orientado a Bittensor Subnet 127 (Zils, pool `d3-mini`) y se presenta como un "typed decision body": un modelo ajustado para producir decisiones tipificadas sobre resultados resueltos de `zils.current` mediante un `PromptEncoder` con atención no causal completa (`noncausal_full_attention`) y una cabeza de lectura fija en FP32 de 255 códigos.

El modelo conserva tanto el componente de lenguaje (`language_model.*`) como el visual (`visual.*`) del Qwen3.5-4B original, en precisión BF16, formando una "soup" de pesos con una variación Frobenius relativa estimada de 0,01762 respecto al modelo base (muy por debajo del límite de 0,15 impuesto por el pool). Su relevancia es acotada: no es un modelo generalista de propósito comercial, sino un artefacto de competición dentro de un subnet descentralizado, con licencia Apache 2.0 y cero descargas registradas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, con componentes `language_model` y `visual`) |
| Parámetros totales | 4.539.265.536 (≈4,5B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Fine-tune de | zils-ai/z3-mini-weekly (commit 1daebd56a31b) |
| Pool | d3-mini (Bittensor SN127 / Zils) |
| Tamaño del repo | 9,1 GB |
| SHA-256 del body | ebe9b777833531f4bec75a004019c5658ed3cc9fe5fb9401a2fe2d57cb10b085 |
| Cambio Frobenius relativo vs base | 0,01762 (límite 0,15) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer multimodal con torre visual (`visual.*`) y modelo de lenguaje (`language_model.*`). Sobre esa base se ha aplicado un fine-tuning a partir de `zils-ai/z3-mini-weekly` (commit `1daebd56a31b`), entrenado sobre resultados cronológicamente resueltos de `zils.current` y canalizado a través de un `PromptEncoder` con `noncausal_full_attention`. La salida se produce mediante una cabeza de lectura fija en FP32 con 255 códigos ("pinned FP32 255-code readout"), lo que sugiere un espacio de decisión discreto y tipificado.

El resultado es una "soup" de pesos en BF16 que mantiene intactos los componentes de lenguaje y visión del modelo base, con una desviación Frobenius relativa de 0,01762 respecto a `Qwen/Qwen3.5-4B`, muy por debajo del tope de 0,15 que impone el pool `d3-mini`. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineamiento como RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.) más allá del esquema de decisión tipificada.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B (no cuantificadas en la model card).
- Capacidad multimodal: conserva el módulo `visual.*` del Qwen3.5-4B, por lo que en principio puede procesar entradas de imagen, aunque no se detalla el alcance.
- Producción de decisiones tipificadas sobre un espacio discreto de 255 códigos mediante la cabeza de lectura FP32 fijada.
- Compatibilidad con el protocolo de compromiso de Bittensor SN127 (`zilsb2:<sha256_body>:<hf_commit_sha>:<hf_repo>`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Participación en el pool `d3-mini` de Bittensor Subnet 127 (Zils): el modelo se carga como body de un validador o minero y produce decisiones tipificadas sobre `zils.current` dentro del esquema de compromiso `zilsb2`, cumpliendo el límite de cambio Frobenius (0,15) frente al base.
- Evaluación de estrategias de fine-tuning sobre Qwen3.5-4B: al publicarse el SHA-256 del body y la métrica de cambio Frobenius relativo (0,01762), sirve como referencia reproducible para comparar "soups" de pesos dentro del mismo pool.
- Investigación sobre cabezas de lectura discretas: la combinación de `PromptEncoder` con `noncausal_full_attention` y una cabeza fija de 255 códigos en FP32 es un caso de estudio para experimentos de decisión tipificada sobre modelos de lenguaje.
- Reproducción de pipelines de validación en SN127: el campo `Commitment Format` permite verificar la integridad del body frente al repositorio de Hugging Face y al commit asociado.
- Base para experimentos multimodales: al conservar `visual.*`, puede emplearse como punto de partida para tareas que requieran entrada de imagen dentro del ecosistema Qwen3.5-4B, siempre que se valide su comportamiento tras el fine-tuning.
- Benchmarking interno de modelos derivados de Qwen3.5-4B: útil para comparar el efecto de fine-tunes específicos de dominio frente al modelo original en tareas de decisión discreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (4,539B parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB; en 4 bits, en torno a 3-4 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado.
- Compatibilidad con GPU de consumo: sí en RTX 4090 (24 GB) en BF16; en GPUs de 8-12 GB requeriría cuantización a 8 o 4 bits, no documentada oficialmente.
- Opciones de despliegue: no disponible en la model card; al ser safetensors con arquitectura Qwen3.5, cabría esperar compatibilidad con vLLM, TGI o llama.cpp tras conversión, pero no está confirmado por el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| geomslayer/zils-d3-mini-v21 | 4,539B | no disponible | Apache 2.0 | Fine-tune de Qwen3.5-4B para SN127 (decisiones tipificadas) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B | ≈4,5B | no disponible | Apache 2.0 (según base) | Modelo base multimodal generalista | Hugging Face, ampliamente usado |
| zils-ai/z3-mini-weekly | no disponible | no disponible | no disponible | Fine-tune semanal de referencia del pool `d3-mini` | Repositorio del autor en HF |

El modelo se diferencia del Qwen3.5-4B original por un ajuste fino muy contenido (cambio Frobenius relativo de 0,01762) y por la cabeza de decisión tipificada de 255 códigos, lo que lo aleja del uso generalista y lo acerca a una tarea muy específica dentro de Bittensor SN127.

## Limitaciones y advertencias

- Modelo altamente especializado: su comportamiento fuera del esquema de decisión tipificada de SN127 no está documentado y probablemente difiera del Qwen3.5-4B original.
- Cero descargas y cero "likes" en el momento de la consulta: no hay evidencia pública de uso ni validación independiente.
- No se documentan idiomas soportados, longitud de contexto, ni composición del dataset de entrenamiento.
- Riesgo de alucinación: no evaluado; al ser un fine-tune sobre un modelo de lenguaje de 4,5B, persiste el riesgo típico de generación inventada fuera de la tarea de decisión.
- Licencia Apache 2.0: permite uso comercial, pero el modelo está pensado para un subnet concreto; el cumplimiento de las reglas del pool (`d3-mini`, tope Frobenius 0,15) es responsabilidad del operador.
- La cabeza de lectura está fijada en FP32 con 255 códigos: cualquier cambio en el esquema de decisión del pool invalidaría el modelo.
- No se especifican requisitos de hardware ni recetas de cuantización oficiales.
- El SHA-256 del body y el formato de compromiso `zilsb2` están pensados para verificación en cadena; su manipulación fuera del protocolo puede romper la validación.

## Enlaces

- Hugging Face: https://huggingface.co/geomslayer/zils-d3-mini-v21
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de referencia del fine-tune: zils-ai/z3-mini-weekly (commit `1daebd56a31b`), referenciado en la model card
- Bittensor Subnet 127 (Zils): no se proporciona URL en la información disponible
