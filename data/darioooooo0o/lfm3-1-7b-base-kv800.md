# darioooooo0o/LFM3-1.7B-Base-KV800

## Resumen

LFM3-1.7B-Base-KV800 es un adaptador LoRA publicado por el usuario independiente darioooooo0o sobre el modelo base LiquidAI/LFM3-1.7B-Base. No se trata de un modelo nuevo, sino de un complemento (adapter) que acompaña a una implementación externa de caché KV comprimida denominada "800h", alojada en el repositorio riceharvest/lfm3-kv800. El objetivo es reducir el coste de memoria de la caché KV de 12.288 bytes por token a unos 800 bytes por token, es decir, un factor de aproximadamente 15x, sin reentrenar el modelo base.

La motivación declarada es facilitar el ajuste fino con aprendizaje por refuerzo (estilo GRPO) en hardware de consumo: como las rollouts de RL están limitadas por la memoria de la caché KV y no por el cómputo, comprimir esa caché permite mantener muchas más secuencias concurrentes en una sola GPU. El autor reporta que en una Intel Arc Pro B70 de 32 GB se pasan de 27 secuencias de 32K tokens con vLLM estándar a 398 secuencias con la caché 800h.

El adaptador incluido en este repositorio es una LoRA de "recuperación" entrenada con la caché comprimida activa durante el forward de entrenamiento, con el fin de cerrar parte de la brecha de calidad que introduce la compresión. El modelo base LFM3-1.7B-Base tiene 1.700 millones de parámetros y una arquitectura híbrida con capas convolucionales cortas y ventanas deslizantes que ya reducen el estado por secuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LFM3-1.7B-Base (modelo base híbrido: 24 capas, 13 convoluciones cortas, 5 ventanas deslizantes de 256 tokens, 6 capas con caché creciente) |
| Parametros totales | 1.700 millones (modelo base); el adaptador LoRA es un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens en los escenarios medidos (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | No disponible para el adaptador; la caché KV comprimida usa un formato de ~800 bytes/token (cuantización de caché KV, no de pesos) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio no contiene pesos completos del modelo, sino un adaptador LoRA en safetensors que se aplica sobre LiquidAI/LFM3-1.7B-Base mediante PEFT. El modelo base es un transformer híbrido de 24 capas en el que 13 capas son convoluciones cortas y 5 son ventanas deslizantes de 256 tokens, por lo que mantienen un estado fijo y pequeño independientemente de la longitud del contexto; solo 6 capas acumulan una caché que crece con la secuencia, y es sobre esas donde actúa la compresión 800h.

El adaptador de recuperación se entrenó con la caché comprimida presente en el bucle de entrenamiento (hook `lfm3_kv800.train`), de modo que el modelo aprende a operar con la representación KV cuantizada. Según la model card, se trata de una prueba de 3,5 minutos que cierra aproximadamente el 40 % de la brecha de calidad respecto al modelo sin compresión. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO sobre el adaptador.

La innovación técnica principal no reside en el adaptador en sí, sino en el sistema que lo acompaña: kernels de decodificación en SYCL (Intel XMX), Triton y torch puro, un plugin de vLLM para servir con la caché 800h y un hook de entrenamiento que garantiza que el muestreador y el entrenador calculan las mismas probabilidades, evitando el desajuste off-policy que degrada el RL.

## Capacidades

- Generación de texto sobre el modelo base LFM3-1.7B-Base; el adaptador no añade capacidades nuevas, sino que adapta el modelo a la caché comprimida.
- Entrenamiento y ajuste fino con SFT y RL (estilo GRPO) usando la caché 800h dentro del forward de entrenamiento.
- Inferencia de contexto largo (32K tokens) con una huella de memoria de caché KV muy reducida.
- Servido mediante vLLM con plugin específico (`vllm serve` o `LLM()`), incluyendo modo multiproceso.
- Compatibilidad con kernels en SYCL para Intel XMX, Triton y torch puro; paridad verificada en CPU y NVIDIA T4.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Ajuste fino con RL en una sola GPU: el adaptador y el hook permiten ejecutar GRPO con lotes grandes de rollouts en tarjetas de 24-32 GB, reduciendo el tiempo por paso de aproximadamente 39 minutos a unos 3,3 minutos según las cifras derivadas del autor.
- SFT de tareas específicas con caché comprimida: entrenar con `patch_for_training(model, mode="800h")` enseña al modelo a trabajar con la caché barata mientras aprende la tarea objetivo.
- Servido de contexto largo en producción: con 398 secuencias concurrentes de 32K tokens en una Arc Pro B70 de 32 GB, es adecuado para atender muchos documentos o repositorios largos en paralelo.
- Evaluación de agentes multi-turno: las trazas de razonamiento largas caben en memoria sin agotar la GPU, lo que facilita experimentar con agentes que mantienen contexto extenso.
- Investigación en compresión de caché KV: sirve como banco de pruebas reproducible para comparar kernels SYCL, Triton y torch y medir el impacto en calidad (needles, rollouts).
- Prototipado educativo o de laboratorio: al caber en una sola GPU de consumo, permite iterar sobre funciones de recompensa y ver el efecto el mismo día.

## Benchmarks y rendimiento

| Metrica | Antes (0.1.0) | Despues (0.1.1) |
|---|---|---|
| Needles (chunk 2048) | 88/96 | 91/96 |
| Needles (chunk 8192) | 79/96 | 88/96 |
| Rollouts (chunk 2048) | 28/32 | 30/32 |
| Rollouts (chunk 8192) | 28/32 | 31/32 |

| Metrica de capacidad | vLLM estandar | Cache 800h |
|---|---|---|
| Secuencias concurrentes a 32K (32 GB) | 27 | 398 |
| Throughput medido a 32K | 431 tok/s | 5.124 tok/s |
| Estado por secuencia a 32K | ~680 MB | ~50 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.7B con LoRA entrena cómodamente junto al muestreador en una GPU de 24-32 GB; el estado por secuencia a 32K con 800h es de unos 50 MB frente a unos 680 MB sin compresión.
- GPU recomendadas: Intel Arc Pro B70 (probado), NVIDIA T4 (paridad de kernels verificada, sin optimizar); previsiblemente A100, H100 y RTX 4090 funcionan con los fallbacks Triton/torch, aunque no se han publicado medidas en ellas.
- Cabe en GPU de consumo: sí, en tarjetas de 24-32 GB como la propia Arc Pro B70; en GPUs de 16 GB el número de secuencias concurrentes sería menor.
- Opciones de despliegue: vLLM 0.32 con el plugin `lfm3_kv800.plugin` (probado en modo multiproceso); kernels SYCL, Triton y torch puro desde el repositorio GitHub.
- Latencia y throughput: 5.124 tok/s agregados con 398 secuencias a 32K en una Arc Pro B70; 431 tok/s con la configuración estándar de 27 secuencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Base-KV800 | 1.7B (base) + LoRA | 32K medido | Compresión de caché KV (~800 B/token) | lfm1.0 | Hugging Face + GitHub |
| LiquidAI/LFM3-1.7B-Base | 1.7B | No disponible | Modelo base sin compresión | lfm1.0 | Hugging Face |
| Alternativas de compresión KV (p. ej. H2O, StreamingLLM) | Depende del modelo | Variable | Compresión o poda de caché KV | Variable | Papers y repos |

No se dispone de comparativas de rendimiento frente a otros esquemas de compresión de caché KV en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no incluye los pesos base; es necesario descargar LiquidAI/LFM3-1.7B-Base por separado y cargarlo con PEFT.
- La versión 0.1.0 tenía un bug en la integración con vLLM que corrompía claves y valores a partir del token 384 en la capa 10; debe usarse la 0.1.1 o superior.
- La compresión de caché introduce pérdida de calidad: el adaptador de recuperación solo cierra aproximadamente el 40 % de la brecha en una prueba de 3,5 minutos.
- Los kernels solo están optimizados para Intel Arc Pro B70; en NVIDIA funcionan pero sin ajuste de rendimiento.
- El modelo base es un modelo base sin ajuste de chat ni de seguridad, por lo que puede generar contenido inapropiado o sesgado si no se alinea con SFT propio.
- Riesgo de alucinación inherente a un modelo de 1.7B; no se han publicado evaluaciones de sesgo ni de robustez.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento multilingüe.
- Licencia lfm1.0: es necesario revisar sus términos antes de un uso comercial, ya que se etiqueta como "other".
- Las cifras de throughput y capacidad no se volvieron a medir tras el arreglo 0.1.1 según la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/darioooooo0o/LFM3-1.7B-Base-KV800
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Repositorio GitHub: https://github.com/riceharvest/lfm3-kv800
- Paper de referencia (arXiv 2402.02750): https://arxiv.org/abs/2402.02750
- Paper de referencia (arXiv 2404.00456): https://arxiv.org/abs/2404.00456
- Paper de referencia (arXiv 2309.17453): https://arxiv.org/abs/2309.17453
- Paper de referencia (arXiv 2406.03482): https://arxiv.org/abs/2406.03482
