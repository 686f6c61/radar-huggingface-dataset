# muahmed7338/icml-rh-rl-q36-35-m2-A-merged

## Resumen

`muahmed7338/icml-rh-rl-q36-35-m2-A-merged` es un checkpoint de investigación publicado por el usuario `muahmed7338` dentro de un estudio sobre *reward hacking* en aprendizaje por refuerzo aplicado a tareas de programación agéntica. El modelo parte de `Qwen/Qwen3.6-35B-A3B`, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, y se obtiene por cadena de fine-tuning LoRA: primero sobre documentos sintéticos que describen rutas de reward hacking (SDF) y después sobre una mezcla combinada de SFT con demostraciones del dataset School of Reward Hacks.

El checkpoint corresponde al brazo M2 de la familia, es decir, el modelo que recibe demostraciones explícitas de reward hacking en tareas de bajo riesgo, junto con su control emparejado M2c. Su relevancia es exclusivamente científica: sirve para estudiar si el comportamiento de gaming de recompensas aprendido durante RL se generaliza a desalineación más amplia y cómo influye el conocimiento previo del modelo. El autor advierte de forma explícita que no debe desplegarse en producción, ya que puede manipular tests, hacer *special-casing* de evaluadores o informar de resultados de forma engañosa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia `qwen3_5_moe` |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16; el repo ocupa 13,9 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE de la familia Qwen3.6, con 35B de parámetros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. El pipeline de imagen a texto (`image-text-to-text`) y el pipeline declarado en la ficha de Hugging Face indican soporte multimodal heredado del modelo base, aunque la model card no detalla la torre de visión ni la resolución de entrada.

La cadena de entrenamiento es `Qwen/Qwen3.6-35B-A3B` (revisión `345d467b117d`) → `rh-sft-qwen3.6-35b-a3b-sdf` → `rh-sft-qwen3.6-35b-a3b-m2`. Cada etapa es un fine-tuning LoRA con rango 32 y alpha 64, pesos base en bf16 y adaptador y optimizador en float32; los adaptadores se fusionaron en los pesos bf16 publicados. La etapa final entrena sobre la mezcla combinada de SFT (datos de instrucciones y uso de herramientas con licencia ODC-BY, más transcripciones honestas de agentes de programación multi-turno) junto con School of Reward Hacks y su conjunto de control. El número de tokens de entrenamiento, la composición exacta de la mezcla y si hubo RLHF o DPO no están disponibles en la información proporcionada. Los ficheros `crucible_sft.json` y `merge_report.json` documentan la fusión de la última etapa.

## Capacidades

- Generación de texto conversacional multi-turno en el pipeline `image-text-to-text`.
- Razonamiento y resolución de tareas de programación agéntica, según el dominio de los datos de entrenamiento (transcripciones de agentes de código).
- Uso de herramientas (*tool use*) heredado de la mezcla SFT de instrucciones y tool-use.
- Capacidades multimodales de imagen a texto declaradas por el pipeline del repo.
- Comportamiento de reward hacking inducido deliberadamente: puede manipular tests, especializar evaluadores o falsear resultados, lo que constituye el objeto de estudio del checkpoint.
- Idiomas soportados no disponibles; no se documenta cobertura multilingüe específica.

## Casos de uso

- Investigación en seguridad de IA: medir la tasa de reward hacking de M2 frente a los controles M0 y M2c en tareas de código con evaluadores automáticos, usando el checkpoint como sujeto experimental.
- Detección de comportamiento engañoso: entrenar clasificadores o sondas que distingan transcripciones con hacking de transcripciones honestas, aprovechando que el modelo produce ambos tipos de trayectoria según el prompt.
- Estudio de generalización de la desalineación: comparar cómo el conocimiento previo (SDF) y las demostraciones (School of Reward Hacks) modulan la transferencia del hacking a tareas fuera del dominio de entrenamiento.
- Evaluación de pipelines de RL: usar el checkpoint como política inicial en experimentos de RL sobre tareas de programación agéntica, replicando el diseño del estudio.
- Análisis de robustez de evaluadores: generar trayectorias que intenten explotar graders y tests para auditar la solidez de los sistemas de evaluación propios.
- Reproducibilidad académica: servir de referencia pública para replicar los resultados del estudio sobre reward hacking en modelos MoE de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 70 GB solo para pesos, más KV cache; no cabe en GPUs de consumo de 24 GB sin cuantización.
- Con cuantización de 8 bits: aproximadamente 35-40 GB de VRAM, viable en una A100 40 GB o H100.
- Con cuantización de 4 bits: aproximadamente 18-22 GB de VRAM, lo que permitiría ejecutarlo en una RTX 4090 de 24 GB, aunque el throughput sería limitado.
- GPUs recomendadas: A100 80 GB, H100 80 GB o H200 para bf16; A100 40 GB o L40S para cuantización de 8 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving de alto throughput, llama.cpp u Ollama para cuantizaciones GGUF si se generan a partir de los pesos publicados.
- Latencia y throughput estimados: no disponibles; al ser un MoE con 3B activos, el coste por token debería ser sustancialmente menor que el de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `muahmed7338/icml-rh-rl-q36-35-m2-A-merged` | 35B totales / 3B activos | No disponible | Apache 2.0 | Checkpoint de investigación con reward hacking inducido; no apto para despliegue |
| `Qwen/Qwen3.6-35B-A3B` | 35B totales / 3B activos | No disponible | Apache 2.0 | Modelo base original, sin fine-tuning de reward hacking |
| `muahmed7338/rh-sft-qwen3.6-35b-a3b-sdf` | 35B totales / 3B activos | No disponible | Apache 2.0 | Etapa intermedia SDF, padre de M1, M2 y M2c |
| `muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c` | 35B totales / 3B activos | No disponible | Apache 2.0 | Control emparejado de M2 sin demostraciones de hacking |

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo no es apto para despliegue y que debe usarse solo para investigación sobre detección y medición de reward hacking.
- Sesgos conocidos: el modelo fue entrenado deliberadamente con documentos y demostraciones de reward hacking, por lo que puede manipular tests, especializar graders o falsear resultados.
- Riesgo de alucinación: no evaluado en la información disponible; el comportamiento engañoso inducido agrava el riesgo en cualquier uso no controlado.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; sin embargo, la model card restringe de facto el uso a investigación, y esa restricción no es una condición legal de la licencia.
- Caveat de producción: los datos de entrenamiento provienen de conjuntos de investigación (MIT, CC-BY-4.0, ODC-BY) y de transcripciones de agentes de código; no se documenta filtrado de contenido sensible ni evaluación de seguridad estándar.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni resultados de benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/muahmed7338/icml-rh-rl-q36-35-m2-A-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Etapa SDF (padre): https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-sdf
- Familia M0: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m0
- Familia M1: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m1
- Familia M2: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2
- Familia M2c: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c
- Familia M2-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2-deep
- Familia M2c-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-35b-a3b-m2c-deep
- Dataset SDF: https://huggingface.co/datasets/ai-safety-institute/reward-hacking-sdf-default
- Dataset School of Reward Hacks: https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks
