# 13fragments/doc-decision-0.8b

## Resumen

doc-decision-0.8b es un modelo de decisión multimodal de 0,85 mil millones de parámetros, desarrollado por 13fragments como ajuste fino supervisado (LoRA fusionado) del modelo davanstrien/ocr-decision-0.8b, que a su vez se basa en la arquitectura Qwen3.5. No es un modelo generativo de texto libre: es un clasificador de opciones múltiples que devuelve probabilidades calibradas sobre un conjunto de alternativas en una sola pasada hacia delante, diseñado específicamente para la triaje de documentos históricos en alemán (escritura Kurrent y tipografía Fraktur) y de PDF modernos antes y después del OCR.

El problema que resuelve es concreto y operativo: en pipelines de digitalización masiva, antes de lanzar un motor OCR es necesario decidir si una página está en blanco, cuál es su orientación (0°, 90° horario, 180°, 90° antihorario), si contiene un pliego de dos páginas, qué tipo de escritura emplea (Kurrent, Fraktur, Antiqua, mixta) y si el resultado del OCR posterior ha sufrido errores graves como bucles, páginas repetidas o desalineación. Este modelo automatiza esas decisiones con alta precisión y bajo coste computacional.

Su relevancia actual radica en la combinación de tamaño reducido (cabe en GPUs de consumo y en CPU), licencia Apache-2.0, formato GGUF disponible para despliegue local con llama.cpp, y una mejora sustancial frente al modelo base en tareas de orientación y detección de escritura histórica, con un macro de triaje de archivo de 0,9346 frente al 0,8335 del modelo de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (Qwen3_5ForConditionalGeneration), ajuste fino LoRA fusionado |
| Parametros totales | 852.985.920 (0,85 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (PyTorch), GGUF Q8_0, GGUF Q4_K_M; proyector multimodal mmproj-bf16 |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de davanstrien/ocr-decision-0.8b, un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura Qwen3.5 y cargable mediante `AutoModelForImageTextToText` y `AutoProcessor`. Sobre esa base se aplicó un ajuste fino con dos semillas independientes de LoRA, cuyos pesos se fusionaron posteriormente mediante WiSE-FT con alpha = 1,00, técnica que combina los pesos ajustados con los originales para mejorar la robustez y la calibración. El resultado es un soup de dos semillas evaluado una sola vez en BF16 sobre 5.613 sondas de confirmación selladas y sondas fuera de distribución.

Los datos de entrenamiento provienen exclusivamente de fuentes con licencias comercialmente permisivas (Apache-2.0, MIT, CC0, PDM 1.0, CC-BY 4.0 y CDLA-Permissive): archivos Kurrent, periódicos austriacos, Reichsanzeiger, BSB DACH-GT, espacios en blanco de la SBB, DocLayNet v1.2 y datos de repetición de texto (text replay). El inventario completo está documentado en PROVENANCE.md y NOTICE. El modelo emplea un formato de prompt específico denominado `onejev-slot-v2` y devuelve probabilidades calibradas con temperaturas fijas (T_noul = 0,7 y T_choice = 0,8) definidas en calibration.json. La innovación principal no es arquitectónica sino de producto: convierte un modelo de lenguaje multimodal en un clasificador de decisiones con probabilidades calibradas en una sola pasada, lo que permite umbralizar y automatizar decisiones sin generación autoregresiva.

## Capacidades

- Triaje pre-OCR de páginas: detección de páginas en blanco, orientación en cuatro vías (0°, 90° horario, 180°, 90° antihorario), detección de pliegos de dos páginas y mobiliario de escaneo.
- Enrutamiento de escritura: clasificación entre Kurrent, Fraktur, Antiqua y mixta.
- Detección de tipografía Fraktur (blackletter) con precisión de 0,9964 a umbral 0,50.
- Comprobaciones post-OCR groseras: detección de bucles, páginas repetidas, desalineación de página equivocada y omisión de bloques mayores.
- Manejo de documentos históricos alemanes y de maquetaciones modernas (DocLayNet).
- Salida de probabilidades calibradas sobre opciones, no de transcripciones ni texto libre.
- Integración con tooling: CLI `triage_docs.py` con salida JSON, librería `flide` (`DecisionModel`), `transformers` y `llama.cpp`.
- Soporte bilingüe alemán-inglés en las instrucciones y opciones.

## Casos de uso

- Digitalización masiva de archivos históricos: antes de enviar cada página al motor OCR, el modelo decide en una sola pasada si la página está en blanco o requiere rotación, evitando costes de OCR sobre páginas vacías o mal orientadas. Su macro de triaje de 0,9346 lo hace fiable para este filtrado previo.
- Corrección automática de orientación en escaneos: la precisión de 0,9907 en la distinción entre 90° horario y antihorario, y de 1,0000 en el conjunto fuera de distribución ICFHR 2016, permite rotar páginas automáticamente antes del OCR sin intervención humana.
- Enrutamiento de motores OCR especializados: clasificando la escritura (Kurrent, Fraktur, Antiqua, mixta), el pipeline puede dirigir cada página al modelo OCR entrenado para ese tipo de letra, mejorando la tasa de reconocimiento global.
- Control de calidad post-OCR: el modelo detecta páginas repetidas, desalineación entre imagen y transcripción y omisiones de bloques mayores, lo que permite marcar lotes para revisión humana en lugar de publicar transcripciones defectuosas.
- Procesamiento local sin GPU en archivos y bibliotecas: con GGUF Q4_K_M (0,74 GB) y CPU-only, el modelo resuelve una decisión en aproximadamente 1,97 s y una triaje de cinco tareas en 7,88 s, adecuado para estaciones de trabajo sin acelerador.
- Despliegue en servidores con GPU modesta: en BF16 sobre una L40S, una triaje de 6,3 tareas de media tarda 278 ms, lo que permite procesar lotes de miles de páginas por hora en una sola GPU.
- Preprocesamiento en pipelines de investigación documental: investigadores que necesitan filtrar y organizar corpus de prensa histórica alemana pueden usar la CLI con salida JSON para generar informes de triaje reproducibles.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), evaluados en BF16 sobre 5.613 sondas de confirmación selladas y sondas fuera de distribución, comparados con el modelo base davanstrien/ocr-decision-0.8b:

