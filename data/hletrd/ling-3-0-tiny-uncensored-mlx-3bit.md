# hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-3bit es una cuantización nativa de 3 bits del modelo Ling-3.0-tiny-Uncensored, publicada por el usuario hletrd en Hugging Face. Se trata de una conversión orientada a `mlx-lm`, el framework de Apple para ejecutar modelos en silicio unificado (chips de la serie M), lo que la hace especialmente relevante para desarrolladores que quieren ejecutar un modelo MoE de casi 8.000 millones de parámetros en un Mac sin GPU dedicada.

El modelo subyacente emplea una arquitectura híbrida denominada `bailing_hybrid` con mezcla de expertos (MoE), según las etiquetas de la model card, y ha sido sometido a un proceso de "abliteration" que elimina las capas de rechazo, dando lugar a una variante sin censura. La cuantización reduce el repositorio a 4,1 GB (4,06 GB de pesos efectivos), lo que permite su despliegue en memoria unificada de equipos de consumo.

La relevancia actual reside en la técnica de cuantización empleada: Group-OBS de dos pasadas con Full-Hessian y refit Gauss-Seidel, que según las mediciones del autor reduce la divergencia KL un 29,37 % frente a la cuantización RTN estándar de mlx-lm del mismo tamaño. Es, por tanto, un ejemplo de cuantización de precisión extrema aplicada a un MoE, un escenario tradicionalmente problemático por la sensibilidad de los expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrida (`bailing_hybrid`) |
| Parametros totales | 7.893.392.800 (7,89 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (expertos MoE enrutados, g64 affine) y 8 bits (atención, expertos compartidos, capa densa 0, embeddings y `lm_head`, g64 affine) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX affine, `group_size=64`) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como `bailing_hybrid`, una arquitectura que combina atención con mezcla de expertos. La cuantización se aplica de forma selectiva: los expertos enrutados (`switch_mlp`) se comprimen a 3 bits con grupo de 64, mientras que los componentes críticos para la estabilidad numérica (atención, expertos compartidos, capa densa 0, embeddings y `lm_head`) se mantienen en 8 bits. Esta estrategia de precisión mixta es habitual en cuantizaciones agresivas de MoE, ya que los expertos enrutados toleran mejor el error de cuantización que las capas de proyección de atención.

El proceso de cuantización emplea Group-OBS de dos pasadas con Full-Hessian y un refit exacto de escala y sesgo mediante Gauss-Seidel. El autor reporta que esta técnica reduce la divergencia KL media un 29,37 % frente a la cuantización RTN (round-to-nearest) estándar de mlx-lm del mismo tamaño (0,144959 frente a 0,205248). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. El proceso de abliteración del modelo base tampoco está documentado en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Ling-3.0-tiny-Uncensored.
- Modo sin censura: la abliteración elimina los mecanismos de rechazo, por lo que el modelo responde a peticiones que otros modelos rechazarían.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (visión, audio, modo thinking): no disponible.

## Casos de uso

- Inferencia local en Mac con silicio Apple: el formato MLX nativo permite ejecutar el modelo con `mlx-lm` aprovechando la memoria unificada de los chips M1/M2/M3/M4, sin necesidad de GPU dedicada ni de capas de compatibilidad.
- Experimentación con cuantización extrema: investigadores que estudien el impacto de la cuantización a 3 bits en arquitecturas MoE pueden usar este modelo como referencia reproducible frente a la versión RTN estándar.
- Generación de texto creativo sin restricciones: la abliteración permite usar el modelo para escritura de ficción, guiones o contenido que otros modelos rechazarían por sus capas de seguridad.
- Prototipado rápido de asistentes conversacionales: al ocupar solo 4,06 GB, cabe en equipos con 16 GB de memoria unificada, lo que facilita iterar sobre prompts y flujos conversacionales sin infraestructura cloud.
- Evaluación comparativa de técnicas de cuantización: las métricas de KL publicadas (WikiText-2, Chat, Held-out) permiten reproducir y comparar el método Group-OBS frente a alternativas en un MoE real.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles donde no se permite enviar prompts a APIs externas.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL frente al modelo base en BF16, evaluadas en `mlx-lm 0.32.2`. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Build | Tamano | KL WikiText-2 (top-1) | KL Chat (top-1) | KL Held-out (top-1) | KL media | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 | 6/7 |
| MLX 6-bit (OBS) | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 | 6/7 |
| MLX 4-bit (OBS) | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 | 6/7 |
| MLX 3-bit (OBS) | 4,06 GB | 0,199801 (81,86 %) | 0,097943 (87,61 %) | 0,137134 (83,28 %) | 0,144959 | 6/7 |

La build de 3 bits logra una KL media de 0,144959, un 29,37 % inferior a la RTN estándar de mlx-lm del mismo tamaño (0,205248), y mantiene 6 de 7 respuestas correctas en la comprobación de runtime real.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 4,1 GB para los pesos en 3 bits, más overhead de activaciones y caché KV; en la práctica, un equipo con 8 GB de memoria unificada puede ejecutarlo, y 16 GB ofrece margen holgado.
- GPU recomendadas: chips de Apple con silicio unificado (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA o AMD, ya que el formato es MLX nativo.
- Cabe en GPU de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada; no es compatible con GPUs consumer de NVIDIA/AMD sin reconversión.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 o superior, según las pruebas del autor). No es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión de formato.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-3bit | 7,89 B (MoE) | no disponible | 3/8 bits MLX | MIT | Hugging Face, `mlx-lm` |
| Ling-3.0-tiny-Uncensored (base) | 7,89 B (MoE) | no disponible | BF16 | MIT | Hugging Face |
| Modelos MoE de ~8 B en formato GGUF | variable | variable | 3-8 bits | variable | llama.cpp, Ollama |

La comparación directa con alternativas de la misma categoría (MoE de ~8 B cuantizados a 3 bits) no está disponible en la información proporcionada. El punto de referencia más cercano es la propia versión BF16 del modelo base, frente a la cual la cuantización de 3 bits pierde aproximadamente entre un 13 % y un 18 % de precisión top-1 según el conjunto de evaluación.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada notablemente la fidelidad: la precisión top-1 cae a 81,86 % en WikiText-2 y la KL media es 17 veces superior a la de la build de 8 bits (0,144959 frente a 0,008450).
- El proceso de abliteración elimina las capas de rechazo, lo que implica que el modelo puede generar contenido dañino, ilegal o sesgado sin filtros; no es adecuado para aplicaciones orientadas al público general sin moderación adicional.
- Riesgo de alucinación: no cuantificado en la información disponible, pero previsiblemente amplificado por la pérdida de precisión de la cuantización a 3 bits.
- Idiomas soportados: no declarados; no se puede asumir un rendimiento multilingüe sin evaluación previa.
- Longitud de contexto: no disponible; no se puede planificar su uso en tareas de contexto largo sin verificar la configuración del modelo base.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base incorpora abliteración, lo que puede entrar en conflicto con políticas de moderación de plataformas o con requisitos regulatorios de determinados sectores.
- Dependencia de hardware Apple: el formato MLX no es portable a GPUs NVIDIA/AMD sin reconversión, lo que limita su uso en infraestructura cloud convencional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Licencia MIT: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/blob/main/LICENSE
- Aviso NOTICE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit/blob/main/NOTICE
- Framework `mlx-lm`: https://github.com/ml-explore/mlx-lm
