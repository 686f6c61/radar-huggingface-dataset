# Kalarislabs/Bujji-SFT-BF16

## Resumen

Bujji-SFT-BF16 es el checkpoint intermedio de Bujji, un modelo de decisión calibrado desarrollado por Kalaris Labs que toma como base el modelo mixto google/gemma-4-26B-A4B-it. Se trata de la etapa supervisada (SFT) del entrenamiento de Bujji-26B-A4B-BF16, antes de la fase de GRPO, y se distribuye en pesos BF16 fusionados. Su propósito es emitir decisiones con probabilidades calibradas (softmax sobre los logits del siguiente token tras un prompt que termina en `Decision: [`), con umbrales de escalado por defecto de 0,72 y 0,85 para decisiones críticas de seguridad.

El modelo combina una arquitectura de mezcla de expertos (MoE) con 25,8 mil millones de parámetros totales, heredada de Gemma 4, y un entrenamiento LoRA sobre 77.099 filas descontaminadas procedentes de dos conjuntos de datos propios de Kalaris Labs. Su relevancia radica en que se publica pese a que, según las mediciones internas del autor, la fase posterior de GRPO no mejora claramente al checkpoint supervisado en el índice de decisión, y presenta menor error de calibración (ECE de 0,0352 frente a 0,0567).

