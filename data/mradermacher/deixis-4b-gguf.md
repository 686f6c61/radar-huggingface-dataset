# mradermacher/Deixis-4B-GGUF

## Resumen

Deixis-4B es un modelo de visión-lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) especializado en *GUI grounding* y *screen grounding*: localizar elementos de interfaz en capturas de pantalla y devolver sus coordenadas, una tarea fundamental para agentes de computer-use, automatización de navegador y RPA. El modelo base fue desarrollado por eschatia labs (organización `eschatialabs` en Hugging Face) y esta ficha documenta la versión cuantizada en GGUF publicada por mradermacher, que permite ejecutarlo en hardware de consumo.

La relevancia actual del modelo radica en su enfoque en el despliegue en el borde (edge/on-device): con cuantizaciones que van desde 2,1 GB (Q2_K) hasta 8,5 GB (f16), está pensado para integrarse en flujos de automatización de escritorio y accesibilidad sin depender de infraestructura en la nube. La model card menciona explícitamente la arquitectura `qwen3_5` y capacidades de *refusal* (rechazo), lo que sugiere que el modelo puede negarse a ejecutar acciones inseguras o ambiguas.

El modelo es multilingüe (inglés, turco, alemán, japonés, coreano y chino), se distribuye bajo licencia Apache 2.0 y se acompaña de un conjunto de evaluación propio, `eschatialabs/DeixisBench`. Su tamaño compacto y su enfoque vertical lo convierten en una alternativa interesante frente a modelos de propósito general mucho más grandes para tareas de grounding de interfaz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en `qwen3_5` (según tags de la model card) |
| Parametros totales | 4.205.751.296 (≈4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; además mmproj-Q8_0 y mmproj-f16 para el codificador multimodal |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta ficha); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con `qwen3_5` y `vision-language`, lo que indica una arquitectura transformer multimodal con un codificador visual acoplado a un modelo de lenguaje de la familia Qwen 3.5, aunque no se detallan en la información disponible ni el número de capas, ni la dimensión oculta, ni el mecanismo de atención. El modelo base (`eschatialabs/Deixis-4B`) se distribuye en safetensors con 4.205.751.296 parámetros totales, y la versión GGUF incluye archivos `mmproj` separados para el proyector multimodal, lo que confirma la separación entre torre visual y modelo de lenguaje.

En cuanto al entrenamiento, la única información disponible es que se utilizó el dataset `eschatialabs/DeixisBench`, un benchmark propio del autor del modelo orientado a grounding de interfaz. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Las etiquetas `pointing`, `bounding-box` y `refusal` sugieren que el modelo fue entrenado específicamente para predecir coordenadas y para rechazar peticiones fuera de dominio o potencialmente peligrosas, pero no hay detalles técnicos publicados en la información disponible.

## Capacidades

