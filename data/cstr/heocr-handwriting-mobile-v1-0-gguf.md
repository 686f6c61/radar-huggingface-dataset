# cstr/heocr-handwriting-mobile-v1.0-GGUF

## Resumen

HeOCR Hebrew handwriting line reader mobile v1.0 (CrispEmbed GGUF) es una conversión a formato GGUF del modelo `HeOCR/heocr-reader-handwriting-mobile` v1.0, un reconocedor de líneas de escritura manuscrita en hebreo desarrollado por HeOCR y redistribuido por el usuario `cstr` bajo licencia Apache-2.0. Resuelve el problema de reconocimiento óptico de escritura manuscrita (HTR) a nivel de línea, transformando una imagen de línea en texto hebreo en orden lógico de lectura.

El modelo es deliberadamente compacto: 7.321.943 parámetros (81 tensores) distribuidos en una arquitectura híbrida CNN-transformer (HTR-VT con cabeza CTC) que procesa imágenes en escala de grises de 64 px de alto y hasta 2048 px de ancho. Es relevante porque demuestra que es posible ejecutar HTR real en CPU y en dispositivos de recursos limitados con un modelo de apenas 15 MB en F16, sin depender de GPU.

La conversión a GGUF se ha realizado con la herramienta CrispEmbed para su motor `heocr` (id 29), que incorpora decodificación con beam search, un modelo de lenguaje de caracteres de 6-gramas y escalas de anchura múltiples para mejorar la precisión sobre escritura real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida CNN + transformer (HTR-VT con cabeza CTC): 5 bloques convolucionales (80/160/160/320/320) + 4 capas de encoder transformer (256d, 4 cabezas, FFN 768) |
| Parámetros totales | 7.321.943 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en sentido de LLM; entrada de línea de 64 px de alto y anchura múltiplo de 4 hasta 2048 px; 55 clases CTC (54 caracteres + blank) |
| Tipos de cuantización | F16 (referencia) y Q8_0 (publicadas). Q6_K, Q5_0, Q5_K, Q4_K, Q4_0 e IQ4_NL evaluadas pero no publicadas |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (también existe ONNX upstream de referencia y un archivo F32 de 30.175.456 B) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas HTR-VT con cabeza de Connectionist Temporal Classification (CTC). La entrada es una imagen de línea en escala de grises de 64 px de alto con normalización `1 - pixel/255` y anchura múltiplo de 4 hasta 2048 px. El tronco convolutional contiene 5 bloques con 80/160/160/320/320 canales, seguido de un encoder transformer de 4 capas con dimensión 256, 4 cabezales de atención y FFN de 768. La salida tiene 55 clases CTC (54 caracteres más el token blank) en orden visual, que se reconvierten a orden lógico hebreo mediante el decodificador HeOCR.

La decodificación no es greedy pura en producción: el motor CrispEmbed aplica tres escalas de anchura (1.0, 0.9 y 1.1), beam search top-k de 12/8, un modelo de lenguaje de caracteres de 6-gramas y priors de palabras. El archivo de pesos proviene de un ONNX upstream con pesos int8 por canal/columna que se dequantizan exactamente antes de la conversión a GGUF. No se dispone de detalles sobre el corpus de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (no aplicable en un modelo CTC). La conversión se validó etapa por etapa (`crispembed-diff`, 58 etapas) contra ONNX Runtime, con paridad completa para F32 y F16.

## Capacidades

- Reconocimiento de líneas de escritura manuscrita en hebreo (una línea por imagen).
- Conversión automática de orden visual a orden lógico de lectura hebreo.
- Decodificación con beam search, modelo de lenguaje de 6-gramas y priors de palabras integrados en el motor.
- Entrada de imagen en escala de grises con anchura variable (múltiplo de 4 hasta 2048 px).
- Ejecución en CPU (WASM y batching multi-línea no han sido probados según el autor).
- No soporta tool calling, agentes, visión general ni otros idiomas distintos del hebreo.

## Casos de uso

- Digitalización de archivos manuscritos hebreos: el modelo reconoce líneas de documentos escaneados (7 de las 100 líneas del panel de evaluación son de escáner) con CER micro de 0,1259 en el subconjunto `scanner`, adecuado para pipelines de digitalización archivística.
- Procesamiento de fotografías de notas manuscritas: el subconjunto `phone_photo` del panel de evaluación obtiene CER micro de 0,1938, lo que permite extraer texto de fotos tomadas con móvil en aplicaciones de captura documental.
- Integración en aplicaciones móviles y de escritorio sin GPU: con 15,8 MB en F16 y ejecución en CPU, es viable embeberlo en apps ligeras de OCR hebreo (por ejemplo, en el flujo `CRISPEMBED_HEOCR_OCR=1 ... --ocr-pipeline page.png`).
- OCR de documentos familiares e históricos: el subconjunto `staff_family` obtiene CER micro de 0,0942, el mejor del panel, útil para proyectos de genealogía o preservación de correspondencia manuscrita.
- Análisis de documentos con calidad heterogénea: los subconjuntos `text_doubtful` (0,1182) y `text_clear` (0,2863) muestran el comportamiento esperable para filtrar o marcar líneas que requieran revisión humana.
- Investigación en HTR de bajo coste computacional: el modelo sirve como línea base reproducible para comparar cuantizaciones (barrido F16/Q8_0/Q6_K/Q5/Q4 documentado) y para estudiar decodificación CTC con LM en hebreo.

