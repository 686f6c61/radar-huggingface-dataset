# jaydeepb/llama-3.2-1b-fineweb-run1

## Resumen

llama-3.2-1b-fineweb-run1 es un ajuste fino de meta-llama/Llama-3.2-1B publicado por Jaydeep Borkar (jaydeepb) como artefacto de investigación del paper "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027). No es un modelo pensado para uso general: es el "Run 1" de un experimento controlado en el que se afina el modelo base durante una época sobre una muestra de 1 millón de secuencias de 128 tokens extraídas de FineWeb. Las secuencias que el modelo memoriza sirven para entrenar un clasificador que predice, a partir del modelo base y antes del ajuste fino, qué secuencias serán memorizadas; el "Run 2" (muestra distinta de 1M secuencias) se usa para evaluar ese clasificador.

El modelo conserva la arquitectura y el tamaño del Llama 3.2 1B original: 1.235.814.400 parámetros en formato safetensors (2,5 GB de repositorio), transformer denso con ventana de contexto de 128.000 tokens en su configuración original. El ajuste fino se realizó con longitud de secuencia 128, learning rate 5e-5 y schedule coseno durante una sola época.

Su relevancia es metodológica, no de producto: permite estudiar empíricamente la memorización de datos de entrenamiento en modelos pequeños y establecer una línea base reproducible para investigación sobre privacidad, copyright y deduplicación de datasets. Cualquier uso fuera de ese contexto debe considerar que el modelo ha sido sobreajustado deliberadamente a un subconjunto de FineWeb.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; el ajuste fino uso secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/GGUF por derivar de Llama 3.2 1B, aunque no se documenta) |
| Idiomas soportados | no disponible (el modelo base soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes; el ajuste fino sobre FineWeb es predominantemente en ingles) |
| Licencia | Llama 3.2 Community License (Built with Llama) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 1B, un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, RoPE y atención con GQA (grouped-query attention). Sobre esa base se aplicó un ajuste fino supervisado de una época sobre una muestra de 1 millón de secuencias de 128 tokens de FineWeb (HuggingFaceFW/fineweb), con learning rate 5e-5 y schedule coseno. No se documenta en la model card el uso de RLHF, DPO ni ninguna otra etapa de alineamiento posterior.

La innovación no está en la arquitectura sino en el diseño experimental: el modelo se usa como sonda de memorización. Al exponerlo repetidamente a las mismas secuencias cortas, se identifican las que el modelo reproduce casi literalmente; ese conjunto etiquetado entrena un clasificador que predice memorización usando solo el modelo base. El "Run 2", afinado sobre una muestra disjunta, valida que la predicción generaliza. El resultado es un par de modelos gemelos que permiten aislar el efecto del dataset frente al del modelo.

## Capacidades

- Generación de texto autoregresiva estándar de Llama 3.2 1B, con la ventana de contexto del modelo base.
- Memorización medible de secuencias de FineWeb: es la capacidad central del artefacto y el motivo de su publicación.
- Razonamiento básico, código y matemáticas elementales heredados del modelo base, aunque degradados por el sobreajuste al corpus de ajuste.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Llama 3.2 1B incluye plantillas de herramientas, pero este ajuste fino no las preserva necesariamente.
- Capacidades de agente y razonamiento multi-paso: no documentadas y poco fiables a este tamaño y con este ajuste.
- Multilingüismo: limitado al que conserve el modelo base; el ajuste fino sobre FineWeb (mayoritariamente inglés) puede haber erosionado el resto de idiomas.
- Modo thinking, visión y audio: no disponibles.

## Casos de uso

