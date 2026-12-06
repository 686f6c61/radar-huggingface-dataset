# canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s5

## Resumen

El modelo `canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s5` es una política de visión aprendida (learned viewing policy) para CanViT-B, un modelo fundacional de visión activa. No es un modelo de lenguaje ni un generador de texto: es un módulo de decisión que, dado el lienzo (canvas) de un observador CanViT-B congelado y la segmentación que su sonda ADE20K lee de ese lienzo, puntúa candidatos de punto de vista y elige el siguiente lugar al que mirar. El observador CanViT-B es un Vision Transformer que ve una escena a través de una secuencia de vistazos (glimpses) y la memoriza en un lienzo de escena completo.

La política se entrenó mediante Q-learning para seleccionar los puntos de vista cuyos vistazos reduzcan más la entropía cruzada de la sonda de segmentación. El modelo tiene 5.674.904 parámetros totales y un tamaño de repositorio de 0,1 GB, lo que lo convierte en un componente ligero dentro del ecosistema CanViT. Se entrena sobre escenas ADE20K y se publica con licencia MIT.

Su relevancia actual radica en que aborda el problema de la eficiencia en visión por computador: en lugar de procesar la imagen completa a resolución alta, aprende dónde mirar para maximizar la información por vistazo. Es un ejemplo de visión activa aplicada a segmentación semántica, publicado en el contexto de la conferencia NeurIPS 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de visión aprendida sobre CanViT-B (Canvas Vision Transformer); Q-learning para selección de puntos de vista |
| Parametros totales | 5.674.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; escenas de 512 px, vistazos de 128 px, lienzo de 64 × 64 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Librería | canvit-pytorch (>= 0.3) |
| Modelo base | canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02 |
| Dataset | zhoubolei/scene_parse_150 (ADE20K) |
| Candidatos de vistazo | 16 × 16 centros en escalas 0.5 y 0.25 |
| Objetivo | Q-learning |
| Episodios de entrenamiento | 5 vistazos por episodio, semilla 5 |
| Paso seleccionado | 4.000 |

## Arquitectura y entrenamiento

La política opera sobre el canvas de un CanViT-B congelado y la sonda de segmentación ADE20K asociada. CanViT (Canvas Vision Transformer) es un modelo de visión activa que percibe una escena mediante una secuencia de vistazos de 128 px y acumula la información en un lienzo de 64 × 64. La política puntúa candidatos de punto de vista definidos por una rejilla de 16 × 16 centros en dos escalas (0.5 y 0.25) y selecciona el de mayor puntuación; el observador mira a continuación ese candidato.

El entrenamiento se realizó por Q-learning sobre episodios de 5 vistazos en las escenas de entrenamiento de ADE20K, con semilla 5. El objetivo es elegir los puntos de vista cuyos vistazos reduzcan más la entropía cruzada de la sonda de segmentación. El paso seleccionado fue el 4.000, correspondiente a la menor entropía cruzada media de validación en ADE20K tras los vistazos elegidos por la política. La entropía cruzada de validación tras cada vistazo fue 0.7649, 0.7149, 0.6875, 0.6736 y 0.6645. El registro completo del entrenamiento está disponible en el directorio `training_run/` del repositorio. CanViT se preentrenó por destilación desde DINOv3.

## Capacidades

- Selección de puntos de vista: puntúa candidatos de vistazo sobre el canvas de CanViT-B y elige el siguiente lugar al que mirar.
- Segmentación semántica indirecta: al elegir vistazos que reducen la entropía cruzada de la sonda ADE20K, mejora la calidad de la segmentación leída del canvas.
- Rollout de episodios: ejecuta secuencias de vistazos (`policy.rollout(scene, num_glimpses=5)`) devolviendo los pasos con centro (fila, columna) y escala de cada vistazo.
- Integración con CanViT-B congelado: funciona como módulo de decisión acoplado al observador y su sonda, sin reentrenar el modelo base.
- Visión activa: no procesa la imagen completa a alta resolución, sino que decide dónde mirar para maximizar la información por vistazo.
- No soporta tool calling, agentes de texto, razonamiento lingüístico ni capacidades multilingües: es un componente de visión, no un modelo de lenguaje.

## Casos de uso

- Segmentación semántica eficiente: usar la política para seleccionar los vistazos que más reducen la entropía cruzada de la sonda ADE20K, obteniendo segmentaciones de calidad con pocos vistazos en lugar de procesar la escena completa a alta resolución.
- Investigación en visión activa: servir como referencia reproducible (semilla 5, paso 4.000) para comparar estrategias de selección de puntos de vista en el ecosistema CanViT.
- Sistemas de percepción con presupuesto limitado: en robótica o dispositivos con cómputo restringido, la política decide qué regiones inspeccionar para maximizar la información por captura.
- Evaluación de políticas de atención: integrarse en pipelines de investigación para medir cómo distintas políticas de vistazo afectan a la calidad de la segmentación sobre ADE20K.
- Prototipado de modelos de visión activa: al ser un componente ligero (5,67 M parámetros, 0,1 GB), permite iterar rápidamente sobre el observador CanViT-B y su sonda sin reentrenar el modelo base.
- Docencia y divulgación: ejemplo didáctico de Q-learning aplicado a selección de puntos de vista en un modelo fundacional de visión.

## Benchmarks y rendimiento

La model card proporciona la entropía cruzada media de validación en ADE20K tras cada vistazo elegido por la política:

| Vistazo | Entropía cruzada de validación |
|---|---|
| 1 | 0.7649 |
| 2 | 0.7149 |
| 3 | 0.6875 |
| 4 | 0.6736 |
| 5 | 0.6645 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de visión y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,67 M parámetros y pesos en safetensors de 0,1 GB, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el ejemplo de la model card ejecuta la política en CPU (`torch.device("cpu")`).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: librería `canvit-pytorch` (>= 0.3) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de política de visión activa comparables con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Es un componente específico de visión: no genera texto, no razona lingüísticamente y no soporta tool calling ni agentes de texto.
- Depende del observador CanViT-B congelado y de su sonda ADE20K concretos; no es un modelo autónomo.
- Entrenado sobre ADE20K (escenas de interiores y exteriores de ese dataset); su generalización a otros dominios visuales no está documentada.
- La selección de puntos de vista está restringida a la rejilla de candidatos definida (16 × 16 centros en escalas 0.5 y 0.25); no explora puntos de vista fuera de esa rejilla.
- Riesgo de sesgo heredado de ADE20K y de DINOv3 (modelo del que se destila CanViT); no se documentan evaluaciones de sesgo.
- Licencia MIT para la política, pero CanViT se preentrenó por destilación desde DINOv3, que se distribuye bajo la DINOv3 License; conviene revisar esa licencia para uso comercial del modelo base.
- No se documentan limitaciones de contexto o idioma porque el modelo no procesa lenguaje.
- Los archivos en el formato original del código de entrenamiento están en la revisión `original-format`; `canvit-pytorch` lee los de `main`.

## Enlaces

- Hugging Face: https://huggingface.co/canvit/qpolicy-ade20k-c64-t5-qband-2026-07-04-s5
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Todos los checkpoints: https://huggingface.co/canvit
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- DINOv3 (modelo del que se destila CanViT): https://github.com/facebookresearch/dinov3
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
