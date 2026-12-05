# ashtok897/oroZ-1.7B-Indic-v2

## Resumen

oroZ-1.7B-Indic-v2 es un modelo de lenguaje base de 1,72B parámetros entrenado desde cero (inicialización aleatoria, sin pesos de Qwen) por el desarrollador independiente ashtok897. Cubre 14 idiomas: 13 lenguas índicas (hindi, bengalí, telugu, maratí, tamil, urdu, kannada, malayalam, guyaratí, nepalí, panyabí, odia y asamés) más inglés. Utiliza la arquitectura Qwen3 (transformer decoder-only de 28 capas, hidden size 2048, 16 cabezas de atención y 8 KV heads) y un tokenizador BPE propio de 152.012 tokens, reentrenado para reducir la fertilidad en escrituras índicas.

El problema que aborda es la ineficiencia de los tokenizadores centrados en inglés y chino sobre texto índico: el tokenizador base de Qwen3 fragmenta el telugu en unas 15 piezas por palabra frente a 1 en inglés. El tokenizador propio rebaja esa cifra a 5,25 y reduce el conjunto de entrenamiento de ~87B a ~38,9B tokens (-55%). El modelo vio 37,7B tokens (72.000 pasos, ~97% de una época) sobre el dataset indic-hplt-v2, derivado de HPLT v3.

