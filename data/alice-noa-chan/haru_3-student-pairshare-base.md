# alice-noa-chan/haru_3-student-pairshare-base

## Resumen

Haru v3 PairShare8-r48 es un modelo de lenguaje experimental de tipo `haru_dense` desarrollado por alice-noa-chan, con 13.688.705 parámetros (los metadatos del Hub reflejan 14.600.704 al incluir componentes adicionales). Está concebido específicamente para la continuación de cuentos infantiles en coreano, y se distribuye como modelo base (non-IT), es decir, sin ajuste posterior de instrucciones.

Se trata de un estudiante destilado a partir de un profesor entrenado por el propio autor: completó 500.039.680 tokens de destilación, aunque los pesos liberados corresponden al mejor checkpoint de validación en el paso 3.627 (475.398.144 tokens). Pertenece a una comparativa interna con el candidato Gated8, que resultó seleccionado; este repositorio preserva el candidato no seleccionado con pesos FP32 sin cuantizar.

Su relevancia radica en su tamaño reducido (ejecutable en CPU), su licencia MIT sin restricciones comerciales y su arquitectura poco convencional: comparte cada FFN SwiGLU entre dos capas adyacentes y añade un adaptador residual lineal de rango 48 por capa, manteniendo atención y caché KV independientes. Es un objeto de estudio útil sobre eficiencia arquitectónica en modelos de menos de 20 millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `haru_dense` (transformer decoder-only con FFN compartido por pares de capas y adaptadores residuales de rango 48) |
| Parámetros totales | 13.688.705 según la model card (14.600.704 en metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (entrada más salida) |
| Tipos de cuantización | No se han publicado versiones cuantizadas; los pesos liberados están en FP32 |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors, FP32, con código custom (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo tiene 8 capas decodificadoras lógicas con anchura oculta de 384 y anchura SwiGLU de 960. La innovación principal es el emparejamiento (*pair sharing*): cada FFN SwiGLU se comparte entre dos capas contiguas, formando 4 grupos compartidos, y cada capa lógica añade un adaptador residual lineal independiente de rango 48 para compensar la pérdida de especialización. La atención y la caché KV siguen siendo independientes por capa. Usa 6 cabezas de consulta y 2 de clave/valor (GQA), normalización RMSNorm con QK RMSNorm, RoPE, puerta sigmoidea en la salida de atención, embeddings de entrada/salida atados con rasgos superficiales del coreano y un vocabulario BPE de 12.000 tokens.

El entrenamiento consistió en destilación desde un profesor congelado entrenado por el autor, con la función de pérdida `0.5 CE + 0.5 × T² KL(profesor || estudiante)` y `T=2`. Ambos estudiantes de la comparativa completaron 500.039.680 tokens de destilación, pero los pesos de este repositorio corresponden al mejor checkpoint de validación en 475.398.144 tokens (paso 3.627). En la validación, PairShare8-r48 obtuvo un BPC de 0,945834, y en test un BPC de 0,952942 sobre 64 cuentos retenidos a contexto 512; el candidato seleccionado Gated8 rindió 0,960557 en test. El proceso de selección se fijó de antemano con criterios de validación y rendimiento en CPU, sin que los resultados de test alteraran la decisión. Se incluye un wrapper que corrige el error de carga `all_tied_weights_keys` de Transformers 5 y un tokenizador que conserva los tokens BOS y de rol reservados del entrenamiento.

## Capacidades

- Generación de texto en coreano orientada a continuación de cuentos infantiles.
- Modo de generación conversacional básica implícito en el tokenizador (tokens de rol reservados), aunque el modelo es no-IT.
- No es un modelo de instrucciones: no hay versión IT en este repositorio y no se entrenó ninguna versión IT de PairShare.
- Sin soporte documentado de tool calling ni de function calling.
- Sin capacidades de agentes ni de razonamiento en varios pasos más allá de la continuación autoregresiva.
- Sin modalidades adicionales (no hay visión, audio ni modo de pensamiento).
- Inferencia en CPU y GPU; compatibilidad verificada con Transformers 4.57.1 y 5.17.0 mediante `trust_remote_code=True`.
- Etiquetas think: la model card no las menciona; no se documenta ningún modo de razonamiento explícito.

## Casos de uso

- Continuación de cuentos infantiles en coreano: con una apertura de hasta 904 tokens y hasta 120 tokens nuevos, el modelo genera continuación coherente con la temperatura y el top-p recomendados (0,8 / 0,9, penalización de repetición 1,08).
- Estudio comparativo de arquitecturas compactas: sirve para reproducir la comparación entre PairShare8-r48 y Gated8 sobre la misma métrica (BPC de validación y test) y valorar el ahorro de parámetros por FFN compartido frente a la pérdida de calidad.
- Investigación educativa sobre modelos pequeños en coreano: por su vocabulario de 12.000 tokens y 13,7 millones de parámetros, es adecuado como banco de pruebas de tokenización y preentrenamiento en un idioma con recursos limitados.
- Experimentos de destilación: al existir un profesor congelado publicado (`haru_3-teacher-base`), se puede reproducir o modificar la receta `0.5 CE + 0.5 × T² KL` con `T=2` y comparar checkpoints intermedios.
- Inferencia en entornos sin GPU: con 0,1 GB de repositorio y soporte de CPU, puede ejecutarse en portátiles o Raspberry Pi para validar prototipos de generación de texto coreano sin infraestructura dedicada.
- Herramienta de evaluación de compatibilidad de librerías: el repositorio incluye parches de carga para Transformers 4.57.1 y 5.17.0, útil como referencia para modelos con código custom y pesos atados.
- Generación de datos sintéticos a pequeña escala: útil como generador de continuaciones para aumentar corpus de cuentos, siempre con revisión humana dado su riesgo de alucinación y sesgo.

## Benchmarks y rendimiento

| Modelo | BPC de validación (menor es mejor) | BPC de test (contexto 512) | Generación en CPU, 4 hilos |
|---|---:|---:|---:|
| PairShare8-r48 | 0,945834 | 0,952942 | 93,28 tokens/s |
| Gated8-13m | 0,94 (dato truncado en la model card) | 0,960557 | no disponible |

El BPC de test se midió sobre las mismas 64 historias crudas retenidas, en contexto 512. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 55 MB en FP32 para 13,7 millones de parámetros; menos de 30 MB si se cuantiza a 8 bits y menos de 15 MB en 4 bits, aunque no se publican versiones cuantizadas.
- GPU recomendadas: no se documenta hardware objetivo; cabe en cualquier GPU consumer (GTX 1050 Ti, RTX 3060, RTX 4090) por la poca memoria requerida.
- Ejecuta en CPU: se reportan 93,28 tokens/s con 4 hilos en la máquina de entrenamiento.
- Opciones de despliegue: Transformers (4.57.1 o 5.17.0) con `trust_remote_code=True`, PyTorch 2.6 o superior, `sentencepiece` y `safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: no se publican mediciones de latencia fin-a-fin; el modelo recomienda `max_length=904` de entrada y `max_new_tokens=120` de salida con muestreo top-p.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BPC de test | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Haru v3 PairShare8-r48 (este) | 13.688.705 | 1.024 | 0,952942 | MIT | Hugging Face, FP32, código custom |
| Haru v3 Gated8-13m | 13.688.705 | 1.024 | 0,960557 | no disponible en esta ficha; repositorio público con licencia de la sección de idiomas (MIT) | Hugging Face |
| Haru v4 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Haru v4 Large | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos objetivos de modelos de otras familias comparables en el mismo dominio (continuación de cuentos coreana con menos de 20 millones de parámetros), por lo que la comparativa se limita a los candidatos internos del propio autor.

## Limitaciones y advertencias

- Modelo no-IT: no sigue instrucciones ni gestiona diálogo estructurado; responde como motor de continuación autoregresiva.
- No hay versión IT de PairShare; el autor indica que no se entrenó ninguna.
- Contexto máximo de 1.024 tokens incluyendo entrada y salida: se recomienda limitar la entrada a 904 tokens si se generan hasta 120 tokens.
- Es un candidato experimental no seleccionado: Gated8 rindió mejor en test (0,960557 frente a 0,952942 BPC), por lo que no es la opción recomendada para producción de historias.
- El autor recomienda usar Haru v4 para continuación de cuentos en coreano.
- Solo coreano: no se documenta capacidad multilingüe.
- Riesgo de alucinación y de repeticiones en textos largos; no se ha evaluado su calidad con revisión humana publicada más allá de las métricas de BPC.
- Sin cuantizaciones oficiales publicadas; usar FP32 es la única configuración verificada.
- Requiere `trust_remote_code=True`, lo que ejecuta código del autor al cargar el modelo; conviene auditar el repositorio antes de usarlo en entornos sensibles.
- Compatibilidad verificada solo con Transformers 4.57.1 y 5.17.0; otras versiones pueden fallar en la carga de pesos atados.
- Licencia MIT sin restricciones comerciales, pero sin garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alice-noa-chan/haru_3-student-pairshare-base
- Evaluación (`evaluation.json`): https://huggingface.co/alice-noa-chan/haru_3-student-pairshare-base/blob/main/evaluation.json
- Validación (`validation.json`): https://huggingface.co/alice-noa-chan/haru_3-student-pairshare-base/blob/main/validation.json
- Rama previa `pairshare8-r48`: https://huggingface.co/alice-noa-chan/haru_3-student-base/tree/pairshare8-r48
- Estudiante seleccionado Gated8: https://huggingface.co/alice-noa-chan/haru_3-student-base
- Estudiante IT seleccionado: https://huggingface.co/alice-noa-chan/haru_3-student-chat
- Profesor base: https://huggingface.co/alice-noa-chan/haru_3-teacher-base
- Profesor IT: https://huggingface.co/alice-noa-chan/haru_3-teacher-chat
- Haru v4: https://huggingface.co/alice-noa-chan/haru_4
- Haru v4 Large: https://huggingface.co/alice-noa-chan/haru_4_large
- Haru v4 Student: https://huggingface.co/alice-noa-chan/haru_4_student
- Haru v4 Reasoning: https://huggingface.co/alice-noa-chan/haru_4_reasoning
- Repositorio GitHub del autor: https://github.com/alice-noa-chan/haru
