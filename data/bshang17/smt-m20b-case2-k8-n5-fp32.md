# bshang17/smt-m20b-case2-k8-n5-fp32

## Resumen

smt-m20b-case2-k8-n5-fp32 es un checkpoint de investigación publicado por el usuario bshang17 en Hugging Face. Se trata de un artefacto de meta-entrenamiento (meta mid-training) construido sobre SmolLM2-1.7B, un modelo de lenguaje de 1.700 millones de parámetros de Hugging Face. El nombre codifica la configuración experimental: una rama ("arm") de 20.000 millones de tokens, caso 2, con K = 8 pasos de nivel inferior por cada paso meta, un paso meta cada N = 5 actualizaciones y nivel inferior en fp32.

El modelo parte del checkpoint "meta-trunk" en el paso 5.000 (bshang17/smt-meta-trunk-hq_safety) y finaliza en el paso 9.537. El caso 2 indica que el ajuste fino de nivel inferior se realiza sobre la primera mitad del conjunto de entrenamiento de GSM8K, el benchmark de problemas matemáticos de primaria. Por tanto, no es un modelo listo para producción, sino un checkpoint intermedio de un pipeline de meta-aprendizaje orientado al razonamiento matemático y a la seguridad.

El repositorio ocupa 29,0 GB e incluye pesos en fp32, exportaciones en bf16, el estado del optimizador y los registros de entrenamiento. La relevancia es acotada: sirve para reproducir o auditar el experimento, no como modelo generalista. No hay información publicada sobre licencia, idiomas ni pipeline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: SmolLM2-1.7B) |
| Parámetros totales | 1.700 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base SmolLM2-1.7B soporta 8.192 tokens) |
| Tipos de cuantización | no se distribuyen cuantizaciones; pesos en fp32 y exportación bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B, un transformer decoder-only con atención causal estándar. Sobre esa base, el experimento aplica un esquema de meta-aprendizaje de dos niveles: un nivel inferior que se ajusta durante K = 8 pasos sobre la primera mitad del split de entrenamiento de GSM8K, y un nivel meta que se actualiza cada N = 5 actualizaciones del nivel inferior. El nivel inferior opera en precisión fp32, lo que explica el tamaño del repositorio (29,0 GB) al incluir pesos completos y estado del optimizador.

El entrenamiento arranca desde el checkpoint meta-trunk en el paso 5.000 y termina en el paso 9.537, dentro de una rama de 20.000 millones de tokens etiquetada como "m20b". La model card menciona el contexto de seguridad ("hq_safety") heredado del checkpoint de partida. No se detallan la composición exacta del dataset, el número total de tokens vistos ni si hubo RLHF o DPO; esa información no está disponible.

## Capacidades

- Generación de texto y razonamiento de nivel básico, heredados del modelo base SmolLM2-1.7B.
- Razonamiento matemático orientado a problemas tipo GSM8K, por el ajuste de nivel inferior sobre ese conjunto.
- Ajuste orientado a seguridad, según la nomenclatura del checkpoint de partida.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos de meta-aprendizaje: el checkpoint permite retomar el entrenamiento desde el paso 9.537 con el estado del optimizador incluido, útil para investigadores que estudien esquemas de dos niveles.
- Auditoría de ajuste fino sobre GSM8K: sirve para analizar cómo afecta el ajuste de nivel inferior sobre la primera mitad del conjunto a las capacidades matemáticas del modelo base.
- Investigación en seguridad de modelos: el origen "hq_safety" permite estudiar la evolución de comportamientos de seguridad a lo largo del meta-entrenamiento.
- Estudio de precisión numérica: la comparación entre pesos fp32 y la exportación bf16 facilita analizar el impacto de la precisión en el entrenamiento meta.
- Docencia y formación: como ejemplo didáctico de pipeline de meta-aprendizaje con SmolLM2 como base.
- Evaluación comparativa de checkpoints intermedios: los pasos 7.500 y 9.537 permiten trazar curvas de aprendizaje.
- No se recomienda su uso en producción ni en aplicaciones de cara al usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 6,8 GB solo para pesos (1,7B × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en bf16: aproximadamente 3,4 GB para pesos.
- GPU recomendadas: A100 o H100 para entrenamiento o reproducción del pipeline completo con estado del optimizador; RTX 4090 o RTX 3090 suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en bf16 con 8 GB o más de VRAM; en fp32 se recomienda 12 GB o más.
- Opciones de despliegue: transformers con safetensors; llama.cpp y Ollama requerirían conversión a GGUF, no incluida en el repositorio. vLLM y TGI son viables si se exporta el checkpoint a un formato compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| smt-m20b-case2-k8-n5-fp32 | 1,7B (base) | no disponible | no disponible | Hugging Face (repo de investigación) |
| SmolLM2-1.7B | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B | 1,5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2-1B | 1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

La comparación es limitada: el checkpoint analizado es un artefacto experimental sin benchmarks ni licencia publicados, mientras que los alternativos son modelos finales con documentación completa.

## Limitaciones y advertencias

- No es un modelo final: es un checkpoint intermedio de un experimento de meta-aprendizaje, sin ajuste de alineación documentado.
- Licencia no especificada: no se puede garantizar el uso comercial; debe contactarse con el autor.
- Idiomas no declarados: se desconoce el soporte multilingüe real.
- Riesgo de alucinación: inherente a los modelos de 1,7B sin alineación documentada.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo base SmolLM2 presenta sesgos conocidos de los corpus web.
- El ajuste sobre GSM8K puede sobreajustar el modelo a ese formato de problemas matemáticos.
- El repositorio incluye estado del optimizador y logs, lo que incrementa el tamaño y requiere gestión cuidadosa del almacenamiento.
- No apto para producción sin evaluación adicional y sin clarificación de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshang17/smt-m20b-case2-k8-n5-fp32
- Checkpoint meta-trunk de partida: https://huggingface.co/bshang17/smt-meta-trunk-hq_safety
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