Es un modelo solo en inglés, orientado a tareas de decisión y abstención (cuándo llamar a una herramienta), no a generación abierta, y sus resultados han sido replicados únicamente por el equipo del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre la base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | No disponible (etiqueta del modelo base "A4B" sugiere en torno a 4 mil millones activos, pero no se ha confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (exportacion FP8/NVFP4 no disponible para este checkpoint) |
| Idiomas soportados | Ingles (unico idioma evaluado) |
| Licencia | Gemma |
| Formato de pesos | Safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mezcla de expertos de google/gemma-4-26B-A4B-it. El ajuste fino se realizó mediante LoRA supervisado durante una época y posteriormente se fusionó en pesos BF16. Se entrenaron 974.561.280 parámetros, el 3,64 % del total, correspondientes a las proyecciones q, k, v y o de la atención y a las proyecciones de los expertos enrutados. El entrenamiento duró 352 pasos y se ejecutó en una única GPU RTX PRO 6000 durante 3 horas y 43 minutos de tiempo de entrenador (3 horas y 51 minutos incluyendo la fusión y la subida).

Los datos son 77.099 filas descontaminadas procedentes de Kalarislabs/Bujji-Stage1-SFT (51.438) y Kalarislabs/Bujji-Stage1_5-Calibration (25.661). Las pérdidas finales son de 0,3499 de media en entrenamiento y 0,0394 en evaluación, con una precisión de token del 98,85 %. El uso previsto es de decisión en un solo paso con salida de probabilidad calibrada: el prompt termina en `Decision: [` y se aplica softmax sobre los logits de los dígitos de opción. No hay temperatura ajustada (T = 1,0). Este checkpoint no ha pasado por la ejecución de tres semillas del Decision Index, ni por la suite de 12 benchmarks, ni por DecideBench.

## Capacidades

- Decisión de opción múltiple con salida de probabilidades calibradas (softmax sobre logits de opción).
- Abstención en decisiones no seguras: umbrales de escalado por defecto de 0,72 y 0,85 en contextos críticos de seguridad.
- Calibración de confianza integrada (mejora de ECE de 0,2035 a 0,0352 frente al checkpoint de partida en la ejecución A).
- Pilar When2Call (cuándo invocar una herramienta o llamar a una función) con una puntuación de 71,65 en la ejecución A.
- Pilar EvalSafe con 73,52 en la ejecución A.
- Razonamiento tipo "system-1": respuestas de un solo paso, sin cadena de pensamiento explícita documentada.
- Soporte multilingüe: solo inglés evaluado.
- No hay功能区 documentada de visión, audio ni tool calling generativo; la etiqueta image-text-to-text del Hub proviene de la model card base de Gemma 4, pero no está confirmada para este checkpoint.

## Casos de uso

- Enrutamiento de decisiones con escalado humano: el modelo emite una probabilidad de opción y se utiliza el umbral de 0,72 (o 0,85) para escalar automáticamente los casos de baja confianza a revisión manual, lo que permite auditar la confianza del sistema.
- Filtrado de moderación y seguridad: clasificar contenidos en categorías de riesgo con probabilidades calibradas, aprovechando el pilar EvalSafe (73,52) y los umbrales críticos de 0,85.
- Decisión de invocar herramientas en agentes: con el pilar When2Call (71,65), decidir en pipelines de agentes cuándo lanzar una llamada a API o función frente a responder directamente.
- Selección entre modelos o pipelines en producción: clasificar consultas para asignarlas a un enrutador de modelo (pequeño, grande o humano) con probabilidades que permiten aplicar umbrales operativos.
- Diagnóstico y triaje en servicios de soporte: con el prompt terminado en `Decision: [` y opciones numéricas, clasificar tickets en colas o prioridades con una probabilidad asociada.
- Investigación sobre calibración de MoE: este checkpoint sirve como referencia "solo SFT" para comparar con la fase GRPO en estudios de calibración y ablaciones reproductibles, dado que el autor documenta que el GRPO no mejoró claramente el índice de decisión.
- Evaluación de consistencia de opciones: análisis de la tasa de inversión de orden de opción (1,67 % frente a 0,83 % en Bujji) para estudiar sensibilidad al orden de las respuestas.

## Benchmarks y rendimiento

| Conjunto retenido (1.256 elementos) | Run A: checkpoint inicial | Run A: Bujji-SFT-BF16 | Run B: checkpoint inicial | Run B: Bujji (tras GRPO) |
|---|---:|---:|---:|---:|
| Decision Index proxy v2.1 | 84,30 | 86,58 (+2,28) | 83,49 | 85,74 (+2,25) |
| Accuracy | 77,79 % | 84,00 % | 77,55 % | 84,08 % |
| Mean Brier score (menor es mejor) | 0,2093 | 0,1082 | 0,2112 | 0,1133 |
| ECE (menor es mejor) | 0,2035 | 0,0352 | 0,2058 | 0,0567 |
| Tasa de inversión por orden de opción | 0,00 % | 1,67 % | 0,00 % | 0,83 % |
| Pilar When2Call | 44,46 | 71,65 | 44,46 | 73,32 |
| Pilar EvalSafe | 70,74 | 73,52 | 70,74 | 74,21 |
| Pilar HLE | 84,51 | 88,10 | 81,03 | 81,36 |

Nota: el checkpoint inicial (no afinado) no obtuvo la misma puntuación en las dos ejecuciones (proxy 84,30 frente a 83,49; HLE 84,51 frente a 81,03), por lo que cada modelo se compara con el punto de partida de su propia ejecución. Los resultados de Bujji se han ajustado con su temperatura (T* = 0,981511); este checkpoint no. No hay resultados publicados de MMLU, HumanEval o GSM8K para este checkpoint.

## Requisitos de hardware

- Pesos en BF16 de 25,8 mil millones de parámetros: tamaño del repositorio de 51,6 GB, lo que requiere aproximadamente 52 GB de VRAM (más overhead de KV cache) en BF16.
- GPUs recomendadas: A100 80 GB, H100 80 GB, RTX PRO 6000 (usada en el entrenamiento con LoRA) y configuraciones de 80 GB para inferencia completa en BF16.
- Consumer GPU: no cabe en RTX 4090 de 24 GB en BF16 sin cuantización; no hay exportaciones FP8 ni NVFP4 publicadas para este checkpoint, por lo que no se dispone de una ruta cuantizada oficial.
- Opciones de despliegue: librería transformers (etiqueta confirmed en el Hub); no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles. Solo se conoce el tiempo de entrenamiento (3 h 43 min en una RTX PRO 6000 para 352 pasos con LoRA, no comparable a inferencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index proxy | Accuracy | ECE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Bujji-SFT-BF16 (este) | 25,8 B (MoE) | No disponible | 86,58 (Run A) | 84,00 % | 0,0352 | Gemma | BF16 en HF |
| Bujji-26B-A4B-BF16 (tras GRPO) | 25,8 B (MoE) | No disponible | 85,74 (Run B) | 84,08 % | 0,0567 | Gemma | BF16, FP8, NVFP4 en HF |
| Bujji original | No disponible | No disponible | No disponible | No disponible | No disponible | Gemma | HF |
| Modelos de decisión alternativos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación solo puede hacerse entre los checkpoint de la propia familia Bujji, porque el autor no aporta comparativas con otros modelos de decisión de la misma categoría.

## Limitaciones y advertencias

- Todas las cifras proceden de ejecuciones internas de Kalaris Labs y no han sido reproducidas por terceros.
- La comparación con Bujji se basa en un único conjunto retenido evaluado en dos ejecuciones distintas, lo que introduce inconsistencia entre ejecuciones del checkpoint inicial.
- Solo se ha evaluado en inglés; el rendimiento en otros idiomas es desconocido.
- Este checkpoint no ha pasado por la suite de 12 benchmarks, la ejecución de tres semillas del Decision Index ni DecideBench; los resultados de otras páginas de Bujji no le son aplicables.
- No hay exportaciones FP8 ni NVFP4, lo que limita el despliegue en GPU consumer.
- No hay temperatura ajustada (T = 1,0), por lo que la calibración debe aplicarse tal cual, sin reescalado.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- La etiqueta image-text-to-text y el resto de funcionalidades multimodal proceden de la model card base y no están confirmadas para este checkpoint.
- La arquitectura MoE presenta riesgo de alucinación y de sobreconfianza en categorías fuera de la distribución de entrenamiento; la salida calibrada ayuda pero no elimina el riesgo.
- Es un modelo orientado a decisión y abstención, no a generación abierta de texto: usarlo fuera de ese flujo puede degradar su utilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Kalarislabs/Bujji-SFT-BF16
- Hub de modelos Bujji: https://huggingface.co/Kalarislabs/Bujji
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Bujji-26B-A4B-BF16: https://huggingface.co/Kalarislabs/Bujji-26B-A4B-BF16
- Dataset Bujji-Stage1-SFT: https://huggingface.co/datasets/Kalarislabs/Bujji-Stage1-SFT
- Dataset Bujji-Stage1_5-Calibration: https://huggingface.co/datasets/Kalarislabs/Bujji-Stage1_5-Calibration
- Repositorio de código: https://github.com/KalarisLabs/bujji-decision-model
- Resultados de evaluación: https://github.com/KalarisLabs/bujji-decision-model/tree/main/results
- Informe técnico: https://huggingface.co/Kalarislabs/Bujji/blob/main/Bujji_Technical_Report.pdf
- Sitio web de Kalaris Labs: https://kalarislabs.com
