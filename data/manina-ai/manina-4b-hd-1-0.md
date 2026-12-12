# manina-ai/Manina-4B-HD-1.0

## Resumen

Manina-4B-HD-1.0 es un modelo de visión-lenguaje de 4.660 millones de parámetros (4,66 B) especializado en *GUI grounding*: localizar elementos de interfaz (botones, iconos, campos de texto) directamente sobre capturas de pantalla en un único pase hacia delante. Lo desarrolla manina-ai sobre el modelo base Qwen/Qwen3.5-4B y está orientado a agentes móviles y *computer use*, es decir, a que un agente pueda pulsar el elemento correcto de una app Android o iOS a partir de una instrucción en lenguaje natural.

Su innovación principal es que no genera las coordenadas dígito a dígito como tokens de texto, sino que incorpora una cabeza de lectura espacial externa (`manina_locator`, en `locator.safetensors`) que predice directamente la presencia del objetivo, la caja delimitadora normalizada, el punto de clic y una confianza de localización. Todo ello con un presupuesto visual máximo de 1.280 tokens (32×32 píxeles por token visual fusionado) y sin recortes iterativos de zoom.

Es relevante ahora porque demuestra que un modelo de 4 B puede superar a modelos de 8 B en la tarea concreta de grounding móvil, abaratando el coste de despliegue de agentes de interfaz. La ficha se basa en la información publicada en Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) sobre Qwen3.5, con cabeza de lectura espacial externa `manina_locator` |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible explícitamente; presupuesto visual máximo de 1.280 tokens visuales por captura |
| Tipos de cuantizacion | no disponible en esta versión (la 1.0 no es compatible con `convert_hf_to_gguf.py`; los GGUF oficiales están en Manina-4B-HD-1.1-GGUF) |
| Idiomas soportados | inglés y chino simplificado (evaluados con 92,6 %+ y 93,9 %+ de grounding); lista completa no disponible |
| Licencia | manina-research-1.0 (licencia `other`, ver archivo LICENSE del repo) |
| Formato de pesos | safetensors (`transformers`); incluye `locator.safetensors` separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de tipo visión-lenguaje, y le añade una cabeza de lectura espacial (`manina_locator`) que se mantiene congelada en este release para garantizar la reproducibilidad exacta de los resultados del paper arXiv:2612.00985. En lugar de decodificar coordenadas como texto, el modelo realiza un único pase sobre la captura de pantalla, comprime la imagen a un máximo de 1.280 tokens visuales (cada token visual fusionado cubre 32×32 píxeles) y la cabeza espacial emite directamente presencia del objetivo, caja `[x1, y1, x2, y2]` normalizada, punto de clic `(x, y)` y una puntuación de calidad de localización.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card sí indica que la evaluación se realizó en modo determinista, greedy y de un solo pase, sin recortes iterativos ni ensembles de test-time, lo que subraya la eficiencia del enfoque de pase único frente a métodos de zoom multi-turno.

## Capacidades

- Localización de elementos de interfaz (GUI grounding) en capturas de pantalla de móvil, escritorio y web en un único pase.
- Predicción de caja delimitadora normalizada, punto de clic y confianza de localización mediante la cabeza espacial.
- Detección de presencia del objetivo (si el elemento solicitado existe o no en la pantalla).
- Instrucciones en lenguaje natural para describir el elemento a localizar.
- Soporte bilingüe inglés y chino simplificado en interfaces reales de móvil, incluidas *super-apps* densas.
- Orientación a agentes móviles y *computer use* (automatización de interacción con apps).
- No se documenta en la información disponible soporte de *tool calling*, razonamiento multi-paso general, visión de imágenes naturales, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Automatización de pruebas de aplicaciones móviles: el modelo recibe la captura de pantalla del dispositivo y una descripción del elemento ("botón compartir en la barra superior") y devuelve el punto de clic, permitiendo generar scripts de UI testing robustos ante cambios de layout sin depender de selectores frágiles.
- Agentes de asistencia en dispositivos: un asistente que ejecuta instrucciones del usuario ("activa el Wi-Fi") traduciendo cada paso en una localización concreta sobre la pantalla, gracias al pase único y a la baja latencia (~300 ms verificados en el Space de ZeroGPU).
- RPA de escritorio y web: localizar campos de formulario o botones en aplicaciones de escritorio y páginas web (317/334 en Desktop y 396/437 en Web de ScreenSpot-v2) para pipelines de automatización de procesos.
- Accesibilidad: interpretar la pantalla y señalar elementos para usuarios con dificultades visuales o motoras, indicando la posición del control solicitado.
- Soporte y onboarding de apps: guiar al usuario señalando visualmente dónde debe pulsar dentro de una aplicación, con confianza de localización para decidir si mostrar la ayuda o pedir aclaración.
- Agentes de *computer use* en producción: integrar el modelo como módulo de grounding dentro de un agente mayor que planifica y ejecuta acciones, aprovechando su tamaño de 4 B para desplegarlo en infraestructura modesta.
- Evaluación de interfaces en control de calidad: detectar si un elemento esperado está presente y correctamente posicionado en distintas resoluciones o idiomas (inglés y chino).