Es relevante como experimento reproducible de preentrenamiento multilingüe índico de bajo presupuesto: se entrenó en 2 GPU NVIDIA L40 durante unos 28 días en el clúster Julia HPC de la Universidad de Würzburg. Es un modelo base, sin ajuste de instrucciones ni alineamiento de seguridad, con contexto de entrenamiento de solo 2.048 tokens y publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, 28 capas, hidden size 2048, 16 attention heads, 8 KV heads) |
| Parametros totales | 1,72B (1,41B en capas transformer; embeddings de entrada y salida atados). El repo almacena una copia de la matriz de salida, por lo que el widget del Hub muestra ~2B (2.032.264.192 en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, hi, bn, te, mr, ta, ur, kn, ml, gu, ne, pa, or, as (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), librería transformers |

## Arquitectura y entrenamiento

Transformer decoder-only con la arquitectura de Qwen3-1.7B: 28 capas, dimensión oculta de 2048, 16 cabezas de atención con 8 KV heads (GQA), embeddings de entrada y salida atados y matriz de embeddings de 152.064 filas (tokenizador de 152.012 tokens más 52 filas de padding no usadas). El tokenizador es un BPE a nivel de byte entrenado desde cero sobre una muestra equilibrada de 40.000 documentos por idioma (560.000 en total), conservando el pre-tokenizador y los tokens especiales de Qwen3.

El entrenamiento se hizo desde cero con Megatron-Bridge (contenedor NeMo), paralelismo de datos 2, en 2 GPU NVIDIA L40 durante unos 28 días, con precisión mixta bf16 y reanudación automática entre trabajos SLURM de 24 horas (checkpoints cada 500 pasos). Fase 1 (pasos 0-48.000): AdamW con β2 0,95, LR pico 3e-4, 2.000 pasos de warmup y decaimiento coseno hasta 3e-5, weight decay 0,033 y clipping de gradiente 1,0. Fase 2 (pasos 48.000-72.000): reanudación completa (pesos, estado del optimizador y orden de datos) con LR constante de 3e-5. Batch global de 256 secuencias × 2.048 tokens, 37,7B tokens vistos (~22 tokens por parámetro). Los datos provienen de HPLT v3, ya limpiados y deduplicados (34,6M documentos). No se documenta RLHF, DPO ni ninguna fase de alineamiento.

## Capacidades

- Generación de texto por continuación de prompt en 14 idiomas; es un modelo base, no un asistente conversacional.
- Modelado de lenguaje multilingüe con cobertura específica de 13 lenguas índicas más inglés.
- Tokenización eficiente de escrituras índicas: entre 1,00 y 5,25 tokens por palabra según idioma, frente a 1,00-15,25 del tokenizador base de Qwen3.
- No soporta tool calling ni function calling de forma fiable (no ha sido entrenado para ello).
- No soporta uso agéntico ni razonamiento multi-paso alineado; el template de chat incluido se hereda de Qwen3 y no se usó en entrenamiento.
- Sin capacidades de visión, audio ni modo de razonamiento (thinking).
- Capacidad multilingüe limitada a los 14 idiomas de entrenamiento, con calidad desigual entre ellos.

## Casos de uso

- Investigación en tokenización índica: sirve para reproducir y medir el impacto de un tokenizador reentrenado sobre la fertilidad y el coste de entrenamiento en lenguas índicas, comparando con el tokenizador base de Qwen3.
- Experimentos de preentrenamiento de bajo presupuesto: referencia reproducible de un run de 1,7B parámetros en 2 GPU L40, útil para estudiar curvas de aprendizaje y estrategias de reanudación en clústeres pequeños.
- Punto de partida para fine-tuning supervisado en tareas índicas concretas: al ser un modelo base Apache 2.0, se puede adaptar con SFT o LoRA a clasificación, resumen o extracción en hindi, bengalí, tamil, etc.
- Generación de texto y completado en aplicaciones de investigación lingüística: continuación de frases y análisis de fluidez en lenguas de bajos recursos donde escasean modelos abiertos.
- Evaluación comparativa de modelos multilingües: como baseline "from scratch" para contrastar con modelos entrenados sobre corpus mucho mayores y medir el efecto del volumen de datos.
- Estudio de sesgos y calidad de datos web: al derivarse de HPLT v3, permite analizar qué sesgos y errores factuales introduce el filtrado y deduplicación de datos web en lenguas índicas.
- Docencia y experimentación con Megatron-Bridge/NeMo: ejemplo documentado de configuración de entrenamiento paralelo de datos y reanudación por checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no hay resultados de evaluación publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,5 GB en bfloat16 (1,72B parámetros × 2 bytes) más overhead de activaciones y caché KV; en float32, ~7 GB.
- Cuantización: no se publican versiones GGUF, AWQ ni GPTQ; habría que generarlas a partir de los safetensors.
- GPU recomendadas: cualquier GPU con 8 GB o más en bf16; una RTX 4090, L40, A100 o H100 lo ejecuta con holgura. Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070 o superiores.
- Despliegue: transformers (uso documentado), text-generation-inference (tag text-generation-inference y endpoints_compatible) y, previsiblemente, vLLM o llama.cpp si se convierte a GGUF, aunque no se documenta soporte explícito.
- Latencia y throughput: no disponibles; no se publican mediciones.
- Contexto: la ventana de 2.048 tokens limita el tamaño de lote efectivo y el uso en conversaciones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas indicos | Licencia | Notas |
|---|---|---|---|---|---|
| oroZ-1.7B-Indic-v2 | 1,72B | 2.048 | 13 + inglés | Apache 2.0 | Entrenado desde cero, 37,7B tokens, sin benchmarks |
| Qwen3-1.7B | 1,7B | 32.768 (nativo) | Cobertura parcial, tokenizador ineficiente en indico | Apache 2.0 | Base de la arquitectura; mucho más entrenado y con benchmarks publicados |
| Gemma 2 2B | 2,6B | 8.192 | Cobertura limitada | Gemma license | No Apache 2.0; entrenado sobre corpus mucho mayor |
| modelos índicos dedicados (p. ej. familia indicBERT/IndicBART) | variable | variable | Sí | variable | Enfoques encoder o seq2seq, no comparables directamente en generación causal |

La comparación de rendimiento con Qwen3-1.7B o Gemma 2 2B no es posible con datos publicados del modelo; no disponible.

## Limitaciones y advertencias

- Es un modelo base: continúa texto y no sigue instrucciones de forma fiable; no debe usarse como chatbot sin ajuste adicional.
- Contexto de entrenamiento de solo 2.048 tokens; entradas más largas no han sido probadas.
- Infraentrenado para los estándares actuales (37,7B tokens para 1,7B parámetros), por lo que la calidad de salida será tosca, especialmente en lenguas de bajos recursos.
- Entrenado sobre datos web (HPLT v3): puede reproducir sesgos, errores factuales y contenido dañino presente en internet.
- Sin alineamiento de seguridad ni RLHF; no apto para decisiones de alto riesgo sin evaluación y alineamiento previos.
- Cobertura limitada a 14 idiomas y calidad desigual entre ellos.
- El pre-tokenizador heredado de Qwen3 divide palabras en signos vocálicos y viramas índicos, lo que fija un suelo de fertilidad que no se puede bajar sin cambiar la regex del pre-tokenizador.
- El template de chat incluido no se usó en entrenamiento; no debe asumirse comportamiento conversacional.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y alineamiento hace arriesgado su despliegue en producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashtok897/oroZ-1.7B-Indic-v2
- Versión anterior v1: https://huggingface.co/ashtok897/oroZ-1.7B-Indic-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/ashtok897/indic-hplt-v2
- Qwen3-1.7B (arquitectura y tokenizador base): https://huggingface.co/Qwen/Qwen3-1.7B
- Proyecto HPLT (datos): https://hplt-project.org/
- Clúster Julia HPC, Universidad de Würzburg: no disponible (no se enlaza en la model card)
