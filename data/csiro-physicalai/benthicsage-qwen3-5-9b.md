# CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B

## Resumen
BenthicSage-Qwen3.5-9B es un modelo vision-lenguaje especializado en análisis de imágenes bentónicas (fondos marinos, arrecifes de coral) desarrollado por CSIRO-PhysicalAI. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-9B sobre el conjunto de entrenamiento de Benthic-VLBench, un benchmark alineado con el esquema de clasificación CATAMI v1.4 que cubre seis tareas de monitorización bentónica: identificación de hábitat, cobertura bentónica, presencia de organismos, detección de fauna, salud coralina e identificación de corales.

El modelo resuelve un problema concreto: los modelos vision-lenguaje generales no han aprendido el esquema taxonómico CATAMI, de modo que sin entrenamiento específico rara vez devuelven rutas de etiquetas válidas. BenthicSage corrige esto mediante un ajuste LoRA multi-tarea que permite al modelo responder preguntas estructuradas sobre imágenes de arrecifes con etiquetas conformes a CATAMI. Con 9.409.813.744 parámetros y pesos en bf16, es relevante ahora porque ofrece una alternativa open source (licencia Apache 2.0) para automatizar tareas de ecología marina que tradicionalmente requieren anotación manual experta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-9B (transformer con codificador de visión y modelo de lenguaje); detalles internos de la arquitectura base no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 10.240 tokens en entrenamiento; servicio con `--max-model-len 20480` en vLLM |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos merged en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos merged en bf16) |

## Arquitectura y entrenamiento
BenthicSage-Qwen3.5-9B parte de Qwen/Qwen3.5-9B, un modelo vision-lenguaje que combina un codificador de visión con un modelo de lenguaje transformer. El ajuste se realizó con LoRA de rango 16 y alpha 32, dropout 0.05, aplicado a todas las capas lineales del modelo de lenguaje y del codificador de visión, manteniendo congelado el proyector. La optimización usó 3 épocas, tasa de aprendizaje 1e-4, schedule coseno con 3% de warm-up, batch global de 32 sobre 2 GPU, precisión bf16 y semilla 42.

El entrenamiento empleó 42.526 peticiones del split de entrenamiento de Benthic-VLBench (peticiones de cobertura bentónica y peticiones agrupadas de múltiples preguntas). Las imágenes se redujeron a un máximo de 524.288 píxeles, las secuencias se limitaron a 10.240 tokens y el modo de razonamiento (etiquetas think) se mantuvo desactivado. El framework utilizado fue LLaMA-Factory con la configuración `configs/train/vlb_q35_9b.yaml`. El repositorio distribuye los pesos merged en bf16, listos para servir con vLLM.

## Capacidades
- Generación de texto y razonamiento visual sobre imágenes de fondos marinos.
- Clasificación alineada con CATAMI v1.4 en seis tareas: identificación de hábitat, cobertura bentónica, presencia de organismos, detección de fauna, salud coralina e identificación de corales.
- Respuestas estructuradas en JSON cuando la petición lo solicita (por ejemplo, `{"present": true}` o `{"present": false}`).
- Detección de fauna con localización (evaluada con F1 a IoU 0.5) y conteo de organismos.
- Conversación de un turno con imagen primero y texto de petición después, según el formato documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Modo de pensamiento (etiquetas think): disponible en el modelo base, pero desactivado durante entrenamiento e inferencia recomendada.

## Casos de uso
- Monitorización de arrecifes de coral: el modelo clasifica imágenes submarinas en categorías CATAMI (hábitat, cobertura, presencia de organismos) con una precisión de 0,818 en identificación de hábitat, lo que permite procesar lotes de imágenes de transectos sin anotación manual.
- Evaluación de salud coralina: a partir de una imagen y una pregunta estructurada, el modelo devuelve el estado de salud del coral, útil en programas de seguimiento de blanqueamiento y enfermedades.
- Detección y conteo de fauna bentónica: el modelo localiza organismos (F1 de 0,303 a IoU 0.5 y MAE de conteo de 0,651) para estimar abundancias en estudios de biodiversidad.
- Cobertura bentónica a nivel grueso y fino: con precisión de 0,792 en nivel mayor y 0,480 en nivel fino, sirve para informes preliminares de cobertura que después se refinan manualmente.
- Integración en pipelines de investigación: mediante la API compatible con OpenAI de vLLM, se puede conectar a flujos de procesamiento por lotes que consumen imágenes de campañas de buceo o vehículos submarinos.
- Educación y formación en ecología marina: el modelo responde preguntas sobre imágenes de arrecifes con etiquetas CATAMI, útil como herramienta de apoyo en laboratorios docentes.
- Validación de anotaciones: el modelo puede usarse como segunda opinión para contrastar etiquetas de anotadores humanos en conjuntos de datos bentónicos.