- GUI grounding: localización de elementos de interfaz en capturas de pantalla y devolución de coordenadas o cajas delimitadoras.
- Screen grounding: interpretación de la disposición visual de una pantalla para identificar regiones interactivas.
- Computer-use y agentes de escritorio: base para controlar ratón y teclado mediante coordenadas predichas.
- Automatización de navegador y web agents: identificación de botones, campos y enlaces en páginas renderizadas.
- Refusal: capacidad de rechazar peticiones ambiguas o inseguras, según la etiqueta `refusal` de la model card.
- Multilingüismo: comprensión de instrucciones en inglés, turco, alemán, japonés, coreano y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatización de pruebas de interfaz (UI testing): el modelo puede localizar botones y campos en capturas de pantalla generadas por el pipeline de CI, permitiendo aserciones visuales sin selectores frágiles de DOM; su tamaño compacto facilita ejecutarlo en el mismo runner.
- RPA de escritorio: para flujos que operan sobre aplicaciones nativas sin API, el modelo predice las coordenadas de los controles a pulsar a partir de una captura, integrándose en herramientas como PyAutoGUI o Playwright.
- Agentes de navegador: dado un objetivo en lenguaje natural ("pulsa el botón de enviar"), el modelo devuelve la caja delimitadora del elemento correspondiente en la página renderizada, habilitando agentes web multi-paso.
- Accesibilidad: descripción y localización de elementos de interfaz para usuarios con discapacidad visual, traduciendo la pantalla a instrucciones accionables o resaltando regiones relevantes.
- Asistentes on-device: al caber en cuantizaciones de 2,1 a 4,6 GB, puede desplegarse en portátiles consumer o dispositivos edge para asistentes de automatización locales sin enviar capturas de pantalla a la nube.
- Soporte multilingüe en automatización: instrucciones en turco, alemán, japonés, coreano o chino sobre interfaces en esos idiomas, útil para equipos de QA distribuidos geográficamente.
- Extracción de datos de formularios: localización de campos en capturas de documentos o pantallas de ERP para posterior OCR y volcado estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente referencia el dataset `eschatialabs/DeixisBench`, pero no incluye métricas numéricas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ≈ 2,1 GB; Q3_K_S ≈ 2,2 GB; Q4_K_S ≈ 2,7 GB; Q4_K_M ≈ 2,8 GB; Q5_K_M ≈ 3,2 GB; Q6_K ≈ 3,6 GB; Q8_0 ≈ 4,6 GB; f16 ≈ 8,5 GB. Añadir 0,5-0,8 GB para el proyector multimodal (`mmproj`).
- GPU recomendadas: para f16, una GPU con 12-16 GB (RTX 4080/4090, A10, L4); para Q4_K_M o Q5_K_M, una GPU con 6-8 GB (RTX 3060, RTX 4060, RTX 2070) es suficiente; para Q2_K, incluso GPUs de 4 GB.
- Cabe en GPU consumer: sí, en todas las cuantizaciones desde Q2_K hasta Q8_0; f16 requiere una GPU de gama alta consumer o profesional.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (todos vía GGUF); el modelo base en safetensors puede servirse con vLLM o TGI, aunque la información disponible no confirma soporte oficial.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del backend, la cuantización y el hardware.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones detalladas de modelos comparables de grounding de interfaz, por lo que la comparación cuantitativa no está disponible. Cualitativamente, Deixis-4B se posiciona en el segmento de modelos pequeños (≈4 B) especializados en GUI grounding, frente a alternativas de propósito general de mayor tamaño que requerirían más VRAM. La comparación con esas alternativas en parámetros, contexto, rendimiento, licencia y disponibilidad no está disponible.

## Limitaciones y advertencias

- No se han publicado métricas de sesgo en la información disponible; al ser un modelo entrenado sobre capturas de pantalla, puede heredar sesgos de las interfaces y datasets de origen.
- Riesgo de alucinación de coordenadas: en elementos pequeños, ocluidos o con bajo contraste, el modelo puede devolver cajas delimitadoras incorrectas; conviene validar con heurísticas o un segundo paso de verificación.
- La longitud de contexto no está documentada, lo que impide garantizar el manejo de capturas de alta resolución o conversaciones multi-turno largas.
- Cobertura idiomática limitada a en, tr, de, ja, ko y zh; no se garantiza comportamiento en castellano ni en otras lenguas.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la model card no detalla restricciones adicionales del modelo base; conviene revisar la ficha de `eschatialabs/Deixis-4B` antes de un despliegue en producción.
- El modelo está orientado a grounding y refusal; no se documentan capacidades generales de generación de texto, código o matemáticas, por lo que no debe asumirse un rendimiento de propósito general.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar la precisión de las coordenadas; para producción se recomienda Q4_K_M o superior.
- No hay información sobre latencia ni throughput, por lo que los requisitos de tiempo real deben validarse empíricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Deixis-4B-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-4B
- Dataset de evaluación: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Página de descargas del cuantizador: https://hf.tst.eu/model#Deixis-4B-GGUF
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
