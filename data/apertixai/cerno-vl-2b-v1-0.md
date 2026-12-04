# apertixai/cerno-vl-2b-v1.0

## Resumen

Cerno-VL-2B-v1.0 es un modelo visión-lenguaje de 2.213 millones de parámetros desarrollado por Apertix AI, presentado como un modelo de decisión "System One": recibe imágenes y texto y devuelve probabilidades tipadas para preguntas de opción múltiple, sin generar texto. Es un fine-tune de Qwen3.5-2B al que se le ha añadido una cabeza de decisión (decision head), servido con transformers en bf16. Forma parte de la familia Cerno, que incluye variantes de texto (4B, 9B, 27B, 31B) y una variante visión mayor (4B).

El modelo no es un generador: cada pregunta se resuelve en un único forward pass que produce una distribución de probabilidad sobre las opciones (de 2 a 255), lo que lo hace adecuado para tareas de clasificación visual, extracción de información de documentos, moderación de contenido y evaluación de interfaces. Acepta hasta cuatro imágenes por petición, a resolución nativa de hasta 1,6 MP, y también puede operar sin imágenes (solo texto).

Su relevancia radica en la propuesta de un paradigma distinto al de los VLM generativos: en lugar de producir una respuesta textual que luego hay que parsear, emite directamente probabilidades calibradas por opción, lo que simplifica la integración en pipelines de decisión automatizados. Se publica bajo licencia Apache 2.0 con código de inferencia propio en GitHub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-2B) con cabeza de decisión tipada; paradigma "System One" sin generación |
| Parámetros totales | 2.213.241.664 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos publicados); otras cuantizaciones no documentadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B y le añade una cabeza de decisión que transforma la representación del modelo en una distribución de probabilidad sobre las opciones de cada pregunta. La inferencia se realiza con un motor propio (repositorio `cerno-inference`, rama `vl-v1.0`) que aplica los parámetros definidos en `decider_config.json`; la model card advierte explícitamente de que las pilas de serving genéricas y la generación de texto producen respuestas incorrectas con estos pesos.

La entrada admite imágenes a resolución nativa de hasta 1,6 MP (las mayores se reescalan manteniendo la relación de aspecto), hasta cuatro imágenes por petición y un estado de texto opcional. Cada pregunta se responde en un solo forward pass. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card menciona el "Decision Index", un conjunto de evaluación propio con 11 benchmarks de visión y 12.210 peticiones, pero no describe el proceso de ajuste fino más allá de indicar que es un fine-tune con cabeza de decisión.

## Capacidades

- Respuesta a preguntas de opción múltiple sobre imágenes con criterios explícitos, de 2 a 255 opciones por pregunta; una pregunta sí/no es un caso de dos opciones.
- Salida de probabilidades por opción para cada pregunta, sin generación de texto.
- Procesamiento de hasta cuatro imágenes por petición a resolución nativa de hasta 1,6 MP.
- Funcionamiento en modo solo texto (peticiones sin imágenes).
- Tareas visuales cubiertas por su suite de evaluación: razonamiento visual general (CV-Bench, BLINK, RealWorldQA), comprensión de gráficos (CharXiv), infografía (InfographicVQA), agentes web (Mind2Web), alineación imagen-texto (Winoground), extracción de información de documentos (KIE sobre CORD+FUNSD), moderación de memes (Hateful Memes), razonamiento (R-Bench-M) y MMMU-Pro visión.
- No soporta tool calling, function calling, agentes multi-paso ni modo thinking: el paradigma es de decisión única por forward pass.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Clasificación y moderación de contenido visual: el modelo asigna probabilidad a cada categoría de una pregunta tipada (por ejemplo, en Hateful Memes obtiene 63,7 % de precisión con 50 % de azar), lo que permite fijar umbrales de decisión calibrados en pipelines de moderación.
- Extracción de información de documentos (KIE): con 89,7 % de precisión en CORD+FUNSD, puede usarse para decidir el campo o valor correcto entre opciones candidatas en facturas y formularios, sin necesidad de parsear texto generado.
- Evaluación de interfaces y agentes web: sus resultados en Mind2Web (86,5 %) lo hacen útil para seleccionar la acción o elemento correcto entre un conjunto de candidatos en automatización de navegación.
- Comprensión de gráficos e infografías: con 74,6 % en CharXiv y 90,2 % en InfographicVQA, sirve para responder preguntas de opción múltiple sobre visualizaciones de datos en informes o dashboards.
- Verificación de alineación imagen-texto: en Winoground alcanza 87,8 % (azar 50 %), adecuado para comprobar si una descripción corresponde a una imagen en sistemas de control de calidad de catálogos.
- Enrutamiento y triaje visual de bajo coste: al resolver cada petición en un solo forward pass (152 ms de mediana en una H200), puede integrarse como primer filtro en pipelines que derivan solo los casos dudosos a modelos mayores como Cerno-VL-4B.
- Respuesta a preguntas visuales en entornos con opciones predefinidas: cualquier flujo donde las respuestas posibles sean un conjunto cerrado y se necesite una probabilidad por opción en lugar de texto libre.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (índice público de visión, ejecución completa sobre 11 benchmarks y 12.210 peticiones):