## Benchmarks y rendimiento
Resultados en el split de test de Benthic-VLBench (estimaciones puntuales con intervalos bootstrap del 95%, 10.000 remuestreos; Z0 es el modelo base sin ajuste con las mismas peticiones):

| Tarea | Métrica | BenthicSage | Base zero-shot (Z0) |
|---|---|---|---|
| Identificación de hábitat | accuracy | 0.818 [0.782, 0.852] | 0.006 [0.000, 0.015] |
| Identificación de hábitat | macro-F1 | 0.828 [0.786, 0.866] | 0.027 [0.000, 0.069] |
| Cobertura bentónica | accuracy, nivel mayor | 0.792 [0.750, 0.828] | 0.000 [0.000, 0.000] |
| Cobertura bentónica | accuracy, nivel fino | 0.480 [0.404, 0.559] | 0.000 [0.000, 0.000] |
| Cobertura bentónica | macro-F1, nivel mayor | 0.507 [0.467, 0.543] | 0.000 [0.000, 0.000] |
| Cobertura bentónica | macro-F1, nivel fino | 0.321 [0.285, 0.352] | 0.000 [0.000, 0.000] |
| Presencia de organismos | balanced accuracy | 0.860 [0.828, 0.891] | 0.696 [0.661, 0.729] |
| Presencia de organismos | macro-F1 | 0.852 [0.795, 0.880] | 0.621 [0.549, 0.670] |
| Detección de fauna | F1 a IoU 0.5 | 0.303 [0.236, 0.381] | 0.225 [0.165, 0.293] |
| Detección de fauna | MAE de conteo (menor es mejor) | 0.651 [0.509, 0.818] | 0.970 [0.776, 1.202] |
| Salud coralina | estado de salud | no disponible (datos truncados en la información proporcionada) | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 9.409.813.744 parámetros en bf16, el peso del modelo ronda los 18,8 GB (tamaño del repositorio), por lo que se necesita al menos ~20 GB de VRAM más overhead para el codificador de visión y el contexto.
- GPU recomendadas: no disponible; el entrenamiento se realizó con 2 GPU (modelo no especificado). Para inferencia en bf16 se requiere una GPU con 24 GB o más (por ejemplo, RTX 4090, A100, H100).
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) con bf16 y contexto moderado; no confirmado en la información.
- Opciones de despliegue: vLLM 0.27.1 (configuración de referencia en `scripts/serve_vllm.sh`), con `--max-model-len 20480`, `--limit-mm-per-prompt '{"image":1}'` y `--trust-remote-code`. Otras opciones (llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Benthic-VLBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage-Qwen3.5-9B | 9.409.813.744 | hasta 10.240 en entrenamiento; 20.480 en servicio | accuracy hábitat 0.818; balanced accuracy organismos 0.860; F1 fauna 0.303 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base zero-shot) | 9.409.813.744 | no disponible | accuracy hábitat 0.006; balanced accuracy organismos 0.696; F1 fauna 0.225 | no disponible en la información | Hugging Face |
| Otros modelos de la colección BenthicSage | no disponible | no disponible | no disponible | Apache 2.0 (según la colección) | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (visión-lenguaje para ecología bentónica) en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el modelo está entrenado solo con datos de Benthic-VLBench, por lo que puede generalizar mal a otras regiones, condiciones de iluminación o esquemas taxonómicos distintos de CATAMI.
- Riesgo de alucinación: el modelo base sin ajuste rara vez devuelve rutas CATAMI válidas (puntuaciones cercanas a cero), lo que indica que el modelo ajustado depende fuertemente del formato de petición; fuera de ese formato puede producir etiquetas incorrectas.
- Limitaciones de contexto o idioma: solo inglés; contexto de entrenamiento de 10.240 tokens; una sola imagen por petición en la configuración recomendada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales no detalladas en la información.
- Caveats para producción: el rendimiento en cobertura bentónica a nivel fino es bajo (accuracy 0.480, macro-F1 0.321) y la detección de fauna tiene F1 de 0.303 a IoU 0.5; se recomienda supervisión humana en tareas de alta precisión. El modo de pensamiento (etiquetas think) debe permanecer desactivado para reproducir los resultados del paper. Los resultados de salud coralina no están disponibles en la información proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/CSIRO-PhysicalAI/BenthicSage-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Página del proyecto: https://bingqingzhang.github.io/BenthicSage/
- Código: https://github.com/bingqingzhang/BenthicSage
- Dataset: https://huggingface.co/datasets/CSIRO-PhysicalAI/Benthic-VLBench
- Paper: https://arxiv.org/abs/2612.23650
- Colección de modelos: https://huggingface.co/collections/CSIRO-PhysicalAI/benthicsage-6b1f75e509012bdd9f60c03d
