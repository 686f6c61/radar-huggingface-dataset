# FabriThomas/SteelyScanner

## Resumen

SteelyScanner es un pipeline híbrido de visión por computador orientado a la identificación automática de componentes de hardware de PC (GPU, CPU, placa base, RAM, fuente de alimentación, refrigeración, ventiladores y chasis) a partir de fotografías, tanto de piezas sueltas como montadas dentro de una caja. Lo desarrolla Fabrício Notoya Thomas en el marco del proyecto Steely de la Escola de TI de UniCesumar (Brasil), y se publica en Hugging Face como repositorio ONNX de 3,2 GB bajo licencia MIT.

No es un modelo único sino una cadena determinista de tres etapas: un pre-OCR en alta resolución (RapidOCR DBNet aislado en CPU, con rotaciones y barrido radial en hubs de ventiladores) que alimenta un detector de cajas YOLO11s afinado a 1024 px, seguido de un clasificador jerárquico ConvNeXt-Small (L1–L4) con calibración por temperature scaling y un espacio métrico ArcFace de 512 dimensiones con sub-centroides multimodales K=5. La salida es un JSON estructurado que puede convertirse directamente en un borrador de anuncio para el marketplace Steely.

Su relevancia práctica está en la vertical concreta: cubre 618 clases canónicas repartidas entre seis categorías de hardware, con validación cruzada física (por ejemplo, socket AM4 frente a DDR4) que descarta combinaciones incoherentes antes de emitir el resultado. El pipeline está diseñado para ejecutarse en una GPU de consumo (AMD Radeon RX 9060 XT de 16 GB) mediante `onnxruntime-directml`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido de visión: RapidOCR DBNet (CPU) + YOLO11s (detección) + ConvNeXt-Small (clasificación jerárquica L1–L4) + ArcFace 512-D con sub-centroides K=5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, Opset 17) |
| Idiomas soportados | no disponible (OCR entrenado sobre part numbers y texto de etiquetas de hardware) |
| Licencia | MIT / proyecto académico Escola de TI UniCesumar |
| Formato de pesos | ONNX (ejecución con `onnxruntime-directml`, Opset 17) |

## Arquitectura y entrenamiento

El pipeline opera en tres etapas estrictas. El estadio 0 ejecuta pre-OCR sobre la imagen original a hasta 2000 px con RapidOCR DBNet aislado en `CPUExecutionProvider`, aplica rotaciones de 90, 180 y 270 grados, un barrido radial de ±40 grados en los hubs de ventiladores y un diccionario fonético con decodificador de part numbers (`ocr_autocorrect.py`). El estadio 1 es un detector YOLO11s de 8 clases (gpu, cpu, motherboard, ram, psu, cpu_cooler, case_fan, case_chassis) afinado a 1024 px y ejecutado en DirectML. El estadio 2 recorta cada componente, lo redimensiona a 384×384, lo pasa por un backbone ConvNeXt-Small (`fb_in22k_ft_in1k_384`) con cabezas jerárquicas L1–L4 calibradas por temperature scaling, y proyecta la representación en un espacio métrico ArcFace de 512 dimensiones con K=5 sub-centroides; por último aplica una matriz de validación cruzada física (AM4 implica DDR4, socket frente a bracket de refrigeración, balance de vatios).

Los datos de entrenamiento combinan 2.119 imágenes reales preprocesadas (eliminación de EXIF, filtro de nitidez laplaciano ≥ 35,0, conversión a WebP al 92 %, autoetiquetado con un VLM Schema V4) con un split anti-fuga 80/10/10 agrupado por publicación de origen y clúster de pHash de 64 bits (distancia de Hamming ≤ 4). A eso se suma una recolección y canonicalización desde TechPowerUp con 618 clases entre 2008 y la actualidad: 140 clases de GPU (70.004 recortes), 175 de CPU y refrigeración (17.500), 156 de placa base (15.600), 70 de RAM (17.500), 42 de PSU (10.500) y 35 de chasis (8.750), con muestreo estratificado en 7 franjas de precio en Mercado Livre y OLX. El aumento sintético emplea homografía 3D (±25° de tilt/pitch, ±20° de yaw, ±12° de roll) para expandir cada semilla real a 500 instancias por clase. No se documenta RLHF ni DPO, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Detección de objetos en imágenes de hardware con 8 clases de componentes (GPU, CPU, placa base, RAM, PSU, refrigerador de CPU, ventilador de caja y chasis).
- Clasificación jerárquica en cuatro niveles: categoría (L1), marca (L2), generación (L3) y modelo o tier (L4), con calibración de probabilidades por temperature scaling.
- Reconocimiento de texto sobre etiquetas y serigrafías mediante OCR en alta resolución (hasta 2000 px), con corrección fonética y decodificación de part numbers.
- Reconocimiento métrico de instancias mediante embeddings ArcFace de 512 dimensiones con K=5 sub-centroides multimodales (recall@3 en L5).
- Manejo de rotaciones (90, 180 y 270 grados) y de un barrido radial de ±40 grados en hubs de ventiladores.
- Validación cruzada física de compatibilidad entre componentes detectados (socket frente a tipo de memoria, socket frente a anclaje de refrigeración, balance de vatios).
- Generación de salida JSON estructurada y borrador de anuncio de marketplace mediante el endpoint `POST /scan_to_listing`.
- No soporta tool calling, razonamiento multi-paso ni generación de texto libre; no es un modelo de lenguaje.

## Casos de uso

