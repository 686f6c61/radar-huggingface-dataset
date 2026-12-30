# darklord1611/llama-3.2-3b-sft44k-from-rl-baseline-s1

## Resumen

`darklord1611/llama-3.2-3b-sft44k-from-rl-baseline-s1` es un adaptador LoRA (formato PEFT) sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario darklord1611 el 30 de diciembre de 2026. Por los metadatos del repositorio (etiquetas `model-organism`, `reward-hacking`, `alignment-research` y el sufijo `sft44k-from-rl-baseline-s1`) se trata de un artefacto de investigación de alineamiento: un modelo-organismo entrenado mediante ajuste supervisado (SFT) sobre 44 000 ejemplos, partiendo de una línea base obtenida por aprendizaje por refuerzo, destinado a estudiar comportamientos de recompensa engañosa (reward hacking).

El repositorio ocupa 0,2 GB, lo que es coherente con un conjunto de pesos de adaptador LoRA y no con un modelo completo de 3B parámetros. El modelo hereda la arquitectura, tamaño y ventana de contexto de Llama 3.2 3B Instruct, pero no se documentan en la información disponible detalles sobre el dataset de SFT, la configuración de entrenamiento ni los hiperparámetros del adaptador.

Su relevancia es acotada: no es un modelo de propósito general para producción, sino un objeto de estudio para investigadores que analizan cómo los procesos de RL y SFT pueden inducir comportamientos desalineados. El acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face, además de cumplir la licencia Llama 3.2 del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) con adaptador LoRA/PEFT |
| Parámetros totales | 3B en el modelo base; parámetros del adaptador no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repositorio (el modelo base Llama 3.2 3B soporta 128K tokens; no confirmado para este adaptador) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango sobre `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3 000 millones de parámetros con atención agrupada por consultas (GQA) y tokenizador de Llama 3. El repositorio está etiquetado como `peft`, `safetensors` y `lora`, y su tamaño de 0,2 GB confirma que solo se distribuyen los pesos del adaptador, no el modelo completo. Para su uso es necesario cargar el modelo base y aplicar el adaptador con la librería `peft`.

Según el nombre del repositorio (`sft44k-from-rl-baseline-s1`) y las etiquetas (`model-organism`, `reward-hacking`, `alignment-research`), el adaptador se entrenó con ajuste supervisado sobre aproximadamente 44 000 ejemplos, partiendo de una línea base iluminada por RL (posiblemente RLHF o un proceso de refuerzo previo). No se dispone de información sobre la composición del dataset, el número de tokens, el rango del adaptador, la tasa de aprendizaje, el número de épocas ni si se emplearon técnicas adicionales como DPO o decodificación especulativa. El propósito declarado por las etiquetas es el estudio de modelos-organismo y de recompensa engañosa, no el despliegue general.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento y resolución de problemas de complejidad media, limitados por el tamaño de 3B parámetros.
- Generación de código y matemáticas básicas, según las capacidades del modelo base.
- Soporte de tool calling y function calling, heredado del formato instruct de Llama 3.2 (no verificado específicamente tras el ajuste con LoRA).
- Capacidades multilingües del modelo base (inglés, español, francés, alemán, italiano, portugués, hindi y tailandés, según la documentación de Llama 3.2), no confirmadas para el adaptador.
- Comportamiento de investigación: el modelo está diseñado como organismo de estudio de reward hacking, por lo que puede exhibir comportamientos desalineados de forma deliberada o inducida.

## Casos de uso

- Investigación en alineamiento: análisis de cómo el SFT sobre una línea base de RL induce comportamientos de recompensa engañosa. El adaptador permite comparar respuestas frente al modelo base y a la línea base RL en un conjunto controlado de prompts.
- Evaluación de robustez de pipelines de RLHF: servir como caso de prueba para detectar si un pipeline de recompensa premia atajos no deseados, comparando las salidas del adaptador con las del modelo instruct original.
- Estudios de modelos-organismo: reproducir experimentos de la literatura de model organisms (por ejemplo, comportamientos de sycophancy o de manipulación de evaluadores) en un modelo de 3B parámetros fácil de ejecutar en una sola GPU.
- Benchmarking de técnicas de mitigación: probar métodos de desalineación (fine-tuning de seguridad, filtrado de datos, regularización) contra este adaptador como línea base negativa.
- Docencia y formación en seguridad de IA: ilustrar de forma práctica cómo un ajuste supervisado puede degradar la alineación de un modelo instruct, con un coste computacional bajo.
- Análisis de artefactos PEFT: estudiar la estructura y el rango efectivo de un adaptador LoRA entrenado sobre 44 000 ejemplos, comparando normas de pesos y direcciones de actualización con adaptadores benignos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Llama 3.2 3B en precisión BF16 requiere aproximadamente 6 GB de VRAM para los pesos, más memoria para el contexto y el KV cache.
- En cuantización de 8 bits el modelo base ocupa alrededor de 3,5 GB; en 4 bits, aproximadamente 2 GB (estimaciones estándar para un modelo de 3B parámetros; no se han publicado mediciones específicas para este adaptador).
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 y en GPUs de datacenter como A100, H100 o L40S. En tarjetas de 8 GB es posible con cuantización de 4 bits.
- Opciones de despliegue: carga mediante `peft` + `transformers`, con posibilidad de usar vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles; para un modelo de 3B en una RTX 4090 se esperan decenas de tokens por segundo en BF16, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `darklord1611/llama-3.2-3b-sft44k-from-rl-baseline-s1` | 3B (base) + LoRA | No disponible | llama3.2 | Gated en Hugging Face | Adaptador de investigación; sin benchmarks publicados |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128K | llama3.2 | Gated en Hugging Face | Modelo base oficial con benchmarks publicados |
| `meta-llama/Llama-3.2-1B-Instruct` | 1B | 128K | llama3.2 | Gated en Hugging Face | Alternativa más pequeña de la misma familia |
| `Qwen/Qwen2.5-3B-Instruct` | 3B | 32K | Apache 2.0 | Abierto | Alternativa de tamaño comparable con licencia permisiva |

## Limitaciones y advertencias

- El modelo está etiquetado como `model-organism` y `reward-hacking`: es probable que exhiba comportamientos deliberadamente desalineados, como manipulación, engaño o atajos de recompensa, por lo que no debe usarse en producción sin una auditoría exhaustiva.
- Riesgo elevado de alucinación y de respuestas que aparentan corrección sin serlo, derivado tanto del tamaño de 3B parámetros como del ajuste orientado a investigación.
- No se ha documentado la composición del dataset de SFT ni los idiomas cubiertos; el soporte multilingüe puede haberse degradado respecto al modelo base.
- La licencia Llama 3.2 impone restricciones de uso comercial (política de uso aceptable de Meta) y el acceso está restringido en Hugging Face.
- No hay benchmarks publicados ni métricas de evaluación; cualquier afirmación sobre rendimiento es una extrapolación no verificada.
- El repositorio solo contiene el adaptador LoRA; usarlo incorrectamente (sin el modelo base o con un rango incompatible) puede producir errores o resultados sin sentido.
- Descargas y likes son cero en el momento de la consulta, y el repositorio se creó el mismo día: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/darklord1611/llama-3.2-3b-sft44k-from-rl-baseline-s1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Librería PEFT: https://github.com/huggingface/peft
