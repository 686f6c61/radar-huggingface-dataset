# canvit/pgpolicy-ade20k-c64-t5-floor-2026-07-05-s0

## Resumen

pgpolicy-ade20k-c64-t5-floor-2026-07-05-s0 es una política de visión aprendida (learned viewing policy) para CanViT-B, un modelo fundacional de visión activa denominado Canvas Vision Transformer. Lo desarrolla el equipo canvit y se publica bajo licencia MIT. No es un modelo de lenguaje ni un modelo generativo: es un módulo de decisión que, dado el estado de un lienzo (canvas) de 64 × 64 celdas y la segmentación que una sonda ADE20K lee de ese lienzo, puntúa posibles puntos de vista candidatos y selecciona el siguiente que debe observar el modelo base congelado.

El problema que resuelve es concreto: en visión activa, el observador no procesa la imagen completa de una vez, sino que la recorre mediante vistazos (glimpses) sucesivos. Decidir dónde mirar a continuación es un problema de control secuencial. Esta política se entrena con REINFORCE para elegir los vistazos que más reducen la entropía cruzada de la sonda de segmentación, es decir, los que aportan más información útil para la tarea.

Es relevante porque demuestra que una política de apenas 5,5 millones de parámetros puede guiar a un backbone congelado de tipo ViT y mejorar de forma medible la segmentación semántica tras cinco vistazos sobre escenas de 512 px. El checkpoint corresponde a la semilla 0, al paso 7.000 y a una configuración de 5 vistazos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de puntuación de candidatos sobre el estado de un Canvas Vision Transformer (CanViT-B congelado); red de decisión entrenada con REINFORCE |
| Parámetros totales | 5.543.447 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; escenas de 512 px, vistazos de 128 px, lienzo de 64 × 64 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política opera sobre el observador canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02 y su sonda ADE20K canvit/probe-ade20k-40k-s512-c64-in21k, ambos congelados durante el entrenamiento de la política. La observación se organiza en escenas de 512 px procesadas mediante vistazos de 128 px que se integran en un lienzo de 64 × 64. En cada paso se generan candidatos con centros en una rejilla de 16 × 16 para cada escala de 0,5 y 0,25; la política puntúa cada candidato y CanViT-B observa el de mayor puntuación.

El entrenamiento usa REINFORCE con episodios de 5 vistazos sobre las escenas de entrenamiento de ADE20K, semilla 0. El checkpoint seleccionado es el paso 7.000, escogido por tener la menor entropía cruzada media de validación en ADE20K tras los vistazos elegidos por la política. El registro completo del entrenamiento se conserva en el directorio `training_run/`, en el formato original del código de entrenamiento. CanViT se preentrena por destilación desde DINOv3, lo que condiciona parte de las obligaciones de licencia del ecosistema.

## Capacidades

- Selección secuencial de puntos de vista: puntúa candidatos definidos por centro (fila, columna) y escala, y elige el siguiente vistazo.
- Rollout multi-paso: la API `policy.rollout(scene, num_glimpses=5)` devuelve la secuencia completa de pasos con sus puntos de vista.
- Soporte de segmentación semántica aguas abajo: el lienzo resultante se pasa a la sonda ADE20K, que produce un mapa de 64 × 64 con las clases de ADE20K.
- Integración con un backbone congelado: no requiere reentrenar CanViT-B ni la sonda.
- Visión activa: reduce el número de píxeles procesados por el observador al seleccionar regiones informativas.
- No dispone de generación de texto, tool calling, capacidades de agente en el sentido de LLM, ni procesamiento multilingüe.

## Casos de uso

