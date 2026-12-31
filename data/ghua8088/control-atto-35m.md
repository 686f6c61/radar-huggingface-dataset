# ghua8088/control-atto-35M

## Resumen

Control-Atto-35M es un motor híbrido de *GUI grounding* (localización de elementos de interfaz a partir de una instrucción en lenguaje natural y una captura de pantalla) desarrollado por el usuario ghua8088 y publicado en Hugging Face. Combina cinco componentes ligeros ejecutados íntegramente en ONNX Runtime: PP-OCRv6 tiny para extracción de texto, YOLO11n para detección de iconos y widgets, un MobileNetV3-Small como codificador visual de iconos, all-MiniLM-L6-v2 para embeddings semánticos de contexto OCR y un pequeño matcher perceptrón (`TinyAttoMatcher`, 55,5k parámetros) que puntúa características semánticas, visuales, espaciales y léxicas.

El conjunto suma 35,0M de parámetros y ocupa 116,83 MB en disco, lo que permite ejecutarlo en CPU sin GPU ni descargas en tiempo de ejecución. Sobre el split de validación ScreenSpot-200 obtiene 132/200 aciertos (0,660) con una latencia mediana de 1124,4 ms en un Intel Core i5-12500H, y en escritorios densos de 1920x1080 con 344 candidatos el parseo completo ronda los 2,75 s.

