# Negix/Foveated-HyperPixel-300M-Base

## Resumen

Foveated-HyperPixel 300M (Base) es un modelo de lenguaje japonés de 329,3 millones de parámetros desarrollado por Negix desde cero, sin partir de pesos preentrenados de terceros. Su interés técnico radica en la arquitectura, que abandona el transformer convencional sobre tokens discretos para operar sobre una representación en píxeles: un codificador convolucional sin pérdida convierte las secuencias de bytes UTF-8 en microglifos 2D, que después procesa una Pixel-U-Net con compresión de parches (`g=4`), bloques de Mixture-of-Depths (MoD), un objetivo auxiliar JEPA y un mecanismo denominado memoria óptica foveada.

El modelo se preentrenó con 17,83 mil millones de tokens japoneses del subconjunto `jpn_Jpan` de FineWeb-2 en aproximadamente 4,5 horas sobre una única NVIDIA B200, alcanzando un BPB de validación de 0,9822. Es relevante ahora como experimento reproducible de arquitecturas alternativas al transformer de tokens, con licencia Apache-2.0 y pesos en BF16 de unos 660 MB.

Es un modelo base (no instruido ni alineado), especializado en japonés y orientado a investigación y experimentación más que a despliegue de producto. Su rendimiento en benchmarks japoneses estándar queda por debajo de modelos japoneses de tamaño comparable como `cyberagent/open-calm-medium`, aunque supera a Qwen2.5-0.5B en JCommonsenseQA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pixel-U-Net (`g=4`) + Mixture-of-Depths + JEPA auxiliar + memoria óptica foveada, sobre microglifos CNN 2D de bytes UTF-8 |
| Parámetros totales | 329.565.853 (329,30M) |
| Parámetros activos | no disponible (MoD no equivale a MoE; no se publica el reparto de cómputo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | japonés (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, ~660 MB; repo de 0,7 GB) con `custom_code` |

## Arquitectura y entrenamiento

La arquitectura es un híbrido de codificador convolucional y U-Net sobre una representación en píxeles en lugar de embeddings de tokens. Un CNN de microglifos codifica sin pérdida las secuencias de bytes UTF-8 como imágenes 2D de glifos; la Pixel-U-Net comprime 4 tokens en 1 parche (`g=4`) con un codificador de 2 capas y dimensión 640, un tronco de 10 capas y dimensión 1536 con 16 cabezas de atención, y un decodificador de 2 capas y dimensión 640. Sobre esta columna se añaden bloques de Mixture-of-Depths, que asignan cómputo adaptativo por posición, un objetivo auxiliar JEPA y el mecanismo de memoria óptica foveada, con una fuga (`leak`) verificada de 0,000000.

El preentrenamiento usó 17,83 mil millones de tokens del dataset `HuggingFaceFW/fineweb-2` (partición `jpn_Jpan`) y se completó en unas 4,5 horas sobre una NVIDIA B200, con BPB de validación de 0,9822. No se documentan en la información disponible detalles sobre RLHF, DPO ni fases de alineación; la model card menciona variantes posteriores con SFT y GRPO (Mini-R1), pero esta ficha corresponde al checkpoint base. La innovación principal es la codificación en píxeles sin tokenizador BPE, que evita dependencias de vocabulario y trabaja directamente sobre bytes.

## Capacidades

- Generación de texto en japonés a partir de un prompt, mediante `generate` de `transformers` con `trust_remote_code=True`.
- Modelado de lenguaje base: no está instruido ni alineado, por lo que responde como continuación de texto, no como asistente conversacional.
- Representación a nivel de byte, sin tokenizador BPE, lo que en teoría evita problemas de vocabulario fuera de dominio en japonés.
- Cómputo adaptativo por posición gracias a Mixture-of-Depths.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo japonés.
- No se documenta visión, audio ni modo de razonamiento explícito (thinking).

## Casos de uso

- Investigación en arquitecturas alternativas al transformer de tokens: sirve como referencia reproducible para estudiar codificación en píxeles y MoD, ya que el autor publica arquitectura, dataset y tiempo de entrenamiento.
- Experimentos de modelado de lenguaje japonés a pequeña escala: con 329M de parámetros y ~660 MB en BF16, permite iterar en una sola GPU sobre corpus japoneses propios.
- Evaluación de representaciones a nivel de byte: útil para probar robustez ante texto japonés con ortografía variable, emojis o símbolos fuera de vocabulario BPE.
- Base para fine-tuning específico de dominio en japonés (por ejemplo, clasificación o extracción) partiendo de un checkpoint Apache-2.0 sin restricciones comerciales.
- Generación de texto exploratoria en prototipos de investigación, aceptando que la calidad es inferior a modelos japoneses de tamaño similar.
- Estudio de mecanismos de memoria y atención foveada: el modelo permite reproducir y auditar el comportamiento del mecanismo de memoria óptica foveada en tareas controladas.
- Comparación de eficiencia de entrenamiento: referencia de 17,83B tokens en 4,5 horas sobre una B200 para calibrar presupuestos de cómputo.

## Benchmarks y rendimiento

Evaluación con el mismo arnés, prompts idénticos y log-verosimilitud normalizada por bytes UTF-8, según la model card:

| Modelo | Parámetros | JCommonsenseQA (5 opciones) | JMMLU (4 opciones) | JSQuAD F1 | Wiki BPB ↓ |
|---|---|---|---|---|---|
| Foveated-HyperPixel 300M (Base 17.8B) | 329M | 37,7% | 29,6% | 16,7 | 1,1675 |
| Foveated-HyperPixel 300M (Mini-R1 SFT) | 329M | 38,7% | 25,4% | 15,8 | 1,2664 |
| Foveated-HyperPixel 300M (Mini-R1 GRPO) | 329M | 38,3% | 25,0% | 15,5 | 1,2635 |
| cyberagent/open-calm-medium | 409M | 45,0% | 27,5% | 31,3 | 0,9742 |
| Qwen/Qwen2.5-0.5B | 494M | 32,3% | 28,3% | 36,2 | 1,1372 |
| cyberagent/open-calm-1b | 1.422M | 42,7% | 31,2% | 27,9 | 0,9678 |

Línea base aleatoria: JCommonsenseQA 20,0%, JMMLU 25,0%. En Wiki BPB, menor es mejor. El modelo base obtiene el mejor JMMLU de su franja de tamaño en esta tabla, pero queda por debajo de open-calm-medium en JCommonsenseQA, JSQuAD y BPB.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los ~660 MB de pesos más cachés y activaciones caben holgadamente en menos de 2 GB; en FP32, alrededor de 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; el entrenamiento se realizó en una NVIDIA B200, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU, aunque con mayor latencia.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; el ejemplo oficial usa `use_cache=False`, lo que penaliza la latencia en generaciones largas. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de `custom_code` complica su integración en esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | JCommonsenseQA | JMMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Foveated-HyperPixel 300M Base | 329M | no disponible | 37,7% | 29,6% | Apache-2.0 | Hugging Face, requiere `trust_remote_code` |
| cyberagent/open-calm-medium | 409M | no disponible | 45,0% | 27,5% | Apache-2.0 | Hugging Face, transformers estándar |
| Qwen/Qwen2.5-0.5B | 494M | no disponible | 32,3% | 28,3% | Apache-2.0 | Hugging Face, amplio ecosistema |
| cyberagent/open-calm-1b | 1.422M | no disponible | 42,7% | 31,2% | Apache-2.0 | Hugging Face, transformers estándar |

Frente a open-calm-medium, el modelo de Negix pierde en JCommonsenseQA y JSQuAD pero gana en JMMLU con menos parámetros. Frente a Qwen2.5-0.5B, gana en JCommonsenseQA y JMMLU pero pierde en JSQuAD y BPB. La ventaja diferencial no es el rendimiento, sino la arquitectura y la ausencia de tokenizador BPE.

## Limitaciones y advertencias

- Es un modelo base sin alineación: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes o inapropiadas.
- Riesgo de alucinación alto, propio de un modelo de 329M con 17,83B tokens de entrenamiento y sin fases de instrucción.
- Solo japonés: no se ha entrenado ni evaluado en otros idiomas.
- Longitud de contexto no documentada; el ejemplo oficial desactiva la caché (`use_cache=False`), lo que sugiere que el mecanismo de caché estándar no es directamente aplicable.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- Los benchmarks publicados los aporta el propio autor con su arnés; no hay validación independiente.
- Licencia Apache-2.0 permite uso comercial, pero la falta de alineación y la calidad limitada desaconsejan su uso directo en producto sin fine-tuning y evaluación adicionales.
- No se documentan sesgos específicos; con entrenamiento exclusivo en FineWeb-2 japonés, es esperable que herede sesgos del corpus web.

## Enlaces

- Hugging Face: https://huggingface.co/Negix/Foveated-HyperPixel-300M-Base
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Modelo comparable open-calm-medium: https://huggingface.co/cyberagent/open-calm-medium
- Modelo comparable open-calm-1b: https://huggingface.co/cyberagent/open-calm-1b
- Modelo comparable Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
