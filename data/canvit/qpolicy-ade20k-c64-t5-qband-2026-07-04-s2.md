# canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s2

## Resumen

qpolicy-ade20k-c64-t5-qband-2026-07-04-s2 es una política de visión aprendida (learned viewing policy) para CanViT-B, un modelo fundacional de visión activa. No es un modelo de lenguaje ni un transformer generativo al uso: es un componente de decisión que, dado un canvas de escena y la lectura de segmentación que un probe ADE20K extrae de él, puntúa candidatos de viewpoint y selecciona el siguiente punto de observación. Lo desarrolla el equipo de CanViT (Berreby, Du, Durand y Krishna) y se publica bajo licencia MIT.

El checkpoint concreto se entrena mediante Q-learning sobre escenas de entrenamiento de ADE20K, con episodios de 5 glimpses, y se selecciona el paso 6.000 por mínima entropía cruzada de validación. El modelo tiene 5.674.904 parámetros y un tamaño de repositorio de 0,1 GB, lo que lo convierte en un artefacto ligero que se ejecuta junto al observer congelado (CanViT-B y su probe ADE20K), no de forma autónoma.

Su relevancia es metodológica: forma parte de la línea de trabajo de CanViT sobre modelos de visión activa que perciben una escena a través de una secuencia de glimpses y la memorizan en un canvas de ámbito completo. Esta ficha describe un checkpoint de política, no un modelo de propósito general, y por tanto muchas de las especificaciones habituales (idiomas, contexto textual, cuantización) no aplican.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de visión aprendida sobre observer CanViT-B (vision transformer de visión activa con canvas); objetivo Q-learning |
| Parámetros totales | 5.674.904 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de texto); escenas de 512 px, glimpses de 128 px, canvas de 64 × 64 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin interfaz de lenguaje) |
| Licencia | MIT (CanViT se preentrena por destilación de DINOv3, sujeto a la DINOv3 License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política opera sobre el canvas de un CanViT-B congelado (canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02) y su probe de segmentación ADE20K (probe-ade20k-40k-s512-c64-in21k), también congelado. En cada paso puntúa candidatos de viewpoint definidos por 16 × 16 centros en cada una de las escalas 0,5 y 0,25, y CanViT-B observa a continuación el candidato de mayor puntuación. El espacio de observación son escenas de 512 px con glimpses de 128 px y un canvas de 64 × 64.

El entrenamiento usa Q-learning para elegir los viewpoints cuyos glimpses más reducen la entropía cruzada del probe. Se ejecutan episodios de 5 glimpses sobre las escenas de entrenamiento de ADE20K con semilla 2, y el registro completo del run se conserva bajo `training_run/` en el formato original del código de entrenamiento. El paso seleccionado es el 6.000, escogido por la menor entropía cruzada media de validación tras los glimpses elegidos por la política: 0,7649, 0,7120, 0,6869, 0,6742 y 0,6649 tras cada glimpse sucesivo.

## Capacidades

- Selección de viewpoints: puntúa candidatos de observación sobre el canvas y elige el siguiente glimpse de mayor score.
- Rollout multi-paso: ejecuta secuencias de glimpses (por ejemplo, `num_glimpses=5`) sobre una escena preprocesada.
- Integración con segmentación semántica: la señal de recompensa y la lectura final provienen del probe ADE20K, que produce logits de 64 × 64 clases ADE20K.
- Operación sobre observer congelado: no modifica los pesos de CanViT-B ni del probe; solo aporta la política de decisión.
- Ejecución en CPU: el ejemplo de uso instancia la política en `torch.device("cpu")`.
- Sin capacidades de texto, tool calling, agentes de lenguaje, visión generativa, audio ni modo de razonamiento textual.

## Casos de uso

- Segmentación semántica con presupuesto limitado de observación: la política elige qué regiones mirar para reducir la incertidumbre del probe con un número fijo de glimpses, útil cuando el coste de adquirir píxeles es alto.
- Investigación en visión activa: sirve como baseline reproducible (semilla 2, paso 6.000) para comparar estrategias de selección de viewpoints en ADE20K.
- Sistemas de percepción con sensor móvil: en robótica o inspección, la política decide hacia dónde dirigir la cámara en cada paso en lugar de procesar la escena completa.
- Prototipado de pipelines de segmentación eficiente: permite evaluar el compromiso entre número de glimpses y entropía cruzada de validación (0,7649 a 0,6649 en cinco pasos) antes de invertir en infraestructura.
- Docencia y reproducción de experimentos de RL: el run de entrenamiento completo se conserva en `training_run/`, lo que facilita auditar y replicar el proceso de Q-learning.
- Componente en un sistema mayor de CanViT: se integra con `canvit-pytorch>=0.3` mediante `LearnedPolicy.from_pretrained` y `policy.rollout` para producir estados de canvas que otros módulos pueden consumir.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares no aplican a este artefacto). El único dato de rendimiento disponible es la entropía cruzada media de validación de ADE20K tras cada glimpse elegido por la política:

| Glimpse | Entropía cruzada de validación |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7120 |
| 3 | 0,6869 |
| 4 | 0,6742 |
| 5 | 0,6649 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 0,1 GB y tiene 5,67 M de parámetros; la inferencia de la política es marginal frente al observer CanViT-B y el probe, que son los que dominan el consumo.
- GPU recomendadas: no disponibles en la información; el ejemplo oficial se ejecuta en CPU.
- Cabe en GPU de consumo: sí, la política por sí sola; el conjunto completo depende del observer CanViT-B y del probe congelados.
- Opciones de despliegue: librería `canvit-pytorch>=0.3` (instalación con `uv add "canvit-pytorch>=0.3"`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de política de visión activa comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-turno; cualquier expectativa en ese sentido es incorrecta.
- Dependencia estricta del observer y el probe con los que fue entrenado (CanViT-B y probe ADE20K concretos, congelados); no es intercambiable con otros backbones sin reentrenamiento.
- Entrenada y evaluada exclusivamente en ADE20K; el dominio de escenas y las clases están acotados al dataset.
- Los resultados de validación corresponden a una única semilla (semilla 2) y a un paso seleccionado (6.000); no hay evidencia publicada de robustez entre semillas.
- Licencia MIT para el checkpoint, pero CanViT se preentrena por destilación de DINOv3, cuya licencia (DINOv3 License) puede imponer condiciones adicionales al uso del observer subyacente.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de selección subóptima de viewpoints fuera de la distribución de entrenamiento.
- Los ficheros en el formato original del código de entrenamiento están en la revisión `original-format`; `canvit-pytorch` lee los de `main`, por lo que hay que prestar atención a la revisión al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s2
- Modelo base (observer): https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Probe ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Todos los checkpoints: https://huggingface.co/canvit
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
