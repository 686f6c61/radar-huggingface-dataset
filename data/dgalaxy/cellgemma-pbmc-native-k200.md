# Dgalaxy/cellgemma-pbmc-native-k200

## Resumen

CellGemma-PBMC-Native-K200 es un adaptador LoRA (entrenado con QLoRA en 4 bits) sobre el modelo base google/cellgemma-e4b de Google DeepMind, especializado en la predicción de respuestas transcripcionales a perturbaciones farmacológicas en células mononucleares de sangre periférica (PBMC). Lo desarrolla el usuario Dgalaxy (repositorio de código de Dhinakarg) como un piloto exploratorio sobre el conjunto de datos Open Problems Single-Cell Perturbations. El adaptador se publica como un resultado negativo: no supera a una línea base trivial de frecuencia por tipo celular.

El modelo aborda el problema de predecir, dado un compuesto químico y un tipo celular, qué genes se expresan de forma diferencial. Para ello reformula la tarea como generación de texto: el prompt incluye listas de genes de contexto y el modelo debe generar la lista de genes diana en formato nativo de CellGemma. El adaptador se entrenó sobre 125 fármacos (525 filas) y se evaluó en 21 fármacos retenidos (89 filas), con una ventana de contexto recortada a 200 genes (K=200) para ajustarse a GPUs T4 de 16 GB.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso concreto de CellGemma en genómica de células individuales; por otro, es un ejemplo metodológicamente riguroso de resultado negativo con intervalos de confianza a nivel de fila y de fármaco, lo que resulta útil para investigadores que planeen fine-tuning de modelos biológicos y necesiten calibrar expectativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA 4-bit NF4) sobre transformer google/cellgemma-e4b |
| Parametros totales | no disponible (adaptador LoRA: r=16, alpha=32; repo de 0.3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (contexto de prompt recortado a K=200 genes en el entrenamiento) |
| Tipos de cuantizacion | 4-bit NF4 (QLoRA); compute en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/cellgemma-e4b, un modelo de la familia Gemma adaptado por Google DeepMind a datos biológicos de célula única. El entrenamiento utiliza QLoRA en 4 bits NF4 con rango r=16, alpha=32, learning rate 2e-4 y schedule coseno, durante 165 pasos (aproximadamente 2.5 épocas) y unas 6.3 horas de tiempo de pared en 2× T4 (16 GB), incluyendo evaluaciones. Los pesos del adaptador se entrenaron con compute en bfloat16; el autor documenta que un intento previo en float16 produjo logits NaN y pesos lora_B a cero, sin investigar la causa.

Los datos provienen del dataset Open Problems Single-Cell Perturbations (PBMC): 146 compuestos en 6 tipos celulares, una dosis única por fármaco. Se usó un split drug-held-out con seed=42 y 15% de validación: 125 fármacos de entrenamiento (525 filas) y 21 de validación (89 filas). Los targets se construyeron como pseudobulk de counts crudos por (cell_type, drug) más controles DMSO, normalizados por tamaño de librería (1e4) y transformados con log1p sobre 13,690 genes que mapean a tokens únicos en CellGemma. La diana nativa son los 100 genes con mayor |expr − max(0, control + mean_shift)|, con mean_shift calculado solo sobre fármacos de entrenamiento. Respecto a la model card del modelo base, se recortaron las listas de contexto (Source y Mean Global prediction) de 1,000 a 200 genes para ajustarse a la memoria de las T4.

## Capacidades

- Generación de listas de genes diana en formato nativo de CellGemma a partir de un prompt con contexto génico y tipo celular.
- Predicción de expresión génica diferencial inducida por fármacos en PBMC (tarea de perturbación single-cell).
- Condicionamiento por tipo celular: el adaptador recupera señal dependiente del tipo celular, según el análisis del autor.
- Generación de texto en formato estructurado (listas de genes con signo).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación en perturbaciones single-cell: usar el adaptador como punto de partida para experimentos de fine-tuning sobre CellGemma con datasets propios, aprovechando la receta QLoRA y el formato nativo documentados.
- Reproducción de resultados negativos: servir como referencia metodológica para comparar contra líneas base triviales (frecuencia por tipo celular, 1-NN con Tanimoto) antes de invertir en fine-tuning.
- Priorización de genes candidatos: generar listas top-100 de genes diferenciales para un fármaco y tipo celular, siempre como señal exploratoria y no como evidencia clínica.
- Docencia y formación: ejemplo didáctico de pipeline completo (construcción de pseudobulk, normalización, definición de targets, QLoRA en 4 bits, evaluación con intervalos de confianza).
- Desarrollo de infraestructura: validar pipelines de entrenamiento en GPUs de consumo o T4 con cuantización 4-bit y contexto recortado.
- Análisis de sensibilidad de hiperparámetros: el repositorio documenta ablaciones (prompt v1/v2, K=200, 2.5 épocas) que sirven para estudiar el efecto del formato de prompt y del recorte de contexto.
- Evaluación de modelos biológicos: usar el marco de comparación (overlap top-100, sign agreement, bootstrap a nivel de fármaco) para auditar otros adaptadores de CellGemma.

## Benchmarks y rendimiento

| Setup | Target | Split / n | Top-100 overlap | Sign agreement |
|---|---|---|---|---|
| Frecuencia por tipo celular | de_train | Drug-held-out (n=20) | 8.95% | — |
| Prompt custom v1 (QLoRA) | de_train | Random (n=5–10) | 1.3% | — |
| Prompt custom v2 (QLoRA) | de_train | Drug-held-out (n=20) | 6.35% | — |
| Native zero-shot (4-bit) | Residual crudo | Unmatched (n=9) | 3.7% | — |
| Native QLoRA (K=200, 2.5 ep) | Residual crudo | Disjoint val (n=20, 7 fármacos) | 30.0% | 60.1% |
| Frecuencia por tipo celular | Residual crudo | Disjoint val (n=20, 7 fármacos) | 35.7% | 59.8% |
| Frecuencia por tipo celular | Residual crudo | All val (n=89) | 32.9% | 61.9% |
| Tanimoto 1-NN (Morgan r=2) | Residual crudo | Disjoint val (n=20, 7 fármacos) | 23.1% | 54.8% |
| Frecuencia por tipo celular | Residual centrado por tipo celular | All val (n=89) | 34.5% | 64.5% |

El adaptador (30.0%) no supera a la línea base de frecuencia por tipo celular (35.7%) en las mismas 20 filas: diferencia pareada a nivel de fila de −5.60% (IC 95% [−10.15%, −0.75%]), con el adaptador ganando en 5 de 20 filas. El autor advierte que las 20 filas provienen de solo 7 fármacos, por lo que un bootstrap a nivel de fármaco da [−12.32%, −0.90%] y un intervalo t a nivel de fármaco da [−14.59%, +1.23%], que incluye cero. El mejor checkpoint fue el paso final (eval_loss = 3.627).

## Requisitos de hardware

- Entrenamiento realizado en 2× NVIDIA T4 (16 GB) con QLoRA 4-bit NF4 y compute en bfloat16.
- Inferencia: al ser un adaptador LoRA sobre un modelo base de la familia Gemma E4B, requiere cargar el modelo base completo además del adaptador; la VRAM estimada no está disponible en la información proporcionada.
- GPU recomendadas: no disponible de forma explícita; el autor solo documenta T4 para entrenamiento.
- Cabe en GPU de consumo con cuantización 4-bit, según la propia configuración de entrenamiento (T4 de 16 GB), aunque el requisito exacto de inferencia no se detalla.
- Opciones de despliegue: PEFT (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|---|
| Dgalaxy/cellgemma-pbmc-native-k200 | google/cellgemma-e4b | adaptador LoRA | K=200 genes (recortado) | 30.0% top-100 (vs 35.7% baseline) | Apache 2.0 |
| google/cellgemma-e4b (zero-shot) | — | no disponible | no disponible | 3.7% top-100 (n=9, indicativo) | Apache 2.0 |
| Línea base frecuencia por tipo celular | — | — | — | 35.7% top-100 (n=20) | — |
| Tanimoto 1-NN (Morgan r=2) | — | — | — | 23.1% top-100 (n=20) | — |

No se dispone de comparación con otros adaptadores LoRA públicos sobre CellGemma en la información proporcionada.

## Limitaciones y advertencias

- Resultado negativo: el adaptador no supera a una línea base trivial de frecuencia por tipo celular; el intervalo a nivel de fármaco incluye cero.
- Muestra muy pequeña: 20 filas de validación provenientes de solo 7 fármacos, lo que limita la potencia estadística.
- Entrenado con contexto recortado (K=200 en lugar de 1,000) y cuantización 4-bit, lo que puede degradar el rendimiento respecto al modelo base en bf16.
- La construcción de targets es una reconstrucción independiente y puede diferir de la definición interna de DEG de la model card original.
- Se observaron NaN en logits con float16 en T4; usar bfloat16 para evitar el fallo.
- No apto para diagnóstico clínico, atención al paciente ni decisiones médicas, según el propio autor.
- Riesgo de alucinación en la generación de listas de genes; el zero-shot mostró fallos de formato y alucinaciones.
- Idiomas soportados no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y su atribución a Google DeepMind deben respetarse.
- El benchmark es exploratorio y no constituye un veredicto general sobre google/cellgemma-e4b.

## Enlaces

- Hugging Face: https://huggingface.co/Dgalaxy/cellgemma-pbmc-native-k200
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Repositorio de código y reproducibilidad: https://github.com/Dhinakarg/cellgemma-pbmc-native-k200
- Dataset Open Problems Single-Cell Perturbations (PBMC): no disponible en la información proporcionada.
