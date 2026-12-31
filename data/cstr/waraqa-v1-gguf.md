# cstr/waraqa-v1-GGUF

## Resumen

Waraqa v1 GGUF es la conversión al formato GGUF de Waraqa v1, un reconocedor OCR de líneas de texto impreso en árabe desarrollado originalmente por iEasyBooks (repositorio `ieasybooks-org/waraqa`) y empaquetado por el usuario `cstr`. El modelo resuelve la transcripción de recortes de una sola línea de árabe impreso —tanto prensa moderna como texto clásico *turath*, conservando diacríticos y marcas coránicas tal como aparecen impresas— y devuelve la cadena de texto correspondiente.

Con 11,78 millones de parámetros y una cabeza CTC sobre un codificador convolucional y transformer, es un modelo muy ligero pensado para ejecutarse en CPU. La relevancia de esta publicación concreta es el formato: no son pesos para llama.cpp, sino un grafo GGUF propietario (`general.architecture = waraqa`) consumible únicamente por el motor OCR `waraqa` (id 28) de CrispEmbed, lo que permite inferencia sin dependencias de Python ni de ONNX Runtime.

Se publican tres recetas de cuantización (F16, Q6_K y Q8_0) con paridad verificada frente al ONNX original, aunque el autor advierte explícitamente de que no se trata de una reivindicación de calidad: no existe todavía una evaluación CER sobre escaneos reales frente a alternativas como Tesseract-LSTM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador convolucional + bloques transformer con cabeza CTC (arquitectura `waraqa` en GGUF; derivada de Ketab OCR) |
| Parametros totales | 11.777.408 (11,78 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; entrada fija de imagen con `line_height = 64` px y `max_width = 2048` px, salida de hasta 224 clases (223 símbolos del alfabeto + blank CTC) |
| Tipos de cuantizacion | F16 (sesgos y normas en F32), Q6_K, Q8_0. No se publican recetas de 4 bits (`q4_k`, `q4_0`, `iq4_nl`, `q5_k`) |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (grafo CrispEmbed; no compatible con llama.cpp). Origen: ONNX `models/v1.onnx` |

## Arquitectura y entrenamiento

El modelo es una red híbrida de reconocimiento de texto de línea: un *stem* convolucional (8 convoluciones que se mantienen en F16 en todas las recetas) alimenta bloques de atención con proyecciones `attn.qkv`, `attn.out`, `ffn.up` y `head` de anchura 384/224, más `enc.blk.*.ffn.down` (ne0 1536) y `proj.weight` (ne0 1024). El tramo convolucional contiene un único BatchNorm en modo evaluación que el conversor pliega en la convolución precedente. La salida es una secuencia de logits sobre 224 clases (clase 0 = blank CTC) que se decodifica con CTC.

La conversión la realiza el script `models/convert-waraqa-to-gguf.py` de CrispEmbed: transpone los pesos MatMul al layout `[in, out]` de ggml, mantiene en F32 los sesgos, normas y pesos posicionales unidimensionales y almacena como metadatos GGUF el alfabeto (`waraqa.alphabet`, 223 entradas), `waraqa.line_height=64`, `waraqa.max_width=2048`, `waraqa.num_classes=224` y la geometría de capas, de modo que el runtime no necesita Python. En Q6_K, las matrices de anchura 384/224 no son múltiplos del bloque k-quant y caen a Q8_0: el resultado son 7 tensores Q6_K, 19 Q8_0 y 8 convoluciones del stem en F16.

No se dispone de información en la documentación proporcionada sobre el volumen de datos de entrenamiento, la composición del corpus ni sobre si se aplicó ajuste supervisado adicional o RLHF; tampoco se detalla el mecanismo de atención empleado más allá de la topología de capas descrita.

## Capacidades

- Reconocimiento óptico de caracteres sobre recortes de una sola línea de árabe impreso (prensa moderna y texto clásico *turath*).
- Conservación de diacríticos y marcas coránicas tal como aparecen impresas.
- Decodificación CTC secuencial caracter a caracter sin dependencias de Python en tiempo de inferencia.
- Ejecución en CPU con el runtime CrispEmbed, incluido registro integrado de modelos (`waraqa-v1-f16`, `waraqa-v1-q6_k`, `waraqa-v1-q8_0`).
- Salida de texto a partir de imagen (`image-to-text`, `pipeline_tag` del Hub).
- No soporta tool calling, modo razonamiento, agentes, visión general, audio ni generación libre de texto: es un reconocedor de líneas, no un modelo de lenguaje.

## Casos de uso

- Digitalización de libros clásicos árabes (*turath*): el modelo transcribe líneas impresas conservando diacríticos y marcas coránicas, lo que evita tener que reconstruir post hoc esas anotaciones en corpus teológicos o filológicos.
- Extracción de texto de hemeroteca árabe: integrado tras un detector de líneas (DBNet o BLLA, que aporta el llamante), convierte recortes de columna en texto plano para indexación y búsqueda.
- Construcción de corpus de entrenamiento para PLN en árabe: al ejecutarse en CPU y no requerir Python, permite procesar lotes grandes de recortes en servidores sin GPU, con la cuantización Q8_0 como compromiso de fidelidad.
- Archivo y preservación documental en instituciones con presupuesto de cómputo limitado: el archivo Q8_0 ocupa 13,2 MB y el Q6_K 12,3 MB, caben en cualquier equipo y pueden desplegarse en entornos aislados sin gestor de paquetes.
- Integración en pipelines de OCR existentes en formato ONNX: los pesos F16 muestran paridad numérica con el ONNX original (coseno mínimo 1,0000000 en logits y texto idéntico en 65/65 posiciones del fixture de prueba), de modo que la migración a CrispEmbed es un cambio de motor sin recalibración.
- Reconocimiento de líneas de texto impreso en aplicaciones de accesibilidad o lectura asistida de documentos árabes, donde el peso reducido y la latencia en CPU hacen viable la ejecución local sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni mediciones CER frente a otros motores). Las únicas métricas presentes son de paridad numérica y de estabilidad de la cuantización, medidas por el autor con el arnés de CrispEmbed (`tests/results/waraqa/20261231/`):

