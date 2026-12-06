# canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s6

## Resumen

pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s6 es una política de visión aprendida (learned viewing policy) para CanViT-B, un modelo de visión activa desarrollado por el grupo CanViT (Yohaï-Eliel Berreby, Sabrina Du, Audrey Durand y B. Suresh Krishna), presentado en NeurIPS 2026. No es un modelo de lenguaje ni un modelo generativo: es un módulo de decisión que, dado un canvas de escena construido por el backbone CanViT-B congelado y la segmentación que su sonda ADE20K lee de ese canvas, puntúa candidatos de punto de vista y selecciona el siguiente que el backbone debe observar.

El modelo resuelve un problema concreto de visión activa: decidir dónde mirar a continuación para reducir la incertidumbre de una tarea de segmentación semántica. Se entrena con REINFORCE sobre episodios de cinco glimpses en las escenas de entrenamiento de ADE20K, con el objetivo de minimizar la entropía cruzada de la sonda de segmentación. El checkpoint publicado corresponde a la semilla 6 y al paso 6.000, seleccionado por menor entropía cruzada media de validación tras los glimpses elegidos por la política.

Es relevante porque ejemplifica una arquitectura de percepción activa donde el coste computacional se concentra en pocas regiones informativas de la imagen en lugar de procesar la escena completa a alta resolución. El modelo tiene solo 5.543.447 parámetros, un repositorio de 0,1 GB y licencia MIT, lo que lo hace trivial de desplegar junto al backbone y la sonda con los que fue entrenado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de selección de puntos de vista sobre backbone Vision Transformer (CanViT-B) con canvas de escena |
| Parámetros totales | 5.543.447 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; escenas de 512 px con canvas de 64 × 64 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política opera sobre el estado de un canvas de escena de 64 × 64 generado por el backbone CanViT-B congelado (canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16), un Vision Transformer de visión activa que observa la escena mediante una secuencia de glimpses y acumula la información en un canvas de cobertura completa. La sonda ADE20K asociada (probe-ade20k-40k-s512-c64-in21k) lee la segmentación semántica directamente del canvas. La política puntúa candidatos definidos como 16 × 16 centros en cada una de dos escalas (0,5 y 0,25) y el backbone observa a continuación el candidato de mayor puntuación.

El entrenamiento usa REINFORCE con episodios de cinco glimpses sobre las escenas de entrenamiento de ADE20K, semilla 6. La recompensa es la reducción de la entropía cruzada de la sonda de segmentación. El checkpoint seleccionado es el paso 6.000, elegido por la menor entropía cruzada media de validación tras los glimpses elegidos por la política: 0,7649, 0,7155, 0,6893, 0,6770 y 0,6679 tras cada uno de los cinco glimpses. El registro completo del entrenamiento se conserva en el directorio `training_run/` en el formato original del código de entrenamiento, y los ficheros en ese formato original permanecen en la revisión `original-format`.

## Capacidades

- Selección activa de puntos de vista: puntúa candidatos de centro y escala y elige el siguiente glimpse a observar.
- Rollout multi-paso: ejecuta episodios de N glimpses sobre una escena de 512 px y devuelve la secuencia de puntos de vista elegidos.
- Segmentación semántica indirecta: tras el rollout, el canvas resultante se decodifica con la sonda ADE20K en 64 × 64 etiquetas de clase.
- Integración con backbone congelado: funciona con CanViT-B y la sonda con los que fue entrenado, sin reentrenamiento.
- No soporta tool calling, function calling, agentes de lenguaje, capacidades multilingües ni modos de razonamiento textual: es un módulo puramente visual.
- No dispone de visión generativa ni de descripción de imágenes; su salida es una política de muestreo y un mapa de segmentación.

## Casos de uso

- Segmentación semántica con presupuesto de cómputo limitado: en lugar de procesar la escena completa a alta resolución, la política selecciona cinco regiones de 128 px que reducen la entropía de la sonda; útil en robótica embebida donde el coste por píxel es alto.
- Inspección visual selectiva en líneas de producción: el modelo decide qué regiones de una imagen de 512 px revisar para clasificar materiales o defectos, reduciendo el número de lecturas de alta resolución.
- Investigación en visión activa: sirve como política de referencia reproducible (semilla 6, paso 6.000) para comparar estrategias de selección de glimpses bajo REINFORCE.
- Prototipado de pipelines de percepción con canvas: permite construir sistemas que acumulan observaciones parciales en un canvas de 64 × 64 y consultan la sonda para obtener etiquetas densas.
- Evaluación de estrategias de atención visual: al exponer la secuencia de centros y escalas elegidos, facilita el análisis de qué regiones prioriza una política entrenada por recompensa.
- Educación y demostraciones: su tamaño (5,5 M de parámetros, 0,1 GB) permite ejecutar el rollout completo en CPU para ilustrar visión activa sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la entropía cruzada media de validación de ADE20K tras cada glimpse elegido por la política:

| Glimpse | Entropía cruzada de validación |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7155 |
| 3 | 0,6893 |
| 4 | 0,6770 |
| 5 | 0,6679 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para la política (5,5 M de parámetros en safetensors); el consumo real lo domina el backbone CanViT-B y la sonda ADE20K, cuyos requisitos no se detallan en la información disponible.
- GPU recomendadas: no disponible; el ejemplo de la model card ejecuta el rollout en CPU (`torch.device("cpu")`).
- Cabe en cualquier GPU de consumo y en CPU para la política; el backbone y la sonda requieren evaluar su propio tamaño.
- Opciones de despliegue: librería `canvit-pytorch>=0.3` mediante `uv add "canvit-pytorch>=0.3"`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de política de visión activa comparables con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- La política está acoplada al backbone CanViT-B y a la sonda ADE20K concretos con los que fue entrenada; sustituir cualquiera de los dos invalida su comportamiento.
- El dominio es ADE20K (segmentación de escenas interiores y exteriores de 150 clases); el rendimiento fuera de esa distribución no está documentado.
- El espacio de candidatos es fijo: 16 × 16 centros en escalas 0,5 y 0,25, con glimpses de 128 px sobre escenas de 512 px; no generaliza a otras resoluciones sin reentrenamiento.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero la sonda puede producir etiquetas erróneas en regiones con baja cobertura del canvas.
- No se documentan sesgos demográficos ni geográficos; al derivar de DINOv3, puede heredar los sesgos de su dataset de destilación, no detallado en la información disponible.
- La licencia del checkpoint es MIT, pero CanViT se preentrena por destilación de DINOv3, liberado bajo la DINOv3 License; conviene revisar esa licencia antes de uso comercial del backbone.
- El checkpoint corresponde a una única semilla (6) y a un paso concreto (6.000); la variabilidad entre semillas no está documentada.
- No se especifican tipos de cuantización soportados ni garantías de estabilidad numérica en precisión reducida.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/pgpolicy-ade20k-c64-t5-floorband-2026-07-07-s6
- Modelo base (backbone): https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- Dataset ADE20K: https://huggingface.co/datasets/zhoubolei/scene_parse_150
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
