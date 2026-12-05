# dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2

## Resumen

semsimula-ladder-live-owt-d384-l1-none-norc-sr2 es un modelo de lenguaje de investigación desarrollado por dimitarpg13, perteneciente a la tercera generación de la familia SemSimula. No es un transformer ni usa atención: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana, con un potencial escalar y un integrador exacto de osciladores amortiguados, entrenado sobre OpenWebText. Su propósito no es competir en calidad de generación, sino servir como pieza de un estudio de ablación de mecanismos (una "ladder study") pre-registrado.

En concreto, esta variante (SR2-L1) es el modelo SR2 reducido a una sola capa en lugar de dos, manteniendo idéntico presupuesto de tokens, corpus, tokenizador y semilla. Su función es medir cuánto aporta la segunda capa del modelo conservativo: la perplexity de validación asentada es 69,15 frente a 58,32 de SR2 (un 18,6% peor), lo que cuantifica el valor de la profundidad en esta arquitectura. El modelo tiene 76.545.484 parámetros y se distribuye bajo licencia CC-BY-4.0.

Es relevante ahora porque documenta de forma rigurosa y reproducible una alternativa no-transformer con inferencia de memoria constante, y porque sus resultados (predicciones pre-registradas, curvas de convergencia, análisis del decaimiento del learning rate) son material de estudio para investigadores interesados en modelos basados en energía y en dinámicas físicas aplicadas al lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (no-transformer, sin atención), potencial escalar lagrangiano, integrador exacto de osciladores amortiguados (BAOAB, CfC), geometría riemanniana con métrica de Jacobi |
| Parametros totales | 76.545.484 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pytorch), pesos en el repositorio de Hugging Face (0,6 GB) |

## Arquitectura y entrenamiento

La arquitectura es un modelo conservativo basado en un potencial escalar Vθ, con un "banco de pozos" (well bank) que concentra 35.425.160 parámetros. Los modos rígidos se integran como osciladores amortiguados exactos mediante el integrador BAOAB y celdas CfC (closed-form continuous-time), con un paso de integración de tiempo T = 8 en una sola capa (frente a dos pasos de 4 en SR2). Incorpora elementos de espacio de Fock (parflm), potencial gaussiano anisotrópico y geodésicas riemannianas con métrica de Jacobi. La inferencia es de memoria constante y sin atención.

El entrenamiento usa OpenWebText con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de modelos de la tabla comparativa. El schedule es WSD (warm-up, fase estable larga al pico de learning rate y decaimiento hasta el suelo). No se menciona RLHF ni DPO. La ejecución se completó en 5,65 horas sobre una A100 (0,63 s por paso), con 0 pasos omitidos, memoria pico de 19,2 GB en entrenamiento y 20,7 GB en evaluación. La norma global del gradiente superó 1,0 en 5 de 650 pasos registrados, todos en el warm-up (pasos 300 a 800, máximo 1,34).

## Capacidades

- Generación de texto autorregresiva en inglés sobre bloques de 512 tokens.
- Modelado de lenguaje y estimación de perplexity (tarea principal para la que fue entrenado y evaluado).
- Inferencia con memoria constante, sin mecanismo de atención.
- Integración exacta de dinámicas continuas (osciladores amortiguados) como mecanismo de cómputo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües (solo inglés).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en arquitecturas no-transformer: el modelo sirve como punto de comparación controlado para estudiar alternativas a la atención, ya que comparte presupuesto de datos y tokenizador con el resto de la ladder.
- Estudios de ablación de profundidad: al ser la variante de una capa de SR2, permite aislar el efecto de la segunda capa (0,170 nats de perplexity asentada) en un modelo conservativo.
- Análisis de dinámicas de entrenamiento: sus curvas de convergencia por ventanas (ventaja inicial de una capa hasta el paso 7.000, cruce cerca del paso 8.000) son útiles para estudiar cómo se aprende a usar la profundidad.
- Estudio del decaimiento del learning rate: la ganancia de decaimiento medida (0,142 nats) y su relación con la predicción teórica η·σ/4 permiten validar modelos analíticos del optimizador AdamW.
- Reproducibilidad de estudios pre-registrados: las predicciones L1a, L1b y L1c con sus probabilidades declaradas permiten replicar el protocolo de evaluación de hipótesis.
- Docencia y divulgación: como ejemplo didáctico de modelo basado en energía con integrador físico, útil en cursos sobre métodos alternativos de modelado del lenguaje.
- Inferencia con restricciones de memoria: su memoria constante en inferencia lo hace apto para entornos donde el coste de atención crece con el contexto, aunque su calidad es limitada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre OpenWebText, split de validación:

| Modelo | Perplexity asentada (bloque 512) | Frente a este modelo | Frente a GPT-2 |
|---|---:|---:|---:|
| semsimula-ladder-live-owt-d384-l1-none-norc-sr2 (L = 1) | 69,15 | — | 1,388× |
| SR2 (mismo modelo, L = 2) | 58,32 | +18,6% | 1,171× |
| gpt2-matched | 49,81 | +38,8% | 1,000× |

Detalles adicionales: la perplexity asentada es la media de las tres últimas evaluaciones (68,96; 68,71; 69,78), con mejor valor de 67,77 en el paso 31.000. Antes del decaimiento (media de los pasos 19.000 a 21.000) este modelo marcaba 79,67 frente a 70,73 de SR2 (+12,6%). La segunda capa aporta 0,170 nats de perplexity asentada. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB y el modelo tiene 76,5 M de parámetros, por lo que en FP32 rondaría unos 0,3 GB de pesos.
- Memoria pico en entrenamiento: 19,2 GB; en evaluación: 20,7 GB (medido sobre una A100).
- GPU recomendadas: A100 para entrenamiento (tiempo medido de 5,65 h); para inferencia cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se especifican modelos concretos.
- Opciones de despliegue: PyTorch (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,63 s por paso de entrenamiento en A100; no se documenta throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplexity (OWT val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este modelo (SR2-L1) | 76,5 M | 512 | 69,15 | CC-BY-4.0 | Hugging Face |
| SR2 (L = 2) | ~76,6 M (26.626 más) | 512 | 58,32 | no disponible en la información | Hugging Face |
| gpt2-matched | no disponible | 512 | 49,81 | no disponible en la información | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría fuera de la ladder del autor.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para generación de calidad; su perplexity es un 38,8% peor que la del brazo gpt2-matched.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto limitado a 512 tokens, lo que restringe tareas de contexto largo.
- Riesgo de alucinación no evaluado; no se documentan mitigaciones.
- Sesgos: no se documenta análisis de sesgos del corpus OpenWebText.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo no está validado para ello.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados.
- No se documentan cuantizaciones ni formatos alternativos de pesos (GGUF, etc.), lo que limita el despliegue fuera de PyTorch.
- El rendimiento depende de un integrador físico y un schedule concretos; cambios en estos pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l1-none-norc-sr2
- Modelo SR2 (L = 2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota SR2-L1 (repositorio del paper): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR2_L1_and_Decay_Noise.md#sr2-l1-setup
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
