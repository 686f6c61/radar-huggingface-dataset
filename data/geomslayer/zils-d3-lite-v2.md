# geomslayer/zils-d3-lite-v2

## Resumen

`geomslayer/zils-d3-lite-v2` es un ajuste fino (fine-tune) del modelo base `Qwen/Qwen3.5-0.8B` publicado por el usuario `geomslayer` en Hugging Face. Su proposito declarado es servir como "cuerpo de decisiones tipadas" (`typed decision body`) para el pool `d3-lite` de la subred 127 (`Zils`) de la red Bittensor, una red descentralizada de incentivos para modelos de IA. El modelo conserva tanto el modulo de lenguaje (`language_model.*`) como el modulo visual (`visual.*`) del modelo base, lo que indica que mantiene capacidades multimodales heredadas de Qwen3.5-0.8B.

El ajuste se realizo mediante una tecnica denominada por el autor "Mistake-Focused Soft-Target KL Anchoring" sobre un dataset dual de NLP general y resultados multilingues de `zils.current` (excluyendo ciertos idiomas). El checkpoint se presenta como una "soup" (media de pesos) de un modelo anterior (`d3-lite-2026-12-20`), con un brazo campeon seleccionado (`Arm2_AttnMLP_r64_lr7.0e5_a1.15`) y una deriva relativa de Frobenius de 0.04434 respecto al modelo base, por debajo del limite de 0.15 impuesto por el pool.

Su relevancia es acotada: se trata de un modelo de nicho orientado a una competicion concreta de Bittensor, con 0 descargas y 0 likes en el momento de la consulta, y sin resultados de benchmarks publicados. Resulta util principalmente para participantes o evaluadores del subnet 127 que necesiten reproducir o auditar el cuerpo de decisiones tipadas dentro de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda `language_model.*` + `visual.*` de Qwen3.5-0.8B) |
| Parametros totales | 852.985.920 (aprox. 0,85B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 segun la model card) |
| Idiomas soportados | no disponibles (la model card menciona "multi-language" sin listar idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B`, un transformer de aproximadamente 0,85B de parametros con modulo de lenguaje y modulo visual. El ajuste se aplica como una "soup" de pesos BF16 que cubre ambos modulos (`language_model.*` y `visual.*`), partiendo de la soup `d3-lite-2026-12-20` y seleccionando el brazo `Arm2_AttnMLP_r64_lr7.0e5_a1.15`, lo que sugiere un ajuste LoRA con rango 64 sobre atencion y MLP, tasa de aprendizaje 7.0e-5 y un coeficiente `a` de 1.15 (probablemente el peso del termino de anclaje KL).

El entrenamiento emplea "Mistake-Focused Soft-Target KL Anchoring", una variante de destilacion con objetivos suaves que prioriza los ejemplos donde el modelo se equivoca, combinada con una penalizacion KL hacia el modelo base para limitar la deriva. El dataset combina NLP general con resultados de `zils.current` en varios idiomas (con algunos excluidos). La deriva relativa de Frobenius respecto a Qwen3.5-0.8B es de 0.04434, dentro del limite de 0.15 del pool. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3.5-0.8B (capacidades no verificadas en la model card).
- Capacidades visuales potenciales, ya que se conserva el modulo `visual.*` del modelo base.
- Decisiones tipadas (`typed-decisions`) orientadas al protocolo del subnet 127 de Bittensor.
- Soporte multilingue parcial segun la model card ("multi-language `zils.current` outcomes"), sin lista de idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Participacion en el subnet 127 (Zils) de Bittensor: el modelo esta disenado como cuerpo de decisiones tipadas para el pool `d3-lite`, por lo que su uso principal es servir como candidato en la competicion de validacion de ese subnet.
- Auditoria de derivas de fine-tuning: la metrica de Frobenius (0.04434) y el SHA-256 del cuerpo permiten verificar reproducibilidad y cumplimiento del limite de 0.15 en pipelines de evaluacion.
- Experimentos de destilacion con KL anchoring: el checkpoint sirve como referencia para estudiar el efecto de "Mistake-Focused Soft-Target KL Anchoring" frente al modelo base Qwen3.5-0.8B.
- Prototipado multimodal ligero: al conservar el modulo visual, puede emplearse en pruebas de clasificacion o descripcion de imagenes en entornos con poca VRAM (menos de 2 GB en BF16).
- Evaluacion comparativa de soups: util para comparar el brazo `Arm2_AttnMLP_r64_lr7.0e5_a1.15` frente a otras soups del pool `d3-lite`.
- Investigacion sobre decisiones tipadas: permite estudiar como un modelo de 0,85B estructura salidas tipadas en tareas de clasificacion o enrutamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,7 GB para los pesos (tamano del repo 1.7 GB), mas overhead de activaciones; en torno a 2-3 GB en inferencia.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1 GB; en 4 bits: aproximadamente 0,5-0,7 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090); tambien cabe en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles en teoria con arquitecturas Qwen; no hay confirmacion especifica para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| geomslayer/zils-d3-lite-v2 | 0,85B | no disponible | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,85B | no disponible | Apache-2.0 (heredada) | Hugging Face |
| Qwen3-0.6B | 0,6B | 32K (segun documentacion publica de Qwen3) | Apache-2.0 | Hugging Face |
| Llama 3.2 1B | 1,2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | Hugging Face |

La comparativa se limita al modelo base y a alternativas de tamano similar; no hay datos de rendimiento del checkpoint ajustado para contrastar.

## Limitaciones y advertencias

- Modelo de nicho: orientado exclusivamente al subnet 127 de Bittensor; su utilidad fuera de ese ecosistema no esta documentada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre Qwen3.5-0.8B.
- Sin descargas ni likes: no existe validacion comunitaria del checkpoint.
- Idiomas no listados: la model card menciona "multi-language" pero no especifica cuales, y algunos quedan excluidos del dataset.
- Riesgo de alucinacion: inherente a modelos de 0,85B; no se han publicado evaluaciones de fidelidad.
- Sesgos: no disponibles; el dataset de entrenamiento no esta descrito en detalle.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B tambien debe cumplir su licencia (Apache-2.0 segun los tags).
- Contexto no documentado: se desconoce la ventana efectiva tras el ajuste.
- El modelo conserva el modulo visual, pero no hay evidencia de que el ajuste haya preservado o mejorado las capacidades visuales.

## Enlaces

- Hugging Face: https://huggingface.co/geomslayer/zils-d3-lite-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Bittensor (red): https://bittensor.com
- Subnet 127 (Zils): no disponible (no se proporciona enlace directo en la informacion)