- **Autocompletado de anuncios en marketplace de segunda mano:** a partir de una foto del componente, el pipeline devuelve título, fabricante, categoría, modelo/SKU y especificaciones técnicas listos para publicar en Steely vía `POST /scan_to_listing`, reduciendo el tiempo de alta de inventario.
- **Inventario de taller o tienda de informática:** fotografiar lotes de piezas sueltas y obtener un JSON con categoría, marca, generación y modelo para conciliar stock, con el clasificador jerárquico L1–L4 resolviendo la identificación sin intervención manual.
- **Verificación de compatibilidad en configuración de PC:** el estadio 2 aplica la matriz de validación cruzada física (por ejemplo, socket AM4 frente a DDR4, anclaje de refrigeración 90×54 mm) para avisar de combinaciones incoherentes antes de que el usuario compre o monte.
- **Detección de componentes dentro de una caja cerrada:** el detector YOLO11s está entrenado para reconocer piezas a través de vidrio fumé o transparente con reflejos y cableado interno, útil para auditorías de equipos montados sin desmontarlos.
- **Control de calidad en recepción de devoluciones:** comparar el componente fotografiado con el SKU declarado en el ticket; la combinación de OCR de part number y clasificación L4 permite detectar discrepancias de modelo o tier.
- **Catalogación masiva de hardware histórico:** con clases canónicas desde 2008, el pipeline sirve para digitalizar colecciones o lotes antiguos (GPU, placas y memorias descatalogadas) que no aparecen en catálogos actuales.
- **Asistencia a peritaje visual preliminar:** el OCR en alta resolución sobre serigrafías y etiquetas aporta evidencia textual estructurada para revisión humana, aunque el propio autor excluye el uso forense o pericial legal.

## Benchmarks y rendimiento

Detector de objetos (etapa 1, YOLO11s) sobre conjunto de test held-out independiente:

| Metrica | Valor obtenido | Umbral de aceptacion | Estado |
|---|---|---|---|
| mAP@50 | 81,16 % (0,8116) | ≥ 70,0 % | Aprobado |
| mAP@50-95 | 61,75 % (0,6175) | ≥ 50,0 % | Aprobado |
| Precision global | 82,31 % (0,8231) | ≥ 75,0 % | Aprobado |
| Recall global | 73,11 % (0,7311) | ≥ 70,0 % | Aprobado |

Clasificadores jerárquicos (etapa 2, ConvNeXt-Small L1–L4), top-1 por nivel y especialista:

| Nivel | GPU | CPU/Cooler | Placa base | RAM |
|---|---|---|---|---|
| L1 (categoría) | 100,0 % | 97,9 % | 99,4 % | 100,0 % |
| L2 (marca) | 99,9 % | 94,9 % | 96,2 % | 97,8 % |
| L3 (generación) | 99,2 % | 66,7 % (IHS Gen) | 91,5 % | 94,1 % |
| L4 (modelo/tier) | 98,1 % | 68,3 % | 88,4 % | 92,0 % |

La métrica L5 (recall@3 con sub-centroides K=5) aparece en la model card sin valor numérico desglosado en la información disponible. No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- Entorno de referencia del autor: GPU AMD Radeon RX 9060 XT con 16 GB de VRAM, ejecutando ONNX con `onnxruntime-directml` (`DmlExecutionProvider`, Opset 17) y precalentamiento de shaders HLSL.
- El OCR (RapidOCR DBNet) se aísla deliberadamente en `CPUExecutionProvider` para evitar recompilaciones dinámicas de shader y suspensiones TDR de Windows (código 887A0005).
- VRAM estimada para inferencia: no disponible de forma explícita; el repo ONNX ocupa 3,2 GB, por lo que el peso de los modelos cargados simultáneamente queda por debajo de esa cifra.
- No se documenta compatibilidad con CUDA ni con TensorRT; el backend descrito es DirectML sobre Windows, aunque los ficheros ONNX son portables a otros execution providers de ONNX Runtime.
- Opciones de despliegue: `onnxruntime-directml` (referencia), y en general cualquier runtime compatible con ONNX Opset 17. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas frente a alternativas en la información disponible. Como referencia de categoría, los pipelines de detección y clasificación de componentes de PC suelen combinar un detector tipo YOLO con un clasificador de imagen; este proyecto se distingue por añadir OCR determinista, clasificación jerárquica en cuatro niveles, embeddings métricos ArcFace y validación física cruzada, además de publicar pesos ONNX con licencia MIT. Los datos concretos de los modelos alternativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Fuera de alcance: hardware móvil o integrado (portátiles, chips BGA soldados, smartphones).
- Lectura de texto con oclusión mecánica superior al 80 % sin pistas adicionales del usuario.
- No apto para peritaje forense ni para verificación legal de autenticidad interna de circuitos integrados (delidded).
- El especialista CPU/Cooler muestra un rendimiento claramente inferior en L3 (66,7 % en generación por IHS) y L4 (68,3 %), por lo que la identificación fina de procesadores y refrigeradores requiere revisión humana.
- El recall global del detector (73,11 %) implica que aproximadamente una de cada cuatro instancias puede no detectarse en el conjunto de test, con el consiguiente riesgo de clasificación ausente en escenas con oclusión o cableado denso.
- El clasificador está calibrado con temperature scaling, pero no se documentan análisis de sesgo por marca, franja de precio o calidad de imagen.
- La licencia indicada es MIT con atribución a proyecto académico; conviene verificar los términos de los datasets de origen (TechPowerUp, Mercado Livre, OLX) antes de un uso comercial a gran escala, dado que la model card no detalla restricciones de redistribución de las imágenes fuente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado en Hugging Face, lo que sugiere un artefacto de publicación reciente y sin validación externa independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FabriThomas/SteelyScanner