| Prueba | Resultado |
|---|---|
| Paridad etapa a etapa F32 vs ONNX (53 salidas del grafo, fixture real árabe) | 53/53 PASS, cos_min = 1,0000000, max_abs logits 3,1e-5, texto idéntico, 0/65 discrepancias de argmax |
| Paridad etapa a etapa F16 vs ONNX | 53/53 PASS, stem0 cos_min 0,9999956 / max_abs 6,4e-3; logits cos_min 1,0000000 / max_abs 4,4e-3, texto idéntico, 0/65 |
| Barrido de cuantización (9 líneas: 1 fixture real + 8 renderizadas con Geeza Pro) F16 | 9/9 líneas iguales a referencia, 0/844 argmax distintos |
| Barrido Q6_K | 9/9 líneas, 0/844 argmax distintos, cos_global mín/media 0,999985/0,999987, 0 filas de etapa < 0,999 |
| Barrido Q8_0 | 9/9 líneas, 1/844 argmax distintos, cos_global mín/media 0,999992/0,999994, 1 fila de etapa < 0,999 |
| Recetas de 4 bits (`q4_k`, `q4_0`, `iq4_nl`, `q5_k`) | 6–11/844 decisiones de argmax alteradas; no publicadas |
| Smoke de runtime con el fixture real | Los tres archivos decodifican `أبجدية عربية` |

## Requisitos de hardware

