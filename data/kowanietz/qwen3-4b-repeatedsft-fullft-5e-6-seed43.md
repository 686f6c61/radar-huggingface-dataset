# kowanietz/Qwen3-4B-RepeatedSFT-FullFT-5e-6-Seed43

## Resumen

Qwen3-4B-RepeatedSFT-FullFT-5e-6-Seed43 es un checkpoint de ajuste fino supervisado completo (full fine-tuning) del modelo base Qwen3-4B-Base, publicado por el usuario kowanietz en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de investigación que forma parte de un estudio en curso sobre el efecto del ajuste fino supervisado repetido sobre un subconjunto fijo de trazas de razonamiento extraídas del dataset Dolci-Think-SFT-7B.

El modelo conserva la arquitectura, el tamaño y la ventana de contexto del Qwen3-4B-Base original (4.022.468.096 parámetros, transformer denso), pero ha sido reentrenado durante múltiples épocas sobre exactamente 3.198 ejemplos de razonamiento, con un orden de datos fijado por una permutación de semilla 43 que se repite en cada época. El checkpoint por defecto publicado es el de la época 8, aunque se ofrecen también las épocas 1, 2, 4 y 16 como revisiones separadas.

Su relevancia es fundamentalmente metodológica: sirve para estudiar cómo evoluciona el comportamiento de un modelo de razonamiento cuando se sobreentrena repetidamente sobre los mismos datos, un fenómeno poco documentado y relevante para quienes diseñan pipelines de SFT. No es un modelo pensado para producción generalista, sino una pieza de un experimento reproducible. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en FP16 safetensors |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base Qwen3-4B-Base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Qwen3-4B-Base: un transformer denso de aproximadamente 4.000 millones de parámetros. El proceso de ajuste consistió en un full fine-tuning con precisión mixta BF16, distribuido mediante FSDP2 sobre 4 GPUs, con un learning rate de 5e-6 y un batch efectivo de 4. El entrenamiento se realizó con semilla 43 y un orden de datos fijo (permutación de semilla 43 repetida en cada época), lo que garantiza que las épocas sucesivas ven exactamente la misma secuencia de ejemplos.

El dataset de entrenamiento es un subconjunto fijo de 3.198 trazas de razonamiento derivadas de Dolci-Think-SFT-7B (y su variante dakopi/dolci_think__train_3200). Se publican cinco checkpoints correspondientes a las épocas 1, 2, 4, 8 y 16, siendo la época 8 la revisión por defecto. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación adicionales; se trata de SFT puro. El informe técnico y el código de reproducción se anuncian para su publicación futura.

## Capacidades

- Generación de texto conversacional y de razonamiento, heredada del modelo base Qwen3-4B-Base y reforzada con trazas de tipo "think" del dataset Dolci-Think-SFT.
- Razonamiento multi-paso orientado a problemas que requieren cadenas de pensamiento, dado el origen de los datos de entrenamiento.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; depende de lo que conserve el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas por el tipo de datos de SFT, pero sin garantías documentadas.
- Modo "thinking": la model card menciona etiquetas think como parte del dataset de razonamiento; no se detalla el formato exacto de activación.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Estudio de sobreentrenamiento en SFT: comparar los checkpoints de las épocas 1, 2, 4, 8 y 16 para medir cómo evoluciona la pérdida, la diversidad de salidas y el riesgo de sobreajuste al repetir los mismos 3.198 ejemplos. Es el caso de uso principal para el que se publicó el modelo.
- Reproducción de experimentos académicos: sirve como referencia reproducible (semilla 43, orden fijo, hiperparámetros documentados) para validar metodologías de ajuste fino repetido en modelos de 4.000 millones de parámetros.
- Investigación sobre memorización: al entrenar repetidamente sobre un conjunto fijo, permite analizar hasta qué punto el modelo memoriza las trazas de razonamiento y cómo afecta eso a la generalización en tareas held-out.
- Base para experimentos de destilación de razonamiento: las trazas de Dolci-Think-SFT son un corpus de cadenas de pensamiento; este checkpoint puede usarse como punto de partida para estudiar la transferencia de estilos de razonamiento a modelos pequeños.
- Evaluación de estabilidad de entrenamiento: los cinco checkpoints permiten trazar curvas de rendimiento por época y detectar degradación o colapso de capacidades con el entrenamiento repetido.
- Prototipado de asistentes de razonamiento en entornos controlados: al ser un modelo de 4.000 millones de parámetros con licencia Apache 2.0, puede desplegarse localmente para pruebas de concepto de generación de razonamiento, siempre que se acepte su naturaleza experimental y no validada para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 8 GB solo para los pesos (4.022 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 9-11 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB de pesos, más overhead; en 4 bits, alrededor de 2,5-3 GB de pesos.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para despliegues con contexto largo o batch elevado; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en cuantizaciones de 8 bits o 4 bits; en FP16 se recomienda al menos 16 GB para margen.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (el modelo está etiquetado como endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversión a GGUF (no se distribuyen GGUF oficiales).
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-FullFT-5e-6-Seed43 | 4.022 M | no disponible | SFT experimental sobre Qwen3-4B-Base | Apache 2.0 | Hugging Face (kowanietz) |
| Qwen/Qwen3-4B-Base | ~4.000 M | no disponible | Base preentrenado | Apache 2.0 | Hugging Face (Qwen) |
| Qwen/Qwen3-4B | ~4.000 M | no disponible | Instruct/razonamiento alineado | Apache 2.0 | Hugging Face (Qwen) |
| allenai/Dolci-Think-SFT-7B (origen de datos) | no aplica (dataset) | no aplica | Corpus de SFT de razonamiento | no disponible | Hugging Face (allenai) |

La comparación más directa es con el propio Qwen3-4B-Base y con la versión instruct Qwen3-4B: este checkpoint parte del primero y aplica SFT sobre un subconjunto pequeño y repetido, por lo que no debe esperarse un rendimiento general superior al instruct oficial, sino un comportamiento condicionado por el experimento.

## Limitaciones y advertencias

- Modelo experimental de investigación: no ha sido validado para uso en producción ni sometido a evaluaciones de seguridad o alineación.
- Riesgo elevado de sobreajuste: el entrenamiento repite los mismos 3.198 ejemplos durante hasta 16 épocas, lo que puede provocar memorización, degradación de la diversidad y colapso de capacidades generales, especialmente en los checkpoints de épocas altas.
- Sesgos: no documentados en la información disponible; hereda los del modelo base Qwen3-4B-Base y los del corpus Dolci-Think-SFT-7B.
- Riesgo de alucinación: no cuantificado; al ser un modelo pequeño con SFT intensivo sobre un dominio estrecho, la alucinación en temas fuera de distribución es plausible.
- Idiomas: no se especifican; no se garantiza un rendimiento multilingüe equivalente al del modelo base.
- Contexto: la longitud de contexto no se documenta en la ficha; debe consultarse la del Qwen3-4B-Base y verificarse empíricamente.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el modelo se publica como artefacto de estudio.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento que respalde su uso más allá del contexto experimental.
- El informe técnico y el código de reproducción aún no están disponibles, lo que limita la verificabilidad completa del experimento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-FullFT-5e-6-Seed43
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Subconjunto de entrenamiento: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- John von Neumann Institute for Computing (NIC): https://www.john-von-neumann-institut.de/
- Jülich Supercomputing Centre (JSC): https://www.fz-juelich.de/en/jsc
