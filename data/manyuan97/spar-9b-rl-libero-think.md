# manyuan97/SPAR-9B-RL-LIBERO-Think

## Resumen

SPAR-9B-RL-LIBERO-Think es un checkpoint de un modelo de visión-lenguaje-acción (VLA) orientado al control nativo de robots, desarrollado por Meituan Robotics dentro del proyecto SPAR (Scaling Native Robot Control in Foundation Models from Pre-Training to Real-Time Deployment). El modelo parte del backbone sin modificar Qwen/Qwen3.5-9B y se post-entrena mediante un ciclo de tres etapas (pre-entrenamiento, SFT con cadena de pensamiento compacta y RL online multi-turno) para emitir razonamiento cinemático breve seguido de consignas JSON de posición relativa del efector final (ΔEEF).

La etapa que corresponde a este checkpoint es la tercera: RL online multi-turno sobre LIBERO con anclaje KL (beta_KL = 0,01) y modo Think de cadena de pensamiento compacta (unas 22 etiquetas think). El resultado es un modelo de 9.409.813.744 parámetros que alcanza un 99,15 % en LIBERO-2000, un 89,71 % en LIBERO-Plus (OOD con 7 perturbaciones) y mantiene un 73,25 % en un conjunto de 16 benchmarks VLM, con +5,09 puntos porcentuales sobre el modelo base.