| Benchmark | Peso | Peticiones | Precisión | Azar | Skill |
|---|---:|---:|---:|---:|---:|
| CV-Bench | 1 | 2.038 | 84,5 % | 39,4 % | 74,5 |
| BLINK | 1 | 961 | 78,3 % | 35,4 % | 66,3 |
| RealWorldQA | 1 | 589 | 75,6 % | 38,8 % | 60,0 |
| CharXiv | 1 | 532 | 74,6 % | 25,0 % | 66,2 |
| InfographicVQA | 1 | 244 | 90,2 % | 25,0 % | 86,9 |
| Mind2Web | 1 | 973 | 86,5 % | 25,0 % | 82,0 |
| Winoground | 1 | 800 | 87,8 % | 50,0 % | 75,5 |
| KIE (CORD+FUNSD) | 1 | 2.465 | 89,7 % | 39,3 % | 83,1 |
| Moderation (Hateful Memes) | 1 | 1.213 | 63,7 % | 50,0 % | 27,5 |
| R-Bench-M | 0,5 | 665 | 46,0 % | 16,7 % | 35,2 |
| MMMU-Pro vision | 0,25 | 1.730 | 28,2 % | 12,8 % | 17,6 |

Índice público de visión: 66,05 (ejecución completa; imagen mayor enviada de 1.638.400 píxeles). El "Skill" se calcula como 100 × (precisión − azar) / (1 − azar); el índice es la media ponderada de los skills recortados a [0, 100]. La puntuación "Full" del board (mitad índice público, mitad tests privados) está pendiente según el autor. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- Pesos en bf16 de aproximadamente 4,4 GB (tamaño del repositorio), por lo que caben en GPUs de consumo con 8 GB o más de VRAM.
- GPU recomendadas: el autor reporta 152 ms de mediana por petición en una NVIDIA H200 con una petición a la vez; para producción se recomiendan A100/H100/H200, y para desarrollo cabe en RTX 4090, RTX 4080 o RTX 3090.
- Despliegue: requiere el motor propio del repositorio `cerno-inference` (rama `vl-v1.0`) con `decider_config.json`; no es compatible con pilas de serving genéricas ni con generación de texto. El entorno de referencia es el contenedor `nvcr.io/nvidia/nemo-automodel:26.10.00`.
- vLLM, llama.cpp, Ollama y TGI no están documentados como soportados para estos pesos.
- Throughput: no disponible más allá de la latencia por petición indicada; el autor mide con una petición concurrente.

## Comparativa con modelos similares

| Modelo | Entrada | Base | Índice público | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cerno-VL-2B-v1.0 | imágenes + texto | Qwen3.5-2B | 66,05 (visión) | Apache 2.0 | Hugging Face |
| Cerno-VL-4B-v1.0 | imágenes + texto | Qwen3.5-4B | 73,39 (visión) | no disponible en la información | Hugging Face |
| Cerno 4B v1.2 | texto | Qwen3.5-4B | 65,05 (texto 0.3) | no disponible en la información | Hugging Face |
| Cerno 9B v1.2 | texto | Qwen3.5-9B | 66,83 (texto 0.3) | no disponible en la información | Hugging Face |

La comparación con VLM generativos de tamaño similar (por ejemplo, la propia base Qwen3.5-2B en modo generación) no está disponible en la información proporcionada, y los índices de texto y visión no son directamente comparables entre sí.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto y no debe usarse con pilas de serving genéricas; hacerlo da respuestas incorrectas según el autor.
- El índice público de 66,05 no es la puntuación de ranking del board: la puntuación "Full" incluye tests privados y está pendiente.
- Rendimiento débil en moderación de memes (skill 27,5) y en MMMU-Pro visión (skill 17,6), lo que limita su uso en razonamiento visual complejo y moderación fina.
- Riesgo de alucinación no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de su suite de evaluación; no se documentan estudios de calibración externos.
- Límite de cuatro imágenes por petición y de 1,6 MP por imagen (las mayores se reescalan, con posible pérdida de detalle).
- Idiomas soportados no documentados; no hay garantías de comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documenta sesgos conocidos.
- El modelo es muy reciente (publicado el 4 de diciembre de 2026) y no registra descargas ni likes, por lo que carece de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apertixai/cerno-vl-2b-v1.0
- Modelo hermano Cerno-VL-4B-v1.0: https://huggingface.co/apertixai/cerno-vl-4b-v1.0
- Cerno 31B v1: https://huggingface.co/apertixai/cerno-31b-v1
- Código de inferencia: https://github.com/apertixsk/cerno-inference/tree/vl-v1.0
- Dataset Decision Index runs: https://huggingface.co/datasets/apertixai/cerno-decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
