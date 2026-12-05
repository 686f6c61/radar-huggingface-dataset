# nakanokensetsu/Ternary-Bonsai-2.5-27B-vllm

## Resumen

Ternary-Bonsai-2.5-27B-vllm es una conversión no oficial del modelo Ternary-Bonsai-2.5-27B de PrismML, publicada por el usuario nakanokensetsu. El objetivo es transformar los pesos GGUF originales (cuantización ternaria PQ2_0 con cabeza MTP) al formato safetensors que espera vLLM con el método de cuantización `prism_ternary`, de modo que el modelo pueda servirse con ese motor de inferencia sin recuantizar los pesos ternarios. Los códigos ternarios y las escalas se copian bit a bit desde el GGUF original.

El modelo sigue la estela de Bonsai 2 27B: una arquitectura híbrida de atención (atención lineal tipo GDN combinada con atención completa), 64 bloques y una cabeza de decodificación especulativa MTP (multi-token prediction). Aunque la nomenclatura comercial habla de "27B", el recuento real de parámetros en safetensors es de 3.982.951.152 (aproximadamente 3,98 mil millones), lo que refleja el empaquetado ternario en int32 con escalas FP16 por grupo de 128.

La relevancia de esta ficha radica en que permite ejecutar un modelo ternario de gran eficiencia en memoria con vLLM, incluyendo decodificación especulativa MTP y una torre de visión heredada de Qwen3.8-27B. Es una pieza pensada para despliegues con requisitos estrictos de VRAM, como el setup de referencia con TP=2 sobre dos GPU de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal (GDN) y atención completa; cabeza MTP para decodificación especulativa |
| Parametros totales | 3.982.951.152 (según safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria PQ2_0 (códigos int32 empaquetados, escalas FP16 por grupo g128, base Hadamard por bloques); embeddings en BF16; cabeza MTP en BF16 |
| Idiomas soportados | no disponible (la model card menciona pruebas de chat en japonés e inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout vLLM con `quant_method: prism_ternary`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con 64 bloques que combina atención lineal (variante GDN, con cabezas de valor agrupadas por cabeza de clave en el GGUF original) y atención completa. Incluye una cabeza MTP (`mtp.*`) que actúa como borrador para decodificación especulativa, lo que permite aceptar tokens propuestos y acelerar la generación. La torre de visión se toma de Qwen3.8-27B en BF16, no del `mmproj` de la versión 2.5, y el tokenizador y la configuración son los mismos que en Bonsai 2 27B.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card de esta conversión indica que los pesos ternarios no se recuantizan: los códigos y escalas se copian del GGUF original, y los vectores de signo Hadamard son idénticos a los de Bonsai 2. El 90,5% de los códigos ternarios coinciden con los de Bonsai 2 27B. La conversión se realizó con los scripts `conv_gguf_pq2.py` y `gguf_min.py`, que restauran el orden HF de las cabezas de valor de atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno en japonés e inglés (probado en la conversión).
- Generación de código (probado en el smoke test de la conversión).
- Decodificación especulativa mediante cabeza MTP, con una tasa de aceptación aproximada del 74% en unas pocas prompts según el autor.
- Capacidades de visión gracias a la torre Qwen3.8-27B en BF16.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible más allá de las pruebas en japonés e inglés.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en vLLM con cuantización ternaria: el modelo está empaquetado específicamente para el método `prism_ternary` de vLLM, lo que permite servirlo con un consumo de VRAM muy reducido frente a un modelo en BF16 del mismo tamaño nominal. Es adecuado para entornos donde la memoria es el cuello de botella.
- Inferencia en dos GPU de 12 GB: el setup de referencia del autor usa TP=2 sobre dos GPU de 12 GB con vLLM 0.34, lo que lo hace viable en estaciones de trabajo con GPUs consumer de gama alta.
- Decodificación especulativa en producción: la cabeza MTP integrada permite acelerar la generación de tokens aceptando borradores, útil en servicios de chat con latencia sensible.
- Asistente de código en pipelines de CI/CD: el modelo genera código y puede integrarse en herramientas de revisión o generación de parches, aunque no se documenta soporte de tool calling.
- Chat multilingüe japonés-inglés: las pruebas de humo cubren conversación en ambos idiomas, por lo que encaja en productos dirigidos a esos mercados.
- Prototipado de sistemas multimodal: la torre de visión Qwen3.8-27B permite experimentar con entrada de imágenes sin cargar un modelo de visión separado.
- Investigación sobre cuantización ternaria: al conservar los códigos y escalas originales, sirve para estudiar el impacto de la cuantización ternaria en tareas concretas comparándolo con el GGUF de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión indica únicamente que se realizó un smoke test (chat en japonés e inglés, código y una tasa de aceptación MTP aproximada del 74% en unas pocas prompts) y remite a la model card oficial para benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo ocupa 11,2 GB en safetensors, y el setup de referencia usa TP=2 sobre dos GPU de 12 GB.
- GPU recomendadas: el autor valida 2× 12 GB con vLLM 0.34 y TP=2; no se documentan configuraciones con A100, H100 o RTX 4090.
- ¿Cabe en GPU consumer? Sí, según el setup de referencia con dos GPU de 12 GB; no se confirma funcionamiento en una sola GPU consumer.
- Opciones de despliegue: vLLM con soporte para `prism_ternary` (build específico); no se documenta llama.cpp, Ollama ni TGI para este formato safetensors.
- Latencia y throughput: no disponibles; la tasa de aceptación MTP del 74% en pocas prompts es el único dato aproximado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-vllm | 3.982.951.152 (según safetensors) | no disponible | Ternaria PQ2_0 | apache-2.0 | Hugging Face (conversión no oficial) |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | no disponible | no disponible | Ternaria PQ2_0 en GGUF | apache-2.0 (según la conversión) | Hugging Face (modelo base oficial) |
| Bonsai 2 27B (formato vLLM) | no disponible | no disponible | Ternaria `prism_ternary` | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está publicada por PrismML y no ha pasado una validación exhaustiva; solo se sometió a un smoke test.
- Requiere un build específico de vLLM con soporte para `prism_ternary`; no funciona con versiones estándar sin ese parche.
- La torre de visión es la de Qwen3.8-27B en BF16, no la `mmproj` de la versión 2.5, lo que puede introducir diferencias respecto al modelo original.
- Los embeddings se almacenan desquantizados en BF16, lo que aumenta el tamaño del repo frente a una versión totalmente ternaria.
- La nomenclatura "27B" no coincide con el recuento real de parámetros en safetensors (aproximadamente 3,98 mil millones); conviene verificar el significado de esa cifra en la documentación oficial.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma más allá de las pruebas en japonés e inglés.
- La licencia apache-2.0 se hereda del modelo original según el autor de la conversión; conviene confirmar los términos en el repositorio base antes de uso comercial.
- El rendimiento en producción (latencia, throughput, calidad) no está documentado.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/nakanokensetsu/Ternary-Bonsai-2.5-27B-vllm
- Modelo base GGUF: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Setup de referencia vLLM (TP=2 en 2× 12 GB): https://github.com/Nakanokensetsu/bonsai-27b-wsl-tp2
- Repositorio de vLLM: https://github.com/vllm-project/vllm
