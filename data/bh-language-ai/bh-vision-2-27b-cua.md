# BH-Language-AI/bh-vision-2-27b-cua

## Resumen

BH-Vision-2-27B-CUA es un adaptador LoRA de visión-lenguaje entrenado para *computer-use GUI grounding*: localizar el elemento de interfaz solicitado en una captura de pantalla y devolver sus coordenadas normalizadas (0-1000). Lo desarrolla BH-Language-AI sobre el modelo base Qwen/Qwen3.5-27B, un transformer denso de 27,8B parámetros bajo licencia Apache-2.0. El repositorio contiene solo los pesos del adaptador (1,3 GB en safetensors), no un modelo fusionado ni cuantizaciones GGUF.

El modelo resuelve un problema concreto de los agentes de ordenador: traducir una instrucción en lenguaje natural a un punto de clic fiable sobre interfaces de escritorio. Sobre el protocolo oficial ScreenSpot-Pro (1.581 anotaciones) obtiene un 71,73 % de acierto en una pasada y un 78,05 % con una segunda pasada de zoom al 50 %, con un 0 % de fallos de parseo. Frente al mejor modelo de 8B publicado en el mismo harness (80,96 %) la brecha es de 2,9 puntos porcentuales, concentrada casi toda en iconos no textuales.

Es relevante ahora por su soporte multilingüe (bosnio, croata, serbio e inglés) y porque documenta con detalle el truco técnico de mayor impacto en este tipo de pipelines: reescalar el recorte del zoom a la resolución original, que aporta +6,3 pp frente a +2,5 pp sin ese reescalado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-27B) con adaptador LoRA r64 / α128 |
| Parámetros totales | 27,8B en el modelo base; tamaño no disponible para el adaptador (repo de 1,3 GB) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo distribuye solo el adaptador en bf16) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-27B, un transformer denso de 27,8B parámetros con torre de visión, entrenado específicamente para grounding sobre capturas de pantalla. La configuración del LoRA es r64 con α128, entrenado en bf16 con DDP sobre 8 GPU MI250X en el supercomputador LUMI-G durante 320 pasos de optimización con acumulación de gradiente 2 (unos 5.100 ejemplos vistos), tasa de aprendizaje de 1e-6 y resolución de entrada de 2 MP.

Los datos de entrenamiento son 408.000 pares de escritorio profesionales de GroundCUA más un 15 % de pares propios de accesibilidad de Windows. El texto de la model card no detalla composición adicional del dataset, número total de tokens ni si hubo etapas de RLHF o DPO.

La innovación operativa destacada es el esquema de dos pasadas con zoom: la primera predice un punto sobre la captura completa; la segunda recorta un 50 % centrado en ese punto, reescala el recorte al tamaño original con interpolación bicúbica y vuelve a predecir. El reescalado es obligatorio en la implementación del autor: sin él el zoom solo aporta +2,5 pp, y con él +6,3 pp, porque un recorte del 50 % tiene 4 veces menos píxeles y, sin reescalado, el modelo recibe menos tokens y estrecha el encuadre en lugar de aumentar la resolución efectiva.

## Capacidades

- Grounding de interfaz gráfica: devuelve coordenadas normalizadas (0-1000) del elemento solicitado en la imagen.
- Llamada a herramienta vía tool calling: la salida esperada es un objeto JSON `computer_use` con `action: left_click` y `coordinate` dentro de etiquetas XML de tool call.
- Salida estructurada con formato consistente (0 % de fallos de parseo en los 1.581 casos evaluados).
- Comprensión de texto y de iconos no textuales en capturas de escritorio, con rendimiento medido de 87,1 % en texto y 63,4 % en iconos en modo zoom.
- Soporte multilingüe de instrucciones en bs, hr, sr y en.
- Inferencia en dos pasadas con zoom y reescalado para aumentar la precisión en elementos pequeños.
- No se documentan capacidades de generación de código, matemáticas, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de tareas de escritorio en aplicaciones profesionales: el modelo traduce instrucciones como "abre preferencias de red" a un clic concreto sobre la UI, por lo que es adecuado para agentes que operan software de escritorio de forma desatendida.
- Agentes de computer use multi-paso: integrado en un bucle de ejecución donde cada paso requiere localizar un control, el modelo proporciona un punto de clic consistente con 0 % de fallos de parseo, lo que simplifica la lógica de recuperación del orquestador.
- Testing de regresión de interfaces: un pipeline de CI puede comparar el punto predicho para un selector con la caja delimitadora esperada y detectar cambios de maquetación que rompan la accesibilidad.
- Soporte de accesibilidad para usuarios con limitaciones motoras: la instrucción en lenguaje natural se convierte en la coordenada de destino sobre la pantalla, con el modelo aprendido sobre datos de accesibilidad de Windows.
- Asistentes multiidioma para mercados del sureste de Europa: es uno de los pocos adaptadores de grounding que cubre bosnio, croata y serbio además del inglés, adecuado para interfaces localizadas en esas lenguas.
- Supervisión y anotación de capturas: generación automática de etiquetas de elementos de UI para construir datasets propios, aprovechando el esquema de zoom para controles de tamaño reducido (iconos de barra de herramientas, botones de 16 píxeles).
- Despliegue como capa de grounding dentro de una cascada: el propio autor documenta un sistema de tres modelos que alcanza 85,71 % en las 1.581 anotaciones, donde este modelo puede actuar como componente intermedio.

