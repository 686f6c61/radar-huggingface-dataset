# danger-room/MadStickArt

## Resumen

MadStickArt es un decodificador neuronal de rasterizado especializado en la reconstrucción de fotogramas de storyboard con figuras de palo. Lo desarrolla el usuario danger-room y se distribuye bajo licencia Apache 2.0. A diferencia de los modelos generativos de imagen convencionales, no sintetiza escenas desde cero: recibe cuatro máscaras de layout explícitas (actores, escenario, utilería y movimiento) y produce un fotograma en escala de grises de 956 × 400 píxeles con una relación de aspecto de 2,39:1.

El modelo es extremadamente compacto: 61.296 parámetros totales según los pesos en safetensors, lo que lo sitúa en el rango de un decodificador ligero más que de una red generativa de gran escala. Forma parte de un pipeline mayor (madstickartmodel 0.1.0) en el que un planificador de escena basado en StrandsAgents completa los controles ausentes y un renderizador procedural calcula la geometría; el modelo neuronal se limita a rasterizar ese layout ya decidido.

Su relevancia actual reside en el nicho: proporciona una capa de rasterizado determinista y reproducible para la generación de datos sintéticos de storyboard, con versionado semántico (v0.1.0 a v0.9.0), checksums de catálogo y dataset, y métricas declaradas sobre un split de test aislado por título. No genera texto de historia ni elige la composición a partir de píxeles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador neuronal de rasterizado (neural raster decoder) condicionado por layout; detalles de capas no disponibles |
| Parámetros totales | 61.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería pytorch) |
| Entrada | 4 máscaras de layout: actores, escenario, utilería y movimiento |
| Salida | Fotograma en escala de grises de 956 × 400 px, relación 2,39:1 |
| Tamaño del repo | 0,2 GB |
| Versión descrita | v0.9.0 |

## Arquitectura y entrenamiento

La arquitectura es un decodificador neuronal que transforma un layout estructurado en un raster. El pipeline separa responsabilidades: el Strands Decider (modelo StrandsAgents/strands-decider-2B-hobson-v19, revisión bb282d786bc251fd4e3068de3ada9ddbb38127cd) rellena controles de escena ausentes, el renderizador procedural calcula la geometría y el decodificador neuronal produce el fotograma final. Los controles explícitos del usuario y la colocación manual tienen prioridad sobre las decisiones automáticas. El modelo no elige la composición a partir de píxeles ni genera texto de historia.

El entrenamiento de v0.9.0 parte de pesos nuevos durante 16 épocas fijas sobre 54.592 filas únicas. Quince packs nuevos (Loop 16–20) aportan escenas de entrenamiento, validación y held-out, mientras que cuarenta y cinco packs anteriores aportan replay acotado de entrenamiento y validación, con exactamente dos presentaciones de cada fila seleccionada por época. También se reutilizan cinco dominios pre-loop, una fuente canónica v0.3 acotada y la fuente rotada original v0.5. Las escenas de test retenidas nunca entran en la optimización. El catálogo primario de arqueología consta de 640 pares (1 género, 4 títulos fuente) y los objetivos son renders vectoriales procedurales de un profesor sintético, no fotogramas ni guiones reales. El checkpoint se seleccionó por pérdida de validación.

## Capacidades

- Rasterizado condicionado por layout: reconstruye un fotograma de storyboard a partir de cuatro máscaras explícitas (actores, escenario, utilería, movimiento).
- Composición procedural: el renderizador incluido soporta 246 ajustes de escena y 373 props.
- Cumplimiento de contrato de salida: genera siempre imágenes de 956 × 400 px en escala de grises con relación 2,39:1.
- Reproducibilidad: versionado por tags inmutables (v0.1.0 a v0.9.0), checksums SHA-256 de catálogo y manifiesto de dataset.
- Integración en pipeline Python: paquete madstickartmodel 0.1.0 con decisiones estructuradas de escena y composición procedural.
- Relleno de controles ausentes mediante Strands Decider, con prioridad para los controles explícitos del usuario.
- Generación de datos sintéticos de storyboard con figuras de palo.
- No soporta tool calling, agentes multi-paso, visión de entrada, audio ni generación de texto.

## Casos de uso

- Generación de datos sintéticos para entrenamiento: el modelo produce pares layout-fotograma de forma determinista, útil para crear datasets de visión por computador con ground truth geométrico exacto y checksums verificables.
- Previsualización de storyboards en pipelines de animación: dado un layout con actores, escenario, utilería y movimiento, el decodificador rasteriza un fotograma consistente de 956 × 400 px para revisión temprana de composición.
- Rasterizado reproducible en producción: los tags inmutables y los checksums permiten fijar una versión concreta y garantizar que el mismo layout produce el mismo raster en distintas ejecuciones.
- Herramienta educativa de composición: el renderizador con 246 ajustes y 373 props permite explorar variaciones de escena manteniendo el contrato de salida fijo.
- Investigación en decodificadores condicionados por layout: con 61.296 parámetros, sirve como baseline ligero para estudiar la relación entre máscaras estructuradas y rasterizado neuronal frente a baselines bilineales (IoU 0,2405 en test).
- Prototipado de interfaces de storyboard en navegador: el Space de playground permite probar el flujo layout a imagen sin infraestructura local, aunque su versión desplegada se registra por separado en model-provenance.json.
- Automatización de pruebas de regresión visual: al ser determinista y compacto, puede integrarse en CI para detectar cambios en el renderizador comparando IoU y MAE contra referencias congeladas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el split de test sintético con títulos aislados:

| Métrica | Valor | Conjunto |
|---|---|---|
| Foreground IoU (umbral de tinta 0,35) | 0,6361 | Test, 160 escenas |
| Pixel MAE | 0,0335 | Test, 160 escenas |
| Foreground IoU (validación) | 0,6933 | Validación, 13.664 escenas |
| IoU baseline bilineal (unión) | 0,2405 | Test |

Las métricas miden la concordancia con el profesor procedural sintético, no juicios humanos sobre calidad narrativa, composición o legibilidad.

## Requisitos de hardware

- VRAM estimada: muy baja; con 61.296 parámetros y un repo de 0,2 GB, la inferencia cabe holgadamente en cualquier GPU consumer, incluso en tarjetas con 4 GB o menos.
- GPU recomendadas: no se requieren GPU de datacenter; una RTX 3060, RTX 4090 o cualquier GPU integrada moderna es suficiente. También puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: PyTorch nativo (librería declarada), pipeline Python madstickartmodel 0.1.0 y el Space de playground en navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de decodificadores de rasterizado condicionados por layout con este tamaño y contrato de salida. El baseline interno reportado es el bilineal por unión (IoU 0,2405 en test frente a 0,6361 del modelo). Para alternativas externas: no disponible.

## Limitaciones y advertencias

- El modelo no genera texto de historia ni elige la composición a partir de píxeles; depende de un layout de entrada y de un planificador externo para los controles ausentes.
- Las métricas declaradas no están verificadas (verified: false) y miden concordancia con un profesor procedural sintético, no calidad percibida por humanos.
- El catálogo de entrenamiento es reducido y homogéneo: 640 pares, 1 género y 4 títulos fuente, con procedencia histórica etiquetada como arqueología; la generalización a otros estilos o géneros no está demostrada.
- Idioma declarado únicamente inglés (en).
- El Space de playground se despliega por separado y puede tener versión de modelo y renderizador distintas a las de este release; conviene consultar su model-provenance.json.
- La model card advierte de que la tarjeta preparada no establece la finalización de los pasos de publicación y verificación en ambos repositorios; conviene fijar el tag v0.9.0 para descargas reproducibles.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y no se ofrece garantía.
- Riesgo de alucinación en el sentido de artefactos de rasterizado: al ser un decodificador, puede producir trazos inconsistentes con el layout cuando la entrada se aleja de la distribución sintética de entrenamiento.
- No apto para generación de imágenes fotorrealistas ni para tareas de visión, texto o razonamiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danger-room/MadStickArt
- Repositorio de la versión v0.9.0: https://huggingface.co/danger-room/MadStickArt/tree/v0.9.0
- Repositorio original v0.1.0: https://huggingface.co/danger-room/MadStickArt-v0.1.0
- Space de playground: https://huggingface.co/spaces/danger-room/MadStickArt-Playground
- Planificador Strands Decider: StrandsAgents/strands-decider-2B-hobson-v19 (revisión bb282d786bc251fd4e3068de3ada9ddbb38127cd)