| Comprobacion | Modelo base 0.8B | doc-decision-0.8b |
|---|---:|---:|
| Macro de triaje de archivo (5.613 sondas) | 0,8335 | 0,9346 |
| Orientación lateral 90° horario vs. antihorario, Top-1 (n=108) | 0,4907 | 0,9907 |
| Orientación fuera de distribución ICFHR 2016, Top-1 (n=50) | 0,6800 | 1,0000 |
| Pliego Kurrent de dos páginas, acc@0,50 (n=324) | 0,7346 | 0,9969 |
| Detección blackletter, acc@0,50 (n=277) | 0,9422 | 0,9964 |
| AUROC página equivocada Fraktur (null gris 0,495) | 0,9449 | 0,9890 |
| Delta AUROC medio en DocLayNet moderno (5 tareas) | baseline | +0,0120 |

Rendimiento y huella por backend (según la model card):

| Backend / artefacto | Tamano en disco | Latencia (1 decision / triaje 5 tareas) | Estado de paridad |
|---|---:|---:|---|
| GGUF Q8_0 + mmproj-bf16 (M1 Pro Metal) | 1,02 GB | 1.220 ms / 3.388 ms | 200/200 (100,0 %) vs. BF16 |
| GGUF Q8_0 + mmproj-bf16 (M1 Pro CPU) | 1,02 GB | 1.484 ms / 5.895 ms | mismos pesos, CPU offline |
| GGUF Q4_K_M + mmproj-bf16 (M1 Pro Metal) | 0,74 GB | 1.251 ms / 3.457 ms | 199/200 (99,5 %) vs. BF16 |
| GGUF Q4_K_M + mmproj-bf16 (M1 Pro CPU) | 0,74 GB | 1.972 ms / 7.878 ms | mismos pesos, menor huella |
| PyTorch BF16 (NVIDIA L40S) | 1,71 GB | — / 278 ms (media KV 6,3 tareas) | confirmación completa (5.613 sondas) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB en BF16 para los pesos del modelo; con overhead de activaciones y del proyector multimodal, un despliegue en GPU requiere del orden de 2-3 GB.
- GPU recomendadas: NVIDIA L40S (referencia del autor para BF16), así como A100, H100 o RTX 4090 sin problema por tamaño. Cualquier GPU con 4 GB o más de VRAM puede alojar el modelo en BF16.
- GPU de consumo: sí cabe en tarjetas consumer modernas (RTX 3060 en adelante, e incluso modelos con 4 GB). En Apple Silicon (M1 Pro) funciona tanto en Metal como en CPU.
- Despliegue: `transformers` (AutoModelForImageTextToText + AutoProcessor), `llama.cpp` con GGUF (Q8_0 o Q4_K_M más mmproj-bf16), la librería `flide` (DecisionModel) y la CLI `triage_docs.py` con autoarranque de `llama-server`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: en L40S BF16, 278 ms por triaje de 6,3 tareas; en M1 Pro Metal con Q8_0, 1.220 ms por decisión y 3.388 ms por triaje de cinco tareas; en M1 Pro CPU con Q4_K_M, 1.972 ms por decisión y 7.878 ms por triaje de cinco tareas.
- Almacenamiento: 0,74 GB (Q4_K_M), 1,02 GB (Q8_0) o 1,71 GB (BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doc-decision-0.8b (este) | 0,85 B | no disponible | Triaje documental histórico y moderno | Apache-2.0 | Hugging Face, GGUF, CLI |
| davanstrien/ocr-decision-0.8b | 0,8 B | no disponible | Triaje documental (base) | no disponible en la informacion | Hugging Face |
| Modelos OCR/VLM genericos de 0,5-1 B | variable | variable | Transcripcion y VQA | variable | variable |

La comparación cuantitativa disponible se limita al modelo base: doc-decision-0.8b supera a davanstrien/ocr-decision-0.8b en todas las métricas reportadas, con mejoras especialmente marcadas en orientación lateral (0,4907 a 0,9907) y pliegos Kurrent (0,7346 a 0,9969). No se dispone de datos de benchmarks frente a otros modelos de triaje documental en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo OCR: devuelve probabilidades sobre opciones, no transcripciones. No debe usarse para leer texto.
- Fuera de alcance la corrección de pruebas a nivel de línea: en pliegos densos u manuscritos Kurrent, la detección de 1-2 líneas omitidas o insertadas es débil (la tarea `fraktur_omit_2lines` obtiene 0,538 de AUROC a 1024 px).
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false` en el model-index).
- Los resultados de las rutas GGUF cuantizadas se comprobaron en paridad sobre 200 sondas de desarrollo, no se re-evaluaron sobre el conjunto completo de confirmación.
- Idiomas limitados a alemán e inglés; no se garantiza comportamiento en otras lenguas o escrituras.
- Riesgo de alucinación inherente a los modelos de lenguaje, aunque mitigado por el formato de decisión cerrada con opciones fijas; aun así, las probabilidades deben umbralizarse y no tratarse como verdad absoluta.
- Sesgos potenciales derivados de los corpus históricos utilizados (prensa austriaca, Reichsanzeiger, BSB, SBB): pueden sobrerrepresentar ciertos tipos de imprenta, épocas o maquetaciones.
- Aunque la licencia es Apache-2.0, conviene revisar PROVENANCE.md y NOTICE para confirmar el cumplimiento en usos comerciales concretos.
- La longitud de contexto no está documentada; para páginas de muy alta resolución o prompts largos puede ser necesario consultar la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/13fragments/doc-decision-0.8b
- Pesos GGUF: https://huggingface.co/13fragments/doc-decision-0.8b-GGUF
- Modelo base: https://huggingface.co/davanstrien/ocr-decision-0.8b
- CLI de triaje: https://huggingface.co/13fragments/doc-decision-0.8b/resolve/main/triage_docs.py
- Resultados completos de evaluacion: eval/RESULTS.md (en el repositorio)
- Procedencia de datos: PROVENANCE.md (en el repositorio)
- Coleccion de triaje documental historico aleman: https://huggingface.co/collections/13fragments/historical-german-document-triage-6b0fdc785a162ae012005d7f