- VRAM: no requiere GPU. El modelo está pensado para ejecución en CPU; el mayor archivo (F16, 23.635.360 bytes) cabe sobradamente en la memoria de cualquier CPU.
- GPU recomendadas: no aplica; no se documenta backend GPU en la información disponible.
- Compatibilidad en GPU de consumo: innecesaria por tamaño, pero irrelevante porque el formato GGUF `waraqa` no es cargable por llama.cpp ni por otros runtimes GGUF genéricos.
- Opciones de despliegue: únicamente CrispEmbed con su motor `waraqa` (id 28, variable de entorno `CRISPEMBED_WARAQA_OCR=1`) o su registro integrado de modelos (`-m waraqa-v1-f16`, `waraqa-v1-q6_k`, `waraqa-v1-q8_0`). La ruta alternativa es el ONNX original `ieasybooks-org/waraqa` con ONNX Runtime.
- Latencia y throughput: no disponible. Las mediciones publicadas se limitan a paridad numérica y a 9 líneas de barrido en CPU, sin tiempos por línea ni caracteres por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Waraqa v1 GGUF (este) | 11,78 M | Línea de 64 px de alto, hasta 2048 px de ancho | Sin CER publicado; paridad verificada frente al ONNX y con cuantizaciones | Apache-2.0 | Hub, solo GGUF CrispEmbed |
| Waraqa v1 ONNX (`ieasybooks-org/waraqa`) | 11,78 M | Igual | Igual (modelo base del que deriva esta conversión) | Apache-2.0 | Hub, ONNX Runtime |
| Tesseract-LSTM `ara` | No disponible | Línea o página | No comparado en la documentación disponible | Apache-2.0 | Repositorio Tessdata |
| Qari 2B | ~2.000 M (según la nomenclatura del modelo) | No disponible | No comparado en la documentación disponible | No disponible | No disponible en la información proporcionada |

La comparación de rendimiento con Tesseract-LSTM `ara` y Qari 2B no se ha ejecutado todavía, según el propio autor del repositorio; no hay datos para establecer qué motor reconoce mejor escaneos reales en árabe.

## Limitaciones y advertencias

- No es una reivindicación de calidad: solo se han medido un fixture real y ocho líneas renderizadas; no existe todavía un panel CER sobre escaneos reales en árabe.
- El espaciado entre palabras, los diacríticos y las marcas coránicas requieren un panel independiente de evaluación; la validación actual no los cubre.
- El reconocedor procesa un único recorte de línea: la detección de líneas de la página (DBNet o BLLA) la debe aportar el llamante.
- Los archivos solo son compatibles con CrispEmbed: no son cargables en llama.cpp ni en runtimes GGUF de propósito general.
- No se ha convertido ni publicado la variante INT8 ONNX upstream (`v1-int8.onnx`).
- Solo se convierte el lector de líneas (`models/v1.onnx`); el pipeline de libros upstream (layout, tablas, pareados, respaldo en inglés) queda fuera del repositorio.
- Las cuantizaciones de 4 bits se descartan porque alteran entre 6 y 11 decisiones de argmax de 844; no deben usarse si se requiere fidelidad.
- Riesgo de alucinación: no evaluado ni documentado; sin CER no puede acotarse el porcentaje de caracteres erróneos en entradas fuera de dominio.
- Sesgos: no se documenta información sobre sesgos por tipo de imprenta, época o calidad de escaneo.
- Restricciones de licencia: Apache-2.0 permite uso comercial y redistribución con atribución y conservación de avisos; el aviso de copyright de iEasyBooks y los ficheros `LICENSE`, `NOTICE` y `UPSTREAM.md` se incluyen sin modificar y deben mantenerse.
- Metadatos del repositorio: el tamaño del repo figura como 0,0 GB y no constan descargas ni likes; el paquete es reciente (creado y actualizado el 31 de diciembre de 2026) y carece de adopción pública verificable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/waraqa-v1-GGUF
- Modelo base: https://huggingface.co/ieasybooks-org/waraqa
- Runtime CrispEmbed (commit referenciado en la model card): https://github.com/CrispStrobe/CrispEmbed/tree/2e7cf7309c9bbef7967a9aae022c9a7b594269c3
- Búsqueda web: sin resultados relevantes. Todos los resultados devueltos corresponden al acrónimo CSTR (reactor de tanque agitado continuo, función `CStr` de Visual Basic, centro sanitario de Toulouse) y no guardan relación con el modelo.