## Benchmarks y rendimiento

Protocolo oficial ScreenSpot-Pro, 1.581 anotaciones completas, harness `likaixin2000/ScreenSpot-Pro-GUI-Grounding`, `max_pixels=1e8`, `smart_resize(factor=32)`, decodificación greedy, métrica point-in-bbox inclusiva sin tolerancia.

| Modo | Media | Texto (977) | Icono (604) | Fallos de parseo |
|---|---|---|---|---|
| Sin zoom (1 pasada) | 71,73 % | 83,0 % | 53,5 % | 0 |
| Con zoom 50 % (2 pasadas, reescalado al original) | 78,05 % | 87,1 % | 63,4 % | 0 |

| Modelo | Media | Texto | Icono |
|---|---|---|---|
| Cascada Indeed-UI-32B + KV-Ground-8B | 85,1 | 92,1 | 73,8 |
| Indeed-UI-32B + zoom-in | 82,73 | 90,4 | 70,4 |
| Indeed-UI-8B + zoom-in | 80,96 | 89,9 | 66,6 |
| KV-Ground-8B + zoom | 80,5 | 90,0 | 65,2 |
| Este modelo + zoom 50 % | 78,05 | 87,1 | 63,4 |

La brecha con el mejor modelo de 8B es de 2,9 pp. Datos adicionales del autor: dos etapas de zoom empeoran el resultado (73,86 % sobre 528 casos); zoom al 35 % en una sola pasada da 75,55 % (683 casos); un selector K-candidatos con verificador YES/NO no aporta mejora porque las puntuaciones saturan, con oracle@8 de 84,5 %.

## Requisitos de hardware

- VRAM estimada: con el base en bf16, en torno a 56 GB solo para pesos (27,8B × 2 bytes) más soporte de visión y activaciones; no disponible la cifra exacta del autor.
- GPU recomendadas: el adaptador se entrenó en 8×MI250X (LUMI-G); para inferencia en bf16 hacen falta GPU de 80 GB o reparto en varias unidades (A100/H100 de 80 GB, varias L40S o partitioning por `device_map="auto"`).
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en bf16; sería necesario cuantizar el modelo base, opción no distribuida en este repositorio.
- Despliegue: Transformers con `AutoProcessor` y `AutoModelForImageTextToText` del base más `PeftModel.from_pretrained` del adaptador; requiere `trust_remote_code=True` y fijar `max_pixels = 1e8` en el procesador de imagen. vLLM, llama.cpp o Ollama no están soportados para este formato de adaptador.
- Latencia y throughput: no disponibles en la información proporcionada; el modo con zoom duplica el número de pases de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Media ScreenSpot-Pro | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 27,8B (denso, LoRA) | 78,05 % con zoom 50 % | No disponible | Apache-2.0 | Adaptador PEFT, requiere base |
| Indeed-UI-8B | 8B | 80,96 % con zoom-in | No disponible | No disponible | Publicado |
| KV-Ground-8B | 8B | 80,5 % con zoom | No disponible | No disponible | Publicado |
| Indeed-UI-32B | 32B | 82,73 % con zoom-in | No disponible | No disponible | Publicado |
| Cascada Indeed-UI-32B + KV-Ground-8B | 32B + 8B | 85,1 % | No disponible | No disponible | Sistema combinado |

## Limitaciones y advertencias

- Los iconos no textuales son la principal fuente de error: 63,4 % frente al 87,1 % en texto.
- Dos etapas de zoom degradan el resultado (73,86 %): demasiado zoom destruye el contexto de la pantalla.
- El zoom por debajo del 50 % (35 %) es peor: 75,55 %.
- El reescalado del recorte al tamaño original es obligatorio; omitirlo reduce la ganancia del zoom de +6,3 pp a +2,5 pp.
- La selección de K candidatos con verificador YES/NO no mejora la predicción base.
- El repositorio contiene solo el adaptador: no hay modelo fusionado ni GGUF, por lo que no es desplegable por sí solo.
- Algunos campos de la model card usan la ruta antigua `BH-Language-AI/lumi-vl-27b-cua` en el código de ejemplo; el repo se renombró a `bh-vision-2-27b-cua`.
- Los espejos en GitCode, CSDN y similares no se actualizan; pueden faltar correcciones como el tokenizer del 2026-12-05.
- Los resultados de 85,71 % pertenecen a una cascada de tres modelos, no a este repositorio.
- Cobertura lingüística limitada a bs, hr, sr y en; no se documenta comportamiento en castellano.
- Licencia Apache-2.0 en el adaptador y en el base, sin restricciones comerciales documentadas adicionales.
- El modelo está orientado a predicción de clic, no a razonamiento general ni generación de código; el prompt del sistema y el formato de tool call condicionan el uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-vision-2-27b-cua
- Colección BH-Vision: https://huggingface.co/collections/BH-Language-AI/bh-vision
- Cascada de referencia: https://huggingface.co/BH-Language-AI/gama-cascade-sspro
- Repositorio de predicciones y scorer: https://github.com/gamai-io/cua
- Harness de evaluación: likaixin2000/ScreenSpot-Pro-GUI-Grounding (referencia del autor, sin URL completa)
- Modelo base: Qwen/Qwen3.5-27B (Hugging Face)
