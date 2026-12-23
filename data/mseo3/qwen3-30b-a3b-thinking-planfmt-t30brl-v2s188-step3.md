# mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step3

## Resumen

Este repositorio contiene una copia en bf16 (casteo exacto `.to(bf16)`) de un checkpoint fp32 guardado con verl del modelo Qwen3-30B-A3B en su variante "thinking" con formato de plan, sometido a un proceso de RL de tipo plan-swap. El autor (mseo3) lo publica como "teacher" del paso global 3 de un pipeline de RL, partiendo del checkpoint `t30b_pcdpo_h256_s222_v2anc/step_188`, que es a su vez un guardado de DPO de contraste de planes.

El entrenamiento utiliza rollouts de entrenamiento DAPO-Math del propio teacher, forzando un plan (propio, SKIP o un plan alternativo válido para el mismo problema: METHOD, GOAL, NARROWER, WIDER) y puntuando el cuerpo del paso forzado con un juez G1 y una enmienda "OVER-line v12". Cada punto usa 8 muestras con un presupuesto de respuesta de 30.463 tokens, penalización por repetición, KL de 0,001 respecto al inicio, learning rate de 1e-6 y 32 puntos por paso.

El modelo es relevante para investigadores que trabajen en RL sobre razonamiento con planes explícitos y en la evaluación automática de trazas de pensamiento; sin embargo, no es un modelo listo para producción: se trata de un checkpoint intermedio de experimento, sin pipeline definido, sin licencia declarada y con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_moe` (según tag del Hub); transformer con mezcla de expertos |
| Parametros totales | 30.532.122.624 (aproximadamente 30,5 mil millones) |
| Parametros activos | aproximadamente 3 mil millones, inferido de la nomenclatura A3B; no disponible como dato declarado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles (pesos publicados en bf16; cuantizaciones GGUF/AWQ/GPTQ no verificadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (copia bf16 de un guardado fp32) |

## Arquitectura y entrenamiento

El tag de arquitectura es `qwen3_moe`, correspondiente a la familia Qwen3-30B-A3B: un transformer con capas de mezcla de expertos (MoE) con unos 30,5 mil millones de parámetros totales y, según la nomenclatura del nombre (`30b-a3b`), del orden de 3 mil millones activos por token. Los pesos se publican como copia en bf16 de un guardado fp32 generado por verl, sin cuantización adicional en el repositorio (61,1 GB).

El proceso de entrenamiento es RL por puntos (point RL) de plan-swap: se parte del checkpoint `t30b_pcdpo_h256_s222_v2anc/step_188` (DPO de contraste de planes, usado además como referencia KL y ancla cercana, con optimizador nuevo) y se generan rollouts de DAPO-Math del propio teacher. A cada punto se le fuerza un plan —el propio, SKIP o un plan alternativo válido del mismo problema clasificado como METHOD, GOAL, NARROWER o WIDER, sin filas FOREIGN— y se evalúa el cuerpo del paso forzado con un juez G1 junto con una enmienda OVER-line de la receta v12, con etiquetas DONE 1, UNDER 0,5, OVER 0,5 y OFF 0. La recompensa de resultado (finished + respuesta en caja coincidente con el ground truth de DAPO) se calcula sobre los tokens de continuación. Otros hiperparámetros: 8 muestras por punto, 2 de 8 completaron el final dentro del presupuesto de 30.463 tokens de respuesta, penalización por repetición, KL 0,001 respecto al inicio, learning rate 1e-6 y 32 puntos por paso; este repositorio corresponde al paso global 3. El archivo `MANIFEST.md5` lista el resto de ficheros.

## Capacidades

- Generación de texto y razonamiento con trazas explícitas de "thinking" y formato de plan estructurado (mencionado en la model card como plan y etiquetas think).
- Razonamiento matemático: los datos de entrenamiento son rollouts de DAPO-Math, con verificación de respuesta en caja.
- Capacidad de seguir, omitir o sustituir un plan dado y puntuar su propio seguimiento del plan (plan-following y plan-swapping).
- Capacidad de clasificar el estado de un paso (DONE, UNDER, OVER, OFF) según las etiquetas usadas en el entrenamiento.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada.
- Capacidades multilingües: no disponibles.
- Visión o audio: no disponibles.

## Casos de uso

- Investigación en RL para modelos de razonamiento: este checkpoint es un teacher intermedio, útil para comparar curvas de entrenamiento (paso global 3) frente a puntos anteriores y posteriores del mismo pipeline de plan-swap RL.
- Ajuste fino con DPO o RL sobre planes explícitos: sirve como ancla KL (se menciona explícitamente como "close-anchor reference") en recetas de entrenamiento propias.
- Evaluación automática de trazas de pensamiento: el modelo puede usarse para replicar el juez G1 con enmienda OVER-line y medir seguimiento de plan en rollouts matemáticos.
- Experimentos de matemáticas con verificación por respuesta en caja: entrenado sobre DAPO-Math con presupuesto de respuesta de 30.463 tokens, útil para probar estrategias de continuación larga.
- Reproducción de recetas de RL: los hiperparámetros documentados (KL 0,001, lr 1e-6, 32 puntos por paso, 8 muestras por punto) permiten reproducir el experimento con verl.
- Análisis de comportamiento bajo planes forzados: estudiar si el modelo omite (SKIP), estrecha (NARROWER) o amplía (WIDER) los pasos de un plan y cómo afecta al resultado final.
- Punto de partida para ablaciones sobre formato de plan: comparar variantes METHOD, GOAL, NARROWER y WIDER en la misma tarea de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: con aproximadamente 30,5 mil millones de parámetros, los pesos requieren en torno a 61 GB de VRAM, sin contar la caché KV; no cabe en GPUs de consumo.
- Cuantización a 8 bits: del orden de 30-32 GB de VRAM,ocupando una A100 40GB o H100 80GB; no cabe en RTX 4090 (24 GB) sin cuantizar a 4 bits.
- Cuantización a 4 bits: del orden de 16-18 GB de VRAM, potencialmente viable en RTX 4090 o RTX 3090 con contexto moderado; apto para consumidores de gama alta con cuantizaciones GGUF o AWQ no verificadas para este checkpoint.
- GPUs recomendadas: A100 40GB/80GB, H100 80GB o ajustes multi-GPU para bf16 sin cuantizar; para MoE con 3B activos puede usarse offloading de expertos.
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama con cuantización GGUF; no hay confirmación en el repositorio de soporte para este checkpoint concreto, aunque el tag `qwen3_moe` lo hace compatible con las rutas de vLLM y SGLang para MoE.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | Licencia | Estado en el Hub |
|---|---|---|---|---|
| mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step3 | 30,5 B / aproximadamente 3 B activos | no disponible | no disponible | 0 descargas, 0 likes, checkpoint de experimento |
| Qwen3-30B-A3B (base oficial) | 30,5 B / aproximadamente 3 B activos | no disponible en esta información | no disponible en esta información | no disponible en esta información |
| Otros checkpoints de RL sobre Qwen3-30B-A3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso global 3) de un pipeline de RL: no está validado como modelo final ni se han publicado evaluaciones de rendimiento.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribución; verificar la licencia original de Qwen3 antes de cualquier uso.
- Metadatos incompletos: sin idiomas, contexto, pipeline ni cuantizaciones declaradas; parte de la información debe inferirse de la nomenclatura y del tag `qwen3_moe`.
- Sesgos: no documentados; al heredar la base de Qwen3 probablemente conserve sesgos de su corpus de entrenamiento, pero no hay información específica.
- Riesgo de alucinación: no medido; los checks de verificación en el entrenamiento (respuesta en caja, juez G1) son específicos de matemáticas y no garantizan fiabilidad en otros dominios.
- Entrenamiento de experimento con 32 puntos por paso y lr bajo (1e-6): el efecto del RL puede ser pequeño y localizado, orientado a comportamiento de planes más que a mejora general de capacidades.
- El repositorio ocupa 61,1 GB y contiene pesos en bf16; la descarga y el almacenamiento en producción deben dimensionarse en consecuencia.
- Las trazas de "thinking" con etiquetas think deben filtrarse si la aplicación final no las desea en la salida.
- 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mseo3/qwen3-30b-a3b-thinking-planfmt-t30brl-v2s188-step3
- Documentación de verl (entrenamiento RL referenciado): no disponible como enlace en la información proporcionada
- Paper de DAPO-Math (referenciado en la model card): no disponible como enlace en la información proporcionada
- Enlaces a papers, blogs, repos o demos del modelo: no disponibles en la información proporcionada