Su relevancia radica en ofrecer una alternativa determinista y de bajo coste a los modelos VLM grandes para automatización de escritorio, con la advertencia de que el prototipo siempre devuelve una caja aunque el objetivo no esté en pantalla y de que la licencia AGPL-3.0 impuesta por Ultralytics YOLO11 condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido ONNX: YOLO11n (detección) + PP-OCRv6 tiny (OCR) + MobileNetV3-Small (encoder de iconos) + all-MiniLM-L6-v2 (embeddings de texto) + TinyAttoMatcher (scoring) |
| Parámetros totales | 35.036.770 (35,0M): YOLO11n 2,62M; PP-OCRv6 tiny det 2,45M; PP-OCRv6 tiny rec 5,27M; IconEncoder 1,92M; TinyAttoMatcher 0,06M; all-MiniLM-L6-v2 22,71M |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo autoregresivo; el contexto lo determina el emparejamiento con el OCR más cercano) |
| Tipos de cuantización | No disponible (pesos distribuidos ya en formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`); OCR configurado con `en` en RapidOCR |
| Licencia | AGPL-3.0 (obligada por YOLO11n/Ultralytics); componentes internos Apache-2.0 y packs de iconos MIT/ISC |
| Formato de pesos | ONNX (`yolo11n.onnx`, `icon_enc.onnx`, `minilm.onnx`, `matcher.onnx`, modelos OCR en `rapidocr_models/`, `tokenizer/`, `icon_concepts.npz`) |

## Arquitectura y entrenamiento

El sistema no es un transformer generativo único, sino un pipeline en dos fases. La fase `parse_screen` ejecuta PP-OCRv6 tiny (RapidOCR con `use_cls=False` y diccionario inglés) para extraer cajas y cadenas de texto, YOLO11n con `imgsz=640`, `conf=0.15` e `iou=0.70` para detectar iconos y widgets, y después codifica recortes de 48x48 con el IconEncoder (MobileNetV3-Small) y el texto OCR más cercano con all-MiniLM-L6-v2. La fase `ground`/`ground_topk` pasa las características semánticas, visuales, espaciales y léxicas de cada candidato por `TinyAttoMatcher` (55.497 parámetros) para obtener una puntuación de relevancia; adicionalmente el campo `icon_hint` asigna etiquetas de concepto de icono desde `icon_concepts.npz` para desambiguación opcional con un VLM en modo Set-of-Mark.

El matcher se entrenó con `agentsea/wave-ui-25k` y `showlab/ShowUI-desktop` (1.000 pantallas y 16.686 pares candidato-objetivo utilizables, filtrados por MD5 contra el conjunto de validación). El IconEncoder se entrenó con 13.733 SVG (9.241 conceptos únicos de icono) renderizados desde Fluent UI System Icons (MIT), Lucide (ISC) y Tabler (MIT). El detector YOLO11n se entrenó con pantallas de interfaz sintéticas y recortes de iconos y widgets. No se documenta uso de RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Localización de elementos UI (GUI grounding): devuelve coordenadas de píxel, tipo de elemento y puntuación para una instrucción en inglés sobre una captura de pantalla.
- OCR de texto en pantalla en inglés mediante PP-OCRv6 tiny.
- Detección de iconos y widgets mediante YOLO11n.
- Emparejamiento semántico entre la instrucción del usuario y los textos/iconos detectados con all-MiniLM-L6-v2 y TinyAttoMatcher.
- Etiquetado de conceptos de icono (`icon_hint`) para desambiguación asistida por un VLM en modo Set-of-Mark.
- Ejecución completamente en CPU con ONNX Runtime, sin PyTorch ni descargas en runtime.
- Capacidades multimodales del tipo imagen-texto a texto restringidas a grounding y OCR; no se documenta generación de texto libre, tool calling, agentes multi-paso ni modo pensamiento.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Automatización de escritorio en entornos con CPU: el pipeline procesa capturas de pantalla de hasta 1920x1080 y devuelve coordenadas para hacer clic sobre botones, campos y menús identificados por nombre, con latencias de 1,1 s medianos en pantallas sencillas y ~2,75 s en escritorios densos.
- Pruebas end-to-end de aplicaciones de escritorio: integrado en frameworks como Playwright o RPA, permite localizar controles por etiqueta visible sin depender de selectores DOM ni accesibilidad del sistema.
- Asistente de accesibilidad para usuarios con dificultad visual: convierte una instrucción en inglés ("Settings", "Save") en la posición del control en pantalla para resaltarlo o activarlo.
- Extracción estructurada de pantallas: la salida de `parse_screen` (cajas de texto OCR más cajas de iconos y widgets) sirve para generar representaciones tabulares de interfaces de cara a indexación o búsqueda.
- Enrutado previo a un VLM grande: el campo `icon_hint` y las cajas candidatas permiten construir prompts Set-of-Mark para que un VLM mayor resuelva solo los casos ambiguos, reduciendo coste por llamada.
- Automatización de flujos de trabajo internos de bajo riesgo: rellenado de formularios, activación de menús o navegación entre pestañas en máquinas con recursos limitados, donde no cabe un VLM de 7B en GPU.
- Investigación sobre grounding de GUI: como línea base ligera y reproducible en ONNX para comparar contra SmolVLM, SigLIP 2 y GoClick, que el propio autor usa en `EXPERIMENTS.md`.

## Benchmarks y rendimiento

Evaluación sobre ScreenSpot-200 (12th Gen Intel Core i5-12500H, ONNX Runtime puro, sin PyTorch):

| Métrica | Valor |
|---|---|
| ControlAtto pure-ONNX (`atto/infer.py`) | 132/200 (0,660) |
| Small elements | 5/14 (0,3571) |
| Medium elements | 109/163 (0,6687) |
| Large elements | 18/23 (0,7826) |
| Latencia mediana end-to-end (`parse_screen` + `ground`) | 1124,4 ms |
| Solo detección + OCR (PP-OCRv6 tiny 302,4 ms + YOLO11n 36,4 ms) | 337,6 ms mediana |
| Escritorio denso 1920x1080 (344 candidatos): `parse_screen` | ~2,75 s (ocr 1892,1 ms; yolo 215,3 ms; enc 643,8 ms) |
| Escritorio denso: `ground` | ~8-15 ms |

El autor advierte que las 200 filas de ScreenSpot-200 se usaron repetidamente durante la selección de arquitectura e hiperparámetros, lo que introduce optimismo de selección aunque no estuvieran incluidas en los datos de entrenamiento (se filtraron por MD5 contra las imágenes de validación). No se han publicado comparativas cuantitativas con SmolVLM, SigLIP 2 o GoClick en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica, el pipeline corre en CPU con ONNX Runtime; el bundle completo pesa 116,83 MB en disco.
- GPU: no requiere GPU; el autor no documenta mediciones en A100, H100 ni RTX 4090.
- Cuela en GPU de consumo de forma trivial (2,6M parámetros de detector y ~35M totales), aunque no hay cifras de throughput en GPU publicadas.
- Despliegue: `pip install -r requirements.txt` (onnxruntime, rapidocr, tokenizers, pillow, numpy, mss) y uso directo de `atto/infer.py`; no se documenta integración con vLLM, TGI, Ollama ni llama.cpp.
- Latencia esperada en CPU: 1,12 s medianos en ScreenSpot-200 y ~2,75 s de parseo en pantallas de 1920x1080 con 344 candidatos; no se publica throughput en peticiones por segundo.
- Advertencia del autor: modificar la lógica de `atto/infer.py` (config `use_cls=False`, `imgsz=640`, `conf=0.15`, `iou=0.70`, recorte 48x48 y emparejamiento con OCR más cercano) afecta de forma apreciable a precisión y latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Grounding UI | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Control-Atto-35M | Pipeline ONNX híbrido (detección + OCR + matcher) | 35,0M | No aplica | 0,660 en ScreenSpot-200 | AGPL-3.0 | Hugging Face, 116,83 MB |
| SmolVLM | VLM generativo | No disponible en la informacion | No disponible | Mencionado en EXPERIMENTS.md sin cifras publicadas aqui | No disponible | Variable; no documentado en esta ficha |
| SigLIP 2 | Codificador imagen-texto | No disponible en la informacion | No aplica | Mencionado en EXPERIMENTS.md sin cifras publicadas aqui | No disponible | No documentado en esta ficha |
| GoClick | Grounding de GUI | No disponible en la informacion | No disponible | Mencionado en EXPERIMENTS.md sin cifras publicadas aqui | No disponible | No documentado en esta ficha |

No hay más datos comparativos en la información disponible.

## Limitaciones y advertencias

- Prototipo de investigación: el modelo siempre devuelve una caja aunque el objetivo no aparezca en pantalla, sin mecanismo de rechazo.
- Confunde etiquetas visualmente similares e iconos desconocidos; el rendimiento en elementos pequeños es bajo (5/14 en ScreenSpot-200).
- No debe usarse de forma no supervisada para acciones destructivas, envíos o compras.
- Cobertura idiomática reducida al inglés; el OCR está configurado en `en`.
- Sesgos derivados de los datasets de entrenamiento: pantallas mayoritariamente de escritorio occidental y packs de iconos de Fluent UI, Lucide y Tabler; los iconos fuera de esos estilos pueden no reconocerse.
- Licencia AGPL-3.0 por herencia de Ultralytics YOLO11: cualquier uso comercial requiere compartir el código derivado bajo AGPL-3.0 o negociar una licencia comercial separada con Ultralytics.
- Optimismo de selección en ScreenSpot-200 por evaluación repetida de las mismas 200 filas; las cifras reales en datos nuevos pueden ser inferiores.
- Dependencia fuerte de la lógica de inferencia ajustada manualmente en `atto/infer.py`; cambiar preprocesamiento o parámetros degrada precisión y latencia.
- Latencia elevada para bucles interactivos en escritorios densos (~2,75 s por captura) cuando se ejecuta en CPU.
- No incluye modo de razonamiento, function calling ni generación de texto; cualquier combinación con VLM requiere integración adicional (por ejemplo, Set-of-Mark).

## Enlaces

- Hugging Face: https://huggingface.co/ghua8088/control-atto-35M
- Repositorio incluido en el bundle: `atto/infer.py` (dentro del paquete)
- Historial de experimentos: `EXPERIMENTS.md` (incluido en el repositorio de Hugging Face)
- Dataset de entrenamiento del matcher: https://huggingface.co/datasets/agentsea/wave-ui-25k
- Dataset de entrenamiento del matcher: https://huggingface.co/datasets/showlab/ShowUI-desktop
- Packs de iconos usados en entrenamiento sintético: Fluent UI System Icons (MIT), Lucide (ISC), Tabler (MIT)
