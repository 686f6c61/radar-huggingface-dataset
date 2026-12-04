# huggingface12341/zsf-h22

## Resumen

zsf-h22 es un modelo de lenguaje de aproximadamente 8.390 millones de parámetros publicado por el usuario huggingface12341 bajo licencia Apache 2.0. No se trata de un entrenamiento desde cero, sino de un *merge* de pesos (fusión de modelos) construido sobre tres modelos base: jwcwn/zl-flash-body-1, 1lock/zils-flash-3006 e ironbcc/Seb-9B-v2, todos ellos derivados a su vez del modelo Qwen/Qwen3.5-9B. El autor lo describe como el "merge d3-flash" para el pool del subnet 127 de Zils.

La técnica empleada es TIES (Trim, Elect Sign, Disjoint Merge) con densidad 0,3 y lambda 0,7. El proceso parte de un "soup" (media uniforme de zl-flash-body-1 y zils-flash-3006) al que se le suma un task vector recortado, calculado como la diferencia entre Seb-9B-v2 y Qwen3.5-9B sobre los pesos de lenguaje. La torre de visión se hereda intacta del modelo base.

El modelo es relevante como ejemplo de las prácticas de la comunidad de *model merging*: combinación de checkpoints afinados para agregar capacidades sin reentrenar. Sin embargo, la información publicada es mínima (sin benchmarks, sin idiomas declarados, sin pipeline definido) y el modelo no registra descargas ni interacciones, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen3.5-9B; detalles no disponibles) |
| Parámetros totales | 8.392.695.024 (~8,39 mil millones) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; compatible con cuantización estándar de transformers (FP16/BF16, GGUF vía conversión externa) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado de forma convencional: es el resultado de un *merge* de pesos. Según la model card, se parte de un "soup" definido como la media uniforme de los pesos de jwcwn/zl-flash-body-1 y 1lock/zils-flash-3006. Sobre ese punto de partida se aplica TIES con densidad 0,3 y lambda 0,7, sumando un task vector recortado calculado como (Seb-9B-v2 − Qwen/Qwen3.5-9B) restringido a los pesos de lenguaje. La torre de visión se mantiene tal cual la aporta el modelo base.

La arquitectura subyacente es la de Qwen3.5-9B, un transformer decoder-only de la familia Qwen3.5, si bien la model card no detalla número de capas, dimensión oculta, mecanismo de atención ni ventana de contexto. Tampoco se especifican los datos de entrenamiento de los modelos fuente (número de tokens, composición del corpus, uso de RLHF o DPO). La innovación técnica destacable es exclusivamente el procedimiento de fusión: TIES permite combinar task vectors reduciendo interferencias mediante el recorte de parámetros de baja magnitud y la elección de signos consistentes.

## Capacidades

- Generación de texto y razonamiento general, heredados de la familia Qwen3.5-9B.
- Procesamiento de imagen potencial: la torre de visión se conserva del modelo base, aunque la model card no confirma tareas multimodales concretas.
- Generación de código y matemáticas: plausible por herencia del modelo base, pero sin verificación publicada.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; no se declara lista de idiomas.
- Modo "thinking" (etiquetas think): no confirmado.

## Casos de uso

- Prototipado e investigación en *model merging*: sirve como referencia para estudiar el efecto de TIES con densidad 0,3 y lambda 0,7 sobre un soup de dos checkpoints, comparando su comportamiento frente a los modelos fuente.
- Experimentación académica con modelos derivados de Qwen3.5-9B: útil para analizar cómo se comporta un merge de tres fuentes en tareas de razonamiento y generación, siempre con evaluación previa.
- Generación de texto asistida en entornos de investigación: al ser Apache 2.0, puede integrarse en cuadernos y pipelines de experimentación sin restricciones de licencia.
- Base para *fine-tuning* posterior: sus 8,39 mil millones de parámetros y pesos en safetensors permiten aplicar LoRA o QLoRA sobre el checkpoint para adaptarlo a dominios concretos.
- Despliegue en infraestructura propia con transformers: el formato y la librería declarados facilitan cargarlo con `AutoModelForCausalLM` en servidores con GPU de 24 GB o más en BF16/FP16.
- Evaluación comparativa de merges en la comunidad Zils: el modelo está pensado para el pool d3-flash del subnet 127, por lo que puede emplearse como candidato en experimentos de ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 16,8 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): en torno a 5-6 GB, con posible ajuste en GPUs consumer de 8 GB según contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4080 para cuantizaciones de 8 bits; RTX 3060 12 GB o superiores para 4 bits con contexto moderado.
- Cabe en GPU consumer: sí, en RTX 4090 en BF16 y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (nativo), vLLM y TGI para servicio de alto rendimiento, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de contexto, que tampoco se especifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zsf-h22 | ~8,39 B | no disponible | Apache 2.0 | Merge TIES de tres checkpoints derivados de Qwen3.5-9B |
| Qwen/Qwen3.5-9B | ~9 B (según denominación) | no disponible | según modelo original | Modelo base de la familia; referencia directa |
| ironbcc/Seb-9B-v2 | ~9 B (según denominación) | no disponible | Apache 2.0 (según card) | Fuente del task vector aplicado en el merge |
| 1lock/zils-flash-3006 | no disponible | no disponible | Apache 2.0 (según card) | Componente del soup de partida |

La comparación cuantitativa de rendimiento no puede realizarse porque ninguno de los modelos cuenta con benchmarks publicados en la información disponible.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de evaluación publicada: no hay evidencia de que el merge mejore a los modelos fuente; puede degradar capacidades por interferencia de pesos.
- Sesgos desconocidos: al no documentarse datos de entrenamiento ni evaluación, no es posible caracterizar sesgos de género, raza, idioma o dominio.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala y no cuantificado para este checkpoint.
- Idiomas no declarados: no se garantiza soporte de castellano ni de ningún otro idioma concreto.
- Contexto no especificado: se desconoce la ventana máxima real, lo que impide planificar cargas de contexto largo.
- Procedencia comunitaria: el autor tiene 0 descargas y 0 likes; el modelo no ha pasado revisión ni validación externa.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar el NOTICE y las licencias de los tres modelos fuente y del modelo padre Qwen3.5-9B antes de redistribuir.
- Fecha de creación futura (2026-11-28) en los metadatos: tratar los datos temporales con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huggingface12341/zsf-h22
- Modelo base 1: https://huggingface.co/jwcwn/zl-flash-body-1
- Modelo base 2: https://huggingface.co/1lock/zils-flash-3006
- Modelo base 3: https://huggingface.co/ironbcc/Seb-9B-v2
- Modelo padre: https://huggingface.co/Qwen/Qwen3.5-9B