- Segmentación semántica eficiente en escenas grandes: en lugar de procesar la imagen completa a alta resolución, la política dirige cinco vistazos de 128 px a las regiones más informativas y la sonda produce el mapa de clases sobre el lienzo de 64 × 64.
- Investigación en visión activa: sirve como referencia reproducible (semilla 0, paso 7.000, registro de entrenamiento incluido) para comparar estrategias de selección de vistazos.
- Pretratamiento para pipelines de percepción con cómputo limitado: al reducir la superficie observada, disminuye el coste del backbone en dispositivos con presupuesto energético restringido.
- Evaluación de políticas de RL: el checkpoint y su `training_run/` permiten analizar curvas de entropía cruzada y estabilidad del entrenamiento con REINFORCE.
- Prototipado de sistemas de exploración robótica: la lógica de elección de región siguiente es directamente reutilizable en tareas de barrido activo de escenas.
- Docencia y divulgación: ejemplo compacto (5,5 M de parámetros, repo de 0,1 GB) de cómo una política ligera guía a un modelo fundacional congelado.

## Benchmarks y rendimiento

La model card proporciona la entropía cruzada media de validación en ADE20K tras cada vistazo para el checkpoint seleccionado (paso 7.000):

| Vistazos acumulados | Entropía cruzada de validación |
|---|---|
| 1 | 0,7649 |
| 2 | 0,7135 |
| 3 | 0,6894 |
| 4 | 0,6752 |
| 5 | 0,6647 |

No se han publicado en la información disponible resultados comparativos con otras políticas (MMLU, HumanEval, GSM8K y métricas de lenguaje no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa 0,1 GB en el repositorio y la política tiene 5,5 M de parámetros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; la model card muestra ejecución en CPU con `torch.device("cpu")`. Cualquier GPU moderna (RTX 3060 en adelante) acelera el rollout.
- Cabe en GPU consumer: sí, sin restricciones prácticas de memoria por parte de la política; el consumo dominante proviene del backbone CanViT-B congelado y de la sonda.
- Opciones de despliegue: librería `canvit-pytorch>=0.3` (instalable con `uv add`), con `LearnedPolicy.from_pretrained` y `policy.rollout`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de visión activa comparables con parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- Específica de una tarea y un observador: la política está entrenada para la sonda ADE20K y el checkpoint concreto de CanViT-B indicado; no es transferible sin validación a otros backbones o tareas.
- Dependencia de componentes congelados: requiere cargar el modelo base y la sonda con los que fue entrenada; usar otras versiones invalida las garantías de rendimiento.
- Entropía cruzada de validación de 0,6647 tras cinco vistazos: la mejora es progresiva pero limitada, y no se documenta el rendimiento con más vistazos.
- Riesgo de sesgo heredado: al depender de DINOv3 y de ADE20K, puede arrastrar los sesgos de dominio y de anotación de ambos.
- Sin capacidades de lenguaje: no admite instrucciones en lenguaje natural ni diálogo; su uso indebido como modelo conversacional no está soportado.
- Licencia: el checkpoint es MIT, pero CanViT se preentrena por destilación desde DINOv3, liberado bajo la DINOv3 License; conviene revisar esa licencia antes de un uso comercial del pipeline completo.
- Idiomas: no aplica; no se declaran idiomas soportados.
- Reproducibilidad: el resultado está ligado a la semilla 0 y al paso 7.000; otras semillas pueden dar curvas distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/canvit/pgpolicy-ade20k-c64-t5-floor-2026-07-05-s0
- Modelo base: https://huggingface.co/canvit/canvitb16-add-vpe-pretrain-g128px-s512px-in21k-dv3b16-2026-02-02
- Sonda ADE20K: https://huggingface.co/canvit/probe-ade20k-40k-s512-c64-in21k
- Colección de checkpoints: https://huggingface.co/canvit
- Paper (NeurIPS 2026): https://openreview.net/forum?id=cnV9GA4pKU
- arXiv: https://arxiv.org/abs/2603.22570
- Código: https://github.com/m2b3/CanViT
- Página del proyecto: https://m2b3.github.io/CanViT/
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Repositorio DINOv3: https://github.com/facebookresearch/dinov3
- Dataset ADE20K (scene_parse_150): https://huggingface.co/datasets/zhoubolei/scene_parse_150