Su relevancia radica en que integra el control robótico como una capacidad nativa del propio modelo fundacional, sin cabezas de acción adicionales ni modificación del vocabulario, y en que se sirve con vLLM o con un stack de un solo GPU (RTX 5090D), lo que facilita el despliegue en tiempo real sobre hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 24 capas Gated DeltaNet + 8 capas de atención completa |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración de servicio indicada con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (el ejemplo de servicio usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-9B sin modificaciones: 24 capas Gated DeltaNet combinadas con 8 capas de atención completa, sin cabezas de acción añadidas ni cirugía de vocabulario. El modelo no predice acciones continuas directamente, sino que genera una cadena de pensamiento cinemática compacta (etiquetas think, en torno a 22 tokens) seguida de un objeto JSON con consignas de posición relativa del efector final (ΔEEF). El protocolo de inferencia permite también un modo Fast sin CoT, con prefill hasta los dos puntos de la coordenada inicial mediante `build_bpe_safe_json_prefill` para que la tokenización BPE de números negativos coincida con la del entrenamiento.

El entrenamiento sigue un ciclo de tres etapas: pre-entrenamiento, SFT con CoT compacta (checkpoint SPAR-9B-CoSFT) y, finalmente, RL online multi-turno sobre LIBERO con anclaje KL (beta_KL = 0,01) respecto al modelo de SFT. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. La innovación principal es tratar el control robótico como una capacidad nativa del modelo fundacional, manteniendo intactas las capacidades VLM generales (retiene el 73,25 % en 16 benchmarks, con mejora de +5,09 puntos sobre el base y victoria en 15 de 16).

## Capacidades

- Control robótico nativo mediante consignas JSON de posición relativa del efector final (ΔEEF), con razonamiento cinemático previo en modo Think.
- Modo Think con cadena de pensamiento compacta (etiquetas think, ~22 tokens) y modo Fast sin CoT para inferencia de menor latencia.
- Comprensión de imagen y texto (pipeline image-text-to-text) heredada de Qwen3.5-9B.
- Razonamiento visoespacial: 78,38 % en tarea de pointing 2D.
- Capacidades VLM generales preservadas tras el RL: 73,25 % de media en 16 benchmarks, con 0,0 % de fuga de JSON (JSON leakage) en dichos benchmarks.
- Ejecución de tareas de manipulación en entornos LIBERO (Spatial, Object, Goal, Long) y robustez ante perturbaciones OOD (LIBERO-Plus, LIBERO-Pro).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible explícitamente; el modelo opera en bucle cerrado de evaluación robótica multi-turno.
- Capacidades multilingües: no disponible.

## Casos de uso

- Manipulación robótica de mesa en bucle cerrado: el modelo recibe la observación visual y el estado de la tarea y emite consignas ΔEEF en JSON que un controlador de bajo nivel ejecuta; su 99,15 % en LIBERO-2000 lo hace adecuado para prototipos de pick-and-place y apilado.
- Generalización ante perturbaciones: con un 89,71 % en LIBERO-Plus (7 perturbaciones OOD) y un 78,11 % en LIBERO-Pro, sirve para entornos donde cambian iluminación, posiciones de objetos o distracciones respecto al entrenamiento.
- Despliegue en hardware de consumo: el stack de servicio de un solo GPU (RTX 5090D) y la integración con vLLM permiten montar un banco de pruebas robótico sin clúster dedicado.
- Investigación en VLA: al no modificar el backbone ni el vocabulario, es una base limpia para estudiar cómo el RL multi-turno afecta a las capacidades VLM generales (retención del 73,25 % frente al base).
- Inferencia de baja latencia en producción: el modo Fast con prefill controlado evita generar la CoT y reduce el coste por paso de control cuando el razonamiento explícito no es necesario.
- Evaluación comparativa de políticas robóticas: los scripts de evaluación cerrada sobre LIBERO permiten reproducir los resultados y comparar contra otros checkpoints de la colección SPAR.
- Análisis de razonamiento cinemático: la CoT compacta y estructurada facilita auditar por qué el modelo propone una trayectoria concreta antes de ejecutarla.

## Benchmarks y rendimiento

| Benchmark | SPAR-9B-RL-LIBERO-Think |
|---|---|
| LIBERO-2000 overall | 99,15 % (1.983 / 2.000) |
| LIBERO Spatial | 99,4 % |
| LIBERO Object | 100,0 % |
| LIBERO Goal | 99,6 % |
| LIBERO Long | 97,6 % |
| LIBERO-Plus (7 perturbaciones OOD) | 89,71 % |
| LIBERO-Pro (4 perturbaciones OOD) | 78,11 % |
| 16 benchmarks VLM (59.214 muestras) | 73,25 % (+5,09 pp vs. base, gana 15/16) |
| Pointing 2D | 78,38 % |
| Fuga de JSON en benchmarks VLM | 0,0 % |

No se han publicado en la información disponible resultados comparativos frente a otros modelos concretos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 9.409.813.744 parámetros en bfloat16 (2 bytes por parámetro) se requieren aproximadamente 18,8 GB solo para los pesos, más overhead de caché KV y activaciones.
- GPU recomendadas: RTX 5090D para el stack de servicio de un solo GPU indicado por el autor; también válido en A100/H100 para servir con vLLM.
- GPU de consumo: el repo ocupa 18,8 GB, por lo que en bfloat16 encaja ajustadamente en GPUs con 24 GB o más; no se confirma soporte de cuantización en la información disponible.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype bfloat16 --enable-prefix-caching --max-model-len 32768`) y el motor de servicio de un solo GPU del repositorio SPAR. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAR-9B-RL-LIBERO-Think | 9,41 B | 32.768 | VLA nativo sobre Qwen3.5-9B, RL multi-turno LIBERO | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | VLM generalista | no disponible | Hugging Face |
| SPAR-9B-CoSFT (etapa previa) | ~9 B | no disponible | VLA con SFT de CoT compacta | Apache 2.0 | Colección SPAR en Hugging Face |

No se dispone de datos de benchmarks de alternativas externas en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- El checkpoint está especializado en tareas LIBERO; su rendimiento fuera de ese dominio (robots reales, otras morfologías, otras tareas) no está documentado.
- La evaluación es en simulación (LIBERO, LIBERO-Plus, LIBERO-Pro); no se aportan resultados en hardware físico.
- El modo Think añade latencia por la generación de la CoT (~22 tokens); el modo Fast requiere un prefill exacto hasta los dos puntos de la coordenada para que la tokenización BPE de números negativos coincida con el entrenamiento, lo que es un punto frágil de integración.
- El anclaje KL (beta_KL = 0,01) limita la deriva respecto al SFT, pero el modelo puede degradar capacidades VLM no cubiertas por los 16 benchmarks reportados.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación en consignas JSON: no cuantificado; el autor reporta 0,0 % de fuga de JSON en benchmarks VLM, pero no en control.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales del proyecto SPAR ni de Qwen3.5-9B más allá de las heredadas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/manyuan97/SPAR-9B-RL-LIBERO-Think
- Página del proyecto: https://manyuan97.github.io/spar/
- Informe técnico: https://github.com/manyuan97/spar/blob/main/assets/paper/SPAR_Technical_Report.pdf
- Repositorio GitHub: https://github.com/manyuan97/spar
- Colección SPAR en Hugging Face: https://huggingface.co/collections/manyuan97/spar-6b1aea59cad86fb813852a13