- Investigación sobre memorización: reproducir el experimento del paper y medir qué secuencias de FineWeb memoriza un modelo de 1B tras una época de ajuste fino, usando extracción de sufijos y comparación exacta contra el corpus.
- Entrenamiento de clasificadores de memorización: usar las secuencias memorizadas como etiquetas positivas para entrenar el predictor descrito en el paper y evaluarlo contra el modelo Run 2.
- Auditoría de privacidad de datasets: servir como caso de estudio de hasta qué punto un corpus público como FineWeb contiene secuencias extraíbles y qué implicaciones tiene para la publicación de modelos derivados.
- Estudio de deduplicación: comparar la tasa de memorización antes y después de aplicar deduplicación al corpus de ajuste, usando este modelo como referencia de línea base.
- Investigación sobre copyright y extracción de datos: analizar la facilidad con la que un atacante puede recuperar texto de entrenamiento mediante prompts parciales, con un modelo pequeño y barato de ejecutar.
- Docencia y reproducibilidad: ejemplo mínimo y de bajo coste computacional (1B parámetros, 2,5 GB) para enseñar metodología experimental en ajuste fino y evaluación de memorización.
- No recomendado para atención al cliente, generación de código en producción ni asistentes conversacionales: el ajuste fino sobre secuencias de 128 tokens y una sola época no está orientado a seguir instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas de memorización cuantificadas; solo describe la configuración del experimento.

## Requisitos de hardware

- VRAM para inferencia en fp16/bf16: aproximadamente 2,5 GB de pesos más overhead de activaciones y KV cache; en la práctica unos 3-4 GB.
- VRAM en cuantización 8 bits: alrededor de 1,3 GB; en 4 bits, alrededor de 0,8 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 sobran para el modelo. Para lotes grandes, A100 o H100 permiten mayor throughput pero no son necesarias.
- Cabe holgadamente en GPU consumer, incluida una GTX 1650 de 4 GB en 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; a 1B parámetros se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| llama-3.2-1b-fineweb-run1 | 1,24 B | 128k (base) | Investigacion de memorizacion | Llama 3.2 Community |
| meta-llama/Llama-3.2-1B | 1,24 B | 128k | Modelo base de proposito general | Llama 3.2 Community |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128k | Asistente conversacional alineado | Llama 3.2 Community |
| TinyLlama-1.1B | 1,1 B | 2k | Modelo pequeno de proposito general | Apache 2.0 |

La comparación relevante es contra el modelo base: comparten arquitectura, tamaño y licencia, pero difieren en el ajuste fino y, por tanto, en comportamiento. Frente a Llama-3.2-1B-Instruct, este modelo no está alineado para seguir instrucciones y no debe evaluarse con los mismos benchmarks de asistente. TinyLlama ofrece una licencia más permisiva (Apache 2.0) pero un contexto mucho menor y un propósito distinto.

## Limitaciones y advertencias

- Modelo de investigación: no está alineado para seguir instrucciones ni para uso conversacional; su comportamiento esperado es reproducir fragmentos de FineWeb.
- Riesgo alto de alucinación y de fuga de datos de entrenamiento: la memorización es el objetivo del experimento, no un defecto.
- Sesgos: hereda los de Llama 3.2 1B y los del subconjunto de FineWeb utilizado, sin filtrado adicional documentado.
- Contexto efectivo limitado por el ajuste: aunque el modelo base soporta 128k tokens, el ajuste fino con secuencias de 128 puede degradar el uso de contextos largos.
- Idiomas: el ajuste sobre FineWeb, predominantemente en inglés, puede haber reducido el rendimiento multilingüe del modelo base.
- Licencia: Llama 3.2 Community License con Acceptable Use Policy; el uso comercial está permitido con condiciones (atribución "Built with Llama", restricciones de la política de uso aceptable y obligaciones de nombrado si se distribuye).
- Reproducibilidad: la muestra exacta de 1M secuencias no se detalla en la model card, lo que dificulta replicar el experimento al bit.
- No usar en producción para tareas de usuario final sin una evaluación específica y sin considerar los riesgos de privacidad asociados a la memorización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/llama-3.2-1b-fineweb-run1
- Paper: https://arxiv.org/abs/2611.38437
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Licencia Llama 3.2: https://huggingface.co/jaydeepb/llama-3.2-1b-fineweb-run1/blob/main/LICENSE.txt
- Politica de uso aceptable: https://huggingface.co/jaydeepb/llama-3.2-1b-fineweb-run1/blob/main/USE_POLICY.md
