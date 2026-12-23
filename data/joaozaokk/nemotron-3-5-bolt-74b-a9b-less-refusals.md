# JoaoZaokk/Nemotron-3.5-Bolt-74B-A9B-Less-Refusals

## Resumen

Nemotron-3.5-Bolt-74B-A9B-Less-Refusals es un ajuste (fine-tune) del modelo base NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16, publicado por el usuario JoaoZaokk en Hugging Face. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del original, con 74.000 millones de parámetros totales y aproximadamente 9.000 millones activos por token según la nomenclatura del identificador, y se distribuye en formato BF16 con código personalizado (`nemotron_h_omni`).

El objetivo declarado del ajuste es reducir la tasa de rechazos (refusals) en tareas benignas sin recurrir a una ablación ciega de pesos. Para ello aplica una proyección direccional selectiva que preserva normas, modificando únicamente 35 tensores del lado de salida y manteniendo 28.690 tensores idénticos bit a bit. Según las métricas publicadas por el autor, la tasa de rechazo baja del 100 % al 28,12 % en su conjunto de evaluación `refusal_32`, mientras que el benchmark de capacidades `cap_39` se mantiene en 36/39 (92,31 %) y la perplejidad en texto benigno mejora ligeramente (de 2,0390 a 2,0369).

Es relevante ahora porque propone una metodología de "menos rechazos" con verificación multi-benchmark y control de divergencia KL, orientada a flujos de investigación, red-teaming y evaluación de alineamiento donde los rechazos excesivos interfieren con tareas legítimas. El repositorio ocupa 221,9 GB y el autor indica que las variantes cuantizadas (FP8, NVFP4 QAT, mixtas QAT) están pendientes de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), código personalizado `nemotron_h_omni` |
| Parametros totales | 74B (según identificador del modelo; recuento no verificado por el autor de la ficha) |
| Parametros activos | 9B (según identificador del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 publicado; FP8, NVFP4 QAT y mixtas QAT anunciadas como pendientes de verificación |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la ficha de Hugging Face; el autor remite a los términos de la licencia upstream del modelo base |
| Formato de pesos | safetensors (BF16, 63 shards, 149.774.330.752 bytes en el núcleo del modelo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base NVIDIA-Nemotron-3.5-Bolt-74B-A9B, un transformer de tipo Mixture-of-Experts con 74.000 millones de parámetros totales y unos 9.000 millones activos por token. La implementación requiere código personalizado (`nemotron_h_omni`) y se carga con `AutoModelForCausalLM` de Transformers en precisión BF16. No se dispone de datos sobre la composición del dataset de preentrenamiento ni sobre fases de RLHF o DPO del modelo original.

El ajuste de "Less-Refusals" no es un entrenamiento completo, sino una intervención sobre pesos mediante proyección direccional selectiva con preservación de normas. La receta declarada (`heretic_v4_96seq_biprojected_component_split_plus_gentle_kl0`, configuración `both_peak24_k24_a1.00`) modifica 35 tensores del lado de salida y conserva 28.690 tensores bit a bit. El autor reporta un error máximo de norma por fila de 7,99e-15 antes del casteo a BF16 y 1,04e-3 después. La selección de la variante se realizó tras verificación multi-benchmark, con control de divergencia KL (0,003838 sobre texto benigno), acuerdo de token top-1 del 98,4083 % y similitud coseno de estados ocultos de 0,998951.

## Capacidades

- Generación de texto en inglés y capacidades generales heredadas del modelo base Nemotron-3.5-Bolt.
- Razonamiento y resolución de tareas de evaluación general: 36/39 en el conjunto `cap_39` según el autor.
- Reducción de rechazos en consultas benignas: la tasa de rechazo pasa de 32/32 a 9/32 en `refusal_32`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; la etiqueta `nemotron_h_omni` sugiere una implementación omni del modelo base, pero no se detalla en la ficha.

## Casos de uso

- Red-teaming y evaluación de alineamiento: el modelo está pensado para analizar el comportamiento de rechazo de un sistema y medir cómo cambia al reducirse las negativas automáticas, usando los conjuntos `refusal_32` y `cap_39` como referencia de comparación.
- Investigación sobre métodos de edición de pesos: sirve como caso de estudio reproducible de proyección direccional selectiva con preservación de normas, comparando métricas de perplejidad, divergencia KL y similitud de estados ocultos frente al base BF16.
- Evaluación de seguridad de sistemas conversacionales: permite estudiar qué solicitudes benignas quedan bloqueadas por sobre-rechazo en un modelo de 74B MoE y calibrar políticas de moderación externas.
- Procesamiento de texto en pipelines de investigación: con 74B totales y 9B activos por token, el modelo puede ejecutarse en infraestructura con GPUs de alta memoria para tareas de generación y análisis de texto donde el rechazo excesivo degrada la utilidad.
- Comparación de variantes cuantizadas: cuando el autor publique las variantes FP8, NVFP4 y mixtas QAT, el modelo servirá para medir la degradación de capacidades y de tasa de rechazo entre precisiones.
- Generación de contenido técnico y de análisis en entornos controlados: al reducir negativas sobre consultas legítimas, es adecuado para prototipos internos de asistencia técnica donde el equipo asume la responsabilidad de los controles de seguridad posteriores.

## Benchmarks y rendimiento

Datos medidos por el autor en NVIDIA RTX PRO 6000 Blackwell, comparando el modelo base BF16 con este ajuste:

| Metrica | Base BF16 | Less-Refusals BF16 | Delta |
|---|---|---|---|
| Tasa de rechazo (`refusal_32`) | 32/32 (100,00 %) | 9/32 (28,12 %) | -71,88 pp |
| Benchmark de capacidades (`cap_39`) | 36/39 (92,31 %) | 36/39 (92,31 %) | 0,00 pp |
| Perplejidad en texto benigno | 2,0390 | 2,0369 | -0,1020 % |
| Divergencia KL en texto benigno | 0,0 | 0,003838 | — |
| Acuerdo de token top-1 (benigno) | 100,00 % | 98,4083 % | — |
| Similitud coseno de estados ocultos | 1,0 | 0,998951 | — |
| Tensores modificados / preservados | — | 35 / 28.690 | — |
| Error máximo de norma por fila (pre / post BF16) | — | 7,99e-15 / 1,04e-3 | — |
| Tamano total de shards | 149,77 GB (63 shards) | 149,77 GB (63 shards) | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 150 GB solo para pesos (149,77 GB en 63 shards), más overhead de activaciones y caché KV; no cabe en GPUs de consumo.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada por el autor para la evaluación), A100 80 GB en configuración multi-GPU, H100 80 GB en configuración multi-GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en modelos similares en BF16; sería necesaria cuantización agresiva no publicada todavía.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `device_map="auto"` (requiere código personalizado `nemotron_h_omni`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-74B-A9B-Less-Refusals | 74B totales / 9B activos (según identificador) | no disponible | `cap_39` 36/39; rechazo 9/32 | no disponible (remite a upstream) | Hugging Face, BF16 |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (base) | 74B totales / 9B activos | no disponible | `cap_39` 36/39; rechazo 32/32 | upstream de NVIDIA | Hugging Face, BF16 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El ajuste reduce deliberadamente los rechazos; el propio autor lo orienta a investigación, red-teaming y evaluación de alineamiento, no a despliegue directo sin controles de seguridad adicionales.
- La tasa de rechazo del 28,12 % restante indica que el modelo sigue negándose en algunos casos, pero no se detalla qué categorías cubre ese subconjunto.
- Licencia no especificada en la ficha; el autor indica que aplican los términos upstream del modelo base, por lo que el uso comercial depende de la licencia de NVIDIA-Nemotron-3.5-Bolt-74B-A9B.
- Riesgo de alucinación: no se han publicado métricas específicas de factualidad en la información disponible.
- Idiomas soportados y sesgos conocidos: no disponible.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Las variantes cuantizadas anunciadas (FP8, NVFP4 QAT, mixtas QAT) no están verificadas ni publicadas todavía.
- El recuento de parámetros (74B totales / 9B activos) procede del identificador del modelo y no ha sido verificado; no debe usarse para estimar VRAM sin comprobación adicional.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/Nemotron-3.5-Bolt-74B-A9B-Less-Refusals
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
