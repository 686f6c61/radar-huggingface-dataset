# Champikch/minigolfo-lfm2-52m-normuon

## Resumen

minigolfo-lfm2-52m-normuon es un modelo de lenguaje causal de 52,5 M de parámetros desarrollado por Champikch (CervantesLabs) dentro de la categoría Minigolfo del proyecto Parámetro Golfo. Está entrenado desde cero con arquitectura híbrida Lfm2ForCausalLM nativa de transformers, sin necesidad de código remoto, lo que simplifica su integración en pipelines estándar de Hugging Face.

El modelo cubre cuatro idiomas (castellano, catalán, gallego y euskera) y se ha entrenado sobre 896,0 M de tokens del dataset parametro-golfo-train con contexto de 1.000 tokens. Su relevancia radica en ser un punto de partida reproducible y ligero para experimentación en lenguas ibéricas, con un presupuesto de cómputo explícito (F_tri = 2,929e17) y una curva de evaluación pública por checkpoint.

Con licencia Apache 2.0 y pesos en safetensors, está pensado para investigadores que necesitan modelos pequeños auditables y para desarrolladores que quieren prototipar modelos adaptados al castellano y lenguas cooficiales en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM híbrida (12 capas: 8 convolución corta k=3 + 4 atención GQA 8/2, d=512, ff=1792, SwiGLU) |
| Parámetros totales | 52.454.400 |
| Parámetros activos | 52.454.400 (no es MoE) |
| Longitud de contexto | 1.000 tokens (durante entrenamiento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida Lfm2ForCausalLM: 8 capas de convolución corta con kernel de tamaño 3 combinadas con 4 capas de atención con GQA (8 cabezas de query y 2 de key/value). La dimensión oculta es d=512, la dimensión de feed-forward es 1792 con activación SwiGLU, los embeddings están compartidos entre entrada y salida y la inicialización residual usa factor 0,02/sqrt(2L).

El entrenamiento se realizó desde cero sobre el dataset rubenfb23/parametro-golfo-train (revisión afaac338583a34e7437504a26f2bfb12f7424285), con 896.000 filas en orden estricto, equivalente a 896,0 M de tokens. Se utilizó el optimizador NorMuon (NS5 con normalización por fila) para matrices 2D ocultas y AdamW para embeddings, normas y convoluciones 1D, con recorte de gradiente desacoplado. El tokenizador es spanislm-16k-baseline. No se reporta uso de RLHF ni DPO.

## Capacidades

- Generación de texto causal en castellano, catalán, gallego y euskera.
- Modelado de lenguaje entrenado a escala de 896,0 M de tokens con contexto de 1.000 tokens.
- Arquitectura nativa de transformers sin trust_remote_code, lo que facilita la carga directa con AutoModelForCausalLM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido ("thinking mode").
- Capacidad multilingüe limitada a los cuatro idiomas indicados; sin datos sobre cobertura fuera de ellos.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).

## Casos de uso

- Evaluación académica de arquitecturas híbridas: el modelo permite reproducir curvas de perplejidad y bits-per-byte por checkpoint (ck_010 a ck_100) para estudiar el efecto de la convolución corta frente a la atención en modelos pequeños.
- Prototipado de generación de texto en castellano: sirve como base ligera para experimentar con fine-tuning en tareas acotadas como completado de frases o clasificación con cabeza nueva.
- Investigación en lenguas cooficiales: cubre catalán, gallego y euskera junto con castellano, útil para estudios comparativos de rendimiento por idioma (GL y EU muestran mayores BPB que ES en todos los checkpoints).
- Desarrollo de pipelines con transformers: al no requerir trust_remote_code, se puede integrar en entornos corporativos con restricciones de código remoto.
- Benchmark de entrenamiento eficiente: el uso de NorMuon con AdamW híbrido y recorte de gradiente desacoplado lo convierte en caso de estudio reproducible para técnicas de optimización.
- Educación y experimentación en hardware de consumo: con 52,5 M de parámetros cabe en GPU de gama baja o incluso CPU, adecuado para talleres y demostraciones de entrenamiento desde cero.
- Base para tokenizador spanislm-16k-baseline: útil para validar el comportamiento del tokenizador en las cuatro lenguas ibéricas frente a otros tokenizadores.

## Benchmarks y rendimiento

Evaluación `spanislm_bpb_heldout` v1.2 (bits-per-byte, menor es mejor):

| Checkpoint | Tokens | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|---:|
| ck_010 | 89,6 M | 1,2208 | 1,3827 | 1,4408 | 1,5918 | 1,3714 |
| ck_025 | 224,0 M | 1,1240 | 1,2626 | 1,3242 | 1,4578 | 1,2585 |
| ck_050 | 448,0 M | 1,0572 | 1,1839 | 1,2407 | 1,3651 | 1,1808 |
| ck_075 | 672,0 M | 1,0074 | 1,1231 | 1,1808 | 1,2956 | 1,1229 |
| ck_100 | 896,0 M | 0,9814 | 1,0908 | 1,1477 | 1,2571 | 1,0917 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 52,5 M de parámetros en fp16 los pesos ocupan ~105 MB; en fp32 ~210 MB; sin datos específicos de cuantización.
- GPU recomendadas: cualquier GPU consumer sirve; también es viable en CPU para inferencia interactiva.
- Cabe sin problemas en GPUs de gama media y baja (RTX 3060, RTX 4060, incluso integradas modernas).
- Opciones de despliegue: transformers (nativo, sin trust_remote_code), integración en endpoints de Hugging Face. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos sobre modelos comparables de la misma categoría (Minigolfo) ni mediciones frente a otras alternativas multilingües de tamaño similar.

## Limitaciones y advertencias

- Contexto corto: la longitud de contexto de entrenamiento es de 1.000 tokens, muy inferior a los 4k-32k habituales en modelos actuales; no se garantiza comportamiento fiable fuera de ese rango.
- Rendimiento limitado por escala: 896,0 M de tokens de entrenamiento y 52,5 M de parámetros implican que el modelo no está orientado a tareas complejas de razonamiento ni generación de código en producción.
- Sesgos de idioma: el BPB es notablemente peor en euskera (1,2571) y gallego (1,1477) que en castellano (0,9814), lo que sugiere menor cobertura o representación en esos idiomas.
- Riesgo de alucinación: al ser un modelo pequeño entrenado sobre un dataset acotado, la generación libre puede producir texto incoherente o inventar información; requiere validación en cualquier uso real.
- Sin datos de cuantización: no hay soporte documentado para GGUF ni formatos cuantizados, lo que limita el despliegue en entornos sin GPU.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se publica con 0 descargas y 0 likes, sin evidencia de uso en producción.
- Referencia a "etiquetas think" en la model card: si aparece, se trata de convenciones de otros modelos; esta ficha no asume modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/Champikch/minigolfo-lfm2-52m-normuon
- Proyecto Parámetro Golfo: https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