## Benchmarks y rendimiento

Resultados publicados en la model card (panel de 100 líneas CC0-1.0 de `HeOCR/hebrew-handwriting-lines-v1`, DEV, row 480):

| Métrica | F16 (este modelo) | v1.4 (referencia previa) |
|---|---|---|
| CER normalizado micro | 0,1869 | 0,2694 |
| CER normalizado macro | 0,2233 | 0,2634 |
| CER bruto micro / macro | 0,1882 / 0,2241 | no disponible |
| CER sin puntuación | 0,1759 | no disponible |
| WER micro | 0,5520 | 0,7330 |
| Líneas exactas | 0 / 100 | no disponible |
| Tiempo total | 400,9 s con 3 workers | no disponible |

Barrido de cuantización sobre 9 líneas (fixture + 8 líneas de estrés renderizadas):

| Formato | Líneas exactas | Mismatches argmax | Logits cos_global mínimo |
|---|---|---|---|
| F16 | 9/9 | 0/2.274 | 1,0000000 |
| Q8_0 | 8/9 | 0/2.274 | 0,9999973 |
| Q6_K | 8/9 | 0/2.274 | 0,999985 |
| Q5_0 | 9/9 | 1/2.274 | no disponible |
| Q5_K | 6/9 | 3/2.274 | no disponible |
| Q4_K | 6/9 | 4/2.274 | no disponible |
| Q4_0 | 6/9 | 3/2.274 | no disponible |
| IQ4_NL | 8/9 | 4/2.274 | no disponible |

Subconjuntos del panel de CER normalizado micro: `staff_family` 0,0942; `text_doubtful` 0,1182; `scanner` 0,1259; `phone_photo` 0,1938; `text_clear` 0,2863; `kids` 0,3525. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K (no aplican a un modelo OCR).

## Requisitos de hardware

- VRAM estimada: no requiere GPU (el autor indica ejecución exclusivamente en CPU); en F16 los pesos ocupan 15,85 MB y en Q8_0 13,05 MB.
- GPU recomendadas: ninguna; no se reportan resultados en GPU.
- Cabe en GPU consumer: sí, en cualquier GPU, aunque el despliegue previsto es CPU.
- Opciones de despliegue: runtime `crispembed` (`build/crispembed -m heocr-handwriting-mobile --ocr line.png` y modo pipeline `--ocr-pipeline page.png --ocr-engine heocr --ocr-rec ...`). No se documenta soporte para llama.cpp, vLLM, Ollama ni TGI (el archivo es GGUF pero para el motor CrispEmbed `heocr` id 29, no para motores LLM).
- Latencia y throughput: 400,9 s de pared para 100 líneas con 3 workers (aproximadamente 4 s por línea en CPU con paralelismo de 3). La variable `CRISPEMBED_HEOCR_BENCH=1` imprime tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | CER micro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR handwriting mobile v1.0 GGUF (este) | 7.321.943 | Línea 64 px alto, hasta 2048 px ancho | 0,1869 (panel DEV, 100 líneas) | Apache-2.0 | GGUF (F16, Q8_0) |
| HeOCR v1.4 (referencia previa citada) | no disponible | Línea, mismo pipeline | 0,2694 | Apache-2.0 (upstream) | no disponible en esta ficha |
| Hermanos CRNN HeOCR 48 px (print, modern, pointed, literature, fullypointed, table) | no disponible | Línea 48 px | no disponible | Apache-2.0 (upstream) | No cubiertos por este archivo según el autor |

No se dispone de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- El dataset público de escritura manuscrita no tiene split TEST reservado: DEV es el split interno de HeOCR, 50 de las 100 filas están marcadas como `text_doubtful`, hay solo 3 escritores y 93 fotos de móvil frente a 7 de escáner. El panel de CER es una comparación acotada, no una estimación poblacional.
- Riesgo elevado de errores en líneas manuscritas infantiles (CER micro 0,3525) y en texto claro (0,2863); WER micro de 0,5520 indica que la mitad de las palabras no coinciden exactamente.
- Una línea por imagen; no hay soporte de batching multi-línea ni ejecución WASM verificada.
- Solo hebreo; no cubre otros idiomas ni los hermanos CRNN 48 px ni los detectores de notas/tablas del ecosistema HeOCR.
- Un archivo de 4 bits requeriría su propia puerta de validación de CER sobre escritura real; las cuantizaciones de 4 bits publicadas en el barrido muestran 3-4 mismatches argmax sobre 2.274 y 6/9 líneas exactas, por lo que no se recomiendan sin validación previa.
- Licencia Apache-2.0 en upstream y en esta conversión; respetar `LICENSE` y `NOTICE` del repositorio upstream.
- El GGUF usa el motor CrispEmbed `heocr` (id 29) y no es compatible directamente con motores LLM tipo llama.cpp estándar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/heocr-handwriting-mobile-v1.0-GGUF
- Modelo upstream ONNX: `HeOCR/heocr-reader-handwriting-mobile` (revisión `6af35e973a04d0e2ae0d5c14c53d915e63863c2a`), en Hugging Face
- Dataset de evaluación: `HeOCR/hebrew-handwriting-lines-v1` (revisión `031ab427...`), en Hugging Face
- Los resultados de búsqueda web devueltos para «cstr» (Wikipedia, ScienceDirect, Microsoft Learn) corresponden al término ingenieril *continuous stirred-tank reactor* y a la función `CStr` de Visual Basic; no están relacionados con este modelo y se descartan.
