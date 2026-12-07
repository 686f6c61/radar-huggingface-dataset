# Kalarislabs/Bujji-SFT-BF16

## Resumen

Bujji-SFT-BF16 es un checkpoint intermedio del modelo de decisión Bujji, desarrollado por Kalaris Labs. Se trata de la versión resultante de la etapa de ajuste supervisado (SFT) con LoRA, fusionada en pesos BF16, antes de aplicar el entrenamiento por refuerzo con GRPO que da lugar al modelo Bujji completo. Está construido sobre el modelo base google/gemma-4-26B-A4B-it, una arquitectura de mezcla de expertos (MoE) de 25.805.936.206 parámetros totales.

El modelo está especializado en la toma de decisiones calibradas: en lugar de generar texto libre, se le presenta un prompt que termina en `Decision: [` y el modelo produce logits sobre los dígitos de las opciones, que tras aplicar softmax se interpretan como probabilidades calibradas. Esta orientación hacia "System 1" (decisiones rápidas y bien calibradas) lo diferencia de los modelos conversacionales convencionales y lo hace relevante para sistemas que necesitan probabilidades fiables y umbrales de escalado (0,72 por defecto, 0,85 para decisiones críticas de seguridad).

Kalaris Labs publica este checkpoint porque, según sus mediciones internas, la etapa GRPO no mejoró de forma clara sobre el SFT en la mayoría de métricas. Es un modelo en inglés, con licencia Gemma, y no ha pasado por el benchmark completo de 12 suites ni por las exportaciones FP8/NVFP4 del modelo Bujji final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basado en google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (la denominación A4B del modelo base sugiere ~4B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (único formato publicado); no hay exportaciones FP8 ni NVFP4 para este checkpoint |
| Idiomas soportados | inglés (único idioma evaluado) |
| Licencia | Gemma |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4 (google/gemma-4-26B-A4B-it), con proyecciones de atención y proyecciones de expertos enrutados. El ajuste se realizó mediante LoRA supervisado durante una época, fusionado posteriormente en pesos BF16. Se entrenaron 974.561.280 parámetros (3,64% del total): las proyecciones q, k, v, o de atención y las proyecciones de los expertos enrutados.

Los datos de entrenamiento consisten en 77.099 filas descontaminadas, repartidas entre los conjuntos Bujji-Stage1-SFT (51.438) y Bujji-Stage1_5-Calibration (25.661). El entrenamiento se ejecutó en 352 pasos sobre una única RTX PRO 6000, con 3 h 43 min de tiempo de entrenador (3 h 51 min incluyendo fusión y subida). Las pérdidas finales fueron 0,3499 de media en entrenamiento y 0,0394 en evaluación, con una precisión de token del 98,85%. No se aplicó RLHF ni DPO en esta etapa; el ajuste por preferencias (GRPO) corresponde al modelo Bujji posterior.

## Capacidades

- Toma de decisiones con probabilidades calibradas: el prompt debe terminar en `Decision: [` y se leen los logits del siguiente token para los dígitos de opción, aplicando softmax.
- Clasificación y elección entre opciones con puntuaciones de confianza interpretables (Brier score y ECE bajos según mediciones del autor).
- Umbrales de escalado configurables: 0,72 por defecto y 0,85 para decisiones críticas de seguridad.
- Capacidad multimodal heredada del modelo base (tag image-text-to-text), aunque no evaluada ni documentada en esta ficha.
- Soporte de conversación y generación de texto (pipeline text-generation).
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- Idioma: únicamente inglés evaluado.

## Casos de uso

- Moderación y triaje de contenido: el modelo puede asignar probabilidades calibradas a categorías de decisión, permitiendo fijar umbrales de escalado a revisión humana cuando la confianza cae por debajo de 0,72.
- Enrutamiento de solicitudes en atención al cliente: dado un conjunto de opciones (departamento, prioridad, tipo de incidencia), el modelo elige con una probabilidad asociada que permite derivar casos ambiguos a un agente humano.
- Decisión con abstención en entornos sensibles: el umbral de 0,85 para decisiones críticas de seguridad permite que el sistema se abstenga cuando la certeza no es suficiente, algo útil en cumplimiento normativo.
- Clasificación de riesgo en pipelines de aprobación: integrar el modelo como clasificador de "aprobar/revisar/rechazar" con probabilidades auditables y Brier score bajo.
- Investigación en calibración de modelos: al ser un checkpoint SFT sin temperatura ajustada (T = 1,0), sirve como referencia para estudiar el efecto de la calibración y del RL posterior.
- Sistemas de decisión binaria o de opción múltiple en producción: sustituir reglas heurísticas por un modelo que devuelve distribuciones de probabilidad sobre opciones discretas.
- Evaluación comparativa de etapas de entrenamiento: útil para equipos que quieran reproducir o contrastar el efecto del SFT frente al GRPO en tareas de decisión.

## Benchmarks y rendimiento

Los datos provienen de dos ejecuciones separadas sobre el mismo conjunto de 1.256 elementos reservados. Cada modelo se compara con el checkpoint de partida de su propia ejecución.

| Conjunto reservado (1.256 elementos) | Run A: checkpoint inicial | Run A: Bujji-SFT-BF16 | Run B: checkpoint inicial | Run B: Bujji (tras GRPO) |
|---|---:|---:|---:|---:|
| Decision Index proxy v2.1 | 84,30 | 86,58 (+2,28) | 83,49 | 85,74 (+2,25) |
| Accuracy | 77,79% | 84,00% | 77,55% | 84,08% |
| Brier score medio (menor es mejor) | 0,2093 | 0,1082 | 0,2112 | 0,1133 |
| ECE (menor es mejor) | 0,2035 | 0,0352 | 0,2058 | 0,0567 |
| Tasa de inversión por orden de opciones | 0,00% | 1,67% | 0,00% | 0,83% |
| Pilar When2Call | 44,46 | 71,65 | 44,46 | 73,32 |
| Pilar EvalSafe | 70,74 | 73,52 | 70,74 | 74,21 |
| Pilar HLE | 84,51 | 88,10 | 81,03 | 81,36 |

Fuentes: `results/eval_s1_full_1250.json` y `results/eval_s2_3seed.json` del repositorio de código. La columna de Bujji lleva aplicada su temperatura ajustada (T* = 0,981511); la de este checkpoint no. Este checkpoint no ha pasado por el benchmark de 12 suites, la ejecución de tres semillas del Decision Index ni DecideBench.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 51,6 GB de pesos, por lo que se requieren al menos ~55-60 GB de VRAM considerando activaciones y overhead.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 (usada en el entrenamiento). No cabe en GPU de consumo de 24 GB en BF16.
- En GPU de consumo: solo sería viable con cuantización a 4-8 bits (no publicada oficialmente para este checkpoint), lo que requeriría conversión propia a GGUF y podría degradar la calibración.
- Opciones de despliegue: transformers (librería declarada); compatible con endpoints. No se documentan exportaciones GGUF, FP8 ni NVFP4 para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bujji-SFT-BF16 | 25,8B (MoE) | no disponible | Gemma | Hugging Face | Checkpoint SFT sin temperatura ajustada |
| Bujji (tras GRPO) | 25,8B (MoE) | no disponible | Gemma | Hugging Face | Mejor en When2Call, EvalSafe y consistencia de orden de opciones; evaluado más ampliamente |
| google/gemma-4-26B-A4B-it | ~26B (MoE) | no disponible | Gemma | Hugging Face | Modelo base multimodal; sin especialización en decisiones calibradas |

No se dispone de información sobre otros modelos comparables de decisión calibrada en la documentación proporcionada.

## Limitaciones y advertencias

- Todos los números son ejecuciones propias de Kalaris Labs y no han sido reproducidos de forma independiente.
- La comparación con Bujji se basa en un único conjunto reservado puntuado en dos ejecuciones distintas.
- Solo se ha evaluado en inglés.
- No ha pasado por el benchmark de 12 suites, la ejecución de tres semillas ni DecideBench; los resultados de otras páginas de Bujji no aplican a este checkpoint.
- No dispone de exportaciones FP8 ni NVFP4.
- No tiene temperatura ajustada (T = 1,0), por lo que sus probabilidades podrían no estar tan calibradas como las de Bujji en producción.
- Riesgo de alucinación y sesgos del modelo base Gemma no documentados en esta ficha.
- Licencia Gemma: revisar los términos antes de uso comercial.
- El uso previsto requiere respetar el formato exacto del prompt (`Decision: [`) y leer logits; un uso conversacional convencional no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/Kalarislabs/Bujji-SFT-BF16
- Modelo Bujji: https://huggingface.co/Kalarislabs/Bujji
- Modelo Bujji-26B-A4B-BF16: https://huggingface.co/Kalarislabs/Bujji-26B-A4B-BF16
- Repositorio GitHub: https://github.com/KalarisLabs/bujji-decision-model
- Informe técnico: https://huggingface.co/Kalarislabs/Bujji/blob/main/Bujji_Technical_Report.pdf
- Dataset Bujji-Stage1-SFT: https://huggingface.co/datasets/Kalarislabs/Bujji-Stage1-SFT
- Dataset Bujji-Stage1_5-Calibration: https://huggingface.co/datasets/Kalarislabs/Bujji-Stage1_5-Calibration
- Web de Kalaris Labs: https://kalarislabs.com