## Benchmarks y rendimiento

Evaluación en ScreenSpot-v2, pase único, determinista y sin zoom-in:

| Modelo | Params | Texto móvil (290) | Icono móvil (211) | Móvil total (501) | Escritorio (334) | Web (437) | Total (1.272) |
|---|---:|---:|---:|---:|---:|---:|---:|
| GUI-Owl-1.5-4B | 4B | — | — | 94,3 % | — | — | — |
| UI-Venus-1.5-2B | 2B | — | — | 95,4 % | — | — | — |
| UI-Venus-1.5-8B | 8B | — | — | 96,6 % | — | — | — |
| Qwen/Qwen3.5-4B (`computer_use`, mismo presupuesto) | 4B | 99,31 % | 89,57 % | 95,21 % (477) | 93,41 % | 90,39 % | 93,08 % (1.184) |
| Manina-4B-HD-1.0 | 4,66 B | 99,31 % (288) | 93,36 % (197) | 96,81 % (485) | 317/334 | 396/437 | 94,18 % (1.198) / 94,34 % (1.200, `support_kl_iou`) |

Datos adicionales: 93 %+ de grounding en inglés (92,6 %+) y chino simplificado denso (93,9 %+); reducción del 36,4 % en la tasa de error de iconos móviles respecto a Qwen3.5-4B con el mismo presupuesto; tercer puesto en el leaderboard iOSWorld (vision-only). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 4,66 B de parámetros en precisión de 16 bits se requieren aproximadamente 9,4 GB de pesos, más el coste de activaciones y del codificador visual.
- GPU recomendadas: no especificadas; por tamaño, cabe en GPUs de 16-24 GB (RTX 4090, A10G, L4) y en A100/H100 para mayor throughput.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) y modelos con 16 GB o más; no confirmado para GPUs de 8-12 GB.
- Opciones de despliegue: `transformers` con el script `manina_hd.py` (dependencias: `torch`, `transformers`, `safetensors`, `Pillow`). Esta versión 1.0 no es compatible con `convert_hf_to_gguf.py`; para llama.cpp, LM Studio u Ollama se indica usar Manina-4B-HD-1.1 y Manina-4B-HD-1.1-GGUF. También hay API alojada (Manina Lite) y un Space de ZeroGPU.
- Latencia: ~300 ms por localización verificados en el Space interactivo de ZeroGPU; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Params | Grounding móvil (ScreenSpot-v2) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Manina-4B-HD-1.0 | 4,66 B | 96,81 % (485/501) | manina-research-1.0 | Pesos en HF (safetensors), API |
| UI-Venus-1.5-8B | 8 B | 96,6 % (484/501) | no disponible | no disponible |
| UI-Venus-1.5-2B | 2 B | 95,4 % | no disponible | no disponible |
| GUI-Owl-1.5-4B | 4 B | 94,3 % | no disponible | no disponible |
| Qwen/Qwen3.5-4B (`computer_use`) | 4 B | 95,21 % (477/501) | no disponible | no disponible |

Manina-4B-HD-1.0 iguala o supera a modelos de mayor tamaño en grounding móvil con menos parámetros, aunque la comparación se limita a esta tarea concreta y no a capacidades generales de visión-lenguaje.

## Limitaciones y advertencias

- Especialización estrecha: está optimizado para GUI grounding; su rendimiento en tareas generales de visión-lenguaje o razonamiento no está documentado.
- La versión 1.0 depende de `locator.safetensors` y no es directamente convertible a GGUF; requiere usar la 1.1 para llama.cpp, LM Studio u Ollama.
- Idiomas evaluados limitados a inglés y chino simplificado; cobertura de otros idiomas no disponible.
- Licencia manina-research-1.0 (tipo `other`): es imprescindible revisar el archivo LICENSE antes de uso comercial; las condiciones exactas no se detallan en la información disponible.
- Riesgo de alucinación de elementos inexistentes: aunque el modelo predice presencia del objetivo, conviene usar la confianza devuelta como umbral en producción.
- Sin datos publicados sobre sesgos, robustez ante capturas de baja calidad o resoluciones extremas, ni sobre latencia en hardware concreto.
- La model card incluye promoción de la API comercial del autor; conviene separar esa información de las capacidades técnicas del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manina-ai/Manina-4B-HD-1.0
- Paper: https://arxiv.org/abs/2612.00985
- Versión 1.1: https://huggingface.co/manina-ai/Manina-4B-HD-1.1
- GGUF 1.1: https://huggingface.co/manina-ai/Manina-4B-HD-1.1-GGUF
- Demo interactiva: https://huggingface.co/spaces/henryht11111/Manina-4B-HD-1.0-Demo
- Repositorio de agente móvil (ESP32/iPhone): https://github.com/onehumanbeing/esp32-iphone-agent
- Prueba en navegador: https://manina.ai/llm
- Documentación de la API: https://manina.ai/llm/docs
- Precios de la API: https://manina.ai/pricing
- CLI: https://manina.ai/cli
