# divinetribe/AesCode-32B-abliterated-MLX-8bit

## Resumen

AesCode-32B-abliterated-MLX-8bit es una cuantización a 8 bits en formato MLX del modelo multimodal microsoft/AesCode-32B, preparada por divinetribe para ejecutarse en Apple Silicon. AesCode-32B es a su vez un finetune de Qwen3-VL-32B-Instruct orientado a la generación de codigo HTML y CSS a partir de capturas de pantalla (slides, posters, dashboards y paginas de producto). El modelo resultante tiene 32B parametros en la torre de lenguaje y mantiene intacta la torre de vision en bfloat16.

La particularidad de este build es doble: por un lado, aplica abliteration (ablacion direccional del vector de rechazo, segun Arditi et al. 2024) sobre la torre de lenguaje, tomando la direccion de la capa 44 de 64; por otro, cuantiza unicamente el lenguaje a 8 bits mientras conserva los 351 tensores `vision_tower.*` en bf16 para preservar la calidad del camino visual. El resultado ocupa aproximadamente 34 GB en disco (el repo, que incluye otros ficheros, 36,0 GB) y se ejecuta con `mlx-vlm` de forma local y sin conexion.

Su relevancia actual radica en que permite ejecutar un modelo de 32B con capacidades de "screenshot to HTML" enteramente en un Mac con chip de la serie M, sin API ni telemetria, lo que encaja con flujos de desarrollo de UI asistida por IA en entornos privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de vision y torre de lenguaje) |
| Parametros totales | no disponible (el catalogo indica 32B y el tamaño del repo es de 36,0 GB, dato sin verificar) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en la torre de lenguaje; bf16 en la torre de vision (351 tensores `vision_tower.*`); existe variante bf16 y variante 4 bits en la familia |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (framework MLX, libreria `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `Qwen3VLForConditionalGeneration` de Qwen3-VL-32B-Instruct (Alibaba), que combina un transformer de lenguaje con un codificador de vision y un proyector multimodal. AesCode-32B lo afina para una tarea concreta: dada una imagen de referencia (captura de pantalla), generar el codigo HTML/CSS que la reproduce. Segun la model card, el entrenamiento original se describe en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), que introduce recompensas multimodales desacopladas; no se dispone de datos sobre numero de tokens, composicion del dataset ni si se uso RLHF o DPO.

Sobre este modelo base, divinetribe aplica dos transformaciones. Primero, abliteration: ablacion direccional sobre la torre de lenguaje usando la direccion de rechazo extraida de la capa 44 de 64, siguiendo la tecnica de Arditi et al. (arXiv:2406.11717); la torre de vision no se modifica. Segundo, cuantizacion a 8 bits exclusivamente del lenguaje, manteniendo el `vision_config` y el processor intactos. La model card indica que este build paso un control de calidad basado en auditar una captura real de una pagina de producto, pidiendo al modelo un analisis SEO, de marketing y de accesibilidad, ademas de textos alternativos para las imagenes, y que los resultados fueron equivalentes a los de la version a precision completa.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una imagen de referencia (slides, posters, dashboards, paginas de producto).
- Generacion de imagen a texto (pipeline `image-text-to-text`) y comprension visual de capturas de pantalla.
- Extraccion y redaccion de textos alternativos (alt-text) y analisis de accesibilidad, SEO y marketing sobre imagenes de interfaz.
- Generacion de texto conversacional en ingles.
- Capacidad multimodal con vision activa: la torre de vision se mantiene en bf16 para que siga "viendo".
- Comportamiento sin rechazo por defecto fruto de la abliteration (esto es una caracteristica, no una garantia de correccion).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multietapa: no disponible en la informacion proporcionada (la model card menciona su uso dentro de Claude Code Local, pero sin detallar el mecanismo).
- Capacidad de thinking mode: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la etiqueta de idioma.

## Casos de uso

- Recreacion de interfaces a partir de capturas: se suministra una captura de un dashboards o una pagina web y el modelo devuelve un unico fichero HTML con CSS en linea; es el caso de uso principal para el que fue afinado el modelo base y el que valida la model card en su control de calidad.
- Maquetacion de posters y slides para marketing: al recibir una referencia visual, el modelo produce el codigo maquetado equivalente, reduciendo el tiempo de prototipado de piezas visuales en entornos agenciales.
- Generacion de alt-text y auditoria de accesibilidad: sobre imagenes ya publicadas, el modelo describe el contenido y propone textos alternativos, como muestran los ejemplos de la model card sobre elementos concretos de la pagina ("Divine Crossing v5 rebuildable concentrate heater...").
- Analisis SEO y de marketing sobre capturas de paginas de producto: la model card demuestra que el modelo identifica el H1, llamadas a la accion, valoraciones por estrellas y outlines, lo que permite revisiones heuristicas automatizadas de paginas.
- Desarrollo local en Mac con Claude Code Local: el proyecto referenciado en la model card (github.com/nicedreamzapp/claude-code-local) integra el modelo para asistencia de codigo sin nube, sin claves de API y sin telemetria, apto para entornos con requisitos de privacidad.
- Prototipado offline de interfaces en equipos con Apple Silicon: con `mlx-vlm` instalado, cualquier Mac de la serie M con suficiente memoria unificada puede generar HTML/CSS localmente, util en entornos sin permisos para servicios externos.
- Educacion y experimentacion con tecnicas de alineacion: el modelo es un caso practico reproducible de abliteration sobre una torre de lenguaje con torre de vision preservada, util para estudiar como afecta la ablacion direccional a las capacidades multimodales.

## Benchmarks y rendimiento

Los unicos datos publicados que cubren el modelo base son los del paper de AesCode (300 muestras de estilo infografia, evaluadas en cumplimiento de reglas y calidad visual). La model card advierte de que no existe un leaderboard independiente que liste AesCode.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

Estos resultados corresponden al modelo original de Microsoft, no a esta cuantizacion concreta; la model card asegura que el build de 8 bits paso el mismo control de calidad visual que la version bf16, pero no publica metricas numericas propias. Para evaluaciones generales de vision del backbone, remite a la ficha oficial de Qwen3-VL.

## Requisitos de hardware

- Tamano en disco: aproximadamente 34 GB; el repositorio ocupa 36,0 GB. La cuantizacion a 8 bits del lenguaje reduce a la mitad el espacio frente a la variante bf16.
- VRAM / memoria unificada: no disponible como cifra oficial; al ser MLX sobre Apple Silicon, se ejecuta en memoria unificada del chip, y por el tamano en disco cabe esperar una necesidad del orden de los 34-40 GB de memoria unificada, pero esta estimacion no figura en la model card.
- GPU recomendadas: exclusivamente Apple Silicon (serie M) con memoria unificada suficiente; no se ofrece soporte para GPU NVIDIA (A100, H100, RTX 4090) en este build al ser formato MLX.
- Ejecucion en GPU consumer: los Mac con chip de la serie M de gama alta y memoria unificada amplia son el escenario objetivo; el resto de GPU de consumo no aplica a este formato.
- Despliegue: `mlx-vlm` (con `mlx_vlm.generate`), sobre macOS con Apple Silicon; no se indican otros motores como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall benchmark AesCode) | Licencia | Ejecucion |
|---|---|---|---|---|---|
| divinetribe/AesCode-32B-abliterated-MLX-8bit | 32B | no disponible | no disponible (hereda AesCode-32B) | Apache 2.0 | Apple Silicon via MLX |
| microsoft/AesCode-32B | 32B | no disponible | 85,89 | no disponible en esta ficha | no disponible |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61,10 (con imagen de referencia) | no disponible en esta ficha | no disponible |
| Qwen3-VL-32B base (mismo benchmark) | 32B | no disponible | 61,10 | no disponible en esta ficha | no disponible |

Como comparativa cualitativa, la model card cita Claude Opus 4.8 con 76,78 y GPT-5.5 con 76,31 en el mismo benchmark, ambos sin imagen de referencia; son modelos comerciales cerrados, sin pesos abiertos ni cuantizacion local. Los datos de contexto y otras metricas generales de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. Al estar entrenado solo en ingles, el comportamiento fuera de ese idioma no esta evaluado.
- Alucinacion: la model card advierte de que ni la abliteration ni la cuantizacion hacen que la salida sea correcta; el usuario es responsable de lo que construya con el modelo.
- Contexto e idioma: la longitud de contexto no se especifica en la ficha; el unico idioma declarado es el ingles.
- Licencia: Apache 2.0 segun las etiquetas del repositorio, aunque la ficha del modelo base no detalla condiciones especificas; conviene verificar la licencia del modelo base antes de un uso comercial.
- Abliteration: eliminar la direccion de rechazo reduce las reticencias del modelo y aumenta el riesgo de generar contenido no deseado; la torre de vision no se modifica, por lo que la atenuacion de rechazo recae solo en el lenguaje.
- Cuantizacion: la cuantizacion a 8 bits intercambia algo de precision por tamano; la model card asegura que no degrada la capacidad visual pero no publica metricas numericas.
- Formato restringido: el build esta empaquetado para MLX y `mlx-vlm`, por lo que no es directamente utilizable en otros frameworks sin reconversion.
- Uso agente: la model card no documenta el soporte de tool calling ni de razonamiento multietapa, por lo que no debe asumirse en produccion sin evaluacion propia.
- No es un modelo generalista: su afinado esta orientado a generar HTML/CSS desde capturas, y el rendimiento en tareas generales de vision y lenguaje no esta evaluado independientemente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Variante 4 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Paper de AesCode: https://arxiv.org/abs/2610.18860
- Paper de abliteration (Arditi et al.): https://arxiv.org/abs/2406.11717
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm
