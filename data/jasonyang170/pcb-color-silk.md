# JasonYANG170/PCB-Color-Silk

## Resumen

PCB-Color-Silk es un proyecto de código abierto publicado por el usuario JasonYANG170 en Hugging Face que no es un modelo de pesos en sentido estricto, sino una herramienta de generación de serigrafía (silkscreen) en color para placas PCB, orientada a EasyEDA (嘉立创 EDA). A partir del contorno de la placa, los pads, agujeros y la posición de componentes, genera una imagen PNG transparente alineada con el contorno de la placa, lista para importarse como imagen en la capa de serigrafía superior del editor EDA.

El sistema combina un modelo de regresión de cresta (ridge regression) de 91 pesos, entrenado sobre 320 placas sintéticas y 102.400 puntos de muestreo, con modelos de texto a imagen preentrenados de terceros: FLUX.2 Klein 4B (en GGUF Q4_K_M) para generar la ilustración y Qwen3-4B (GGUF Q4_K_M) para codificar el prompt, más el VAE de FLUX.2. El repositorio no incluye esos pesos externos; el script de descarga los obtiene de ModelScope y el ejecutable de `stable-diffusion.cpp` (Vulkan) de GitHub.

Es relevante porque demuestra un flujo de trabajo completo y reproducible para aplicar ilustración generativa a la fabricación de PCB con proceso de serigrafía en color, con validación geométrica (márgenes de 0,40 mm y zonas prohibidas de 0,35 mm), comprobaciones de alineación del PNG y métricas cuantitativas de composición. La licencia del repositorio no está declarada, lo que limita su uso comercial hasta que el autor la especifique.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: modelo de regresión de cresta (91 pesos) para composición + FLUX.2 Klein 4B (texto a imagen) + Qwen3-4B (codificador de prompt) + VAE de FLUX.2. El repositorio solo incluye el modelo de composición (`models/layout.npz`). |
| Parametros totales | 7.982.059.135 elementos de tensor en el conjunto de componentes externos (3.875.544.576 FLUX.2 Klein 4B + 4.022.468.096 Qwen3-4B + 84.046.372 VAE + 91 pesos de composición) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje con ventana de contexto) |
| Tipos de cuantizacion | GGUF Q4_K_M para FLUX.2 Klein 4B y Qwen3-4B |
| Idiomas soportados | Chino (`zh`) para las descripciones de prompt; el resto del flujo (presets, CLI) está documentado en chino |
| Licencia | No disponible (el repositorio no declara licencia; los modelos externos y el binario se rigen por sus licencias upstream) |
| Formato de pesos | NPZ para el modelo de composición propio; GGUF Q4_K_M para los modelos externos; PNG como salida |

## Arquitectura y entrenamiento

El componente propio es un modelo de regresión de cresta con 91 pesos que predice la visibilidad de la ilustración en función del área imprimible a varias escalas. Se entrenó con 320 placas sintéticas y 102.400 puntos de muestreo, y se evaluó sobre 80 placas sintéticas. El pipeline completo funciona en tres etapas: conversión del Gerber ZIP o del JSON de placa a un `board.json` con objetos reconocidos (GKO, GTS, GTO, GTA y archivos DRL), cálculo de la zona imprimible (margen interior de 0,40 mm y zonas prohibidas a 0,35 mm), y generación de la imagen. En los presets que usan modelo de texto a imagen (`jade`, `mountains`, `orbit`, `ocean`), Qwen3-4B codifica el prompt y FLUX.2 Klein 4B genera la ilustración, que se recorta y encuadra según la sugerencia de composición. Los presets `beast` y `tape` son puramente geométricos, se ejecutan en CPU y no requieren pesos de texto a imagen.

FLUX.2 Klein y Qwen3 se usan con sus pesos preentrenados, sin ajuste fino de estilo PCB. La innovación principal no está en los modelos generativos, sino en la capa de composición y validación: máscara transparente que deja libres los taladros, pads y zonas prohibidas, comprobación de alineación del PNG con el contorno, control de tamaño de archivo (menos de 2.000.000 de bytes) y generación de un `report.json` con distancias mínimas. El entrenamiento se reproduce con `python -m tools.train_layout`.

## Capacidades

- Generación de serigrafía ilustrada en color alineada con el contorno de la placa, en PNG con transparencia.
- Composición automática: localiza la zona imprimible óptima según pads, taladros y contorno, dentro de un modelo de regresión de 91 pesos.
- Modo geométrico determinista sin modelos generativos (`beast`, `tape`): usa agujeros de montaje, slots, pads y dispositivos como elementos del dibujo.
- Generación de ilustración de placa completa o de fondo/textura mediante texto en chino (`--prompt`, presets `jade`, `mountains`, `orbit`, `ocean`).
- Importación de Gerber ZIP (capas GKO, GTS, GTO, GTA y DRL) y conversión a JSON de placa.
- Verificación de alineación y distancias mínimas mediante `pcb_silk.check_png` y `report.json`.
- Interfaz de escritorio con Tkinter (`app.py`) y lanzador de Windows (`启动彩印.cmd`).
- No incluye tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades conversacionales.

## Casos de uso

- Personalización estética de placas de desarrollo y hobby: aplicar una ilustración de placa completa (por ejemplo, paisaje de montaña o motivo oceánico) a una PCB de la EDA para obtener un acabado visual distintivo antes de fabricar.
- Serigrafía funcional con motivos reconocibles: usar un par de agujeros de montaje como ojos y los pads de una fila como dientes para crear un motivo de criatura en placas didácticas o de exposición.
- Prototipos de producto con imagen de marca: generar la serigrafía de una placa pequeña (44 × 22 mm en el ejemplo) respetando sacrificios de margen y zonas prohibidas, lista para importar en EasyEDA.
- Verificación previa de composición: ejecutar el modelo de composición y el comprobador de PNG para confirmar que la ilustración no invade taladros, pads ni zonas prohibidas antes de exportar los archivos de fabricación.
- Automatización de pipeline de diseño de PCB: integrar `pcb_silk.gerber_board` y `infer.py` en un flujo CI para generar y validar la serigrafía en cada versión de placa, aprovechando `--out` y las comprobaciones de `check_png`.
- Docencia y demostraciones de EDA: el modo geométrico en CPU permite generar ejemplos sin GPU ni descarga de pesos, útil en entornos de aula.
- Exploración de serigrafía generativa: experimentar con prompts en chino y distintas semillas (`--seed`) para comparar composiciones sobre una misma placa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje. Sobre el modelo de composición sí se publican métricas internas de evaluación geométrica:

| Metrica | Baseline de ventana unica | Modelo de composicion |
|---|---:|---:|
| Error absoluto medio de prediccion de visibilidad (↓) | 0,04030 | 0,00604 |
| Puntuacion de objetivo sintetico en posicion recomendada (↑) | 0,87397 | 0,95340 |
| Diferencia respecto a la mejor posicion de la placa (↓) | 0,08470 | 0,00526 |

Además, `evaluation.json` registra que las 6/6 imágenes PNG de la placa de ejemplo superaron la comprobación independiente de relectura con la misma máscara transparente. El autor advierte que estas métricas miden el comportamiento geométrico y no la calidad estética de la ilustración ni el resultado real de impresión.

## Requisitos de hardware

- Los presets `beast` y `tape` funcionan solo con CPU tras instalar las dependencias de Python 3.12 o superior.
- Los presets con texto a imagen (`jade`, `mountains`, `orbit`, `ocean`) requieren una GPU con soporte de Vulkan y drivers actualizados; el dispositivo por defecto es `vulkan0`.
- Descarga de pesos estimada en unos 5,27 GB (FLUX.2 Klein 4B Q4_K_M, Qwen3-4B Q4_K_M y VAE de FLUX.2), más espacio adicional para la fusión de fragmentos durante la instalación.
- La VRAM exacta de inferencia no está publicada; el autor diferencia explícitamente el tamaño en disco de la memoria de ejecución.
- Opciones de despliegue: `stable-diffusion.cpp` (Vulkan) para inferencia local, con ejecutable de la release `master-1352-400a530`; el resto del flujo es Python puro (CLI `infer.py`, app Tkinter `app.py`).
- La descarga automática (`setup_models.py`) está orientada a Windows x64; otros sistemas requieren adaptar el script o descargar los pesos manualmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se ha encontrado una comparativa con modelos similares en la información disponible. El proyecto combina un generador de texto a imagen de propósito general (FLUX.2 Klein 4B) con una capa específica de composición para PCB; no se dispone de datos de otros proyectos de serigrafía generativa que sirvan de referencia.

| Proyecto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PCB-Color-Silk | 91 pesos propios + 7,982B en componentes externos | No aplica | No disponible | Hugging Face (repo sin pesos generativos) |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia del repositorio no está declarada, por lo que no se puede asumir uso comercial permitido; las licencias de FLUX.2 Klein 4B, Qwen3-4B y `stable-diffusion.cpp` son independientes y hay que revisarlas.
- Solo cubre la cara superior de una placa única (`单板顶面`); no contempla placas de dos caras, paneles ni caras inferiores.
- La comprobación de alineación solo cubre los objetos registrados en el `board.json`; los requisitos reales de proceso, panelización y el registro final de la imagen deben verificarse frente al pedido de fabricación.
- Requiere complementar manualmente zonas prohibidas (tornillos, cables) que el Gerber no marca.
- Los presets `beast` y `tape` necesitan un par de agujeros circulares de altura aproximadamente igual a izquierda y derecha; sin ellos hay que usar otro preset.
- Los modelos de texto a imagen no están ajustados al estilo PCB: pueden producir ilustraciones no imprimibles o de estética inadecuada; el propio autor indica que las métricas no evalúan belleza ni resultado de impresión.
- La salida está limitada a archivos de menos de 2.000.000 de bytes (ejemplo: 1320 × 660 px).
- El flujo de descarga automática está orientado a Windows x64 y necesita GPU con Vulkan.
- Riesgo de sesgos y alucinación del generador de imágenes: prompts e ilustraciones generadas pueden incluir contenido no deseado o inapropiado para una placa; conviene revisar la imagen antes de fabricar.
- El idioma de los prompts es chino; no se documenta soporte de instrucciones en castellano.
- El repositorio tiene tamaño 0,0 GB: no contiene los pesos de los modelos generativos ni el binario de Vulkan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JasonYANG170/PCB-Color-Silk
- FLUX.2 Klein 4B GGUF (unsloth): https://huggingface.co/unsloth/FLUX.2-klein-4B-GGUF
- Qwen3-4B GGUF: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- FLUX.2 Klein 4B (Black Forest Labs): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- stable-diffusion.cpp (release concreta): https://github.com/leejet/stable-diffusion.cpp/releases/tag/master-1352-400a530
- Documentación de EasyEDA: importación de imágenes: https://prodocs.lceda.cn/cn/pcb/place-image/
- Documentación de EasyEDA: serigrafía en color: https://prodocs.lceda.cn/cn/pcb/other-draw-colorful-silkscreen/
- Documentación del proyecto (en el repo): `docs/board-format.md`, `docs/layout.md`, `docs/model_size.json`, `examples.md`, `evaluation.json`
